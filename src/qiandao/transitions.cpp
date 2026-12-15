#include <algorithm>
#include <cmath>
using namespace std;
static inline float cl(float q) { return min(1.f, max(0.f, q)); }
static inline float sm(float q) {
    q = cl(q);
    return q * q * (3.f - 2.f * q);
}
static inline float sq(float q) { return q * q; }
extern "C" void change(unsigned char *d, const unsigned char *src, int w, int h, float u,
                       int scene) {
    const float rise = .3f * sm(u) + .7f * u;
    float env = sq(sinf(u * 3.14159265f));
    // Project one moving waterline across both shots. Result on a separate scan column.
    for (int i = 0; i < w; i++) {
        float x = (i + .5f) / w;
        float waterline = 1.24f - 1.53f * rise + .054f * sinf(x * 7.f - 4.2f * u) +
                          .021f * sinf(29.f * x + 4.5f * u) + .009f * sinf(64 * x + 8 * u);
        float strip = sin(9 * x + 6 * u) * .025 + sin(32 * x - 7 * u) * .006;
        for (int j = 0; j < h; j++) {
            float y = (j + .5f) / h;
            float m, flash = 0, cyan = 0;
            int id = 4 * (j * w + i);
            if (scene == 1) {
                float dist = sqrtf(sq((x - .306f) * .95f) + sq((y - .733f) * 1.12f));
                float q = rise * 1.44f - dist;
                m = sm(.5f + (q - .17f) * 2.64f);
                flash = env * sq(cl(1 - fabsf(q - .165f) / .175f)) * .171f;
                cyan = env * sq(cl(1 - fabsf(q - .156f) / .027f)) * .381f;
            } else if (scene == 3 || scene == 5) {
                float q = (scene == 5 ? 1.f - y : y) - waterline;
                m = sm(.5f + q * (scene == 3 ? 5.4f : 3.22f));
                float glow = sq(cl(1 - fabsf(q) / .113f));
                cyan = env * (.174f * glow + .46f * sq(cl(1 - fabsf(q) / .009f)));
                if (scene == 5)
                    flash = env * (.14f + .28f * glow);
            } else if (scene == 2 || scene == 6 || scene == 7) {
                float v = (scene == 2   ? .67f * x + .33f * y
                           : scene == 7 ? .49f * y + .51f * (1 - x)
                                        : 1 - y);
                m = sm((rise * 1.55f - v * .86f + .5f * strip) / .69f);
                flash = env * (scene == 6 ? .105f : .061f);
            } else if (scene == 8) {
                float q = x + 1.78f * rise - 1.324f - .048f * y;
                m = sm(.5f + q * 10.f);
                flash = env * .074f;
            } else if (scene == 10) {
                m = sm((rise * 1.61f - .54f * y - .07f * x) / 1.f);
            } else if (scene == 9) {
                m = sm((rise * 1.29f - .29f * (1 - x)));
                flash = env * .147f * sq(cl(1.12f - fabsf(x - .68f)));
            } else {
                m = sm((rise * 1.33f - .33f * (1 - y) + strip * .32f));
            }
            if (m == 0 && flash + cyan < .00001f)
                continue;
            for (int c = 0; c < 3; c++) {
                float a = d[id + c], b = src[id + c];
                float val = a + (b - a) * m;
                val += m * (1 - m) * sq((b - a) / 255.f) * 41.f;
                float glint = cyan * (c == 0   ? .58f
                                      : c == 1 ? .998f
                                               : 1.f) +
                              flash * (c == 0   ? 1.f
                                       : c == 1 ? .89f
                                                : .64f);
                d[id + c] = min(255.f, val + (255.f - val) * glint + .5f);
            }
        }
    }
}
