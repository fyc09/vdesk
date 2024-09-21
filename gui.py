import tkinter as tk
import tkinter.font as tkFont
from PIL import Image, ImageTk
import requests
import os

WIDTH = 1280
HEIGHT = 720
GAODE_API_KEY = os.environ.get("GAODE_API_KEY")
GAODE_API_URL = (
    "https://restapi.amap.com/v3/weather/weatherInfo?"
    f"city=610113&key={GAODE_API_KEY}"
)


class T:
    pass


foo = T()


class VDeskScene(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self["width"] = WIDTH
        self["height"] = HEIGHT
        self["background"] = "black"
        self.pack_propagate(False)
        self.small_font = tkFont.Font(family="Microsoft YaHei", size=18)
        self.big_font = tkFont.Font(family="Microsoft YaHei", size=36)
        self.large_font = tkFont.Font(family="Microsoft YaHei", size=54)
        self.create_widgets()

    def switch_scene(self, scene):
        def _():
            self.master.switch_scene(scene)

        return _


class VDeskInit(VDeskScene):
    """初始化页面"""

    def create_widgets(self):
        img = Image.open("./assets/logo.gif")
        self.photo_image = ImageTk.PhotoImage(img)
        self.logo = tk.Label(self, image=self.photo_image)
        self.logo.place(x=512, y=200)

        hint_font = tkFont.Font(family="Microsoft YaHei", size=16)
        self.hint = tk.Label(
            self,
            text="正在初始化，请稍等",
            background="black",
            foreground="white",
            font=hint_font,
        )
        self.hint.place(x=540, y=568)


class VDeskStandby(VDeskScene):
    """待机页面"""

    def create_widgets(self):
        time_big_font = tkFont.Font(
            family="Segoe UI Light", size=108, weight="bold"
        )
        self.time_big = tk.Label(
            self,
            text="08:23",
            background="black",
            foreground="white",
            font=time_big_font,
        )
        self.time_big.place(x=150, y=85)

        time_small_font = tkFont.Font(
            family="Segoe UI Light", size=48, weight="bold"
        )
        self.time_small = tk.Label(
            self,
            text="23",
            background="black",
            foreground="white",
            font=time_small_font,
        )
        self.time_small.place(x=530, y=176)

        font_motto = tkFont.Font(family="仿宋", size=18)
        self.motto = tk.Label(
            self,
            text="太阳永远不会从西边出来。",
            background="black",
            foreground="white",
            font=font_motto,
        )
        self.motto.place(x=150, y=280)

        self.hint = tk.Button(
            self,
            text="开始",
            background="black",
            foreground="white",
            font=self.big_font,
            command=self.switch_scene("focus"),
        )
        self.hint.place(x=570, y=450)

        # 天气
        # whether = self.get_weather()
        # print(whether)
        self.img = tk.PhotoImage(file="./assets/icon/多云.gif")
        self.weather_img = tk.Label(self, image=self.img, background="black")
        self.weather_img.place(x=764, y=107)
        self.weather_name = tk.Label(
            self,
            text="多云",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.weather_name.place(x=794, y=207)
        self.temperature = tk.Label(
            self,
            text="23°C",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.temperature.place(x=887, y=126)
        self.city = tk.Label(
            self,
            text="陕西西安碑林区",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.city.place(x=867, y=205)
        self.wind_direction = tk.Label(
            self,
            text="西北风",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.wind_direction.place(x=775, y=250)
        self.wind_power = tk.Label(
            self,
            text="2级",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.wind_power.place(x=870, y=250)
        self.humidity = tk.Label(
            self,
            text="湿度:36%",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.humidity.place(x=933, y=250)
        # foo.w = self.humidity

    @staticmethod
    def get_weather():
        res = requests.get(GAODE_API_URL)
        return res.json()["lives"][0]


class VDeskHome(VDeskScene):
    """主页"""

    def create_widgets(self):
        time_big_font = tkFont.Font(
            family="Segoe UI Light", size=96, weight="bold"
        )
        self.time_big = tk.Label(
            self,
            text="08:23",
            background="black",
            foreground="white",
            font=time_big_font,
        )
        self.time_big.place(x=150, y=155)

        time_small_font = tkFont.Font(
            family="Segoe UI Light", size=36, weight="bold"
        )
        self.time_small = tk.Label(
            self,
            text="23",
            background="black",
            foreground="white",
            font=time_small_font,
        )
        self.time_small.place(x=487, y=246)

        font_motto = tkFont.Font(family="仿宋", size=18)
        self.motto = tk.Label(
            self,
            text="太阳永远不会从西边出来。",
            background="black",
            foreground="white",
            font=font_motto,
        )
        self.motto.place(x=150, y=330)


class VDeskFocus(VDeskScene):
    """专注页"""

    def create_widgets(self):
        self.exit_button = tk.Button(
            self,
            text="退出",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.exit_button.place(x=11, y=11)
        self.write_button = tk.Button(
            self,
            text="书写模式",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.write_button.place(x=120, y=11)

        self.count_down = tk.Button(
            self,
            text="25:00",
            background="black",
            foreground="white",
            font=self.big_font,
            command=self.switch_scene("set_time"),
        )
        self.count_down.place(x=585, y=5)
        self.clock = tk.Label(
            self,
            text="23:00",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.clock.place(x=1110, y=5)

        self.todo = tk.Label(
            self,
            text="待办事项",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.todo.place(x=3, y=160)

        self.edit = tk.Button(
            self,
            text="编辑",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("set_todo"),
        )
        self.edit.place(x=280, y=160)

        self.todo_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.small_font,
            height=10,
            width=25,
        )
        items = ["完成作业", "准备测试数据", "写模型测试"]
        for i, name in enumerate(items):
            self.todo_list.insert(i, name)
        self.todo_list.place(x=5, y=220)


class VDeskSetTime(VDeskScene):
    """设置时间"""

    def create_widgets(self):
        self.clock = tk.Label(
            self,
            text="23:00",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.clock.place(x=1120, y=5)

        self.exit_button = tk.Button(
            self,
            text="退出",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.exit_button.place(x=11, y=11)

        up_img = Image.open("./assets/button_up.gif")
        self.up_image = ImageTk.PhotoImage(up_img)
        down_img = Image.open("./assets/button_down.gif")
        self.down_image = ImageTk.PhotoImage(down_img)

        self.minute_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.large_font,
            height=1,
            width=2,
        )
        for i in range(24):
            self.minute_list.insert(i, f"{i:02d}")
        self.minute_list.place(x=530, y=250)
        self.minute_up = tk.Button(self, image=self.up_image)
        self.minute_up.place(x=547, y=210)
        self.minute_down = tk.Button(self, image=self.down_image)
        self.minute_down.place(x=547, y=365)

        self.second_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.large_font,
            height=1,
            width=2,
        )
        for i in range(0, 60, 5):
            self.second_list.insert(i, f"{i:02d}")
        self.second_list.place(x=645, y=250)
        self.second_up = tk.Button(self, image=self.up_image)
        self.second_up.place(x=662, y=210)
        self.second_down = tk.Button(self, image=self.down_image)
        self.second_down.place(x=662, y=365)

        self.colon = tk.Label(
            self,
            text=":",
            background="black",
            foreground="white",
            font=self.large_font,
        )
        self.colon.place(x=620, y=250)

        self.ok_button = tk.Button(
            self,
            text="确定",
            background="black",
            foreground="white",
            font=self.small_font,
            width=14,
        )
        self.ok_button.place(x=525, y=460)


class VDeskSetTodo(VDeskScene):
    """设置时间"""

    def create_widgets(self):
        self.title = tk.Label(
            self,
            text="待办事项",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.title.place(x=540, y=5)

        self.clock = tk.Label(
            self,
            text="23:00",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.clock.place(x=1110, y=5)

        self.exit_button = tk.Button(
            self,
            text="退出",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("focus"),
        )
        self.exit_button.place(x=11, y=11)

        self.todo_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.small_font,
            height=15,
            width=25,
        )
        items = ["完成作业", "准备测试数据", "写模型测试"]
        for i, name in enumerate(items):
            self.todo_list.insert(i, name)
        self.todo_list.place(x=420, y=150)

        self.change_status_button = tk.Button(
            self,
            text="完成",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.change_status_button.place(x=780, y=150)
        self.edit_button = tk.Button(
            self,
            text="修改",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.edit_button.place(x=780, y=200)
        self.delete_button = tk.Button(
            self,
            text="删除",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.delete_button.place(x=780, y=250)
        self.delete_button = tk.Button(
            self,
            text="添加",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.delete_button.place(x=780, y=557)
        self.save_button = tk.Button(
            self,
            text="保存",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("focus"),
        )
        self.save_button.place(x=780, y=617)


class VDeskUI(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self["width"] = WIDTH
        self["height"] = HEIGHT
        self["background"] = "black"
        self.scenes = {
            "init": VDeskInit(self),
            "standby": VDeskStandby(self),
            "home": VDeskHome(self),
            "focus": VDeskFocus(self),
            "set_time": VDeskSetTime(self),
            "set_todo": VDeskSetTodo(self),
        }
        self.create_widgets()

    def switch_scene(self, frame_name):
        frame = self.scenes[frame_name]
        frame.tkraise()

    def create_widgets(self):
        for frame_name in self.scenes:
            frame = self.scenes[frame_name]
            frame.place(x=0, y=0)


def mouse_move(event):
    x = event.x_root
    y = event.y_root
    print(x, y)
    # move `foo.w` to (x, y)
    if hasattr(foo, 'w'):
        foo.w.place(x=x, y=y)


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry(f"{WIDTH}x{HEIGHT}+0+0")
    root["background"] = "black"
    app = VDeskUI(root)
    app.switch_scene("standby")
    # 全屏
    # root.overrideredirect(True)
    root.bind("<Motion>", mouse_move)
    root.mainloop()
