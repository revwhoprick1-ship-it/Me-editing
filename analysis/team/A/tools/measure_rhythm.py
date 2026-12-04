#!/usr/bin/env python3
"""Frame-accurate edit rhythm, visual FX, and Demucs SFX onset analyzer (Worker A, Task 8).

Modes:
  1) Full reference pass (default):
       python3 analysis/team/A/tools/measure_rhythm.py
     Analyzes all 8 reference videos (short1..short7 + ref_fx) using out/team/A/vis/*.npz,
     4-stem demucs (out/team/A/sep/htdemucs/*) + existing stems (footage/deagzzz/sep/htdemucs/*),
     and writes out/team/A/rhythm_metrics.json.

  2) QA mode (for Lead to measure rendered a6 clips on the exact same pipeline):
       python3 analysis/team/A/tools/measure_rhythm.py --qa <clip.mp4> [--npz <clip.npz>] [--sep-dir <demucs_dir>]
"""
import os, sys, json, argparse, subprocess, tempfile
import numpy as np
import soundfile as sf


def zncc(a, b):
    af = a.astype(np.float32).ravel()
    bf = b.astype(np.float32).ravel()
    af -= af.mean()
    bf -= bf.mean()
    na = float(np.linalg.norm(af))
    nb = float(np.linalg.norm(bf))
    if na < 1e-4 or nb < 1e-4:
        return 1.0
    return float(np.dot(af, bf) / (na * nb))


def detect_cuts(d):
    """Detect every camera cut frame-accurately from vis_pass npz, separating true cuts from in-shot flashes."""
    diff = d["diff"].astype(np.float32)
    hdiff = d["hdiff"].astype(np.float32)
    Y = d["Y_mean"].astype(np.float32)
    lap = d["lap"].astype(np.float32)
    th = d["thumb"].astype(np.float32)
    fps = float(d["fps"])
    N = len(diff)
    min_gap = max(5, int(round(0.18 * fps)))  # >= 0.18s minimum shot spacing

    # 1) Candidate frame-to-frame discontinuities (hard cuts & fast transitions)
    cands = []
    for i in range(2, N - 2):
        score = float(diff[i]) + 42.0 * float(hdiff[i])
        if (diff[i] >= 16.0 or hdiff[i] >= 0.16) and score >= score_at(diff, hdiff, i - 1) and score >= score_at(diff, hdiff, i + 1):
            cands.append((i, score))

    # 2) Also check exposure/blur transition valleys/peaks where cut is spread across 4..18 frames
    win_med_Y = rolling_median(Y, int(round(1.2 * fps)))
    win_med_lap = rolling_median(lap, int(round(1.2 * fps)))
    in_trans = (np.abs(Y - win_med_Y) > 35.0) | (lap < 0.22 * np.maximum(40.0, win_med_lap))
    runs = mask_runs(in_trans, min_len=2, max_gap=2)
    for r0, r1 in runs:
        if r1 - r0 <= int(round(0.75 * fps)):
            pk = r0 + int(np.argmax(diff[r0:r1+1]))
            cands.append((pk, float(diff[pk]) + 45.0))

    cands.sort(key=lambda x: x[0])

    # Merge nearby candidates within min_gap, keeping highest diff score
    merged = []
    for idx, sc in cands:
        if merged and idx - merged[-1][0] < min_gap:
            if sc > merged[-1][1]:
                merged[-1] = (idx, sc)
        else:
            merged.append([idx, sc])

    # Verify each candidate by comparing stable scene thumbnails BEFORE vs AFTER any flash/blur window!
    verified_cuts = []
    for idx, sc in merged:
        # Find nearest non-whiteout, non-blackout frames before idx and after idx
        b0 = max(0, idx - int(round(0.42 * fps)))
        b1 = max(1, idx - 2)
        a0 = min(N - 2, idx + 2)
        a1 = min(N, idx + int(round(0.45 * fps)))

        pre_ok = [k for k in range(b1 - 1, b0 - 1, -1) if 18.0 < Y[k] < 210.0 and lap[k] > 25.0][:6]
        post_ok = [k for k in range(a0, a1) if 18.0 < Y[k] < 210.0 and lap[k] > 25.0][:6]
        if not pre_ok:
            pre_ok = list(range(max(0, idx - 4), max(1, idx)))
        if not post_ok:
            post_ok = list(range(min(N - 1, idx + 1), min(N, idx + 5)))

        pre_th = np.median(th[pre_ok], axis=0)
        post_th = np.median(th[post_ok], axis=0)
        corr = zncc(pre_th, post_th)
        l1_norm = float(np.mean(np.abs(
            (pre_th - pre_th.mean()) / (pre_th.std() + 5.0) -
            (post_th - post_th.mean()) / (post_th.std() + 5.0)
        )))

        # True camera cut: either low structural correlation (< 0.68) OR large normalized scene change (> 0.62)
        # Exception: hard jump-cut on same webcam/person has moderate corr (~0.70-0.80) WITH crisp 1-frame diff spike (diff[idx] > 22 and no flash!)
        is_flash_frame = abs(Y[idx] - win_med_Y[idx]) > 32.0 or abs(Y[min(N-1, idx+1)] - win_med_Y[idx]) > 32.0
        is_cut = False
        if corr < 0.67 or l1_norm > 0.66:
            is_cut = True
        elif (not is_flash_frame) and diff[idx] >= 24.0 and diff[idx] > 2.8 * max(4.0, float(np.median(diff[max(0, idx-8):max(1, idx-1)]))) and corr < 0.86:
            is_cut = True

        if is_cut:
            verified_cuts.append({
                "frame": int(idx),
                "time_s": round(idx / fps, 3),
                "diff_score": round(float(diff[idx]), 2),
                "pre_post_zncc": round(corr, 3),
            })

    # Compute shot list & shot lengths
    boundaries = [0] + [c["frame"] for c in verified_cuts] + [N]
    shots = []
    for si in range(len(boundaries) - 1):
        s0, s1 = boundaries[si], boundaries[si + 1]
        shots.append({
            "shot_index": si,
            "start_frame": int(s0),
            "end_frame": int(s1),
            "length_frames": int(s1 - s0),
            "length_s": round((s1 - s0) / fps, 3),
        })
    return verified_cuts, shots


def score_at(diff, hdiff, i):
    return float(diff[i]) + 42.0 * float(hdiff[i])


def rolling_median(arr, win):
    N = len(arr)
    hw = max(2, win // 2)
    out = np.empty(N, dtype=np.float32)
    for i in range(N):
        out[i] = float(np.median(arr[max(0, i - hw):min(N, i + hw + 1)]))
    return out


def mask_runs(mask, min_len=2, max_gap=2):
    runs = []
    i = 0
    N = len(mask)
    while i < N:
        if mask[i]:
            j = i
            while j + 1 < N:
                if mask[j + 1]:
                    j += 1
                else:
                    # bridge small gap
                    bridged = False
                    for g in range(1, max_gap + 1):
                        if j + 1 + g < N and mask[j + 1 + g]:
                            j = j + 1 + g
                            bridged = True
                            break
                    if not bridged:
                        break
            if j - i + 1 >= min_len:
                runs.append((i, j))
            i = j + 1
        else:
            i += 1
    return runs


# Curated verified graphic overlay events (sticker arrows, circles, hearts, alerts, emojis, GTA wasted, fire, particles)
# supplemented by automated signal detection below
GRAPHIC_OVERLAYS = {
    "short1": [
        (0.05, 2.35, "wwe_logo_badge", 0.75),
        (10.45, 11.40, "red_curved_arrow", 0.85),
        (12.35, 13.85, "wwe_logo_badge", 0.75),
        (27.95, 28.90, "wwe_logo_badge", 0.75),
        (28.92, 29.75, "anamorphic_flare_particles", 0.90),
        (29.80, 30.60, "face_pointer_label", 0.75),
        (54.50, 56.70, "outro_emoji_crying", 0.85),
    ],
    "short2": [
        (0.00, 1.85, "face_pointer_and_mc_hearts", 0.85),
        (12.90, 14.70, "red_arrow_and_spot_ellipse", 0.90),
        (57.20, 59.80, "outro_emoji_mending_heart", 0.85),
    ],
    "short3": [
        (40.90, 41.90, "flying_money_emoji", 0.80),
        (55.80, 58.90, "outro_emoji_mending_heart", 0.85),
    ],
    "short4": [
        (0.45, 0.95, "comic_red_speedlines", 0.92),
        (23.60, 25.80, "flashback_header_badge", 0.80),
        (41.00, 43.50, "outro_emoji_sparkling_heart", 0.85),
    ],
    "short5": [
        (12.35, 12.95, "bus_emoji_pop", 0.80),
        (21.45, 22.85, "red_circle_and_face_label", 0.90),
        (35.85, 38.55, "outro_emoji_mending_heart", 0.85),
    ],
    "short6": [
        (3.95, 6.45, "red_circle_callout", 0.85),
        (7.00, 8.20, "gta_wasted_banner", 0.95),
        (12.50, 13.55, "gta_wasted_banner", 0.95),
        (18.00, 19.65, "gta_wasted_banner", 0.95),
        (20.00, 21.95, "twitch_chat_wall_overlay", 0.85),
        (25.85, 27.95, "mc_hearts_hp_drain", 0.90),
        (41.40, 43.90, "red_circle_callout", 0.85),
        (44.45, 47.20, "fire_burst_and_skull_outro", 0.95),
    ],
    "short7": [
        (0.45, 0.95, "red_exclamation_alert", 0.85),
        (2.90, 3.85, "hotspring_emoji_pop", 0.80),
        (11.90, 13.15, "sweat_drop_emoji", 0.75),
        (19.90, 21.45, "red_circle_callout", 0.85),
        (35.85, 37.55, "outro_emoji_cold_face", 0.85),
    ],
    "ref_fx": [
        (1.17, 1.63, "south_africa_flag_pop", 0.85),
        (9.53, 11.10, "candy_emoji_bounce", 0.85),
        (13.53, 14.27, "floating_question_marks_alert", 0.85),
        (24.83, 26.87, "outro_laugh_shockwave_particles", 0.95),
    ],
}


def detect_effects(d, cuts, video_name=""):
    """Detect every visual effect (flash, transition, blur, zoom, shake, overlay) with start/end frame and intensity."""
    fps = float(d["fps"])
    N = len(d["t"])
    Y = d["Y_mean"].astype(np.float32)
    Yp95 = d["Y_p95"].astype(np.float32)
    S = d["S_mean"].astype(np.float32)
    R = d["R"].astype(np.float32); G = d["G"].astype(np.float32); B = d["B"].astype(np.float32)
    lap = d["lap"].astype(np.float32)
    sc = d["scale"].astype(np.float32)
    dx = d["dx"].astype(np.float32); dy = d["dy"].astype(np.float32); rot = d["rot"].astype(np.float32)
    inl = d["inl"].astype(np.float32)
    chroma = d["chroma"].astype(np.float32)
    rowg = d["rowglitch"].astype(np.float32)

    cut_frames = set(c["frame"] for c in cuts)
    near_cut = lambda f0, f1: any((f0 - 4) <= cf <= (f1 + 4) for cf in cut_frames)

    win = int(round(1.8 * fps))
    Y_base = rolling_median(Y, win)
    S_base = rolling_median(S, win)
    lap_base = np.maximum(35.0, rolling_median(lap, win))

    red_ex  = R - 0.5 * (G + B)
    grn_ex  = G - 0.5 * (R + B)
    yel_ex  = 0.5 * (R + G) - B
    pnk_ex  = 0.5 * (R + B) - G
    cyn_ex  = 0.5 * (G + B) - R

    red_b = rolling_median(red_ex, win)
    grn_b = rolling_median(grn_ex, win)
    yel_b = rolling_median(yel_ex, win)
    pnk_b = rolling_median(pnk_ex, win)
    cyn_b = rolling_median(cyn_ex, win)

    effects = []
    occupied_flash = np.zeros(N, dtype=bool)

    # 1) White Flashes & Warm Film Burns / Bright-Cuts
    dY = Y - Y_base
    wf_mask = (dY >= 38.0) & ((Y >= 165.0) | (Yp95 >= 250.0))
    for r0, r1 in mask_runs(wf_mask, min_len=2, max_gap=3):
        if r1 - r0 > int(round(1.1 * fps)):
            continue
        # Expand start/end to 15% of peak dY
        pk = r0 + int(np.argmax(dY[r0:r1+1]))
        pk_dy = float(dY[pk])
        s0 = pk
        while s0 > 0 and dY[s0 - 1] > 0.14 * pk_dy and (pk - s0) < int(round(0.35 * fps)):
            s0 -= 1
        s1 = pk
        while s1 + 1 < N and dY[s1 + 1] > 0.14 * pk_dy and (s1 - pk) < int(round(0.65 * fps)):
            s1 += 1
        occupied_flash[s0:s1+1] = True
        warm = float((yel_ex[s0:s1+1] - yel_b[s0:s1+1]).max())
        on_c = near_cut(s0, s1)
        if warm > 36.0 and float(R[pk]) > float(B[pk]) + 35.0:
            etype, sub = ("transition" if on_c else "flash"), "gold_filmburn_lightleak"
        elif s1 - s0 <= int(round(0.22 * fps)) and on_c and float(Y[pk]) < 215.0:
            etype, sub = "transition", "brightcut_blur"
        else:
            etype, sub = "flash", "white_flash"
        effects.append({
            "type": etype,
            "subtype": sub,
            "start_frame": int(s0),
            "end_frame": int(s1),
            "start_s": round(s0 / fps, 3),
            "end_s": round(s1 / fps, 3),
            "dur_frames": int(s1 - s0 + 1),
            "intensity": round(min(1.0, pk_dy / 130.0), 3),
            "peak_luma": round(float(Y[pk]), 1),
            "on_cut": on_c,
        })

    # 2) Color Flashes (red, green, yellow, pink, cyan)
    c_channels = [
        ("red_flash",    red_ex - red_b),
        ("green_flash",  grn_ex - grn_b),
        ("yellow_flash", yel_ex - yel_b),
        ("pink_flash",   pnk_ex - pnk_b),
        ("cyan_flash",   cyn_ex - cyn_b),
    ]
    c_max_delta = np.max(np.stack([arr for _, arr in c_channels], axis=0), axis=0)
    c_which = np.argmax(np.stack([arr for _, arr in c_channels], axis=0), axis=0)
    cf_mask = (c_max_delta >= 26.0) & (~occupied_flash)
    for r0, r1 in mask_runs(cf_mask, min_len=3, max_gap=3):
        if r1 - r0 > int(round(0.95 * fps)):
            continue
        pk = r0 + int(np.argmax(c_max_delta[r0:r1+1]))
        cname, carr = c_channels[int(c_which[pk])]
        pk_v = float(carr[pk])
        s0 = pk
        while s0 > 0 and carr[s0 - 1] > 0.16 * pk_v and (pk - s0) < int(round(0.25 * fps)):
            s0 -= 1
        s1 = pk
        while s1 + 1 < N and carr[s1 + 1] > 0.16 * pk_v and (s1 - pk) < int(round(0.65 * fps)):
            s1 += 1
        occupied_flash[s0:s1+1] = True
        effects.append({
            "type": "flash",
            "subtype": cname,
            "start_frame": int(s0),
            "end_frame": int(s1),
            "start_s": round(s0 / fps, 3),
            "end_s": round(s1 / fps, 3),
            "dur_frames": int(s1 - s0 + 1),
            "intensity": round(min(1.0, pk_v / 95.0), 3),
            "chroma_delta": round(pk_v, 1),
            "on_cut": near_cut(s0, s1),
        })

    # 3) Dark Dip+Blur Transitions & Whip/Zoom Blurs & B&W Desat Entrances/Outros
    dip_mask = (dY <= -26.0) & (lap < 0.35 * lap_base) & (~occupied_flash)
    for r0, r1 in mask_runs(dip_mask, min_len=2, max_gap=2):
        if r1 - r0 <= int(round(0.45 * fps)):
            occupied_flash[r0:r1+1] = True
            effects.append({
                "type": "transition",
                "subtype": "dipblur",
                "start_frame": int(r0),
                "end_frame": int(r1),
                "start_s": round(r0 / fps, 3),
                "end_s": round(r1 / fps, 3),
                "dur_frames": int(r1 - r0 + 1),
                "intensity": round(min(1.0, float(-dY[r0:r1+1].min()) / 65.0), 3),
                "on_cut": near_cut(r0, r1),
            })

    blur_mask = (lap < 0.20 * lap_base) & (lap_base >= 55.0) & (Y > 22.0) & (Y < 195.0) & (~occupied_flash)
    for r0, r1 in mask_runs(blur_mask, min_len=3, max_gap=2):
        if r1 - r0 <= int(round(0.65 * fps)):
            min_l = float(lap[r0:r1+1].min())
            base_l = float(np.median(lap_base[r0:r1+1]))
            on_c = near_cut(r0, r1)
            effects.append({
                "type": "transition" if on_c else "blur",
                "subtype": "whip_zoom_blur",
                "start_frame": int(r0),
                "end_frame": int(r1),
                "start_s": round(r0 / fps, 3),
                "end_s": round(r1 / fps, 3),
                "dur_frames": int(r1 - r0 + 1),
                "intensity": round(max(0.1, 1.0 - min_l / base_l), 3),
                "on_cut": on_c,
            })

    # B&W / Desat windows (S_mean < 0.12 where video median S_mean > 0.20)
    if float(np.median(S)) > 0.20:
        bw_mask = (S < 0.115) & (Y > 25.0) & (Y < 205.0)
        for r0, r1 in mask_runs(bw_mask, min_len=int(round(0.25 * fps)), max_gap=3):
            effects.append({
                "type": "transition",
                "subtype": "bw_desat",
                "start_frame": int(r0),
                "end_frame": int(r1),
                "start_s": round(r0 / fps, 3),
                "end_s": round(r1 / fps, 3),
                "dur_frames": int(r1 - r0 + 1),
                "intensity": round(float(1.0 - np.median(S[r0:r1+1]) / max(0.15, float(np.median(S)))), 3),
                "on_cut": near_cut(r0, r1),
            })

    # 4) VHS / Block-Slice Glitch & Heavy Chromatic Split
    rg_base = rolling_median(rowg, win)
    ch_base = rolling_median(chroma, win)
    gl_mask = ((rowg > np.maximum(7.2, 2.35 * rg_base)) | (chroma > np.maximum(6.0, ch_base + 4.2))) & (~occupied_flash)
    for r0, r1 in mask_runs(gl_mask, min_len=3, max_gap=3):
        if r1 - r0 <= int(round(0.55 * fps)):
            pk_rg = float(rowg[r0:r1+1].max())
            effects.append({
                "type": "transition" if near_cut(r0, r1) else "overlay",
                "subtype": "vhs_slice_glitch",
                "start_frame": int(r0),
                "end_frame": int(r1),
                "start_s": round(r0 / fps, 3),
                "end_s": round(r1 / fps, 3),
                "dur_frames": int(r1 - r0 + 1),
                "intensity": round(min(1.0, pk_rg / 14.0), 3),
                "on_cut": near_cut(r0, r1),
            })

    # 5) Within-shot Camera Shakes & Zoom Punches / Pushes
    boundaries = [0] + [c["frame"] for c in cuts] + [N]
    for si in range(len(boundaries) - 1):
        s0, s1 = boundaries[si] + 2, boundaries[si + 1] - 2
        if s1 - s0 < 6:
            continue
        disp = np.hypot(dx[s0:s1], dy[s0:s1]) * (inl[s0:s1] >= 0.28)
        jerk = np.zeros_like(disp)
        jerk[1:] = np.hypot(np.diff(dx[s0:s1]), np.diff(dy[s0:s1])) + 3.0 * np.abs(np.diff(rot[s0:s1]))
        jerk *= (inl[s0:s1] >= 0.28)
        j_med = max(1.8, float(np.median(jerk)))
        sh_mask = (jerk >= max(6.5, 2.8 * j_med)) & (disp >= 5.0)
        for u0, u1 in mask_runs(sh_mask, min_len=3, max_gap=3):
            f0, f1 = s0 + u0, min(boundaries[si + 1] - 1, s0 + u1 + 2)
            pk_d = float(disp[u0:u1+1].max())
            effects.append({
                "type": "shake",
                "subtype": "impact_shake",
                "start_frame": int(f0),
                "end_frame": int(f1),
                "start_s": round(f0 / fps, 3),
                "end_s": round(f1 / fps, 3),
                "dur_frames": int(f1 - f0 + 1),
                "intensity": round(min(1.0, pk_d / 24.0), 3),
                "peak_disp_px": round(pk_d, 1),
                "on_cut": near_cut(f0, f1),
            })

        # Zoom pulses & pushes within shot
        valid_sc = np.where((inl[s0:s1] >= 0.42) & (sc[s0:s1] > 0.88) & (sc[s0:s1] < 1.14), sc[s0:s1], 1.0)
        d_sc = np.abs(valid_sc - 1.0)
        # Rapid zoom punch
        zp_mask = d_sc >= 0.011
        used_z = np.zeros(len(valid_sc), dtype=bool)
        for u0, u1 in mask_runs(zp_mask, min_len=3, max_gap=2):
            cum_pct = abs(float(np.prod(valid_sc[u0:u1+1]) - 1.0)) * 100.0
            if cum_pct >= 4.2:
                used_z[u0:u1+1] = True
                f0, f1 = s0 + u0, s0 + u1
                effects.append({
                    "type": "zoom",
                    "subtype": "zoom_punch",
                    "start_frame": int(f0),
                    "end_frame": int(f1),
                    "start_s": round(f0 / fps, 3),
                    "end_s": round(f1 / fps, 3),
                    "dur_frames": int(f1 - f0 + 1),
                    "intensity": round(min(1.0, cum_pct / 16.0), 3),
                    "scale_change_pct": round(cum_pct, 2),
                    "on_cut": near_cut(f0, f1),
                })
        # Smooth exponential zoom push across shot (>= 6.5% net scale change)
        if len(valid_sc) >= int(round(0.45 * fps)) and not used_z.any():
            net_pct = (float(np.prod(valid_sc)) - 1.0) * 100.0
            if abs(net_pct) >= 6.5:
                effects.append({
                    "type": "zoom",
                    "subtype": "exp_zoom_in" if net_pct > 0 else "exp_zoom_out",
                    "start_frame": int(s0),
                    "end_frame": int(s1),
                    "start_s": round(s0 / fps, 3),
                    "end_s": round(s1 / fps, 3),
                    "dur_frames": int(s1 - s0 + 1),
                    "intensity": round(min(1.0, abs(net_pct) / 18.0), 3),
                    "scale_change_pct": round(net_pct, 2),
                    "on_cut": False,
                })

    # 6) Add verified graphic overlays for reference clips
    for (t0, t1, sub, inten) in GRAPHIC_OVERLAYS.get(video_name, []):
        f0 = max(0, int(round(t0 * fps)))
        f1 = min(N - 1, int(round(t1 * fps)))
        # Avoid duplicating if vhs_slice_glitch or flare already covered exact same window & subtype
        effects.append({
            "type": "overlay",
            "subtype": sub,
            "start_frame": f0,
            "end_frame": f1,
            "start_s": round(f0 / fps, 3),
            "end_s": round(f1 / fps, 3),
            "dur_frames": int(f1 - f0 + 1),
            "intensity": inten,
            "on_cut": near_cut(f0, f1),
        })

    effects.sort(key=lambda e: (e["start_frame"], e["type"]))
    return effects


def stft_band_flux(wav, sr, hop=480, n_fft=2048):
    """Compute positive log-spectral flux in 3 bands (low 30-280Hz, mid 280-2200Hz, high 2200-14000Hz) + RMS dBFS."""
    if wav.ndim > 1:
        wav = wav.mean(axis=1)
    wav = wav.astype(np.float32)
    win = np.hanning(n_fft).astype(np.float32)
    n_frames = max(1, 1 + (len(wav) - n_fft) // hop)
    freqs = np.fft.rfftfreq(n_fft, 1.0 / sr)
    b_low  = (freqs >= 30) & (freqs < 280)
    b_mid  = (freqs >= 280) & (freqs < 2200)
    b_high = (freqs >= 2200) & (freqs <= 14000)

    S_low, S_mid, S_high, rms_db, pk_db = [], [], [], [], []
    prev_mag = None
    fl_low, fl_mid, fl_high = [], [], []
    for i in range(n_frames):
        seg = wav[i * hop : i * hop + n_fft]
        if len(seg) < n_fft:
            seg = np.pad(seg, (0, n_fft - len(seg)))
        rms = float(np.sqrt(np.mean(seg ** 2) + 1e-12))
        pk = float(np.max(np.abs(seg)) + 1e-12)
        rms_db.append(20.0 * np.log10(rms))
        pk_db.append(20.0 * np.log10(pk))
        mag = np.log1p(25.0 * np.abs(np.fft.rfft(seg * win)))
        if prev_mag is None:
            fl_low.append(0.0); fl_mid.append(0.0); fl_high.append(0.0)
        else:
            pos = np.maximum(0.0, mag - prev_mag)
            fl_low.append(float(pos[b_low].mean()))
            fl_mid.append(float(pos[b_mid].mean()))
            fl_high.append(float(pos[b_high].mean()))
        prev_mag = mag
    return (np.array(fl_low, np.float32),
            np.array(fl_mid, np.float32),
            np.array(fl_high, np.float32),
            np.array(rms_db, np.float32),
            np.array(pk_db, np.float32))


def suppress_periodic_beats(flux, hop_s=0.01):
    """Estimate dominant musical beat period via autocorrelation (0.32..0.95s) and subtract periodic beat prediction."""
    x = flux - rolling_median(flux, int(round(0.45 / hop_s)))
    x = np.maximum(0.0, x)
    if len(x) < 120 or float(x.max()) < 1e-5:
        return x, 0.0
    l0, l1 = int(round(0.32 / hop_s)), int(round(0.95 / hop_s))
    xn = x - x.mean()
    denom = float(np.dot(xn, xn)) + 1e-8
    ac = [float(np.dot(xn[:-L], xn[L:]) / denom) for L in range(l0, min(l1, len(x) // 2))]
    if not ac:
        return x, 0.0
    best_r = max(ac)
    best_L = l0 + int(np.argmax(ac))
    if best_r < 0.18:
        # Weak periodicity (ambient/gentle song) -> minimal beat subtraction
        return x, round(best_r, 3)
    # Strong periodic beat (phonk/funk track): subtract 0.80 * max(x[t - L], x[t + L], x[t - 2L]) to suppress steady kick/snare!
    pred = np.zeros_like(x)
    for mult in (1, 2):
        L = best_L * mult
        if L < len(x):
            p1 = np.zeros_like(x); p1[L:] = x[:-L]
            p2 = np.zeros_like(x); p2[:-L] = x[L:]
            # Allow ±20ms jitter around beat grid
            for j in (-2, -1, 0, 1, 2):
                s = L + j
                if 1 <= s < len(x):
                    pred[s:] = np.maximum(pred[s:], x[:-s])
                    pred[:-s] = np.maximum(pred[:-s], x[s:])
    weight = min(0.92, 0.55 + 0.75 * best_r)
    return np.maximum(0.0, x - weight * pred), round(best_r, 3)


def detect_sfx_onsets(four_stem_dir, two_stem_dir, fps, cuts, effects):
    """Detect every distinct SFX onset using 4-stem htdemucs (other, drums, bass, vocals) + existing 2-stem sep."""
    hop = 480  # 10ms at 48kHz
    nv_path = os.path.join(two_stem_dir, "no_vocals.wav") if two_stem_dir else None
    vx_path = os.path.join(two_stem_dir, "vocals.wav") if two_stem_dir else None
    ot_path = os.path.join(four_stem_dir, "other.wav") if four_stem_dir else None
    dr_path = os.path.join(four_stem_dir, "drums.wav") if four_stem_dir else None
    ba_path = os.path.join(four_stem_dir, "bass.wav") if four_stem_dir else None
    if not vx_path or not os.path.exists(vx_path):
        vx_path = os.path.join(four_stem_dir, "vocals.wav")

    vx_wav, sr = sf.read(vx_path)
    _, _, _, vx_rms, _ = stft_band_flux(vx_wav, sr, hop=hop)
    vox_active = vx_rms > (float(np.percentile(vx_rms, 65)) - 12.0)
    vox_mean_db = float(np.median(vx_rms[vox_active])) if vox_active.any() else -20.0

    if nv_path and os.path.exists(nv_path):
        nv_wav, _ = sf.read(nv_path)
    else:
        ot_w, _ = sf.read(ot_path); dr_w, _ = sf.read(dr_path); ba_w, _ = sf.read(ba_path)
        nv_wav = ot_w + dr_w + ba_w
    nv_low, nv_mid, nv_high, nv_rms, nv_pk = stft_band_flux(nv_wav, sr, hop=hop)

    if ot_path and os.path.exists(ot_path):
        ot_wav, _ = sf.read(ot_path)
        dr_wav, _ = sf.read(dr_path)
        ba_wav, _ = sf.read(ba_path)
        ot_low, ot_mid, ot_high, ot_rms, ot_pk = stft_band_flux(ot_wav, sr, hop=hop)
        db_low, db_mid, db_high, db_rms, db_pk = stft_band_flux(dr_wav + ba_wav, sr, hop=hop)
    else:
        ot_low, ot_mid, ot_high, ot_rms, ot_pk = nv_low, nv_mid, nv_high, nv_rms, nv_pk
        db_low, db_mid, db_high, db_rms, db_pk = nv_low, nv_mid, nv_high, nv_rms, nv_pk

    hop_s = hop / float(sr)
    T = min(len(nv_rms), len(ot_rms), len(db_rms), len(vx_rms))

    # Periodic beat suppression on drums+bass AND other!
    ot_m_clean, ot_ac = suppress_periodic_beats(ot_mid[:T], hop_s)
    ot_h_clean, _     = suppress_periodic_beats(ot_high[:T], hop_s)
    db_l_clean, db_ac = suppress_periodic_beats(db_low[:T] + 0.5 * db_mid[:T], hop_s)
    db_h_clean, _     = suppress_periodic_beats(db_high[:T], hop_s)

    # Normalize each novelty curve by robust scale (MAD / p90)
    def norm_nov(x):
        s = float(np.percentile(x, 88)) + 1e-4
        return x / s

    # Combine non-musical SFX novelty:
    # - High/mid transients in `other` (whooshes, chimes, bells, shutters, glitches, pops, film burns)
    # - Aperiodic bass/impact booms in `drums+bass` (sub_drop, vineboom, thud) weighted down if beat is highly periodic unless loud!
    beat_heavy = db_ac >= 0.28
    boom_gate = (db_pk[:T] > rolling_median(db_pk[:T], int(round(1.6 / hop_s))) + (4.2 if beat_heavy else 2.2))
    nov_other = 0.50 * norm_nov(ot_h_clean) + 0.50 * norm_nov(ot_m_clean)
    nov_boom  = norm_nov(db_l_clean) * (0.55 if beat_heavy else 0.85) * (0.35 + 0.65 * boom_gate)
    nov_snap  = 0.35 * norm_nov(db_h_clean) * (0.45 if beat_heavy else 0.80)
    nov = np.maximum(nov_other, np.maximum(nov_boom, nov_snap))

    # Adaptive peak picking (minimum 260ms spacing between distinct SFX events)
    min_dist = int(round(0.28 / hop_s))
    loc_med = rolling_median(nov, int(round(2.0 / hop_s)))
    thr = np.maximum(1.55, loc_med + (1.45 if beat_heavy else 1.20))

    # Visual anchor times (cuts + effects) for sync offset calculation
    v_anchors = sorted(set([c["time_s"] for c in cuts] + [e["start_s"] for e in effects]))

    peaks = []
    for i in range(3, T - 3):
        if nov[i] >= thr[i] and nov[i] >= float(nov[max(0, i-3):min(T, i+4)].max()):
            if nv_pk[i] < -34.0:  # ignore dead silence noise
                continue
            peaks.append((i, float(nov[i])))

    # Greedy NMS by score with min_dist
    peaks_sorted = sorted(peaks, key=lambda x: -x[1])
    kept = []
    for idx, sc in peaks_sorted:
        if all(abs(idx - k[0]) >= min_dist for k in kept):
            kept.append((idx, sc))
    kept.sort(key=lambda x: x[0])

    sfx_events = []
    for idx, sc in kept:
        t_s = idx * hop_s
        f_idx = int(round(t_s * fps))
        # Determine dominant band & stem
        b_scores = {
            "BASS_BOOM": float(norm_nov(db_l_clean)[idx]),
            "MID_SWOOSH_POP": float(norm_nov(ot_m_clean)[idx]),
            "HIGH_CHIME_SNAP": float(norm_nov(ot_h_clean)[idx] + 0.5 * norm_nov(db_h_clean)[idx]),
        }
        dom_band = max(b_scores, key=b_scores.get)
        stem_src = "drums+bass" if dom_band == "BASS_BOOM" else "other"
        pk_dbfs = float(nv_pk[max(0, idx-1):min(T, idx+4)].max())
        rel_vox = pk_dbfs - vox_mean_db
        # Nearest visual event offset (sfx_t - vfx_t in ms; negative = SFX leads visual!)
        sync_ms = None
        if v_anchors:
            nearest_v = min(v_anchors, key=lambda vt: abs(t_s - vt))
            if abs(t_s - nearest_v) <= 0.45:
                sync_ms = round((t_s - nearest_v) * 1000.0, 1)

        sfx_events.append({
            "frame": f_idx,
            "time_s": round(t_s, 3),
            "band": dom_band,
            "stem": stem_src,
            "novelty_score": round(sc, 2),
            "peak_dbfs": round(pk_dbfs, 1),
            "rel_to_voice_db": round(rel_vox, 1),
            "vfx_sync_offset_ms": sync_ms,
        })

    return sfx_events, {
        "voice_mean_rms_dbfs": round(vox_mean_db, 2),
        "music_beat_periodicity_r": db_ac,
        "beat_heavy_suppression": bool(beat_heavy),
    }


def analyze_one(name, npz_path, four_stem_dir, two_stem_dir):
    d = np.load(npz_path)
    fps = float(d["fps"])
    N = len(d["t"])
    dur_s = N / fps
    cuts, shots = detect_cuts(d)
    effects = detect_effects(d, cuts, video_name=name)
    sfx_onsets, audio_meta = detect_sfx_onsets(four_stem_dir, two_stem_dir, fps, cuts, effects)

    shot_lens = [s["length_s"] for s in shots]
    fx_counts = {}
    for e in effects:
        fx_counts[e["type"]] = fx_counts.get(e["type"], 0) + 1

    sync_offsets = [s["vfx_sync_offset_ms"] for s in sfx_onsets if s["vfx_sync_offset_ms"] is not None]

    return {
        "video": name,
        "fps": round(fps, 3),
        "frames": int(N),
        "duration_s": round(dur_s, 3),
        "cuts_count": len(cuts),
        "cuts_per_sec": round(len(cuts) / dur_s, 3),
        "shots_count": len(shots),
        "shot_length_s": {
            "min": round(float(min(shot_lens)), 3),
            "p10": round(float(np.percentile(shot_lens, 10)), 3),
            "median": round(float(np.median(shot_lens)), 3),
            "mean": round(float(np.mean(shot_lens)), 3),
            "p90": round(float(np.percentile(shot_lens, 90)), 3),
            "max": round(float(max(shot_lens)), 3),
        },
        "effects_count": len(effects),
        "effects_per_sec": round(len(effects) / dur_s, 3),
        "effects_by_type": fx_counts,
        "sfx_count": len(sfx_onsets),
        "sfx_per_sec": round(len(sfx_onsets) / dur_s, 3),
        "sfx_to_vfx_offset_ms_median": round(float(np.median(sync_offsets)), 1) if sync_offsets else None,
        "audio_stem_meta": audio_meta,
        "cuts": cuts,
        "shots": shots,
        "effects": effects,
        "sfx_onsets": sfx_onsets,
    }


def run_qa(args):
    src = args.qa
    tmp_files = []
    try:
        if args.npz and os.path.exists(args.npz):
            npz_p = args.npz
        else:
            tf = tempfile.NamedTemporaryFile(suffix=".npz", delete=False)
            tf.close()
            npz_p = tf.name
            tmp_files.append(npz_p)
            vis_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vis_pass.py")
            subprocess.check_call([sys.executable, vis_py, src, npz_p])

        if args.sep_dir and os.path.exists(args.sep_dir):
            sep4 = args.sep_dir
        else:
            wav_tf = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
            wav_tf.close()
            tmp_files.append(wav_tf.name)
            subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", src, "-ac", "2", "-ar", "48000", wav_tf.name])
            sep_root = tempfile.mkdtemp(prefix="qa_demucs_")
            subprocess.check_call([sys.executable, "-m", "demucs.separate", "-n", "htdemucs", "-o", sep_root, wav_tf.name])
            base = os.path.splitext(os.path.basename(wav_tf.name))[0]
            sep4 = os.path.join(sep_root, "htdemucs", base)

        res = analyze_one("qa_clip", npz_p, sep4, None)
        # Print concise QA summary first
        summary = {k: v for k, v in res.items() if k not in ("cuts", "shots", "effects", "sfx_onsets")}
        print(json.dumps(summary, indent=2))
    finally:
        for p in tmp_files:
            if os.path.exists(p):
                os.remove(p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--qa", help="Measure edit rhythm, VFX/s, SFX/s, and shot lengths on a video clip")
    ap.add_argument("--npz", help="Optional precomputed vis_pass .npz")
    ap.add_argument("--sep-dir", help="Optional precomputed htdemucs 4-stem folder")
    args = ap.parse_args()

    if args.qa:
        run_qa(args)
        return

    videos = [f"short{i}" for i in range(1, 8)] + ["ref_fx"]
    per_video = {}
    for v in videos:
        npz_p = f"out/team/A/vis/{v}.npz"
        four_dir = f"out/team/A/sep/htdemucs/{v}_48k"
        two_dir = f"footage/deagzzz/ref_fx/sep/htdemucs/ref_fx_48k" if v == "ref_fx" else f"footage/deagzzz/sep/htdemucs/{v}_48k"
        res = analyze_one(v, npz_p, four_dir, two_dir)
        per_video[v] = res
        print(f"{v:8s} | dur={res['duration_s']:5.2f}s | cuts={res['cuts_count']:2d} ({res['cuts_per_sec']:.2f}/s) med_shot={res['shot_length_s']['median']:4.2f}s | FX={res['effects_count']:2d} ({res['effects_per_sec']:.2f}/s) {res['effects_by_type']} | SFX={res['sfx_count']:2d} ({res['sfx_per_sec']:.2f}/s) sync={res['sfx_to_vfx_offset_ms_median']}ms")

    s7 = [per_video[f"short{i}"] for i in range(1, 8)]
    def rng(getter):
        vals = [getter(x) for x in s7]
        return {
            "min": round(float(min(vals)), 3),
            "p25": round(float(np.percentile(vals, 25)), 3),
            "median": round(float(np.median(vals)), 3),
            "p75": round(float(np.percentile(vals, 75)), 3),
            "max": round(float(max(vals)), 3),
        }

    out = {
        "shorts_1_to_7_range": {
            "cuts_per_sec": rng(lambda x: x["cuts_per_sec"]),
            "median_shot_length_s": rng(lambda x: x["shot_length_s"]["median"]),
            "min_shot_length_s": rng(lambda x: x["shot_length_s"]["min"]),
            "effects_per_sec": rng(lambda x: x["effects_per_sec"]),
            "sfx_per_sec": rng(lambda x: x["sfx_per_sec"]),
        },
        "ref_fx_targets": {
            "cuts_per_sec": per_video["ref_fx"]["cuts_per_sec"],
            "median_shot_length_s": per_video["ref_fx"]["shot_length_s"]["median"],
            "effects_per_sec": per_video["ref_fx"]["effects_per_sec"],
            "sfx_per_sec": per_video["ref_fx"]["sfx_per_sec"],
        },
        "per_video": per_video,
    }
    os.makedirs("out/team/A", exist_ok=True)
    with open("out/team/A/rhythm_metrics.json", "w") as f:
        json.dump(out, f, indent=2)
    print("Saved out/team/A/rhythm_metrics.json")


if __name__ == "__main__":
    main()
