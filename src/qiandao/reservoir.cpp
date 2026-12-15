#include "../noise.h"
#include <vector>
using namespace std;

struct Point {
    float z, depth, scale;
    unsigned char r, g, b;
};
float height(float x, float v) {
    const float p = .43f + v;
    float a = x * 4.48f / p + .11f * sin(22 * v + x * 2.31f);
    float b = 4.08f * log(p) + 26.f + .11f * sin(a * 3.52f);
    float n1 = noise(a - .72f, b + 5.87f);
    float n2 = noise(a * 2.1f + .12f, b * 1.89f + 2.17f);
    float n3 = noise(a * 4.31f, b * 3.97f);
    float n4 = noise(a * 9.f, b * 9.31f);
    float m = (n1 * .63f + n2 * .24f + n3 * .105f + n4 * .055f);
    float stream = fabs(x + .192f * sin(11.7f * v + 1) + .061f * cos(v * 17));
    float ravine = exp(-stream * stream / ((.047f + .036f * v) * (.047f + .036f * v)));
    return (m - .17f) * 1.65f - .36f * ravine + .036f * noise(a * 18, b * 19) +
           .018f * noise(a * 37, b * 33);
}
static vector<Point> mountain;
extern "C" void valley(unsigned char *pixels, int w, int h, float waterlevel, float t) {
    const int D = 1550;
    if (mountain.size() != static_cast<size_t>(w) * D) {
        mountain.resize(w * D);
        for (int i = 0; i < w; i++)
            for (int j = 0; j < D; j++) {
                float v = j * .00106f;
                float x = (float(i) / w - .5f) * 2;
                Point &p = mountain[i * D + j];
                float f = height(x, v);
                float rough = noise(x * 217, v * 307), fine = noise(x * 379.f, v * 361.f),
                      clump = noise(x * 83.7f, v * 73.3f);
                float woods = .52f * rough + .25f * fine + .23f * clump;
                p.z = f + (woods - .5f) * .056f;
                p.scale = (.298f + v * .946f) * 200 * h / 900;
                p.depth = (241 + v * 754) * h / 900;
                float slope = (height(x + .0037f, v - .0048f) - f) * 9.8f;
                float light = sat(.35f + .35f * f - slope + .57f * (woods - .5f) +
                                  (rough - noise(x * 217 + .66f, v * 307 - .4f)) * .53f);
                float haze = exp(-v * 4.62f) * .83f;
                float leaf = clump * 24;
                p.r = ler(12 + 121 * light * light + leaf * .51f, 152, haze);
                p.g = ler(53 + 123 * light + leaf, 199, haze);
                p.b = ler(54 + 18 * light + 31 * (1 - rough), 175, haze);
            }
    }
    for (int i = 0; i < w; i++) {
        int last = h;
        for (int j = D - 1; j >= 0; j--) {
            const Point &p = mountain[i * D + j];
            bool water = p.z < waterlevel;
            float level = max(waterlevel, p.z);
            int y = max(0, min(h, int(p.depth - p.scale * (level - waterlevel * .347f))));
            if (y >= last)
                continue;
            float shore = sm((p.z - waterlevel) * 28.f);
            for (int k = y; k < last; k++) {
                unsigned char *out = pixels + (k * w + i) * 4;
                if (water) {
                    if (waterlevel - p.z < .134f) {
                        float a = sat((waterlevel - p.z) / .134f);
                        out[0] = ler(114, out[0], sm(a));
                        out[1] = ler(205, out[1], sm(a));
                        out[2] = ler(163, out[2], sm(a));
                    }
                    continue;
                }
                float c = (rnd(i, k) - .5f) * 22 + 14 * (y - k);
                out[0] = clamp(ler(204.f, p.r, shore) + c, .0f, 255.f);
                out[1] = clamp(ler(195.f, p.g, shore) + c, .0f, 255.f);
                out[2] = clamp(ler(132.f, p.b, shore) + c, .0f, 255.f);
            }
            last = y;
        }
    }
}
