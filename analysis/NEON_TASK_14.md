# Neon task 14: make the CLEAR CC neural network super fast (no quality loss)

You do the work. Claude only checks.

## Now
- Full CLEAR CC = `tools/xs/clear_cc.py`.
  - Linear colour/spatial fit `tools/xs/clear/clear_model4.pkl`.
  - Plus a small dilated CNN `tools/xs/clear/cnn.pt` (`cnn.py`).
  - It was trained on pixel-aligned pairs: source vs the user's own After Effects CLEAR render (~2.5/255 mean error).
  - Used in build_xsf.py as `GRADE='py:clear...'`. It is slow.
- `clearfast` = colour-only 3D LUT `tools/xs/clear/CLEAR_color.cube` + unsharp.
  - Fast, but loses the spatial / sharpen / local-contrast part.
  - You also patched its red corner in task 13.
- Find the training pairs and the existing comparison sheets (`out/xs/cc/`, `fit4.py`, `fit_cc`). Read the code first.

## Goal
- A 30 s 1080p30 clip (900 frames, 1080x1920 or 1920x1080) must be graded in **≤ 60 s wall time** on THIS machine:
  - 4 CPU cores, no GPU.
  - Include decode + encode.
- Quality must match the current full model.
  - Mean abs error vs the AE render on the held-out pairs ≤ the current full model's error + 0.3/255.
  - No visible differences: banding, halos, colour shifts, red/black holes.

### Ideas (your choice, measure each)
- Run the net at low resolution and apply full-res via a learned bilateral grid / per-frame 3D LUT + guided upsample.
- Distill into a tiny net or a LUT + detail layer.
- torch.compile / channels_last / int8 / ONNX Runtime / OpenVINO, threads = 4.
- Process frames in batches; pipe raw frames from ffmpeg and encode with ffmpeg in parallel.
- Reuse the result across static frames only if it is exact.

## Deliver
1. A new fast grader `tools/xs/clear_fast_nn.py` with the same CLI as `clear_cc.py`, and a grade key in build_xsf.py: `GRADE='clearnn'`.
   - Do not break existing keys `clearfast` and `py:clear`.
2. A benchmark in `analysis/neon14/BENCH.md`, each row with time for a 30 s clip and error vs AE:
   - old full model
   - clearfast
   - new clearnn
3. Stills, saved to `/tmp/neon14/` (not git):
   - `/tmp/neon14/compare.jpg`: rows of SOURCE | USER AE | OLD FULL | NEW FAST, on held-out pairs.
   - Plus 3 frames from `footage/prowler/src.mp4` and 3 from `footage/miami/miami1080.mp4`: SOURCE | OLD FULL | NEW FAST.
     - Include a red/purple costume frame and a skin close-up.
4. Progress lines go to `analysis/neon14/PROGRESS.txt` (append, UTC).
5. When the time is ≤ 60 s AND quality passes, write `analysis/neon14/DONE`.

## Rules
- Never commit media, model weights over 5 MB, or .cube files (they are gitignored).
- Do not git push.
- Do not change the Prowler project.
