def score(f):
    return 0.7 * f["motion"] + 0.3 * f["frames"]