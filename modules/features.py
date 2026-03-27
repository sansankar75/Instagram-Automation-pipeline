import cv2
import numpy as np

def extract(path):
    cap = cv2.VideoCapture(path)

    motion = 0
    prev = None
    frames = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if prev is not None:
            motion += np.sum(cv2.absdiff(prev, gray))

        prev = gray
        frames += 1

    cap.release()

    return {"motion": motion, "frames": frames}