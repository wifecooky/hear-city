#include "../noise.h"
#include <vector>
using namespace std;

struct Forest {
    float n, sh;
    Forest(int seed) : n(seed * 3.37), sh(seed * 5.21) {}
    float height(float u, float v) const {
        float x = u + .25f * (noise(2.24f * u + n, 2.74f * v) - .5f);
        float y = v + .43f * sin(3.1f * x + n) + .19f * sin(6.7f * x + sh) +
                  .50f * (noise(2.4f * x, 2 * v + n) - .5f);
        float h = 1.06f - x * x - .77f * y * y;
        h += (noise(u * 2.6f + sh, v * 1.7f) - .5f) * .74f +
             (noise(u * 5.1f, v * 3.1f + n) - .5f) * .29f;
        h += (noise(u * 11.4f + n, v * 6.4f + sh) - .5f) * .14f +
             (noise(u * 21.5f + sh, v * 13 + n) - .5f) * .07f;
        return h;
    }
};
extern "C" void grove(unsigned char *pixels, int w, int h, int center, float rx, float ry,
                      float top, int seed, int light) {
    Forest f(seed);
    float dx = 1 / rx, dy = 1 / (ry + .92f * top + 1);
    vector<int> last(w, -1), shore(w, -1);
    for (float y = -1.92f; y < 1.92f; y += dy) {
        for (int i = 1; i < w - 1; i++) {
            float x = (i - w * .5f) * dx;
            float H = f.height(x, y);
            if (H < -.034f) {
                last[i] = -1;
                continue;
            }
            float s = 84 * x + seed * 3.11f, t = 48 * y + seed * 12.1f;
            float c = noise(s, t), b = noise(s * .5f, t * .64f), m = noise(s * .193f, t * .241f),
                  a = noise(s * 2.4f, t * 2.4f);
            float grain = c * .42f + b * .26f + a * .32f;
            float land = sm(H * 20);
            float k = H > 0 ? sqrtf(H) *
                                  (.66f + .54f * noise(x * 1.84f + seed * 9, y * .87f + seed * .4f))
                            : 0;
            float thick = min(9.3f, rx * .048f + 1.15f);
            float crowns = (grain + .36f * m - .34f) * thick * 1.77f;
            float z = land * (k * top + crowns) + min(6.7f, top * .10f) * sm((H + .016f) * 36);
            int yy = center + ry * y - z;
            int base = center + ry * y;
            float lightSide = light * x;
            float slope = (f.height(x + .012f * light, y - .019f) - H) * 10;
            float cap = noise(s + .51f * light, t - .63f);
            float high = (c - cap) * .65f + (a - .5f) * .37f;
            float sun = clamp(.28f + .18f * lightSide - .18f * y - slope + .18f * H +
                                  .38f * (m - .45f) + high,
                              .0f, 1.f);
            float vivid = sat(.5f + (b - .5f) * .64f + (noise(s * .057f, t * .064f) - .5f) * .8f);
            int dst = max(yy, min(yy + int(2 * thick) + 16, last[i] + 1));
            if (last[i] < 0)
                dst = base;
            if (last[i] >= 0 && last[i] + 1 < yy) {
                int beg = last[i];
                for (int v = beg + 1; v < min(h, yy); v++) {
                    unsigned char *prev = pixels + (beg * w + i) * 4,
                                  *out = pixels + (v * w + i) * 4;
                    float n = .97f + .32f * (rnd(i, v) - .5f);
                    for (int k = 0; k < 3; k++)
                        out[k] = min(255.f, prev[k] * n);
                    out[3] = 255;
                }
            }
            last[i] = yy;
            if (yy < 0 || yy >= h)
                continue;
            if (H < .08f)
                shore[i] = base;
            for (int j = yy; j <= min(h - 1, dst); j++) {
                unsigned char *out = pixels + (j * w + i) * 4;
                float A = rnd(i, j) - .5f;
                float L = sat(sun + A * .27f - .065f * (j - yy));
                float R = 13 + L * L * (84 + 64 * vivid) + 10 * A;
                float G = 54 + 103 * L + 30 * vivid * L + 16 * A;
                float B = 49 + 28 * L + 26 * (1 - vivid) + 15 * A;
                float shoreweight = sm((H + .006f) * 29);
                float chalk = (grain - .5f) * 96 + 31 * A;
                R = ler(185 + chalk, R, shoreweight);
                G = ler(174 + chalk, G, shoreweight);
                B = ler(118 + chalk, B, shoreweight);
                out[0] = sat(R / 255) * 255;
                out[1] = sat(G / 255) * 255;
                out[2] = sat(B / 255) * 255;
                out[3] = 255;
            }
        }
    }
    for (int i = 1; i < w - 1; i++) {
        int j = shore[i];
        if (j < 0)
            continue;
        const int length = min(int(ry + top * .49f), h - j - 2);
        for (int k = 1; k <= length; k++) {
            float v = float(k) / length;
            int l =
                clamp(i + int((noise(i * .085f, (j + k) * .56f) - .5f) * (v * 35 + 3)), 0, w - 1);
            int iy = max(0, j - 1 - k);
            unsigned char *in = pixels + (iy * w + l) * 4, *out = pixels + ((j + k) * w + i) * 4;
            if (!out[3] && in[3]) {
                float wgt = sm(1 - v) * (.82f - .11f * rnd(i, k));
                out[0] = 7 + .21 * in[0];
                out[1] = 49 + .34 * in[1];
                out[2] = 49 + .56 * in[2];
                out[3] = 255 * wgt;
            }
        }
    }
}
