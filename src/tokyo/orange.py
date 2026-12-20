from asakusa import *

orange = "ff9610"


def disc(x, y, k, num):
    with move(x, y, k):
        dot(0, 0, 65, "ff9e08")
        dot(0, 0, 52, "fff9de")
        text("G", 0, -3, 41, "162738", True)
        text(num, 0, 39, 46, "162738", True)


def metroGate(t):
    grounds(t, False)
    # A sign farther down the pavement, above the entrance stairs.
    x = 1770 - 508 * e(t, 34.72, 37.33)
    with move(x, 458, 0.91):
        rect(133, 10, 29, 494, lin(130, 0, 161, 0, "394963", "75838a", "273546"))
        rect(-213, -104, 439, 212, "1b2b45", 1, 9)
        rect(-205, -96, 423, 188, "fff7da", 1, 4)
        rect(-205, 76, 423, 15, "e99000")
        disc(-122, -10, 0.96, "19")
        text("浅草", 42, -5, 63, blue, True)
        text("Asakusa", 45, 44, 34, blue, True)
        line(150, -29, 177, -2, blue, 9)
        line(150, 24, 177, -2, blue, 9)


def carriage(t, x, y, k, wide, door=0, actor=False):
    with move(x, y, k):
        for j in range(-1 if not wide else -3, 1):
            with move(1885 * j, 0):
                rect(-927, 599, 1784, 91, "202538")
                for kx in (-688, -531, 521, 678):
                    dot(kx, 674, 51, "0d1623")
                    ring(kx, 674, 31, "424451", 7)
                rect(-941, 30, 1884, 594, "162432", 1, 42)
                rect(
                    -910,
                    0,
                    1820,
                    650,
                    vert(0, 618, "dd841e", "ffbe41", "ffc331", "eda322", "b95809"),
                    1,
                    53,
                )
                rect(-906, 556, 1813, 24, "9d3814")
                rect(-906, 580, 1813, 9, "ffcb59")
                rect(-891, -22, 1755, 41, "364353", 1, 10)
                for i in range(6):
                    rect(-828 + 264 * i, -47, 171, 33, "7a8890", 1, 5)
                # three pairs of sliding doors per car
                for xx in [-555, 0, 555]:
                    with move(xx, 41):
                        rect(-185, -2, 370, 596, "915618", 1, 12)
                        rect(-169, 12, 338, 575, "2a3544", 1, 10)
                        with crop(-165, 9, 330, 576):
                            rect(
                                -164,
                                8,
                                328,
                                580,
                                vert(15, 582, "fffde2", "bcbaac", "5b6570"),
                            )
                            for q in range(4):
                                line(-125 + 85 * q, 9, -125 + 85 * q, 68, "5c695f", 6)
                                ring(-125 + 85 * q, 83, 14, ivory, 7)
                            if not xx and j == 0 and actor:
                                with move(10, 222 + 2 * sin(t * 2), 1.06):
                                    robe(t)
                                    head(t, 3 * sin(t * 2), False, 0.8, 0.66)
                            for side in (-1, 1):
                                with move(side * (door * 167 + 82), 0):
                                    rect(
                                        -83,
                                        1,
                                        166,
                                        585,
                                        lin(
                                            -82,
                                            13,
                                            80,
                                            70,
                                            "da8108",
                                            "ffc539",
                                            "dc9312",
                                        ),
                                    )
                                    rect(-65, 68, 130, 261, "15263c", 1, 22)
                                    rect(
                                        -58,
                                        76,
                                        116,
                                        245,
                                        vert(76, 320, "598193", "263041"),
                                        1,
                                        18,
                                    )
                                    poly(
                                        [(-53, 173), (23, 79), (55, 81), (-50, 231)],
                                        "8ae5eb",
                                        0.24,
                                    )
                                    line(-80, 540, 78, 540, "9e2c0e", 19)
                                    for q in range(7):
                                        rect(-49 + 15 * q, 343, 8, 25, "ae3816")
                        for side in (-1, 1):
                            rect(side * 170 - 4, 9, 8, 571, "edaa16")
                for a in [-818, -278, 278, 818]:
                    with move(a, 0):
                        rect(-72, 114, 144, 253, "302833", 1, 17)
                        rect(
                            -65,
                            121,
                            130,
                            238,
                            vert(120, 367, "b3c2bc", "1d4256"),
                            1,
                            13,
                        )
                        for dx in (-30, 30):
                            dot(dx, 237 + 17 * sin(a + dx), 37, "2d2736")
                            rect(dx - 32, 267, 66, 94, "354251", 1, 15)
                        poly(
                            [(-61, 212), (14, 125), (60, 125), (-61, 290)],
                            "adf4fb",
                            0.25,
                        )
                if j == 0:
                    rect(188, 30, 184, 64, "1b2330", 1, 3)
                    text("浅草", 279, 80, 50, ivory, True)
                    rect(832, 37, 74, 311, "202934", 1, 11)
                    dot(875, 431, 22, "fff3c0")
                    glow(882, 430, 80, "ffb83b", 0.85)
                    text("1000", 735, 542, 29, "865312")


def departure(t):
    u = t - 37.5
    rect(0, 0, 1600, 900, vert(0, 900, "131832", "394056", "132434"))
    for i in range(9):
        x = i * 210
        line(x - 76, 0, x + 38, 122, "6b6557", 22)
        rect(x, 88, 190, 10, "fff7d4")
    carriage(
        t,
        723 + 485 * max(u - 1.9, 0) ** 2,
        175,
        0.872,
        False,
        1 - e(u, 0.62, 1.61),
        True,
    )
    rect(0, 734, 1600, 166, vert(734, 900, "383543", "a69789"))
    for i in range(13):
        line(138 * i, 745, 215 * i - 397, 925, "343046", 3)
    rect(0, 758, 1600, 19, "f4b733")
    for i in range(135):
        rect(i * 12, 763, 8, 7, "a16f20")
    rect(243, 460, 19, 282, "2b353e")
    rect(1187, 460, 19, 282, "2b353e")
    for side in (0, 1):
        dx = 345 + side * 752
        with move(dx, 456):
            rect(
                -337,
                0,
                660,
                288,
                lin(-339, 0, 315, 0, "99afb7", "ebeadc", "64778a"),
                1,
                9,
            )
            rect(-326, 17, 642, 28, "e89314")
            rect(-322, 55, 622, 170, "223144", 0.86, 10)
            for i in (0, 1):
                rect(-311 + 311 * i, 65, 292, 144, "4f6b79", 1, 7)
            rect(-6, -3, 13, 289, "394350")
            line(-276, 85, -137, 85, "f1fcf0", 5, 0.75)
    # stationary yellow line and route number
    rect(0, 0, 1600, 34, "101825")
    with move(801, 80):
        for x in (-292, 292):
            line(x, -90, x, -20, "283341", 12)
        rect(-374, -60, 748, 120, "172235", 1, 5)
        rect(-370, 44, 740, 12, orange)
        disc(-312, -6, 0.69, "19")
        text("浅草", -204, 10, 46, ivory, True)
        text("银座线", -17, 9, 34, "ffa72d", True)
        line(60, -6, 117, -6, ivory, 4)
        curve([(103, -18), (117, -6), (103, 6)], ivory, 4)
        text("涩谷", 214, 10, 46, ivory, True)
        disc(313, -6, 0.69, "01")


def route(t):
    u = t - 41
    rect(0, 0, 1600, 900, vert(0, 900, "223658", "667e88", "f9b668"))
    for i in range(15):
        x = ((i * 217 - 952 * u) % 2300) - 300
        rect(x, 60, 206, 720, "0c2037", 0.46)
        rect(x + 10, 537, 111, 6, "ffe090", 0.75)
    rect(0, 68, 1600, 603, "142138")
    rect(0, 91, 1600, 551, vert(78, 690, "eae6cd", "fdfbf0", "f0debb"))
    rect(99, 135, 12, 76, orange)
    text("银座线", 134, 193, 54, "21293e")
    text("Ginza Line", 345, 188, 35, "8c6946")
    for i in range(3):
        x = 215 + 536 * i
        rect(x - 13, 672, 26, 129, "413e47")
        oval(x, 821, 45, 69, "273042", 1, 19)
        oval(x, 821, 45, 69, ivory, 1, 12)
    labels = {0: "浅草", 3: "上野", 10: "银座", 17: "表参道", 18: "涩谷"}
    p = e(u, 0.14, 3.1) * 18
    line(114, 358, 1486, 358, "988b7e", 29)
    line(114, 358, 114 + 1372 * p / 18, 358, orange, 28)
    for i in range(19):
        x = 114 + 1372 * i / 18
        if i in labels:
            disc(x, 358, 0.69, str(19 - i).zfill(2))
            y = 493 if i != 17 else 255
            text(labels[i], x, y, 57 if i in (0, 18) else 44, blue, True)
        else:
            dot(x, 358, 14, "e28a2d" if p > i else "66594d")
            dot(x, 358, 7, ivory)
    x = 114 + 1372 * p / 18
    glow(x, 358, 87, "ffb329", 0.74)
    poly([(x - 19, 278), (x + 19, 278), (x, 301)], red)
    # Small pictorial reminder of the meeting point
    text("涩谷  八公口", 1478 - 157, 184, 39, "a73523", True)
    text("Hachiko", 1322, 222, 22, "745043", True)


def arrival(t):
    u = t - 44.5
    rect(0, 0, 1600, 900, vert(0, 900, "87619a", "ffbe7d", "ffeab6"))
    for i in range(15):
        x = 112 * i - 10
        y = 74 + 112 * sin(2 * i)
        rect(x, y, 108, 672, lin(x, 50, x + 142, 50, "556080", "9e91a4"))
        for j in range(17):
            rect(x + 7, y + 9 + 35 * j, 80, 15, "464870", 0.78)
            rect(x + 7 + (j % 4) * 19, y + 9 + 35 * j, 18, 15, "ffefab", 0.95)
    rect(0, 686, 1600, 214, "242334")
    # The far and near halves of each rib meet at the same crown, with
    # the carriage masked by the near halves only.
    ribs = range(-528, 1850, 264)
    for x in ribs:
        back = [(x + 224, 99), (x + 421, 99, x + 518, 297, x + 551, 680)]
        curve(back, "495474", 41)
        curve(back, "aabcca", 30)
        curve([(x + 222, 89), (x + 424, 89, x + 527, 297, x + 559, 680)], "fff7df", 7)
    rect(0, 84, 1600, 25, "35445e")
    rect(0, 79, 1600, 11, "fff0cb")
    rect(0, 96, 1600, 5, "978e94")
    y = 678
    z = e(u, 0, 3.5)
    x = 369 + 365 * u + 174 * u * u
    carriage(t, x, y - 315, 0.451, True)
    for x in ribs:
        front = [(x - 24, 675), (x + 1, 330, x + 52, 99, x + 224, 99)]
        curve(front, "39475e", 48)
        curve([(x - 29, 675), (x - 4, 326, x + 47, 94, x + 224, 94)], "e6eadb", 31)
        curve([(x - 39, 675), (x - 14, 325, x + 38, 84, x + 224, 84)], "fff4cc", 7)
        rect(x + 203, 77, 40, 43, "738295", 1, 6)
        rect(x + 203, 77, 35, 39, "ece5d1", 1, 5)
        for h in (87, 105):
            for w in (212, 229):
                dot(x + w, h, 2.7, "616779")
    for h in (158, 564):
        line(h, 104, h, 235, "26344a", 10)
        line(h - 2, 104, h - 2, 230, "929698", 3)
        rect(h - 12, 103, 24, 12, "26344a", 1, 2)
    rect(0, 654, 1600, 69, "87858a")
    rect(0, 675, 1600, 28, "444569")
    for j in range(39):
        x = j * 42
        line(x, 669, x, 565, "414556", 5)
        line(x, 666, x + 39, 566, "6a8493", 3)
    rect(0, 561, 1600, 12, "dad6c3")
    for j in range(9):
        rect(j * 198, 723, 157, 220, "39495e")
        rect(j * 198, 753, 149, 59, "fbba50", 0.69)
    rect(0, 734, 1600, 30, "27283c")
    glow(1343, 212, 525, "ffc148", 0.48)
    with move(304, 283):
        rect(-188, -59, 498, 120, "14233a", 1, 4)
        disc(-128, 0, 0.75, "01")
        text("涩谷", -12, 15, 42, ivory, True)
        line(55, -3, 97, -3, ivory, 3)
        curve([(85, -13), (98, -3), (85, 7)], ivory, 3)
        text("外苑前", 202, 14, 42, ivory, True)
        rect(-187, 56, 497, 9, "ff9d11")
    motes(t)
