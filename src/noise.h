#pragma once
#include <algorithm>
#include <cmath>
#include <stdint.h>

inline float sat(float x) { return std::max(0.f, std::min(1.f, x)); }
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
