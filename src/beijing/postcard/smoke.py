from shots import *

f.S = 0.32
for i, times in enumerate(
    [
        [11, 18.6, 20.98, 22, 37, 42, 45.05, 47, 50],
        [54.6, 61, 65.5, 66.3, 66.9, 67.32, 68.98, 70.51, 76],
    ]
):
    a = np.vstack(
        [
            np.hstack([frame(t) for t in times[j : j + 3]])
            for j in range(0, len(times), 3)
        ]
    )
    f.jpeg(a, "build/board%d.jpg" % i)
