# %% [markdown]
# # 手势识别训练
# 这个模型用于在普通模式识别掌心朝下的动作.

# %%
import cv2
import mediapipe as mp
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
import joblib
import common
from matplotlib import pyplot as plt

# %% [markdown]
# VIDEO_LABELS 是保存所有文件和标签的字典. `'open_1': 'open'` 意思是给 `samples/open_1.avi` 打上
# `open` 的标签.

# %%
GESTURE_LABELS = {
    "palm_down": "palm_down",
    "palm_down_2": "palm_down",
    "palm_up": "palm_up",
    "palm_up_2": "palm_up",
    "others": "others",
}

# mpHands 是 mediapipe 的手部识别模块, `mpDraw` 是 mediapipe 的绘图模块.
mpHands = mp.solutions.hands
mpDraw = mp.solutions.drawing_utils

# %% [markdown]
# `vecterize` 是向量化的函数, `lms` 是 mediapipe 识别出的标记点, `w` 和 `h` 是图片的宽高，用来矫正标记点的位置.
# 该函数会将手腕处的点移动到 (0, 0) 的位置, 并缩放使得大小大致相同, 以此来减小训练的复杂度.

# %%
gesture_data = []

for name, label_name in GESTURE_LABELS.items():
    hands = mpHands.Hands(model_complexity=1)
    filename = f"samples/{name}.avi"
    cap = cv2.VideoCapture(filename)
    while True:
        success, img = cap.read()
        if not success:
            break
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(imgRGB)
        if results.multi_hand_landmarks:
            for handLms in results.multi_hand_landmarks:
                w, h, c = img.shape
                label = common.GESTURES[label_name]
                gesture_data.append((common.vectorize(handLms, w, h), label))
                mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)
        # name
        cv2.putText(
            img, name, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
        )
        cv2.imshow("Image", img)
        key = cv2.waitKey(1)
        if key & 0xFF == ord("q"):
            raise KeyboardInterrupt("InterruptedError")

# %%
vects = []
labels = []
for vect, label in gesture_data:
    vects.append(vect)
    labels.append(label)

vects = np.array(vects)
labels = np.array(labels)

data_train, data_test, label_train, label_test = train_test_split(
    vects, labels, test_size=0.2
)

# %% [markdown]
# 使用神经网络训练模型, 并计算正确率.

# %%
mlc = MLPClassifier(
    hidden_layer_sizes=(300,) * 8,
    max_iter=10000,
    verbose=True,
    tol=0.00001,
    learning_rate="adaptive",
    learning_rate_init=0.00001,
)
mlc.fit(data_train, label_train)
correct = np.count_nonzero(
    (mlc.predict(data_test) == label_test) == True  # noqa: E712
)
print(f"Accurency is: {correct/len(data_test)*100:.2f}%")

# %%
# %matplotlib inline
plt.plot(np.log(mlc.loss_curve_))
# plt.show()

# %%
with open("palm_recognition.pkl", "wb") as f:
    joblib.dump(mlc, f)

# %%
