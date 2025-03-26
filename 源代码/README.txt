 ==========
||源码介绍||
 ==========

 ----------
| 目录结构 |
 ----------

源代码
|   common.py . . . . . . . . . . . . . . . . 模型训练的通用代码，包括向量化的代码和各个手势的编号
|   gesture_main.py . . . . . . . . . . . . . 启动手势识别的主程序，开始控制鼠标操作
|   record.py . . . . . . . . . . . . . . . . 用于录制手势的主程序
|   gesture_recognition_training.py . . . . . 手势识别的模型训练程序
|   gesture_recognition.pkl . . . . . . . . . 手势识别训练好的模型，由于版本不同，很有可能无法直接使用
|   palm_recognition_training.py  . . . . . . 手掌识别的模型训练程序
|   palm_recognition.pkl  . . . . . . . . . . 手掌识别训练好的模型，由于版本不同，很有可能无法直接使用
|   gui.py  . . . . . . . . . . . . . . . . . 图形用户界面 (GUI) 的主程序
|
+---assets  . . . . . . . . . . . . . . . . . 静态资源
|   |   logo.gif  . . . . . . . . . . . . . . vDesk的标志
|   |   mottos.txt  . . . . . . . . . . . . . 在主页显示的格言列表
|   |
|   \---icon  . . . . . . . . . . . . . . . . 图标，每个图标对应主页上的一种天气
|           cloudy.gif
|           fine.gif
|           foggy.gif
|           overcast.gif
|           rainy.gif
|           sleety.gif
|           snowy.gif
|           windy.gif
|
+---data  . . . . . . . . . . . . . . . . . . 数据文件
|       state.json  . . . . . . . . . . . . . GUI 需要保存的数据
|
\---samples . . . . . . . . . . . . . . . . . 样本文件，每个文件是一种手势的视频，使用 record.py 录制
        active.avi
        inactive.avi
        others.avi
        palm_down.avi
        palm_up.avi


 --------
| 库安装 |
 --------

运行本项目需要使用以下库：
opencv-python, mediapipe, scikit-learn, joblib, tkinter
