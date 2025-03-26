# %%
import cv2
import mediapipe as mp
from common import *
import joblib

cap = cv2.VideoCapture(1)
fourcc = cv2.VideoWriter_fourcc("m", "p", "4", "v")

# %%

with open("gesture_recognition.pkl", "rb") as f:
    model = joblib.load(f)

# %%

while True:
    name = input('请输入文件名：')
    print(name)
    video_out = cv2.VideoWriter(f"outs/{name}.mp4", fourcc, 10.0, (640, 480))

    mpHands = mp.solutions.hands
    hands = mpHands.Hands()
    mpDraw = mp.solutions.drawing_utils  # 画线函数

    pTime = 0  # 开始时间初始化
    cTime = 0  # 目前时间初始化

    points = []

    print("start")
    while True:
        success, img = cap.read()
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(imgRGB)
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                h, w, c = img.shape
                mpDraw.draw_landmarks(img, hand_landmarks, mpHands.HAND_CONNECTIONS)
                # result = model.predict_proba([vectorize(hand_landmarks, h, w)])[0]
                # # bar_graph at hand position
                # for i in range(len(result)):
                #     cv2.rectangle(
                #         img,
                #         (70, i * 20),
                #         (70 + int(result[i] * 100), (i + 1) * 20),
                #         (0, 255, 0),
                #         -1,
                #     )
                #     gname = GESTURE_NAMES[model.classes_[i]]
                #     cv2.putText(
                #         img,
                #         gname,
                #         (0, i * 20 + 10),
                #         cv2.FONT_HERSHEY_PLAIN,
                #         1.5,
                #         (255, 0, 255),
                #         1,
                #     )
        video_out.write(img)
        cv2.imshow("Image", img)
        key = cv2.waitKey(1)
        if key & 0xFF == ord("q"):  # 按下q键退出
            break

    video_out.release()

# %%
