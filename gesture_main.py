# %%
import cv2
import mediapipe as mp
import joblib
from common import (
    vectorize,
    PALM_DOWN,
    PALM_UP,
    OTHERS,
    ACTIVE,
    INACTIVE,
    GESTURE_NAMES,
)
import pyautogui
import tkinter as tk

pyautogui.DARWIN_CATCH_UP_TIME = 0

with open("palm_recognition.pkl", "rb") as f:
    palm_recognition = joblib.load(f)

with open("gesture_recognition.pkl", "rb") as f:
    gesture_recognition = joblib.load(f)


mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils  # 画线函数

# %%

cap = cv2.VideoCapture(0)


STATE_NONE = 0
STATE_NONE_WAITING = 1
STATE_OPERATE_B = 2
STATE_OPERATING = 3
STATE_OPERATE_W = 4
STATE_ACTIVE = 5
STATE_INACTIVE = 6
states = [
    "NONE",
    "WAITING",
    "OPERATE_B",
    "OPERATING",
    "OPERATE_W",
    "ACTIVE",
    "INACTIVE",
]

gesture2state = {
    ACTIVE: STATE_ACTIVE,
    INACTIVE: STATE_INACTIVE,
}
state2gesture = {
    STATE_ACTIVE: ACTIVE,
    STATE_INACTIVE: INACTIVE,
}

RATIO = 1000


class HandDetector:
    def __init__(self):
        self._state = STATE_NONE
        self._new_state = STATE_NONE
        self._count = 0
        self.origin = None
        self.app = tk.Tk()
        self.app.attributes("-topmost", True)
        # set background black
        self.app["background"] = "black"
        self.app.geometry("100x40+0+0")
        self.app.overrideredirect(True)
        self.gesture_label = tk.Label(
            self.app, text="PALM_UP", background="black", foreground="white"
        )
        self.gesture_label.pack()
        self.state_label = tk.Label(
            self.app, text="NONE", background="black", foreground="white"
        )
        self.state_label.pack()

    def start(self):
        self.app.after(1000, self.detect)
        self.app.mainloop()

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        if value == self._state:
            return

        if value != self._new_state:
            self._new_state = value
            self._count = 0

        if self._count < 3:
            self._count += 1
        else:
            self._state = value
            self._count = 0

    def detect(self):
        success, img = cap.read()
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        print("Detecting...")

        result = hands.process(imgRGB)
        label = None
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mpDraw.draw_landmarks(
                    img, hand_landmarks, mpHands.HAND_CONNECTIONS
                )
                index = result.multi_hand_landmarks.index(hand_landmarks)
                hand_handness = result.multi_handedness[index]
                h, w, c = img.shape
                if hand_handness.classification[0].label == "Left":
                    print("hand found")
                    if self.state in [STATE_NONE, STATE_NONE_WAITING]:
                        label = palm_recognition.predict(
                            [vectorize(hand_landmarks, h, w)]
                        )[0]
                        if self.state == STATE_NONE and label == PALM_DOWN:
                            self.state = STATE_NONE_WAITING
                        elif (
                            self.state == STATE_NONE_WAITING
                            and label == PALM_UP
                        ):
                            self.state = STATE_OPERATE_B
                        elif (
                            self.state == STATE_NONE_WAITING
                            and label == OTHERS
                        ):
                            self.state = STATE_NONE
                    elif self.state in [
                        STATE_OPERATE_B,
                        STATE_OPERATING,
                        STATE_OPERATE_W,
                        STATE_ACTIVE,
                        STATE_INACTIVE,
                    ]:
                        label = gesture_recognition.predict(
                            [vectorize(hand_landmarks, h, w)]
                        )[0]
                        if self.state == STATE_OPERATING and label == PALM_UP:
                            self.state = STATE_OPERATE_W
                        elif self.state == STATE_ACTIVE and label != ACTIVE:
                            self.state = STATE_OPERATING
                        elif (
                            self.state == STATE_INACTIVE and label != INACTIVE
                        ):
                            self.state = STATE_OPERATING
                        elif self.state == STATE_OPERATING and label in [
                            ACTIVE,
                            INACTIVE,
                        ]:
                            self.state = gesture2state[label]
                        elif self.state == STATE_OPERATE_B and label in [
                            ACTIVE,
                            INACTIVE,
                        ]:
                            self.state = STATE_OPERATING
                        elif (
                            self.state == STATE_OPERATE_W
                            and label == PALM_DOWN
                        ):
                            self.state = STATE_NONE
                        elif self.state in [
                            STATE_OPERATE_B,
                            STATE_OPERATE_W,
                        ] and label not in [
                            PALM_UP,
                            PALM_DOWN,
                        ]:
                            self.state = STATE_OPERATING

                    if self.state in [
                        STATE_ACTIVE,
                        STATE_INACTIVE,
                        STATE_OPERATE_B,
                        STATE_OPERATE_W,
                        STATE_OPERATING,
                    ]:
                        self.do_action(hand_landmarks, img)

                    cv2.putText(
                        img,
                        states[self.state],
                        (10, 70),
                        cv2.FONT_HERSHEY_PLAIN,
                        3,
                        (255, 0, 255),
                        3,
                    )
                    cv2.putText(
                        img,
                        GESTURE_NAMES[label],
                        (10, 120),
                        cv2.FONT_HERSHEY_PLAIN,
                        3,
                        (255, 0, 255),
                        3,
                    )
                    print(states[self.state], GESTURE_NAMES[label])

        self.state_label.config(text=states[self.state])
        if label is not None:
            self.gesture_label.config(text=GESTURE_NAMES[label])
        else:
            self.gesture_label.config(text="Not detected")
        cv2.imshow("Image", img)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            exit()

        self.app.after(1, self.detect)

    def do_action(self, landmarks, img):
        print("do action")
        if self.origin is None:
            # middle point of thumb and index finger
            self.origin = (
                (landmarks.landmark[4].x + landmarks.landmark[8].x) / 2,
                (landmarks.landmark[4].y + landmarks.landmark[8].y) / 2,
            )
        else:
            x = (landmarks.landmark[4].x + landmarks.landmark[8].x) / 2
            y = (landmarks.landmark[4].y + landmarks.landmark[8].y) / 2
            delta_x = x - self.origin[0]
            delta_y = y - self.origin[1]

            pyautogui.moveRel(
                int(delta_x * RATIO),
                int(delta_y * RATIO),
            )

            if self.state == STATE_ACTIVE:
                pyautogui.mouseDown()
            elif self.state == STATE_INACTIVE:
                pyautogui.mouseUp()

            self.origin = (
                (landmarks.landmark[4].x + landmarks.landmark[8].x) / 2,
                (landmarks.landmark[4].y + landmarks.landmark[8].y) / 2,
            )


d = HandDetector()

d.start()
