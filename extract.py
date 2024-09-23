import cv2
import mediapipe as mp
from common import get_vector

def extract_landmarks(name):
    cap = cv2.VideoCapture(f'{name}.mp4')

    mpHands = mp.solutions.hands

    hands = mpHands.Hands()
    mpDraw = mp.solutions.drawing_utils

    landmarks = []

    while True:
        success, img = cap.read()
        if not success:
            break
        # convert BGR to RGB.
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        results = hands.process(imgRGB)

        # If hand landmarks are detected
        if results.multi_hand_landmarks:
            for handLms in results.multi_hand_landmarks:
                lms = list(handLms.landmark)
                h, w, c = img.shape
                mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)
                landmarks.append(get_vector(lms, w, h))
        # 在Image窗口上显示新绘制的图像img
        cv2.imshow('Image', img)
        cv2.waitKey(1)

    import json

    with open(f'{name}.json', 'w') as f:
        json.dump(landmarks, f)

extract_landmarks("active")
extract_landmarks("inactive")
