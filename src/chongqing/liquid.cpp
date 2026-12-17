#include "noise.h"
#include <algorithm>
using namespace std;
using byte_t = unsigned char;
static inline int value(float x) { return int(clamp(x, .0f, 255.f)); }
extern "C" void soup(byte_t *p, int w, float t) {
  const float factor = 740.f / w;
  for (int j = 0; j < w; j++) {
    float y = (j + .5f) * factor - 370.f;
    for (int i = 0; i < w; i++) {
      float x = (i + .5f) * factor - 370.f, l = x * x + y * y;
      auto a = p + 4 * (j * w + i);
      a[3] = 255;
      if (l > 370 * 370) {
        a[0] = a[1] = a[2] = 0;
        continue;
      }
      int cols = round(x / 252.f), rows = round(y / 252.f);
      float u = x - 252 * cols, v = y - 252 * rows;
      float phase = 1.26f * t + 2.3f * cols - 1.7f * rows;
      float f = sm((126.f - max(abs(u), abs(v))) / 68.f);
      float vx =
          x + .34f * f * v * sinf(phase) + 7.f * sinf(.6f * t + u * .031f);
      float vy =
          y - .27f * f * u * sinf(phase) + 7.f * cosf(.65f * t + v * .04f);
      float b = noise(vx * .019f + .19f * t, vy * .021f - .134f * t);
      float c = noise(vx * .032f + b * 2.6f, vy * .044f - b * 2 + t * .38f);
      float oil =
          noise(vx * .02f + .87f * c, vy * .022f - c * .46f + t * .225f);
      float small = noise(vx * .11f - .5f * t, vy * .11f + c + t * .84f);
      float cell = sm((oil - .38f) * 3.6f);
      float lip = sm((.048f - abs(oil - .553f)) * 23);
      float froth = sm((max(fabs(u), fabs(v)) - 89.f) / 28.f) +
                    sm((l - 103500.f) / 27000.f);
      float g = .42f * b + .38f * c + .17f * small;
      float dots = sm((small + g * .38f - .85f) * 6);
      float glint = sm((g - .624f) * 8.5f) + .51f * lip * b + .55f * dots;
      float bright = .42f * sm((x + y + 550.f) / 520.f) + .52f;
      a[0] = value(98 + 89 * g + 59 * cell + 86 * glint + 32 * froth);
      a[1] = value(8 + 24 * b + 52 * cell + 127 * glint + 37 * froth * g);
      a[2] = value(16 + 4 * g + 5 * cell + 61 * bright * glint + 8 * froth);
    }
  }
}
