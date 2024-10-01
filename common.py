import math

ACTIVE = 0
INACTIVE = 1
OPEN = 2
SLIDE = 3
GESTURES = {
    'active': ACTIVE,
    'inactive': INACTIVE,
    'open': OPEN,
    'slide': SLIDE
}
GESTURE_NAMES = ['active', 'inactive', 'open', 'slide']


def vectorize(lms, h, w):
    lms = list(lms.landmark)
    tpl = []
    length = math.sqrt(
        pow(lms[0].x - lms[1].x, 2) + pow(lms[0].y - lms[1].y, 2)
    )
    for lm in lms[1:]:
        tpl.append((lm.x - lms[0].x) * w / length)
        tpl.append((lm.y - lms[0].y) * h / length)
    return tuple(tpl)
