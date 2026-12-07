#include <stdint.h>
#include <math.h>
#include <omp.h>
#include <vector>
#include <algorithm>

static inline float clamp01(float v) { return v < 0.0f ? 0.0f : (v > 1.0f ? 1.0f : v); }

// Fused Pass 1: compute full-res Ly = (r+g+b)/(3*255), horizontal 5-tap (sigma=0.7) -> tmp0,
// horizontal 9-tap (sigma=1.5) -> tmp1, and vertical passes -> g0, g1, plus 2x2 box downsample ly -> ly2.
// Exact BORDER_REPLICATE matching cv2.sepFilter2D(..., borderType=cv2.BORDER_REPLICATE).
extern "C" void clear_ly_and_blurs(
    const uint8_t* __restrict__ src,   // H*W*3 u8
    float* __restrict__ ly,            // H*W f32
    float* __restrict__ g0,            // H*W f32 (sigma=0.7, 5-tap)
    float* __restrict__ g1,            // H*W f32 (sigma=1.5, 9-tap)
    float* __restrict__ tmp0,          // H*W f32
    float* __restrict__ tmp1,          // H*W f32
    float* __restrict__ ly2,           // h2*w2 f32 (2x2 area downsample of ly)
    int H, int W, int h2, int w2, int nthreads
) {
    const float k = 1.0f / (3.0f * 255.0f);
    const float w0_0 = 0.56422f, w0_1 = 0.20756f, w0_2 = 0.01033f;
    const float w1_0 = 0.26656f, w1_1 = 0.21346f, w1_2 = 0.10963f, w1_3 = 0.03609f, w1_4 = 0.00754f;

    // 1. Single pass per row: extract Ly AND compute both horizontal blurs while row stays in L1 cache!
    #pragma omp parallel for schedule(static) num_threads(nthreads)
    for (int y = 0; y < H; ++y) {
        const uint8_t* s = src + (size_t)y * W * 3;
        float* r = ly + (size_t)y * W;
        for (int x = 0; x < W; ++x) r[x] = (s[3*x] + s[3*x+1] + s[3*x+2]) * k;

        float* t0 = tmp0 + (size_t)y * W;
        float* t1 = tmp1 + (size_t)y * W;

        auto clx = [W](int x) { return x < 0 ? 0 : (x >= W ? W - 1 : x); };
        for (int x = 0; x < 4 && x < W; ++x) {
            t0[x] = w0_0*r[x] + w0_1*(r[clx(x-1)] + r[clx(x+1)]) + w0_2*(r[clx(x-2)] + r[clx(x+2)]);
            t1[x] = w1_0*r[x] + w1_1*(r[clx(x-1)] + r[clx(x+1)]) + w1_2*(r[clx(x-2)] + r[clx(x+2)])
                  + w1_3*(r[clx(x-3)] + r[clx(x+3)]) + w1_4*(r[clx(x-4)] + r[clx(x+4)]);
        }
        #pragma omp simd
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
    }

    // 2. Vertical passes for g0, g1 AND 2x2 downsample ly -> ly2 in a single parallel region!
    #pragma omp parallel for schedule(static) num_threads(nthreads)
    for (int y = 0; y < H; ++y) {
        auto cly = [H](int v) { return v < 0 ? 0 : (v >= H ? H - 1 : v); };
        const float *a0 = tmp0 + (size_t)y * W;
        const float *am1 = tmp0 + (size_t)cly(y-1) * W, *ap1 = tmp0 + (size_t)cly(y+1) * W;
        const float *am2 = tmp0 + (size_t)cly(y-2) * W, *ap2 = tmp0 + (size_t)cly(y+2) * W;
        float* d0 = g0 + (size_t)y * W;
        #pragma omp simd
        for (int x = 0; x < W; ++x)
            d0[x] = w0_0*a0[x] + w0_1*(am1[x] + ap1[x]) + w0_2*(am2[x] + ap2[x]);

        const float *b0 = tmp1 + (size_t)y * W;
        const float *bm1 = tmp1 + (size_t)cly(y-1) * W, *bp1 = tmp1 + (size_t)cly(y+1) * W;
        const float *bm2 = tmp1 + (size_t)cly(y-2) * W, *bp2 = tmp1 + (size_t)cly(y+2) * W;
        const float *bm3 = tmp1 + (size_t)cly(y-3) * W, *bp3 = tmp1 + (size_t)cly(y+3) * W;
        const float *bm4 = tmp1 + (size_t)cly(y-4) * W, *bp4 = tmp1 + (size_t)cly(y+4) * W;
        float* d1 = g1 + (size_t)y * W;
        #pragma omp simd
        for (int x = 0; x < W; ++x)
            d1[x] = w1_0*b0[x] + w1_1*(bm1[x] + bp1[x]) + w1_2*(bm2[x] + bp2[x])
                  + w1_3*(bm3[x] + bp3[x]) + w1_4*(bm4[x] + bp4[x]);

        // Exact 2x2 area downsample when H==2*h2 and W==2*w2
        if ((y & 1) == 0 && (y >> 1) < h2 && H == 2 * h2 && W == 2 * w2) {
            const float* r0 = ly + (size_t)y * W;
            const float* r1 = ly + (size_t)(y + 1) * W;
            float* out2 = ly2 + (size_t)(y >> 1) * w2;
            for (int x2 = 0; x2 < w2; ++x2) {
                int x = x2 << 1;
                out2[x2] = 0.25f * (r0[x] + r0[x+1] + r1[x] + r1[x+1]);
            }
        }
    }
}

// Fused Pass 2: 16-wide AVX-512 SoA exact W4 + ClearResNetV8 apply (u8 -> u8)!
// Supports any (H, W) with h2, w2 (1/2 res) and h4, w4 (1/4 res).
extern "C" void clear_fused_apply(
    const uint8_t* __restrict__ src,    // H*W*3 u8
    const float* __restrict__ ly,       // H*W f32
    const float* __restrict__ g0,       // H*W f32
    const float* __restrict__ g1,       // H*W f32
    const float* __restrict__ g2_h2,    // h2*w2 f32
    const float* __restrict__ g3_h2,    // h2*w2 f32
    const float* __restrict__ mb2,      // h2*w2*12 f32 [M(9), B(3)]
    const float* __restrict__ grid23,   // h4*w4*23 f32 [A(9), Q(3), b(3), m_lin(4), m_sc(4)]
    const float* __restrict__ W_poly,   // 3*20 f32
    const float* __restrict__ W_sig,    // 4*12 f32
    const float* __restrict__ detW,     // 4*12 f32
    const float* __restrict__ alphas,   // 4 f32
    uint8_t* __restrict__ dst,          // H*W*3 u8
    int H, int W, int h2, int w2, int h4, int w4, float mix, int nthreads
) {
    const float inv255 = 1.0f / 255.0f;
    const float sy2 = (float)h2 / H, sx2 = (float)w2 / W;
    const float sy4 = (float)h4 / H, sx4 = (float)w4 / W;

    float wp[60], ws[48], dw[48], al[4];
    for (int i = 0; i < 60; ++i) wp[i] = W_poly[i];
    for (int i = 0; i < 48; ++i) { ws[i] = W_sig[i]; dw[i] = detW[i]; }
    for (int i = 0; i < 4; ++i)  al[i] = alphas[i];

    std::vector<int> x2_i(W), x4_i(W);
    std::vector<float> x2_w(W), x4_w(W);
    for (int x = 0; x < W; ++x) {
        float fx2 = (x + 0.5f) * sx2 - 0.5f;
        if (fx2 < 0.0f) fx2 = 0.0f;
        if (fx2 > w2 - 1.0001f) fx2 = w2 - 1.0001f;
        x2_i[x] = (int)fx2; x2_w[x] = fx2 - x2_i[x];

        float fx4 = (x + 0.5f) * sx4 - 0.5f;
        if (fx4 < 0.0f) fx4 = 0.0f;
        if (fx4 > w4 - 1.0001f) fx4 = w4 - 1.0001f;
        x4_i[x] = (int)fx4; x4_w[x] = fx4 - x4_i[x];
    }

    const int* x2_ip = x2_i.data();
    const float* x2_wp = x2_w.data();
    const int* x4_ip = x4_i.data();
    const float* x4_wp = x4_w.data();

    #pragma omp parallel num_threads(nthreads)
    {
        std::vector<float> row_mb(w2 * 12), row_g2(w2), row_g3(w2), row_g(w4 * 23);
        float* rmb = row_mb.data();
        float* rg2 = row_g2.data();
        float* rg3 = row_g3.data();
        float* rg  = row_g.data();
        const int nmb = w2 * 12;
        const int ng  = w4 * 23;

        #pragma omp for schedule(static)
        for (int y = 0; y < H; ++y) {
            float fy2 = (y + 0.5f) * sy2 - 0.5f;
            if (fy2 < 0.0f) fy2 = 0.0f;
            if (fy2 > h2 - 1.0001f) fy2 = h2 - 1.0001f;
            int y20 = (int)fy2; float wy21 = fy2 - y20, wy20 = 1.0f - wy21;
            const float* m_r0 = mb2 + (size_t)y20 * nmb;
            const float* m_r1 = m_r0 + nmb;
            const float* g2_r0 = g2_h2 + (size_t)y20 * w2;
            const float* g2_r1 = g2_r0 + w2;
            const float* g3_r0 = g3_h2 + (size_t)y20 * w2;
            const float* g3_r1 = g3_r0 + w2;

            #pragma omp simd
            for (int k = 0; k < nmb; ++k) rmb[k] = wy20 * m_r0[k] + wy21 * m_r1[k];
            #pragma omp simd
            for (int k = 0; k < w2; ++k) {
                rg2[k] = wy20 * g2_r0[k] + wy21 * g2_r1[k];
                rg3[k] = wy20 * g3_r0[k] + wy21 * g3_r1[k];
            }

            float fy4 = (y + 0.5f) * sy4 - 0.5f;
            if (fy4 < 0.0f) fy4 = 0.0f;
            if (fy4 > h4 - 1.0001f) fy4 = h4 - 1.0001f;
            int y40 = (int)fy4; float wy41 = fy4 - y40, wy40 = 1.0f - wy41;
            const float* g_r0 = grid23 + (size_t)y40 * ng;
            const float* g_r1 = g_r0 + ng;
            #pragma omp simd
            for (int k = 0; k < ng; ++k) rg[k] = wy40 * g_r0[k] + wy41 * g_r1[k];

            const uint8_t* srow = src + (size_t)y * W * 3;
            uint8_t* drow = dst + (size_t)y * W * 3;
            const size_t ro = (size_t)y * W;
            const float* rly = ly + ro;
            const float* rg0 = g0 + ro;
            const float* rg1 = g1 + ro;

            for (int xb = 0; xb < W; xb += 16) {
                int cnt = (xb + 16 <= W) ? 16 : (W - xb);
                alignas(64) float vr[16], vg[16], vb[16];
                alignas(64) float vd0[16], vd1[16], vd2[16], vd3[16];
                alignas(64) float vm[12][16];
                alignas(64) float vc[23][16];

                for (int i = 0; i < cnt; ++i) {
                    int x = xb + i;
                    vr[i] = srow[3*x] * inv255;
                    vg[i] = srow[3*x+1] * inv255;
                    vb[i] = srow[3*x+2] * inv255;
                    int i2 = x2_ip[x]; float w21 = x2_wp[x], w20 = 1.0f - w21;
                    float g2v = w20 * rg2[i2] + w21 * rg2[i2 + 1];
                    float g3v = w20 * rg3[i2] + w21 * rg3[i2 + 1];
                    vd0[i] = rly[x] - rg0[x];
                    vd1[i] = rg0[x] - rg1[x];
                    vd2[i] = rg1[x] - g2v;
                    vd3[i] = g2v - g3v;
                    const float* m0 = rmb + i2 * 12;
                    for (int k = 0; k < 12; ++k) vm[k][i] = w20 * m0[k] + w21 * m0[k + 12];
                    int i4 = x4_ip[x]; float w41 = x4_wp[x], w40 = 1.0f - w41;
                    const float* c0 = rg + i4 * 23;
                    for (int k = 0; k < 23; ++k) vc[k][i] = w40 * c0[k] + w41 * c0[k + 23];
                }

                alignas(64) float oy0[16], oy1[16], oy2[16];
                #pragma omp simd aligned(vr,vg,vb,vd0,vd1,vd2,vd3,oy0,oy1,oy2:64)
                for (int i = 0; i < 16; ++i) {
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

                    p0 += vm[0][i]*r + vm[3][i]*g + vm[6][i]*b + vm[9][i];
                    p1 += vm[1][i]*r + vm[4][i]*g + vm[7][i]*b + vm[10][i];
                    p2 += vm[2][i]*r + vm[5][i]*g + vm[8][i]*b + vm[11][i];

                    float d0 = vd0[i], d1 = vd1[i], d2 = vd2[i], d3 = vd3[i];
                    p0 += d0*(ws[0]+r*ws[3]+g*ws[6]+b*ws[9])  + d1*(ws[12]+r*ws[15]+g*ws[18]+b*ws[21])
                        + d2*(ws[24]+r*ws[27]+g*ws[30]+b*ws[33]) + d3*(ws[36]+r*ws[39]+g*ws[42]+b*ws[45]);
                    p1 += d0*(ws[1]+r*ws[4]+g*ws[7]+b*ws[10]) + d1*(ws[13]+r*ws[16]+g*ws[19]+b*ws[22])
                        + d2*(ws[25]+r*ws[28]+g*ws[31]+b*ws[34]) + d3*(ws[37]+r*ws[40]+g*ws[43]+b*ws[46]);
                    p2 += d0*(ws[2]+r*ws[5]+g*ws[8]+b*ws[11]) + d1*(ws[14]+r*ws[17]+g*ws[20]+b*ws[23])
                        + d2*(ws[26]+r*ws[29]+g*ws[32]+b*ws[35]) + d3*(ws[38]+r*ws[41]+g*ws[44]+b*ws[47]);

                    p0 = clamp01(p0); p1 = clamp01(p1); p2 = clamp01(p2);
                    float q0 = p0*(1.0f-p0), q1 = p1*(1.0f-p1), q2 = p2*(1.0f-p2);

                    float y0 = p0 + 0.3f*(vc[0][i]*p0 + vc[1][i]*p1 + vc[2][i]*p2 + vc[9][i]*q0 + vc[12][i]);
                    float y1 = p1 + 0.3f*(vc[3][i]*p0 + vc[4][i]*p1 + vc[5][i]*p2 + vc[10][i]*q1 + vc[13][i]);
                    float y2 = p2 + 0.3f*(vc[6][i]*p0 + vc[7][i]*p1 + vc[8][i]*p2 + vc[11][i]*q2 + vc[14][i]);

                    float ds[4] = {d0, d1, d2, d3};
                    for (int k = 0; k < 4; ++k) {
                        float dk = ds[k];
                        float ad = fabsf(dk);
                        float sc = dk / (1.0f + al[k] * ad);
                        float ml = 0.3f * vc[15+k][i];
                        float ms = 0.3f * vc[19+k][i];
                        const float* wdk = dw + k * 12;
                        y0 += dk*(wdk[0]+ml) + sc*(wdk[1]+ms) + dk*p0*wdk[2] + ad*wdk[3];
                        y1 += dk*(wdk[4]+ml) + sc*(wdk[5]+ms) + dk*p1*wdk[6] + ad*wdk[7];
                        y2 += dk*(wdk[8]+ml) + sc*(wdk[9]+ms) + dk*p2*wdk[10] + ad*wdk[11];
                    }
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
    }
}
