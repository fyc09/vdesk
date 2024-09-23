import math

def get_vector(lms, h, w):
    tpl = []
    length = math.sqrt(pow(lms[0].x - lms[1].x, 2) + pow(lms[0].y - lms[1].y, 2))
    for lm in lms[1:]:
        tpl.append((lm.x - lms[0].x) * w / length)
        tpl.append((lm.y - lms[0].y) * h / length)
    return tuple(tpl)
