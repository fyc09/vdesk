import cv2
import mediapipe as mp
import math

cap = cv2.VideoCapture(0)
fourcc = cv2.VideoWriter_fourcc("m", "p", "4", "v")
video_out = cv2.VideoWriter("model_test.avi", fourcc, 30.0, (640, 480))

mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

MIN_DISTANCE = 12

points = []

while True:
    success, img = cap.read()
    if not success:
        video_out.release()
        break
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            h, w, c = img.shape
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

            landmark = handLms.landmark
            # 大拇指指尖到食指指尖的距离
            distance = math.sqrt(
                (landmark[4].x - landmark[8].x) ** 2 * w*w
                + (landmark[4].y - landmark[8].y) ** 2 * h*h
            )
            if distance < MIN_DISTANCE:
                color = (0, 255, 0)
            else:
                color = (0, 0, 255)
            cv2.circle(
                img,
                (int(landmark[4].x * w), int(landmark[4].y * h)),
                MIN_DISTANCE // 2,
                color,
                3,
            )
            cv2.circle(
                img,
                (int(landmark[8].x * w), int(landmark[8].y * h)),
                MIN_DISTANCE // 2,
                color,
                3,
            )

            print((landmark[12].y - landmark[4].y) * h)
    video_out.write(img)
    cv2.imshow("Image", img)
    key = cv2.waitKey(1)
    if key & 0xFF == ord("q"):
        video_out.release()
        break
