#include <stdint.h>
#include <math.h>
#include <string.h>
#include <vector>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <functional>
#include <algorithm>
#include <atomic>

static inline float clamp01(float v) { return v < 0.0f ? 0.0f : (v > 1.0f ? 1.0f : v); }

static inline float bf16_to_f32(uint16_t h) {
    uint32_t u = (uint32_t)h << 16;
    float f;
    memcpy(&f, &u, sizeof(f));
    return f;
}

// Exact OpenCV BORDER_REFLECT_101 index reflection (matches cv2.GaussianBlur default!)
static inline int reflect101(int p, int len) {
    if (len <= 1) return 0;
    while (p < 0 || p >= len) {
        if (p < 0) p = -p;
        if (p >= len) p = 2 * len - 2 - p;
    }
    return p;
}

// Zero-spin persistent std::thread pool (zero contention with PyTorch or ffmpeg!)
class ThreadPool {
public:
    explicit ThreadPool(int n) : nworkers_(std::max(1, n) - 1), stop_(false), gen_(0), done_(0) {
        for (int i = 0; i < nworkers_; ++i) {
            workers_.emplace_back([this, i]() { worker_loop(i + 1); });
        }
    }
    ~ThreadPool() {
        {
            std::lock_guard<std::mutex> lk(mu_);
            stop_ = true;
            ++gen_;
        }
        cv_start_.notify_all();
        for (auto& t : workers_) t.join();
    }
    void parallel_for(int N, int nthreads, const std::function<void(int, int)>& fn) {
        int nt = std::min(std::max(1, nthreads), nworkers_ + 1);
        if (nt <= 1 || N <= 1) {
            fn(0, N);
            return;
        }
        cur_fn_ = &fn;
        cur_N_ = N;
        cur_nt_ = nt;
        done_.store(0, std::memory_order_relaxed);
        {
            std::lock_guard<std::mutex> lk(mu_);
            ++gen_;
        }
        cv_start_.notify_all();
        fn(0, N / nt);
        std::unique_lock<std::mutex> lk(mu_done_);
        cv_done_.wait(lk, [this, nt]() { return done_.load(std::memory_order_acquire) >= nt - 1; });
    }
private:
    void worker_loop(int tid) {
        uint64_t my_gen = 0;
        while (true) {
            {
                std::unique_lock<std::mutex> lk(mu_);
                cv_start_.wait(lk, [this, my_gen]() { return gen_ != my_gen; });
                my_gen = gen_;
                if (stop_) return;
            }
            if (tid < cur_nt_) {
                int y0 = (cur_N_ * tid) / cur_nt_;
                int y1 = (cur_N_ * (tid + 1)) / cur_nt_;
                (*cur_fn_)(y0, y1);
                if (done_.fetch_add(1, std::memory_order_acq_rel) + 1 >= cur_nt_ - 1) {
                    std::lock_guard<std::mutex> lk(mu_done_);
                    cv_done_.notify_one();
                }
            }
        }
    }
    int nworkers_;
    bool stop_;
    uint64_t gen_;
    std::atomic<int> done_;
    int cur_N_{0}, cur_nt_{1};
    const std::function<void(int, int)>* cur_fn_{nullptr};
    std::vector<std::thread> workers_;
    std::mutex mu_, mu_done_;
    std::condition_variable cv_start_, cv_done_;
};

static ThreadPool& get_pool() {
    static ThreadPool pool(std::max(1u, std::thread::hardware_concurrency()));
    return pool;
}

static void make_gauss_kernel(float sigma, int forced_ksize, std::vector<float>& k) {
    int ks = forced_ksize;
    if (ks <= 0) {
        ks = (int)std::round(sigma * 6.0f) | 1;
        if (ks < 3) ks = 3;
    }
    int rad = ks / 2;
    k.resize(ks);
    float sum = 0.0f;
    float inv2s2 = 1.0f / (2.0f * sigma * sigma);
    for (int i = -rad; i <= rad; ++i) {
        float v = expf(-(float)(i * i) * inv2s2);
        k[i + rad] = v;
        sum += v;
    }
    for (int i = 0; i < ks; ++i) k[i] /= sum;
}

static void gauss_blur_1ch_reflect(const float* src, float* dst, float* tmp, int H, int W, float sigma, int ksize, int nthreads) {
    std::vector<float> ker;
    make_gauss_kernel(sigma, ksize, ker);
    int rad = (int)ker.size() / 2;
    const float* kp = ker.data();

    get_pool().parallel_for(H, nthreads, [&](int y0, int y1) {
        for (int y = y0; y < y1; ++y) {
            const float* r = src + (size_t)y * W;
            float* t = tmp + (size_t)y * W;
            int xl = std::min(rad, W);
            for (int x = 0; x < xl; ++x) {
                float s = 0.0f;
                for (int d = -rad; d <= rad; ++d) s += kp[d + rad] * r[reflect101(x + d, W)];
                t[x] = s;
            }
            for (int x = rad; x < W - rad; ++x) {
                float s = kp[rad] * r[x];
                for (int d = 1; d <= rad; ++d) s += kp[rad + d] * (r[x - d] + r[x + d]);
                t[x] = s;
            }
            for (int x = std::max(rad, W - rad); x < W; ++x) {
                float s = 0.0f;
                for (int d = -rad; d <= rad; ++d) s += kp[d + rad] * r[reflect101(x + d, W)];
                t[x] = s;
            }
        }
    });
    get_pool().parallel_for(H, nthreads, [&](int y0, int y1) {
        for (int y = y0; y < y1; ++y) {
            float* d = dst + (size_t)y * W;
            const float* r0 = tmp + (size_t)y * W;
            float w0 = kp[rad];
            for (int x = 0; x < W; ++x) d[x] = w0 * r0[x];
            for (int k = 1; k <= rad; ++k) {
                float wk = kp[rad + k];
                const float* rm = tmp + (size_t)reflect101(y - k, H) * W;
                const float* rp = tmp + (size_t)reflect101(y + k, H) * W;
                for (int x = 0; x < W; ++x) d[x] += wk * (rm[x] + rp[x]);
            }
        }
    });
}

static void gauss_blur_3ch_reflect(const float* src, float* dst, std::vector<float>& tmp, int H, int W, float sigma, int nthreads) {
    std::vector<float> ker;
    make_gauss_kernel(sigma, 0, ker);
    int rad = (int)ker.size() / 2;
    const float* kp = ker.data();
    size_t tot = (size_t)H * W * 3;
    if (tmp.size() < tot) tmp.resize(tot);
    float* tp = tmp.data();
    int nt = (H * W < 24000) ? 1 : nthreads;

    get_pool().parallel_for(H, nt, [&](int y0, int y1) {
        for (int y = y0; y < y1; ++y) {
            const float* r = src + (size_t)y * W * 3;
            float* t = tp + (size_t)y * W * 3;
            for (int x = 0; x < W; ++x) {
                float s0 = 0, s1 = 0, s2 = 0;
                if (x >= rad && x < W - rad) {
                    float w0 = kp[rad];
                    s0 = w0 * r[3*x]; s1 = w0 * r[3*x+1]; s2 = w0 * r[3*x+2];
                    for (int d = 1; d <= rad; ++d) {
                        float wd = kp[rad + d];
                        int xm = 3 * (x - d), xp = 3 * (x + d);
                        s0 += wd * (r[xm]   + r[xp]);
                        s1 += wd * (r[xm+1] + r[xp+1]);
                        s2 += wd * (r[xm+2] + r[xp+2]);
                    }
                } else {
                    for (int d = -rad; d <= rad; ++d) {
                        float wd = kp[rad + d];
                        int xi = 3 * reflect101(x + d, W);
                        s0 += wd * r[xi]; s1 += wd * r[xi+1]; s2 += wd * r[xi+2];
                    }
                }
                t[3*x] = s0; t[3*x+1] = s1; t[3*x+2] = s2;
            }
        }
    });
    get_pool().parallel_for(H, nt, [&](int y0, int y1) {
        int W3 = W * 3;
        for (int y = y0; y < y1; ++y) {
            float* d = dst + (size_t)y * W3;
            const float* r0 = tp + (size_t)y * W3;
            float w0 = kp[rad];
            for (int x = 0; x < W3; ++x) d[x] = w0 * r0[x];
            for (int k = 1; k <= rad; ++k) {
                float wk = kp[rad + k];
                const float* rm = tp + (size_t)reflect101(y - k, H) * W3;
                const float* rp = tp + (size_t)reflect101(y + k, H) * W3;
                for (int x = 0; x < W3; ++x) d[x] += wk * (rm[x] + rp[x]);
            }
        }
    });
}

// Exact fractional-overlap INTER_AREA resize matching cv2.resize(..., INTER_AREA)
static void resize_area_3ch(const float* src, int sh, int sw, float* dst, int dh, int dw) {
    if (sh == 2 * dh && sw == 2 * dw) {
        for (int y = 0; y < dh; ++y) {
            const float* r0 = src + (size_t)(2*y) * sw * 3;
            const float* r1 = r0 + (size_t)sw * 3;
            float* o = dst + (size_t)y * dw * 3;
            for (int x = 0; x < dw; ++x) {
                int i = 6 * x;
                o[3*x]   = 0.25f * (r0[i]   + r0[i+3] + r1[i]   + r1[i+3]);
                o[3*x+1] = 0.25f * (r0[i+1] + r0[i+4] + r1[i+1] + r1[i+4]);
                o[3*x+2] = 0.25f * (r0[i+2] + r0[i+5] + r1[i+2] + r1[i+5]);
            }
        }
        return;
    }
    float sy = (float)sh / dh, sx = (float)sw / dw;
    float inv_area = 1.0f / (sy * sx);
    for (int y = 0; y < dh; ++y) {
        float fy0 = y * sy, fy1 = (y + 1) * sy;
        int iy0 = (int)floorf(fy0), iy1 = std::min(sh, (int)ceilf(fy1));
        for (int x = 0; x < dw; ++x) {
            float fx0 = x * sx, fx1 = (x + 1) * sx;
            int ix0 = (int)floorf(fx0), ix1 = std::min(sw, (int)ceilf(fx1));
            float s0 = 0, s1 = 0, s2 = 0;
            for (int yy = iy0; yy < iy1; ++yy) {
                float wy = std::min((float)(yy + 1), fy1) - std::max((float)yy, fy0);
                const float* r = src + (size_t)yy * sw * 3;
                for (int xx = ix0; xx < ix1; ++xx) {
                    float wx = std::min((float)(xx + 1), fx1) - std::max((float)xx, fx0);
                    float w = wy * wx;
                    s0 += w * r[3*xx]; s1 += w * r[3*xx+1]; s2 += w * r[3*xx+2];
                }
            }
            float* o = dst + ((size_t)y * dw + x) * 3;
            o[0] = s0 * inv_area; o[1] = s1 * inv_area; o[2] = s2 * inv_area;
        }
    }
}

static inline void sample_bilinear_3ch(const float* src, int sh, int sw, int y0, float wy0, float wy1, float fx, float& r, float& g, float& b) {
    if (fx < 0) fx = 0; if (fx > sw - 1.0001f) fx = sw - 1.0001f;
    int x0 = (int)fx;
    float wx1 = fx - x0, wx0 = 1.0f - wx1;
    const float* p00 = src + ((size_t)y0 * sw + x0) * 3;
    const float* p01 = p00 + 3;
    const float* p10 = p00 + sw * 3;
    const float* p11 = p10 + 3;
    float w00 = wy0*wx0, w01 = wy0*wx1, w10 = wy1*wx0, w11 = wy1*wx1;
    r = w00*p00[0] + w01*p01[0] + w10*p10[0] + w11*p11[0];
    g = w00*p00[1] + w01*p01[1] + w10*p10[1] + w11*p11[1];
    b = w00*p00[2] + w01*p01[2] + w10*p10[2] + w11*p11[2];
}

// Reusable scratch struct to avoid per-frame malloc/free!
struct PrepScratch {
    std::vector<float> a4, a8, a16, a32;
    std::vector<float> b4, b12, b40, b120, b300;
    std::vector<float> c0, c1, c2, c3, btmp;
};
static PrepScratch& get_prep_scratch() {
    static PrepScratch s;
    return s;
}

extern "C" void clear_v9_prepare(
    const uint8_t* __restrict__ src,
    float* __restrict__ ly,
    float* __restrict__ g0,
    float* __restrict__ g1,
    float* __restrict__ tmp0,
    float* __restrict__ tmp1,
    float* __restrict__ ly2,
    float* __restrict__ g2_h2,
    float* __restrict__ g3_h2,
    float* __restrict__ mb4_planar,
    float* __restrict__ x8_nhwc,
    const float* __restrict__ mb4_r2,
    const float* __restrict__ coords8,
    const float* __restrict__ W_bl,
    const float* __restrict__ W_poly_T,
    int H, int W, int h2, int w2, int h4, int w4, int h8, int w8,
    float scale_s, int nthreads
) {
    const float k_ly = 1.0f / (3.0f * 255.0f);
    const float k_a4 = 1.0f / (16.0f * 255.0f);
    const float w0_0 = 0.56422f, w0_1 = 0.20756f, w0_2 = 0.01033f;
    const float w1_0 = 0.26656f, w1_1 = 0.21346f, w1_2 = 0.10963f, w1_3 = 0.03609f, w1_4 = 0.00754f;
    const bool exact4 = (H == 4 * h4 && W == 4 * w4 && H == 2 * h2 && W == 2 * w2);

    auto& sc = get_prep_scratch();
    int h16 = std::max(16, h8 / 2), w16 = std::max(16, w8 / 2);
    int h32 = std::max(16, h16 / 2), w32 = std::max(16, w16 / 2);
    auto ensure = [](std::vector<float>& v, size_t n) { if (v.size() < n) v.resize(n); };
    ensure(sc.a4,   (size_t)h4*w4*3);   ensure(sc.a8,   (size_t)h8*w8*3);
    ensure(sc.a16,  (size_t)h16*w16*3); ensure(sc.a32,  (size_t)h32*w32*3);
    ensure(sc.b4,   (size_t)h4*w4*3);   ensure(sc.b12,  (size_t)h8*w8*3);
    ensure(sc.b40,  (size_t)h16*w16*3); ensure(sc.b120, (size_t)h32*w32*3);
    ensure(sc.b300, (size_t)h32*w32*3);
    ensure(sc.c0,   (size_t)h8*w8*3);   ensure(sc.c1,   (size_t)h8*w8*3);
    ensure(sc.c2,   (size_t)h16*w16*3); ensure(sc.c3,   (size_t)h32*w32*3);
    float* a4p = sc.a4.data();

    // 1. Single-pass over src_u8: ly, tmp0, tmp1, ly2, a4
    int nblocks = exact4 ? h4 : H;
    get_pool().parallel_for(nblocks, nthreads, [&](int b0, int b1) {
        auto clx = [W](int x) { return x < 0 ? 0 : (x >= W ? W - 1 : x); };
        auto do_ly_row = [&](int y) {
            const uint8_t* s = src + (size_t)y * W * 3;
            float* r = ly + (size_t)y * W;
            for (int x = 0; x < W; ++x) r[x] = (s[3*x] + s[3*x+1] + s[3*x+2]) * k_ly;
            float* t0 = tmp0 + (size_t)y * W;
            float* t1 = tmp1 + (size_t)y * W;
            for (int x = 0; x < 4 && x < W; ++x) {
                t0[x] = w0_0*r[x] + w0_1*(r[clx(x-1)] + r[clx(x+1)]) + w0_2*(r[clx(x-2)] + r[clx(x+2)]);
                t1[x] = w1_0*r[x] + w1_1*(r[clx(x-1)] + r[clx(x+1)]) + w1_2*(r[clx(x-2)] + r[clx(x+2)])
                      + w1_3*(r[clx(x-3)] + r[clx(x+3)]) + w1_4*(r[clx(x-4)] + r[clx(x+4)]);
            }
            for (int x = 4; x < W - 4; ++x) {
                t0[x] = w0_0*r[x] + w0_1*(r[x-1] + r[x+1]) + w0_2*(r[x-2] + r[x+2]);
                t1[x] = w1_0*r[x] + w1_1*(r[x-1] + r[x+1]) + w1_2*(r[x-2] + r[x+2])
                      + w1_3*(r[x-3] + r[x+3]) + w1_4*(r[x-4] + r[x+4]);
            }
            for (int x = std::max(4, W - 4); x < W; ++x) {
                t0[x] = w0_0*r[x] + w0_1*(r[clx(x-1)] + r[clx(x+1)]) + w0_2*(r[clx(x-2)] + r[clx(x+2)]);
                t1[x] = w1_0*r[x] + w1_1*(r[clx(x-1)] + r[clx(x+1)]) + w1_2*(r[clx(x-2)] + r[clx(x+2)])
                      + w1_3*(r[clx(x-3)] + r[clx(x+3)]) + w1_4*(r[clx(x-4)] + r[clx(x+4)]);
            }
        };
        if (exact4) {
            for (int y4 = b0; y4 < b1; ++y4) {
                int y = y4 * 4;
                do_ly_row(y); do_ly_row(y + 1); do_ly_row(y + 2); do_ly_row(y + 3);
                for (int dy = 0; dy < 2; ++dy) {
                    const float* r0 = ly + (size_t)(y + 2*dy) * W;
                    const float* r1 = r0 + W;
                    float* d2 = ly2 + (size_t)(2*y4 + dy) * w2;
                    for (int x2 = 0; x2 < w2; ++x2) {
                        int x = x2 * 2;
                        d2[x2] = 0.25f * (r0[x] + r0[x+1] + r1[x] + r1[x+1]);
                    }
                }
                const uint8_t* s0 = src + (size_t)y * W * 3;
                const uint8_t* s1 = s0 + W * 3;
                const uint8_t* s2 = s1 + W * 3;
                const uint8_t* s3 = s2 + W * 3;
                float* d4 = a4p + (size_t)y4 * w4 * 3;
                for (int x4 = 0; x4 < w4; ++x4) {
                    int x = x4 * 12;
                    int sr = 0, sg = 0, sb = 0;
                    for (int dx = 0; dx < 12; dx += 3) {
                        sr += s0[x+dx]   + s1[x+dx]   + s2[x+dx]   + s3[x+dx];
                        sg += s0[x+dx+1] + s1[x+dx+1] + s2[x+dx+1] + s3[x+dx+1];
                        sb += s0[x+dx+2] + s1[x+dx+2] + s2[x+dx+2] + s3[x+dx+2];
                    }
                    d4[3*x4] = sr * k_a4; d4[3*x4+1] = sg * k_a4; d4[3*x4+2] = sb * k_a4;
                }
            }
        } else {
            for (int y = b0; y < b1; ++y) do_ly_row(y);
        }
    });
    if (!exact4) {
        std::vector<float> a_full((size_t)H * W * 3);
        for (size_t i = 0; i < (size_t)H * W * 3; ++i) a_full[i] = src[i] * (1.0f / 255.0f);
        resize_area_3ch(a_full.data(), H, W, a4p, h4, w4);
        float sy = (float)H / h2, sx = (float)W / w2;
        for (int y = 0; y < h2; ++y) {
            int yy = std::min(H - 1, (int)((y + 0.5f) * sy));
            for (int x = 0; x < w2; ++x) {
                int xx = std::min(W - 1, (int)((x + 0.5f) * sx));
                ly2[(size_t)y * w2 + x] = ly[(size_t)yy * W + xx];
            }
        }
    }

    // 2. Vertical passes for g0, g1 (BORDER_REPLICATE matching K0/K1 sepFilter2D!)
    get_pool().parallel_for(H, nthreads, [&](int y0, int y1) {
        auto cly = [H](int v) { return v < 0 ? 0 : (v >= H ? H - 1 : v); };
        for (int y = y0; y < y1; ++y) {
            const float *a0 = tmp0 + (size_t)y * W;
            const float *am1 = tmp0 + (size_t)cly(y-1) * W, *ap1 = tmp0 + (size_t)cly(y+1) * W;
            const float *am2 = tmp0 + (size_t)cly(y-2) * W, *ap2 = tmp0 + (size_t)cly(y+2) * W;
            float* d0 = g0 + (size_t)y * W;
            for (int x = 0; x < W; ++x)
                d0[x] = w0_0*a0[x] + w0_1*(am1[x] + ap1[x]) + w0_2*(am2[x] + ap2[x]);

            const float *b0 = tmp1 + (size_t)y * W;
            const float *bm1 = tmp1 + (size_t)cly(y-1) * W, *bp1 = tmp1 + (size_t)cly(y+1) * W;
            const float *bm2 = tmp1 + (size_t)cly(y-2) * W, *bp2 = tmp1 + (size_t)cly(y+2) * W;
            const float *bm3 = tmp1 + (size_t)cly(y-3) * W, *bp3 = tmp1 + (size_t)cly(y+3) * W;
            const float *bm4 = tmp1 + (size_t)cly(y-4) * W, *bp4 = tmp1 + (size_t)cly(y+4) * W;
            float* d1 = g1 + (size_t)y * W;
            for (int x = 0; x < W; ++x)
                d1[x] = w1_0*b0[x] + w1_1*(bm1[x] + bp1[x]) + w1_2*(bm2[x] + bp2[x])
                      + w1_3*(bm3[x] + bp3[x]) + w1_4*(bm4[x] + bp4[x]);
        }
    });

    // 3. 1/2-res ly2 blurs (BORDER_REFLECT_101 matching cv2.GaussianBlur!)
    gauss_blur_1ch_reflect(ly2, g2_h2, tmp0, h2, w2, 1.5f, 9, nthreads);
    gauss_blur_1ch_reflect(ly2, g3_h2, tmp0, h2, w2, 3.0f, 15, nthreads);

    // 4. Shared low-res RGB pyramid (exact fractional INTER_AREA + BORDER_REFLECT_101 Gaussian!)
    resize_area_3ch(a4p,          h4,  w4,  sc.a8.data(),  h8,  w8);
    resize_area_3ch(sc.a8.data(), h8,  w8,  sc.a16.data(), h16, w16);
    resize_area_3ch(sc.a16.data(),h16, w16, sc.a32.data(), h32, w32);

    gauss_blur_3ch_reflect(a4p,           sc.b4.data(),   sc.btmp, h4,  w4,  4.0f   * scale_s * ((float)h4  / H), nthreads);
    gauss_blur_3ch_reflect(sc.a8.data(),  sc.b12.data(),  sc.btmp, h8,  w8,  12.0f  * scale_s * ((float)h8  / H), nthreads);
    gauss_blur_3ch_reflect(sc.a16.data(), sc.b40.data(),  sc.btmp, h16, w16, 40.0f  * scale_s * ((float)h16 / H), 1);
    gauss_blur_3ch_reflect(sc.a32.data(), sc.b120.data(), sc.btmp, h32, w32, 120.0f * scale_s * ((float)h32 / H), 1);
    gauss_blur_3ch_reflect(sc.a32.data(), sc.b300.data(), sc.btmp, h32, w32, 300.0f * scale_s * ((float)h32 / H), 1);

    gauss_blur_3ch_reflect(sc.a8.data(),  sc.c0.data(),   sc.btmp, h8,  w8,  6.0f   * scale_s * ((float)h8  / H), nthreads);
    gauss_blur_3ch_reflect(sc.a8.data(),  sc.c1.data(),   sc.btmp, h8,  w8,  20.0f  * scale_s * ((float)h8  / H), nthreads);
    gauss_blur_3ch_reflect(sc.a16.data(), sc.c2.data(),   sc.btmp, h16, w16, 60.0f  * scale_s * ((float)h16 / H), 1);
    gauss_blur_3ch_reflect(sc.a32.data(), sc.c3.data(),   sc.btmp, h32, w32, 180.0f * scale_s * ((float)h32 / H), 1);

    // 5. Accumulate mb4_planar (12, h4, w4)
    const size_t plane4 = (size_t)h4 * w4;
    const float sy8 = (float)h8 / h4,   sx8 = (float)w8 / w4;
    const float sy16 = (float)h16 / h4, sx16 = (float)w16 / w4;
    const float sy32 = (float)h32 / h4, sx32 = (float)w32 / w4;
    const float* b4d = sc.b4.data();
    const float* b12d = sc.b12.data();
    const float* b40d = sc.b40.data();
    const float* b120d = sc.b120.data();
    const float* b300d = sc.b300.data();

    get_pool().parallel_for(h4, nthreads, [&](int y0, int y1) {
        auto prep_y = [](float fy, int lim, int& iy, float& wy0, float& wy1) {
            if (fy < 0) fy = 0; if (fy > lim - 1.0001f) fy = lim - 1.0001f;
            iy = (int)fy; wy1 = fy - iy; wy0 = 1.0f - wy1;
        };
        for (int y = y0; y < y1; ++y) {
            int iy8, iy16, iy32; float wy80, wy81, wy160, wy161, wy320, wy321;
            prep_y((y + 0.5f) * sy8  - 0.5f, h8,  iy8,  wy80,  wy81);
            prep_y((y + 0.5f) * sy16 - 0.5f, h16, iy16, wy160, wy161);
            prep_y((y + 0.5f) * sy32 - 0.5f, h32, iy32, wy320, wy321);
            for (int x = 0; x < w4; ++x) {
                size_t idx = (size_t)y * w4 + x;
                const float* r2p = mb4_r2 + idx * 12;
                float m[9], b[3];
                for (int k = 0; k < 9; ++k) m[k] = r2p[k];
                for (int k = 0; k < 3; ++k) b[k] = r2p[9 + k];

                float gr[5], gg[5], gb[5];
                gr[0] = b4d[idx*3]; gg[0] = b4d[idx*3+1]; gb[0] = b4d[idx*3+2];
                sample_bilinear_3ch(b12d,  h8,  w8,  iy8,  wy80,  wy81,  (x + 0.5f)*sx8  - 0.5f, gr[1], gg[1], gb[1]);
                sample_bilinear_3ch(b40d,  h16, w16, iy16, wy160, wy161, (x + 0.5f)*sx16 - 0.5f, gr[2], gg[2], gb[2]);
                sample_bilinear_3ch(b120d, h32, w32, iy32, wy320, wy321, (x + 0.5f)*sx32 - 0.5f, gr[3], gg[3], gb[3]);
                sample_bilinear_3ch(b300d, h32, w32, iy32, wy320, wy321, (x + 0.5f)*sx32 - 0.5f, gr[4], gg[4], gb[4]);

                for (int s = 0; s < 5; ++s) {
                    float gm = (gr[s] + gg[s] + gb[s]) * 0.33333334f;
                    float gm2 = gm * gm;
                    const float* Wb = W_bl + s * 21;
                    b[0] += gr[s]*Wb[0] + gg[s]*Wb[3] + gb[s]*Wb[6] + gm2*Wb[18];
                    b[1] += gr[s]*Wb[1] + gg[s]*Wb[4] + gb[s]*Wb[7] + gm2*Wb[19];
                    b[2] += gr[s]*Wb[2] + gg[s]*Wb[5] + gb[s]*Wb[8] + gm2*Wb[20];
                    m[0] += gr[s]*Wb[9];  m[1] += gr[s]*Wb[10]; m[2] += gr[s]*Wb[11];
                    m[3] += gg[s]*Wb[12]; m[4] += gg[s]*Wb[13]; m[5] += gg[s]*Wb[14];
                    m[6] += gb[s]*Wb[15]; m[7] += gb[s]*Wb[16]; m[8] += gb[s]*Wb[17];
                }
                for (int k = 0; k < 9; ++k) mb4_planar[k * plane4 + idx] = m[k];
                mb4_planar[9  * plane4 + idx] = b[0];
                mb4_planar[10 * plane4 + idx] = b[1];
                mb4_planar[11 * plane4 + idx] = b[2];
            }
        }
    });

    // 6. Compute p8 + pack x8_nhwc (h8, w8, 20)
    const float* wp = W_poly_T;
    const float sy16_8 = (float)h16 / h8, sx16_8 = (float)w16 / w8;
    const float sy32_8 = (float)h32 / h8, sx32_8 = (float)w32 / w8;
    const float* a8d = sc.a8.data();
    const float* c0d = sc.c0.data(); const float* c1d = sc.c1.data();
    const float* c2d = sc.c2.data(); const float* c3d = sc.c3.data();
    get_pool().parallel_for(h8, nthreads, [&](int y0, int y1) {
        auto prep_y = [](float fy, int lim, int& iy, float& wy0, float& wy1) {
            if (fy < 0) fy = 0; if (fy > lim - 1.0001f) fy = lim - 1.0001f;
            iy = (int)fy; wy1 = fy - iy; wy0 = 1.0f - wy1;
        };
        for (int y = y0; y < y1; ++y) {
            int y4a = std::min(h4 - 1, y * 2), y4b = std::min(h4 - 1, y * 2 + 1);
            int iy16, iy32; float wy160, wy161, wy320, wy321;
            prep_y((y + 0.5f) * sy16_8 - 0.5f, h16, iy16, wy160, wy161);
            prep_y((y + 0.5f) * sy32_8 - 0.5f, h32, iy32, wy320, wy321);
            for (int x = 0; x < w8; ++x) {
                int x4a = std::min(w4 - 1, x * 2), x4b = std::min(w4 - 1, x * 2 + 1);
                size_t i00 = (size_t)y4a*w4 + x4a, i01 = (size_t)y4a*w4 + x4b;
                size_t i10 = (size_t)y4b*w4 + x4a, i11 = (size_t)y4b*w4 + x4b;
                float m[12];
                for (int k = 0; k < 12; ++k) {
                    const float* pl = mb4_planar + k * plane4;
                    m[k] = 0.25f * (pl[i00] + pl[i01] + pl[i10] + pl[i11]);
                }
                size_t pos = (size_t)y * w8 + x;
                float r = a8d[pos*3], g = a8d[pos*3+1], b = a8d[pos*3+2];
                float rr = r*r, rg = r*g, rb = r*b, gg = g*g, gb = g*b, bb = b*b;
                float f[20] = {1.0f, r, g, b, rr, rg, rb, gg, gb, bb,
                               rr*r, rr*g, rr*b, rg*g, rg*b, rb*b, gg*g, gg*b, gb*b, bb*b};
                float p0 = 0, p1 = 0, p2 = 0;
                for (int k = 0; k < 20; ++k) {
                    p0 += f[k]*wp[k]; p1 += f[k]*wp[20+k]; p2 += f[k]*wp[40+k];
                }
                p0 += m[0]*r + m[3]*g + m[6]*b + m[9];
                p1 += m[1]*r + m[4]*g + m[7]*b + m[10];
                p2 += m[2]*r + m[5]*g + m[8]*b + m[11];

                float c2r, c2g, c2b, c3r, c3g, c3b;
                sample_bilinear_3ch(c2d, h16, w16, iy16, wy160, wy161, (x + 0.5f)*sx16_8 - 0.5f, c2r, c2g, c2b);
                sample_bilinear_3ch(c3d, h32, w32, iy32, wy320, wy321, (x + 0.5f)*sx32_8 - 0.5f, c3r, c3g, c3b);

                float* o = x8_nhwc + pos * 20;
                o[0] = r; o[1] = g; o[2] = b;
                o[3] = clamp01(p0); o[4] = clamp01(p1); o[5] = clamp01(p2);
                o[6]  = c0d[pos*3]; o[7]  = c0d[pos*3+1]; o[8]  = c0d[pos*3+2];
                o[9]  = c1d[pos*3]; o[10] = c1d[pos*3+1]; o[11] = c1d[pos*3+2];
                o[12] = c2r;        o[13] = c2g;          o[14] = c2b;
                o[15] = c3r;        o[16] = c3g;          o[17] = c3b;
                o[18] = coords8[pos*2];
                o[19] = coords8[pos*2+1];
            }
        }
    });
}

static inline void upsample_2x_row(const float* __restrict__ in, float* __restrict__ out, int w2) {
    out[0] = in[0];
    for (int j = 0; j < w2 - 1; ++j) {
        float a = in[j], b = in[j + 1];
        out[2*j + 1] = 0.75f * a + 0.25f * b;
        out[2*j + 2] = 0.25f * a + 0.75f * b;
    }
    out[2*w2 - 1] = in[w2 - 1];
}

static inline void upsample_4x_row(const float* __restrict__ in, float* __restrict__ out, int w4) {
    out[0] = in[0]; out[1] = in[0];
    for (int j = 0; j < w4 - 1; ++j) {
        float a = in[j], d = in[j + 1] - a;
        out[4*j + 2] = a + 0.125f * d;
        out[4*j + 3] = a + 0.375f * d;
        out[4*j + 4] = a + 0.625f * d;
        out[4*j + 5] = a + 0.875f * d;
    }
    out[4*w4 - 2] = in[w4 - 1]; out[4*w4 - 1] = in[w4 - 1];
}

static inline void upsample_8x_row(const float* __restrict__ in, float* __restrict__ out, int w8) {
    float f0 = in[0];
    out[0] = f0; out[1] = f0; out[2] = f0; out[3] = f0;
    for (int j = 0; j < w8 - 1; ++j) {
        float a = in[j], d = in[j + 1] - a;
        int o = 8 * j + 4;
        out[o]     = a + 0.0625f * d;
        out[o + 1] = a + 0.1875f * d;
        out[o + 2] = a + 0.3125f * d;
        out[o + 3] = a + 0.4375f * d;
        out[o + 4] = a + 0.5625f * d;
        out[o + 5] = a + 0.6875f * d;
        out[o + 6] = a + 0.8125f * d;
        out[o + 7] = a + 0.9375f * d;
    }
    float fn = in[w8 - 1];
    int tail = 8 * w8 - 4;
    out[tail] = fn; out[tail+1] = fn; out[tail+2] = fn; out[tail+3] = fn;
}

extern "C" void clear_v9_apply_bf16(
    const uint8_t* __restrict__ src,
    const float* __restrict__ ly,
    const float* __restrict__ g0,
    const float* __restrict__ g1,
    const float* __restrict__ g2_h2,
    const float* __restrict__ g3_h2,
    const float* __restrict__ mb4_planar,
    const uint16_t* __restrict__ grid19_u16,
    const float* __restrict__ W_poly,
    const float* __restrict__ W_sig,
    const float* __restrict__ detW,
    const float* __restrict__ alphas,
    uint8_t* __restrict__ dst,
    int H, int W, int h2, int w2, int h4, int w4, int h8, int w8, float mix, int nthreads
) {
    const float inv255 = 1.0f / 255.0f;
    const float sy2 = (float)h2 / H, sx2 = (float)w2 / W;
    const float sy4 = (float)h4 / H, sx4 = (float)w4 / W;
    const float sy8 = (float)h8 / H, sx8 = (float)w8 / W;
    const size_t plane4 = (size_t)h4 * w4;
    const bool fast2 = (W == 2 * w2);
    const bool fast4 = (W == 4 * w4);
    const bool fast8 = (W == 8 * w8);

    float wp[60], ws[48], dw[48], al[4];
    for (int i = 0; i < 60; ++i) wp[i] = W_poly[i];
    for (int i = 0; i < 48; ++i) { ws[i] = W_sig[i]; dw[i] = detW[i]; }
    for (int i = 0; i < 4; ++i)  al[i] = alphas[i];

    std::vector<int> x2_i, x4_i, x8_i;
    std::vector<float> x2_w, x4_w, x8_w;
    auto build_x = [W](int ws_dim, float sx, std::vector<int>& xi, std::vector<float>& xw) {
        xi.resize(W); xw.resize(W);
        for (int x = 0; x < W; ++x) {
            float fx = (x + 0.5f) * sx - 0.5f;
            if (fx < 0.0f) fx = 0.0f; if (fx > ws_dim - 1.0001f) fx = ws_dim - 1.0001f;
            xi[x] = (int)fx; xw[x] = fx - xi[x];
        }
    };
    if (!fast2) build_x(w2, sx2, x2_i, x2_w);
    if (!fast4) build_x(w4, sx4, x4_i, x4_w);
    if (!fast8) build_x(w8, sx8, x8_i, x8_w);

    get_pool().parallel_for(H, nthreads, [&](int y_start, int y_end) {
        thread_local std::vector<float> r_mb_lo, r_g2_lo, r_g3_lo, r_g_lo;
        thread_local std::vector<float> r_mb_hi, r_g2_hi, r_g3_hi, r_g_hi;
        auto ensure = [](std::vector<float>& v, size_t n) { if (v.size() < n) v.resize(n); };
        ensure(r_mb_lo, (size_t)12 * w4); ensure(r_mb_hi, (size_t)12 * W);
        ensure(r_g2_lo, (size_t)w2);      ensure(r_g2_hi, (size_t)W);
        ensure(r_g3_lo, (size_t)w2);      ensure(r_g3_hi, (size_t)W);
        ensure(r_g_lo,  (size_t)19 * w8); ensure(r_g_hi,  (size_t)19 * W);
        float* rmb_lo = r_mb_lo.data(); float* rmb_hi = r_mb_hi.data();
        float* rg2_lo = r_g2_lo.data(); float* rg2_hi = r_g2_hi.data();
        float* rg3_lo = r_g3_lo.data(); float* rg3_hi = r_g3_hi.data();
        float* rg_lo  = r_g_lo.data();  float* rg_hi  = r_g_hi.data();

        for (int y = y_start; y < y_end; ++y) {
            float fy2 = (y + 0.5f) * sy2 - 0.5f;
            if (fy2 < 0.0f) fy2 = 0.0f; if (fy2 > h2 - 1.0001f) fy2 = h2 - 1.0001f;
            int y20 = (int)fy2; float wy21 = fy2 - y20, wy20 = 1.0f - wy21;
            size_t o2 = (size_t)y20 * w2;
            const float* p0 = g2_h2 + o2; const float* p1 = p0 + w2;
            const float* q0 = g3_h2 + o2; const float* q1 = q0 + w2;
            for (int x = 0; x < w2; ++x) {
                rg2_lo[x] = wy20 * p0[x] + wy21 * p1[x];
                rg3_lo[x] = wy20 * q0[x] + wy21 * q1[x];
            }
            if (fast2) {
                upsample_2x_row(rg2_lo, rg2_hi, w2);
                upsample_2x_row(rg3_lo, rg3_hi, w2);
            } else {
                for (int x = 0; x < W; ++x) {
                    rg2_hi[x] = rg2_lo[x2_i[x]] + x2_w[x] * (rg2_lo[x2_i[x] + 1] - rg2_lo[x2_i[x]]);
                    rg3_hi[x] = rg3_lo[x2_i[x]] + x2_w[x] * (rg3_lo[x2_i[x] + 1] - rg3_lo[x2_i[x]]);
                }
            }

            float fy4 = (y + 0.5f) * sy4 - 0.5f;
            if (fy4 < 0.0f) fy4 = 0.0f; if (fy4 > h4 - 1.0001f) fy4 = h4 - 1.0001f;
            int y40 = (int)fy4; float wy41 = fy4 - y40, wy40 = 1.0f - wy41;
            size_t o4 = (size_t)y40 * w4;
            for (int k = 0; k < 12; ++k) {
                const float* m0 = mb4_planar + k * plane4 + o4;
                const float* m1 = m0 + w4;
                float* lo = rmb_lo + k * w4;
                for (int x = 0; x < w4; ++x) lo[x] = wy40 * m0[x] + wy41 * m1[x];
                float* hi = rmb_hi + k * W;
                if (fast4) upsample_4x_row(lo, hi, w4);
                else for (int x = 0; x < W; ++x) hi[x] = lo[x4_i[x]] + x4_w[x] * (lo[x4_i[x] + 1] - lo[x4_i[x]]);
            }

            float fy8 = (y + 0.5f) * sy8 - 0.5f;
            if (fy8 < 0.0f) fy8 = 0.0f; if (fy8 > h8 - 1.0001f) fy8 = h8 - 1.0001f;
            int y80 = (int)fy8; float wy81 = fy8 - y80, wy80 = 1.0f - wy81;
            const uint16_t* g0_row = grid19_u16 + (size_t)y80 * w8 * 19;
            const uint16_t* g1_row = g0_row + (size_t)w8 * 19;
            for (int x = 0; x < w8; ++x) {
                const uint16_t* a = g0_row + x * 19;
                const uint16_t* b = g1_row + x * 19;
                for (int k = 0; k < 19; ++k)
                    rg_lo[k * w8 + x] = wy80 * bf16_to_f32(a[k]) + wy81 * bf16_to_f32(b[k]);
            }
            for (int k = 0; k < 19; ++k) {
                const float* lo = rg_lo + k * w8;
                float* hi = rg_hi + k * W;
                if (fast8) upsample_8x_row(lo, hi, w8);
                else for (int x = 0; x < W; ++x) hi[x] = lo[x8_i[x]] + x8_w[x] * (lo[x8_i[x] + 1] - lo[x8_i[x]]);
            }

            const uint8_t* srow = src + (size_t)y * W * 3;
            uint8_t* drow = dst + (size_t)y * W * 3;
            const size_t ro = (size_t)y * W;
            const float* rly = ly + ro;
            const float* rg0 = g0 + ro;
            const float* rg1 = g1 + ro;

            for (int xb = 0; xb < W; xb += 64) {
                int cnt = (xb + 64 <= W) ? 64 : (W - xb);
                alignas(64) float vr[64], vg[64], vb[64];
                for (int i = 0; i < cnt; ++i) {
                    int x = xb + i;
                    vr[i] = srow[3*x] * inv255;
                    vg[i] = srow[3*x+1] * inv255;
                    vb[i] = srow[3*x+2] * inv255;
                }
                const float* pm0  = rmb_hi + 0*W + xb;  const float* pm1  = rmb_hi + 1*W + xb;
                const float* pm2  = rmb_hi + 2*W + xb;  const float* pm3  = rmb_hi + 3*W + xb;
                const float* pm4  = rmb_hi + 4*W + xb;  const float* pm5  = rmb_hi + 5*W + xb;
                const float* pm6  = rmb_hi + 6*W + xb;  const float* pm7  = rmb_hi + 7*W + xb;
                const float* pm8  = rmb_hi + 8*W + xb;  const float* pm9  = rmb_hi + 9*W + xb;
                const float* pm10 = rmb_hi + 10*W + xb; const float* pm11 = rmb_hi + 11*W + xb;

                const float* pc0  = rg_hi + 0*W + xb;  const float* pc1  = rg_hi + 1*W + xb;  const float* pc2  = rg_hi + 2*W + xb;
                const float* pc3  = rg_hi + 3*W + xb;  const float* pc4  = rg_hi + 4*W + xb;  const float* pc5  = rg_hi + 5*W + xb;
                const float* pc6  = rg_hi + 6*W + xb;  const float* pc7  = rg_hi + 7*W + xb;  const float* pc8  = rg_hi + 8*W + xb;
                const float* pc9  = rg_hi + 9*W + xb;  const float* pc10 = rg_hi + 10*W + xb; const float* pc11 = rg_hi + 11*W + xb;
                const float* pc12 = rg_hi + 12*W + xb; const float* pc13 = rg_hi + 13*W + xb; const float* pc14 = rg_hi + 14*W + xb;
                const float* pc15 = rg_hi + 15*W + xb; const float* pc16 = rg_hi + 16*W + xb; const float* pc17 = rg_hi + 17*W + xb; const float* pc18 = rg_hi + 18*W + xb;

                const float* ply = rly + xb; const float* pg0 = rg0 + xb; const float* pg1 = rg1 + xb;
                const float* pg2 = rg2_hi + xb; const float* pg3 = rg3_hi + xb;

                alignas(64) float oy0[64], oy1[64], oy2[64];
                for (int i = 0; i < cnt; ++i) {
                    float r = vr[i], g = vg[i], b = vb[i];
                    float rr = r*r, rg_ = r*g, rb = r*b, gg = g*g, gb = g*b, bb = b*b;
                    float r3 = rr*r, r2g = rr*g, r2b = rr*b, rg2_ = rg_*g, rgb = rg_*b, rb2 = rb*b;
                    float g3_ = gg*g, g2b = gg*b, gb2 = gb*b, b3 = bb*b;

                    float p0 = wp[0] + wp[1]*r + wp[2]*g + wp[3]*b + wp[4]*rr + wp[5]*rg_ + wp[6]*rb + wp[7]*gg + wp[8]*gb + wp[9]*bb
                             + wp[10]*r3 + wp[11]*r2g + wp[12]*r2b + wp[13]*rg2_ + wp[14]*rgb + wp[15]*rb2 + wp[16]*g3_ + wp[17]*g2b + wp[18]*gb2 + wp[19]*b3;
                    float p1 = wp[20] + wp[21]*r + wp[22]*g + wp[23]*b + wp[24]*rr + wp[25]*rg_ + wp[26]*rb + wp[27]*gg + wp[28]*gb + wp[29]*bb
                             + wp[30]*r3 + wp[31]*r2g + wp[32]*r2b + wp[33]*rg2_ + wp[34]*rgb + wp[35]*rb2 + wp[36]*g3_ + wp[37]*g2b + wp[38]*gb2 + wp[39]*b3;
                    float p2 = wp[40] + wp[41]*r + wp[42]*g + wp[43]*b + wp[44]*rr + wp[45]*rg_ + wp[46]*rb + wp[47]*gg + wp[48]*gb + wp[49]*bb
                             + wp[50]*r3 + wp[51]*r2g + wp[52]*r2b + wp[53]*rg2_ + wp[54]*rgb + wp[55]*rb2 + wp[56]*g3_ + wp[57]*g2b + wp[58]*gb2 + wp[59]*b3;

                    p0 += pm0[i]*r + pm3[i]*g + pm6[i]*b + pm9[i];
                    p1 += pm1[i]*r + pm4[i]*g + pm7[i]*b + pm10[i];
                    p2 += pm2[i]*r + pm5[i]*g + pm8[i]*b + pm11[i];

                    float d0 = ply[i] - pg0[i];
                    float d1 = pg0[i] - pg1[i];
                    float d2 = pg1[i] - pg2[i];
                    float d3 = pg2[i] - pg3[i];

                    p0 += d0*(ws[0]+r*ws[3]+g*ws[6]+b*ws[9])  + d1*(ws[12]+r*ws[15]+g*ws[18]+b*ws[21])
                        + d2*(ws[24]+r*ws[27]+g*ws[30]+b*ws[33]) + d3*(ws[36]+r*ws[39]+g*ws[42]+b*ws[45]);
                    p1 += d0*(ws[1]+r*ws[4]+g*ws[7]+b*ws[10]) + d1*(ws[13]+r*ws[16]+g*ws[19]+b*ws[22])
                        + d2*(ws[25]+r*ws[28]+g*ws[31]+b*ws[34]) + d3*(ws[37]+r*ws[40]+g*ws[43]+b*ws[46]);
                    p2 += d0*(ws[2]+r*ws[5]+g*ws[8]+b*ws[11]) + d1*(ws[14]+r*ws[17]+g*ws[20]+b*ws[23])
                        + d2*(ws[26]+r*ws[29]+g*ws[32]+b*ws[35]) + d3*(ws[38]+r*ws[41]+g*ws[44]+b*ws[47]);

                    p0 = clamp01(p0); p1 = clamp01(p1); p2 = clamp01(p2);
                    float q0 = p0*(1.0f-p0), q1 = p1*(1.0f-p1), q2 = p2*(1.0f-p2);

                    float y0 = p0 + 0.3f*(pc0[i]*p0 + pc1[i]*p1 + pc2[i]*p2 + pc9[i]*q0  + pc12[i]);
                    float y1 = p1 + 0.3f*(pc3[i]*p0 + pc4[i]*p1 + pc5[i]*p2 + pc10[i]*q1 + pc13[i]);
                    float y2 = p2 + 0.3f*(pc6[i]*p0 + pc7[i]*p1 + pc8[i]*p2 + pc11[i]*q2 + pc14[i]);

                    float ad0 = fabsf(d0), ad1 = fabsf(d1), ad2 = fabsf(d2), ad3 = fabsf(d3);
                    float sc0 = d0/(1.0f+al[0]*ad0), sc1 = d1/(1.0f+al[1]*ad1), sc2 = d2/(1.0f+al[2]*ad2), sc3 = d3/(1.0f+al[3]*ad3);
                    float ms0 = 0.3f*pc15[i], ms1 = 0.3f*pc16[i], ms2 = 0.3f*pc17[i], ms3 = 0.3f*pc18[i];

                    y0 += d0*dw[0]+sc0*(dw[1]+ms0)+d0*p0*dw[2]+ad0*dw[3]
                        + d1*dw[12]+sc1*(dw[13]+ms1)+d1*p0*dw[14]+ad1*dw[15]
                        + d2*dw[24]+sc2*(dw[25]+ms2)+d2*p0*dw[26]+ad2*dw[27]
                        + d3*dw[36]+sc3*(dw[37]+ms3)+d3*p0*dw[38]+ad3*dw[39];
                    y1 += d0*dw[4]+sc0*(dw[5]+ms0)+d0*p1*dw[6]+ad0*dw[7]
                        + d1*dw[16]+sc1*(dw[17]+ms1)+d1*p1*dw[18]+ad1*dw[19]
                        + d2*dw[28]+sc2*(dw[29]+ms2)+d2*p1*dw[30]+ad2*dw[31]
                        + d3*dw[40]+sc3*(dw[41]+ms3)+d3*p1*dw[42]+ad3*dw[43];
                    y2 += d0*dw[8]+sc0*(dw[9]+ms0)+d0*p2*dw[10]+ad0*dw[11]
                        + d1*dw[20]+sc1*(dw[21]+ms1)+d1*p2*dw[22]+ad1*dw[23]
                        + d2*dw[32]+sc2*(dw[33]+ms2)+d2*p2*dw[34]+ad2*dw[35]
                        + d3*dw[44]+sc3*(dw[45]+ms3)+d3*p2*dw[46]+ad3*dw[47];

                    y0 = clamp01(y0); y1 = clamp01(y1); y2 = clamp01(y2);
                    if (mix < 1.0f) {
                        y0 = r + (y0 - r) * mix; y1 = g + (y1 - g) * mix; y2 = b + (y2 - b) * mix;
                    }
                    oy0[i] = y0 * 255.0f + 0.5f;
                    oy1[i] = y1 * 255.0f + 0.5f;
                    oy2[i] = y2 * 255.0f + 0.5f;
                }
                for (int i = 0; i < cnt; ++i) {
                    int x = xb + i;
                    drow[3*x]   = (uint8_t)oy0[i];
                    drow[3*x+1] = (uint8_t)oy1[i];
                    drow[3*x+2] = (uint8_t)oy2[i];
                }
            }
        }
    });
}

// Same exact math as clear_v9_apply_bf16, but writes BT.601 studio-range YUV420p directly
// (saves ~12 core-s of swscale rgb24->yuv420p in ffmpeg encode + halves pipe bandwidth!).
extern "C" void clear_v9_apply_bf16_yuv420(
    const uint8_t* __restrict__ src,
    const float* __restrict__ ly,
    const float* __restrict__ g0,
    const float* __restrict__ g1,
    const float* __restrict__ g2_h2,
    const float* __restrict__ g3_h2,
    const float* __restrict__ mb4_planar,
    const uint16_t* __restrict__ grid19_u16,
    const float* __restrict__ W_poly,
    const float* __restrict__ W_sig,
    const float* __restrict__ detW,
    const float* __restrict__ alphas,
    uint8_t* __restrict__ dst_yuv, // H*W + (H/2)*(W/2)*2 bytes
    int H, int W, int h2, int w2, int h4, int w4, int h8, int w8, float mix, int nthreads
) {
    const float inv255 = 1.0f / 255.0f;
    const float sy2 = (float)h2 / H, sx2 = (float)w2 / W;
    const float sy4 = (float)h4 / H, sx4 = (float)w4 / W;
    const float sy8 = (float)h8 / H, sx8 = (float)w8 / W;
    const size_t plane4 = (size_t)h4 * w4;
    const bool fast2 = (W == 2 * w2);
    const bool fast4 = (W == 4 * w4);
    const bool fast8 = (W == 8 * w8);

    float wp[60], ws[48], dw[48], al[4];
    for (int i = 0; i < 60; ++i) wp[i] = W_poly[i];
    for (int i = 0; i < 48; ++i) { ws[i] = W_sig[i]; dw[i] = detW[i]; }
    for (int i = 0; i < 4; ++i)  al[i] = alphas[i];

    std::vector<int> x2_i, x4_i, x8_i;
    std::vector<float> x2_w, x4_w, x8_w;
    auto build_x = [W](int ws_dim, float sx, std::vector<int>& xi, std::vector<float>& xw) {
        xi.resize(W); xw.resize(W);
        for (int x = 0; x < W; ++x) {
            float fx = (x + 0.5f) * sx - 0.5f;
            if (fx < 0.0f) fx = 0.0f; if (fx > ws_dim - 1.0001f) fx = ws_dim - 1.0001f;
            xi[x] = (int)fx; xw[x] = fx - xi[x];
        }
    };
    if (!fast2) build_x(w2, sx2, x2_i, x2_w);
    if (!fast4) build_x(w4, sx4, x4_i, x4_w);
    if (!fast8) build_x(w8, sx8, x8_i, x8_w);

    uint8_t* dst_y = dst_yuv;
    uint8_t* dst_u = dst_yuv + (size_t)H * W;
    uint8_t* dst_v = dst_u + (size_t)(H / 2) * (W / 2);
    const int H2 = H / 2, W2 = W / 2;

    get_pool().parallel_for(H2, nthreads, [&](int yp_start, int yp_end) {
        thread_local std::vector<float> r_mb_lo, r_g2_lo, r_g3_lo, r_g_lo;
        thread_local std::vector<float> r_mb_hi, r_g2_hi, r_g3_hi, r_g_hi;
        thread_local std::vector<float> row_u0, row_v0;
        auto ensure = [](std::vector<float>& v, size_t n) { if (v.size() < n) v.resize(n); };
        ensure(r_mb_lo, (size_t)12 * w4); ensure(r_mb_hi, (size_t)12 * W);
        ensure(r_g2_lo, (size_t)w2);      ensure(r_g2_hi, (size_t)W);
        ensure(r_g3_lo, (size_t)w2);      ensure(r_g3_hi, (size_t)W);
        ensure(r_g_lo,  (size_t)19 * w8); ensure(r_g_hi,  (size_t)19 * W);
        ensure(row_u0, (size_t)W2);       ensure(row_v0, (size_t)W2);
        float* rmb_lo = r_mb_lo.data(); float* rmb_hi = r_mb_hi.data();
        float* rg2_lo = r_g2_lo.data(); float* rg2_hi = r_g2_hi.data();
        float* rg3_lo = r_g3_lo.data(); float* rg3_hi = r_g3_hi.data();
        float* rg_lo  = r_g_lo.data();  float* rg_hi  = r_g_hi.data();
        float* ru0 = row_u0.data();     float* rv0 = row_v0.data();

        for (int yp = yp_start; yp < yp_end; ++yp) {
            uint8_t* urow = dst_u + (size_t)yp * W2;
            uint8_t* vrow = dst_v + (size_t)yp * W2;
            for (int dy = 0; dy < 2; ++dy) {
                int y = yp * 2 + dy;
                float fy2 = (y + 0.5f) * sy2 - 0.5f;
                if (fy2 < 0.0f) fy2 = 0.0f; if (fy2 > h2 - 1.0001f) fy2 = h2 - 1.0001f;
                int y20 = (int)fy2; float wy21 = fy2 - y20, wy20 = 1.0f - wy21;
                size_t o2 = (size_t)y20 * w2;
                const float* p0 = g2_h2 + o2; const float* p1 = p0 + w2;
                const float* q0 = g3_h2 + o2; const float* q1 = q0 + w2;
                for (int x = 0; x < w2; ++x) {
                    rg2_lo[x] = wy20 * p0[x] + wy21 * p1[x];
                    rg3_lo[x] = wy20 * q0[x] + wy21 * q1[x];
                }
                if (fast2) {
                    upsample_2x_row(rg2_lo, rg2_hi, w2);
                    upsample_2x_row(rg3_lo, rg3_hi, w2);
                } else {
                    for (int x = 0; x < W; ++x) {
                        rg2_hi[x] = rg2_lo[x2_i[x]] + x2_w[x] * (rg2_lo[x2_i[x] + 1] - rg2_lo[x2_i[x]]);
                        rg3_hi[x] = rg3_lo[x2_i[x]] + x2_w[x] * (rg3_lo[x2_i[x] + 1] - rg3_lo[x2_i[x]]);
                    }
                }

                float fy4 = (y + 0.5f) * sy4 - 0.5f;
                if (fy4 < 0.0f) fy4 = 0.0f; if (fy4 > h4 - 1.0001f) fy4 = h4 - 1.0001f;
                int y40 = (int)fy4; float wy41 = fy4 - y40, wy40 = 1.0f - wy41;
                size_t o4 = (size_t)y40 * w4;
                for (int k = 0; k < 12; ++k) {
                    const float* m0 = mb4_planar + k * plane4 + o4;
                    const float* m1 = m0 + w4;
                    float* lo = rmb_lo + k * w4;
                    for (int x = 0; x < w4; ++x) lo[x] = wy40 * m0[x] + wy41 * m1[x];
                    float* hi = rmb_hi + k * W;
                    if (fast4) upsample_4x_row(lo, hi, w4);
                    else for (int x = 0; x < W; ++x) hi[x] = lo[x4_i[x]] + x4_w[x] * (lo[x4_i[x] + 1] - lo[x4_i[x]]);
                }

                float fy8 = (y + 0.5f) * sy8 - 0.5f;
                if (fy8 < 0.0f) fy8 = 0.0f; if (fy8 > h8 - 1.0001f) fy8 = h8 - 1.0001f;
                int y80 = (int)fy8; float wy81 = fy8 - y80, wy80 = 1.0f - wy81;
                const uint16_t* g0_row = grid19_u16 + (size_t)y80 * w8 * 19;
                const uint16_t* g1_row = g0_row + (size_t)w8 * 19;
                for (int x = 0; x < w8; ++x) {
                    const uint16_t* a = g0_row + x * 19;
                    const uint16_t* b = g1_row + x * 19;
                    for (int k = 0; k < 19; ++k)
                        rg_lo[k * w8 + x] = wy80 * bf16_to_f32(a[k]) + wy81 * bf16_to_f32(b[k]);
                }
                for (int k = 0; k < 19; ++k) {
                    const float* lo = rg_lo + k * w8;
                    float* hi = rg_hi + k * W;
                    if (fast8) upsample_8x_row(lo, hi, w8);
                    else for (int x = 0; x < W; ++x) hi[x] = lo[x8_i[x]] + x8_w[x] * (lo[x8_i[x] + 1] - lo[x8_i[x]]);
                }

                const uint8_t* srow = src + (size_t)y * W * 3;
                uint8_t* yrow = dst_y + (size_t)y * W;
                const size_t ro = (size_t)y * W;
                const float* rly = ly + ro;
                const float* rg0 = g0 + ro;
                const float* rg1 = g1 + ro;

                for (int xb = 0; xb < W; xb += 64) {
                    int cnt = (xb + 64 <= W) ? 64 : (W - xb);
                    alignas(64) float vr[64], vg[64], vb[64];
                    for (int i = 0; i < cnt; ++i) {
                        int x = xb + i;
                        vr[i] = srow[3*x] * inv255;
                        vg[i] = srow[3*x+1] * inv255;
                        vb[i] = srow[3*x+2] * inv255;
                    }
                    const float* pm0  = rmb_hi + 0*W + xb;  const float* pm1  = rmb_hi + 1*W + xb;
                    const float* pm2  = rmb_hi + 2*W + xb;  const float* pm3  = rmb_hi + 3*W + xb;
                    const float* pm4  = rmb_hi + 4*W + xb;  const float* pm5  = rmb_hi + 5*W + xb;
                    const float* pm6  = rmb_hi + 6*W + xb;  const float* pm7  = rmb_hi + 7*W + xb;
                    const float* pm8  = rmb_hi + 8*W + xb;  const float* pm9  = rmb_hi + 9*W + xb;
                    const float* pm10 = rmb_hi + 10*W + xb; const float* pm11 = rmb_hi + 11*W + xb;

                    const float* pc0  = rg_hi + 0*W + xb;  const float* pc1  = rg_hi + 1*W + xb;  const float* pc2  = rg_hi + 2*W + xb;
                    const float* pc3  = rg_hi + 3*W + xb;  const float* pc4  = rg_hi + 4*W + xb;  const float* pc5  = rg_hi + 5*W + xb;
                    const float* pc6  = rg_hi + 6*W + xb;  const float* pc7  = rg_hi + 7*W + xb;  const float* pc8  = rg_hi + 8*W + xb;
                    const float* pc9  = rg_hi + 9*W + xb;  const float* pc10 = rg_hi + 10*W + xb; const float* pc11 = rg_hi + 11*W + xb;
                    const float* pc12 = rg_hi + 12*W + xb; const float* pc13 = rg_hi + 13*W + xb; const float* pc14 = rg_hi + 14*W + xb;
                    const float* pc15 = rg_hi + 15*W + xb; const float* pc16 = rg_hi + 16*W + xb; const float* pc17 = rg_hi + 17*W + xb; const float* pc18 = rg_hi + 18*W + xb;

                    const float* ply = rly + xb; const float* pg0 = rg0 + xb; const float* pg1 = rg1 + xb;
                    const float* pg2 = rg2_hi + xb; const float* pg3 = rg3_hi + xb;

                    alignas(64) float oyf[64], ouf[64], ovf[64];
                    for (int i = 0; i < cnt; ++i) {
                        float r = vr[i], g = vg[i], b = vb[i];
                        float rr = r*r, rg_ = r*g, rb = r*b, gg = g*g, gb = g*b, bb = b*b;
                        float r3 = rr*r, r2g = rr*g, r2b = rr*b, rg2_ = rg_*g, rgb = rg_*b, rb2 = rb*b;
                        float g3_ = gg*g, g2b = gg*b, gb2 = gb*b, b3 = bb*b;

                        float p0 = wp[0] + wp[1]*r + wp[2]*g + wp[3]*b + wp[4]*rr + wp[5]*rg_ + wp[6]*rb + wp[7]*gg + wp[8]*gb + wp[9]*bb
                                 + wp[10]*r3 + wp[11]*r2g + wp[12]*r2b + wp[13]*rg2_ + wp[14]*rgb + wp[15]*rb2 + wp[16]*g3_ + wp[17]*g2b + wp[18]*gb2 + wp[19]*b3;
                        float p1 = wp[20] + wp[21]*r + wp[22]*g + wp[23]*b + wp[24]*rr + wp[25]*rg_ + wp[26]*rb + wp[27]*gg + wp[28]*gb + wp[29]*bb
                                 + wp[30]*r3 + wp[31]*r2g + wp[32]*r2b + wp[33]*rg2_ + wp[34]*rgb + wp[35]*rb2 + wp[36]*g3_ + wp[37]*g2b + wp[38]*gb2 + wp[39]*b3;
                        float p2 = wp[40] + wp[41]*r + wp[42]*g + wp[43]*b + wp[44]*rr + wp[45]*rg_ + wp[46]*rb + wp[47]*gg + wp[48]*gb + wp[49]*bb
                                 + wp[50]*r3 + wp[51]*r2g + wp[52]*r2b + wp[53]*rg2_ + wp[54]*rgb + wp[55]*rb2 + wp[56]*g3_ + wp[57]*g2b + wp[58]*gb2 + wp[59]*b3;

                        p0 += pm0[i]*r + pm3[i]*g + pm6[i]*b + pm9[i];
                        p1 += pm1[i]*r + pm4[i]*g + pm7[i]*b + pm10[i];
                        p2 += pm2[i]*r + pm5[i]*g + pm8[i]*b + pm11[i];

                        float d0 = ply[i] - pg0[i];
                        float d1 = pg0[i] - pg1[i];
                        float d2 = pg1[i] - pg2[i];
                        float d3 = pg2[i] - pg3[i];

                        p0 += d0*(ws[0]+r*ws[3]+g*ws[6]+b*ws[9])  + d1*(ws[12]+r*ws[15]+g*ws[18]+b*ws[21])
                            + d2*(ws[24]+r*ws[27]+g*ws[30]+b*ws[33]) + d3*(ws[36]+r*ws[39]+g*ws[42]+b*ws[45]);
                        p1 += d0*(ws[1]+r*ws[4]+g*ws[7]+b*ws[10]) + d1*(ws[13]+r*ws[16]+g*ws[19]+b*ws[22])
                            + d2*(ws[25]+r*ws[28]+g*ws[31]+b*ws[34]) + d3*(ws[37]+r*ws[40]+g*ws[43]+b*ws[46]);
                        p2 += d0*(ws[2]+r*ws[5]+g*ws[8]+b*ws[11]) + d1*(ws[14]+r*ws[17]+g*ws[20]+b*ws[23])
                            + d2*(ws[26]+r*ws[29]+g*ws[32]+b*ws[35]) + d3*(ws[38]+r*ws[41]+g*ws[44]+b*ws[47]);

                        p0 = clamp01(p0); p1 = clamp01(p1); p2 = clamp01(p2);
                        float q0 = p0*(1.0f-p0), q1 = p1*(1.0f-p1), q2 = p2*(1.0f-p2);

                        float y0 = p0 + 0.3f*(pc0[i]*p0 + pc1[i]*p1 + pc2[i]*p2 + pc9[i]*q0  + pc12[i]);
                        float y1 = p1 + 0.3f*(pc3[i]*p0 + pc4[i]*p1 + pc5[i]*p2 + pc10[i]*q1 + pc13[i]);
                        float y2 = p2 + 0.3f*(pc6[i]*p0 + pc7[i]*p1 + pc8[i]*p2 + pc11[i]*q2 + pc14[i]);

                        float ad0 = fabsf(d0), ad1 = fabsf(d1), ad2 = fabsf(d2), ad3 = fabsf(d3);
                        float sc0 = d0/(1.0f+al[0]*ad0), sc1 = d1/(1.0f+al[1]*ad1), sc2 = d2/(1.0f+al[2]*ad2), sc3 = d3/(1.0f+al[3]*ad3);
                        float ms0 = 0.3f*pc15[i], ms1 = 0.3f*pc16[i], ms2 = 0.3f*pc17[i], ms3 = 0.3f*pc18[i];

                        y0 += d0*dw[0]+sc0*(dw[1]+ms0)+d0*p0*dw[2]+ad0*dw[3]
                            + d1*dw[12]+sc1*(dw[13]+ms1)+d1*p0*dw[14]+ad1*dw[15]
                            + d2*dw[24]+sc2*(dw[25]+ms2)+d2*p0*dw[26]+ad2*dw[27]
                            + d3*dw[36]+sc3*(dw[37]+ms3)+d3*p0*dw[38]+ad3*dw[39];
                        y1 += d0*dw[4]+sc0*(dw[5]+ms0)+d0*p1*dw[6]+ad0*dw[7]
                            + d1*dw[16]+sc1*(dw[17]+ms1)+d1*p1*dw[18]+ad1*dw[19]
                            + d2*dw[28]+sc2*(dw[29]+ms2)+d2*p1*dw[30]+ad2*dw[31]
                            + d3*dw[40]+sc3*(dw[41]+ms3)+d3*p1*dw[42]+ad3*dw[43];
                        y2 += d0*dw[8]+sc0*(dw[9]+ms0)+d0*p2*dw[10]+ad0*dw[11]
                            + d1*dw[20]+sc1*(dw[21]+ms1)+d1*p2*dw[22]+ad1*dw[23]
                            + d2*dw[32]+sc2*(dw[33]+ms2)+d2*p2*dw[34]+ad2*dw[35]
                            + d3*dw[44]+sc3*(dw[45]+ms3)+d3*p2*dw[46]+ad3*dw[47];

                        y0 = clamp01(y0); y1 = clamp01(y1); y2 = clamp01(y2);
                        if (mix < 1.0f) {
                            y0 = r + (y0 - r) * mix; y1 = g + (y1 - g) * mix; y2 = b + (y2 - b) * mix;
                        }
                        oyf[i] = 16.5f + 65.481f * y0 + 128.553f * y1 + 24.966f * y2;
                        ouf[i] = -37.797f * y0 - 74.203f * y1 + 112.000f * y2;
                        ovf[i] =  112.000f * y0 - 93.786f * y1 - 18.214f * y2;
                    }
                    uint8_t* oyy = yrow + xb;
                    for (int i = 0; i < cnt; ++i) oyy[i] = (uint8_t)oyf[i];
                    int x2b = xb >> 1;
                    int cnt2 = cnt >> 1;
                    if (dy == 0) {
                        for (int i = 0; i < cnt2; ++i) {
                            ru0[x2b + i] = ouf[2*i] + ouf[2*i + 1];
                            rv0[x2b + i] = ovf[2*i] + ovf[2*i + 1];
                        }
                    } else {
                        for (int i = 0; i < cnt2; ++i) {
                            urow[x2b + i] = (uint8_t)(128.5f + 0.25f * (ru0[x2b + i] + ouf[2*i] + ouf[2*i + 1]));
                            vrow[x2b + i] = (uint8_t)(128.5f + 0.25f * (rv0[x2b + i] + ovf[2*i] + ovf[2*i + 1]));
                        }
                    }
                }
            }
        }
    });
}
