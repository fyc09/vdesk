import math

ACTIVE = 0
INACTIVE = 1
PALM_UP = 2
PALM_DOWN = 3
OTHERS = 4
GESTURES = {
    "active": ACTIVE,
    "inactive": INACTIVE,
    "palm_up": PALM_UP,
    "palm_down": PALM_DOWN,
    "others": OTHERS,
}
GESTURE_NAMES = ["active", "inactive", "palm_up", "palm_down", "others"]


def vectorize(lms, h, w):
    lms = list(lms.landmark)
    tpl = []
    length = math.sqrt(
        pow(lms[0].x - lms[1].x, 2) + pow(lms[0].y - lms[1].y, 2)
    )
    for lm in lms[1:]:
        x = (lm.x - lms[0].x) * w / length
        y = (lm.y - lms[0].y) * h / length
        tpl.append(x)
        tpl.append(y)
    return tuple(tpl)
