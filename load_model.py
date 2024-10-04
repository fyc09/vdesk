import cv2
import mediapipe as mp
import joblib
from common import vectorize

with open("palm_recognition.pkl", "rb") as f:
    model = joblib.load(f)

# 获取视频对象，0为摄像头，也可以写入视频路径
cap = cv2.VideoCapture(0)
fourcc = cv2.VideoWriter_fourcc("m", "p", "4", "v")
video_out = cv2.VideoWriter("model_test.avi", fourcc, 30.0, (640, 480))

mpHands = mp.solutions.hands
# Hands是一个类，有四个初始化参数，static_image_mode,max_num_hands,min_detection_confidence,min_tracking_confidence
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils  # 画线函数

pTime = 0  # 开始时间初始化
cTime = 0  # 目前时间初始化

while True:
    # sucess是布尔型，读取帧正确返回True;img是每一帧的图像（BGR存储格式）
    success, img = cap.read()
    # 将一幅图像从一个色彩空间转换为另一个,返回转换后的色彩空间图像
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    # 处理RGB图像并返回手的标志点和检测到的每个手对象
    result = hands.process(imgRGB)
    # results.mjlti_hand_landmarks返回None或手的标志点坐标
    if result.multi_hand_landmarks:
        for index in range(result.count):
            hand_landmarks = result.multi_hand_landmarks[index]
            hand_handness = result.multi_handedness[index]
            h, w, c = img.shape

            result = model.predict_proba([vectorize(hand_landmarks, h, w)])[0]
            # bar_graph at hand position
            for i in range(len(result)):
                cv2.rectangle(
                    img,
                    (0, i * 20),
                    (int(result[i] * 100), (i + 1) * 20),
                    (0, 255, 0),
                    -1,
                )
            mpDraw.draw_landmarks(
                img, hand_landmarks, mpHands.HAND_CONNECTIONS
            )

    video_out.write(img)
    cv2.imshow("Image", img)
    key = cv2.waitKey(1)
    if key & 0xFF == ord("q"):  # 按下q键退出
        video_out.release()
        break
