// Camera-space projection of the opposite bank. The light field is sampled
// from this frame, including gradual window illumination and passing traffic.
#include "noise.h"
using namespace std;
using Byte = unsigned char;
extern "C" void reflect(Byte *p, int w, int h, int y0, float t, float d,
                        float sun) {
  const float r = float(w) / 1600.f;
  for (int y = y0; y < h; y++) {
    float vy = (y - y0) / r;
    const float v = 215.f * log1pf(.00465f * vy);
    const float near = sm(vy / 680.f), tilt = sat(vy / 1090.f),
                z = sm(vy / 47.f);
    const float proj = 1 / (1.f + vy * .00082f);
    const float depth = vy * (1.05f / (1.f + vy * .00193f));
    for (int x = 0; x < w; x++) {
      float xx = x / r, u = xx * proj;
      float a = noise(u * .012f + 1.7f - t * .42f, v * .207f + t * .79f) - .5f;
      float b =
          noise(u * .029f + t * .41f, v * .484f - t * .79f + a * .71f) - .5f;
      float c =
          noise(u * .067f - t * .7f, v * 1.05f + t * 1.07f + b * .63f) - .5f;
      float l = noise(u * .0062f - t * .19f, v * .041f - t * .28f) - .5f;
      float q = .88f * a + .68f * b + .32f * c;
      float sy =
          y0 - 2 + r * (-depth + (78 + 178 * near) * z * q + 53.f * l * z);
      float sx = x + r * z * (a * (24 + 42 * tilt) + 32 * b + 12 * c);
      sy = clamp(sy, 0.f, y0 - 1.001f);
      sx = clamp(sx, .0f, w - 1.001f);
      int j = (int)sy, i = (int)sx;
      const Byte *up = p + 4 * (w * j + i), *down = up + 4 * w;
      float src[3];
      float tx = sx - i, ty = sy - j;
      for (int k = 0; k < 3; k++)
        src[k] =
            ler(ler(up[k], up[k + 4], tx), ler(down[k], down[k + 4], tx), ty);
      float warm = sm((.81f * src[0] + .19f * src[1] - 102.f) / 112.f);
      float lit = sm((.48f * src[0] + .52f * src[1] - 103.f) / 130.f);
      float beam = (xx - sun + 48 * l) / (57.f + vy * .33f);
      float g = 1.f / (1.f + beam * beam) * (1 - d);
      float crest = sm((q + .28f * g + .083f * l - .296f) * 7.f);
      float intensity = (.43f + .45f * lit) * (1.f - .39f * near);
      float scint = sm((c + q * .34f - .19f) * 5.f) * crest;
      float spec = crest * (g * 186.f + 11.f + warm * 73.f) +
                   scint * (19.f + g * 140.f + warm * 116.f);
      float path = g * (71.f + 22.f * l) + 17.f * q + 9.f * l;
      Byte *dst = p + 4 * (y * w + x);
      for (int k = 0; k < 3; k++) {
        float tint = k == 0 ? 1.f : k == 1 ? .79f : .49f;
        float val = ler(dst[k], src[k], intensity);
        val += spec * (tint + (1 - tint) * g * .53f) + path * tint;
        dst[k] = (Byte)clamp(val, 0.f, 255.f);
      }
    }
  }
}
