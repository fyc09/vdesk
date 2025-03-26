# %%
import cv2
import mediapipe as mp

# %%
cap = cv2.VideoCapture('samples/test(1).avi')
fourcc = cv2.VideoWriter_fourcc("m", "p", "4", "v")

while True:
    name = input('请输入文件名：')
    print(name)
    video_out = cv2.VideoWriter(f"samples/{name}.avi", fourcc, 30.0, (640, 480))

    mpHands = mp.solutions.hands
    hands = mpHands.Hands()
    mpDraw = mp.solutions.drawing_utils  # 画线函数

    pTime = 0  # 开始时间初始化
    cTime = 0  # 目前时间初始化

    points = []

    while True:
        success, img = cap.read()
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(imgRGB)
        video_out.write(img)
        if results.multi_hand_landmarks:
            for handLms in results.multi_hand_landmarks:
                h, w, c = img.shape
                mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)
        cv2.imshow("Image", img)
        key = cv2.waitKey(10)
        if key & 0xFF == ord("q"):  # 按下q键退出
            break

    video_out.release()

# %%
