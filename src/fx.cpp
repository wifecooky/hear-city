#include <cmath>
#include <vector>
#include <algorithm>
#include <stdint.h>
using namespace std;
inline float sat(float x) { return max(0.f, min(1.f, x)); }
inline float sm(float x) {
    x = sat(x);
    return x * x * (3 - 2 * x);
}
inline float ler(float a, float b, float s) { return a + (b - a) * s; }
inline unsigned int hash2(unsigned int x) {
    x ^= x >> 16;
    x *= 0x7feb352d;
    x ^= x >> 15;
    x *= 0x846ca68b;
    x ^= x >> 16;
    return x;
}
inline float rnd(int x, int y) { return (hash2(12347u * x + 549083u * y) & 65535) * (1.f / 65535); }
inline float noise(float x, float y) {
    int u = floorf(x), v = floorf(y);
    x = sm(x - u);
    y = sm(y - v);
    return ler(ler(rnd(u, v), rnd(u + 1, v), x), ler(rnd(u, v + 1), rnd(u + 1, v + 1), x), y);
}
extern "C" void liquid(unsigned char *im, int w, int h, int line, float t, float lightx, float beam,
                       float intensity, int darkness, float scale) {
    float factor = 1600.f / w;
    for (int j = line; j < h; j++) {
        float v = float(j - line) / (h - line), y = (j - line) * factor, k = .13f + v * .87f;
        float z = 110 * log(1 + y / 100), q = 1 / (k * .8f + .38f),
              lx = lightx + 5 * sin(t * 1.5 + z * .34);
        float sh = sin(t * .83 + y * .18f - 2 * v), st = z * .4f;
        for (int i = 0; i < w; i++) {
            float x = i * factor;
            float a = noise(x * .021f * q - t * .29f, z * .245f + t * .64f),
                  b = noise(x * .048f * q + t * .41f, z * .65f - t),
                  c = noise(x * .009f * q - t * .26f, z * .11f - t * .49f);
            float wave = a * .51 + b * .31f + c * .18f - .5f;
            float dy = (j - line) * scale +
                       (wave * 57 + (c - .5f) * 23 + sh * 2) * (.18 + v * 1.52f) / factor;
            float dx = k * wave * 46 / factor;
            int xx = max(0, min(w - 1, int(i + dx)));
            float yy = max(0.f, min(line - 1.01f, line - 1 - abs(dy)));
            int iy = int(yy);
            float l = yy - iy;
            unsigned char *r = im + (xx + iy * w) * 4, *p = im + (i + j * w) * 4;
            float ds = (x - lx) / (100 + v * 230), str = 1 / (1 + ds * ds * 6),
                  gl = str * (.28 + sm((wave + .1f) * 3)) * beam;
            float sparkle = (sm((a * .55 + b * .45 - .78f) * 16) * sm((c - .31f) * 4) +
                             sm((b * .7 + c * .3 - .9f) * 16)) *
                            (.36 + str * 2.4) * k;
            float mix = intensity * (.99f - .63f * v) * (1 + wave * .29f);
            float lite = (wave * 21 + (a > .67 ? 6 : 0)) * k + sparkle * 134;
            float H =
                (12 + 100 * sm((a * .65 + b * .35 - .54f) * 5) + 84 * sm((b - .67f) * 8)) * gl;
            if (darkness) {
                lite *= .58f;
                H *= .92f;
            }
            for (int ch = 0; ch < 3; ch++) {
                float val = ler(p[ch], ler(r[ch], r[ch + w * 4], l), mix) + lite +
                            H * (ch == 0   ? 1.f
                                 : ch == 1 ? .85f
                                           : .55f);
                p[ch] = max(0.f, min(255.f, val + .5f));
            }
        }
    }
}
extern "C" void printgrain(unsigned char *im, int w, int h, int f) {
    float s = 1600.f / w;
    static vector<float> tex, vig;
    static int last_w = 0, last_h = 0;
    if (w != last_w || h != last_h) {
        tex.resize(w * h);
        vig.resize(w * h);
        for (int j = 0; j < h; j++) {
            float v = j * 2.f / h - 1;
            int J = j * w;
            for (int i = 0; i < w; i++) {
                float u = i * 2.f / w - 1;
                float x = i * s, y = j * s;
                tex[J + i] = (noise(x * .024f, y * .023f) - .5f) * 10 +
                             (noise(x * .21f, y * .18f) - .5f) * 12 + (rnd(i, j) - .5f) * 15;
                float k = (u * u + v * v);
                vig[J + i] = 1 - .038f * k * k;
            }
        }
        last_w = w;
        last_h = h;
    }
    for (int j = 0; j < h; j++)
        for (int i = 0; i < w; i++) {
            int k = j * w + i;
            float cur = tex[k] + (rnd(i + f * 37, j + f * 17) - .5f) * 6;
            unsigned char *p = im + k * 4;
            for (int ch = 0; ch < 3; ch++)
                p[ch] = min(255.f, max(.0f, p[ch] * vig[k] + cur + .5f));
        }
}
extern "C" void join(unsigned char *dst, unsigned char *next, int w, int h, float t, int mode) {
    for (int j = 0; j < h; j++)
        for (int i = 0; i < w; i++) {
            float x = i * 1600.f / w, y = j * 900.f / h;
            float u = x - 800, v = y - (mode == 1 ? 676 : 450);
            float edge = .0f;
            float n = noise(x * .011f, y * .018f) + .38f * noise(x * .033f, y * .04f);
            if (mode == 1 || mode == 2)
                edge = sqrt(u * u + v * v * (mode == 1 ? 5.5f : 1.f)) / (mode == 1 ? 1820 : 960) +
                       .055 * (n - .7f);
            if (mode == 3)
                edge = (x + y * .25f) / 1825 + .24 * (n - .7f);
            if (mode == 4)
                edge = 1 - (y + x * .3f) / 1380 + .24 * (n - .7f);
            float k = mode == 0 ? sm(t) : sm((t * 1.48f - edge - .14f) * 5.5f);
            int id = (j * w + i) * 4;
            for (int c = 0; c < 3; c++)
                dst[id + c] = min(255.f, ler(dst[id + c], next[id + c], k) +
                                             (mode ? 4.f : 1.f) * k * (1 - k) * 12);
        }
}
