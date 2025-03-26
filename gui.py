import tkinter as tk
import tkinter.font as tkFont
import tkinter.simpledialog as tkSimpleDialog
import tkinter.messagebox as tkMessageBox
from PIL import Image, ImageTk
import requests
import os
import abc
import random
import json
import datetime

WIDTH = 1280
HEIGHT = 720
GAODE_API_KEY = os.environ.get("GAODE_API_KEY")
GAODE_API_KEY = GAODE_API_KEY or "3a9cf7b2c25af3d7ec1e5ec632eeecb9"
GAODE_API_URL = (
    "https://restapi.amap.com/v3/weather/weatherInfo?"
    f"city=610113&key={GAODE_API_KEY}"
)
WHEATHER_ICON_MAP = {
    "有风": "windy",
    "平静": "windy",
    "微风": "windy",
    "和风": "windy",
    "清风": "windy",
    "强风/劲风": "windy",
    "疾风": "windy",
    "大风": "windy",
    "烈风": "windy",
    "风暴": "windy",
    "狂爆风": "windy",
    "飓风": "windy",
    "热带风暴": "windy",
    "龙卷风": "windy",
    "少云": "cloudy",
    "晴间多云": "cloudy",
    "多云": "cloudy",
    "雪": "snowy",
    "阵雪": "snowy",
    "小雪": "snowy",
    "中雪": "snowy",
    "大雪": "snowy",
    "暴雪": "snowy",
    "小雪-中雪": "snowy",
    "中雪-大雪": "snowy",
    "大雪-暴雪": "snowy",
    "冷": "snowy",
    "浮尘": "foggy",
    "扬沙": "foggy",
    "沙尘暴": "foggy",
    "强沙尘暴": "foggy",
    "雾": "foggy",
    "浓雾": "foggy",
    "强浓雾": "foggy",
    "轻雾": "foggy",
    "大雾": "foggy",
    "特强浓雾": "foggy",
    "晴": "fine",
    "热": "fine",
    "雨雪天气": "sleety",
    "雨夹雪": "sleety",
    "阵雨夹雪": "sleety",
    "阵雨": "rainy",
    "雷阵雨": "rainy",
    "雷阵雨并伴有冰雹": "rainy",
    "小雨": "rainy",
    "中雨": "rainy",
    "大雨": "rainy",
    "暴雨": "rainy",
    "大暴雨": "rainy",
    "特大暴雨": "rainy",
    "强阵雨": "rainy",
    "强雷阵雨": "rainy",
    "极端降雨": "rainy",
    "毛毛雨/细雨": "rainy",
    "雨": "rainy",
    "小雨-中雨": "rainy",
    "中雨-大雨": "rainy",
    "大雨-暴雨": "rainy",
    "暴雨-大暴雨": "rainy",
    "大暴雨-特大暴雨": "rainy",
    "冻雨": "rainy",
    "阴": "overcast",
    "霾": "overcast",
    "中度霾": "overcast",
    "重度霾": "overcast",
    "严重霾": "overcast",
    "未知": "overcast",
}

with open("./assets/mottos.txt", "r", encoding="utf-8") as f:
    mottos = [i.strip() for i in f.readlines()]


class T:
    pass


foo = T()


class VDeskState:
    def __init__(self):
        self.todo_list: list[tuple[str, bool]] = []
        self.selected_todo: str | None = None
        self.selected_minute: int = 0
        self.selected_second: int = 0
        self.timer_minute: int = 0
        self.timer_second: int = 0
        self.timing: bool = False

    def load(self):
        with open("./data/state.json", "r") as f:
            data = json.load(f)
            self.todo_list = data["todo_list"]
            self.selected_todo = data["selected_todo"]
            self.selected_minute = data["selected_minute"]
            self.selected_second = data["selected_second"]
            self.timer_minute = data["timer_minute"]
            self.timer_second = data["timer_second"]
            self.timing = data["timing"]
            self.todo_list = [tuple(i) for i in self.todo_list]

    def save(self):
        with open("./data/state.json", "w") as f:
            json.dump(
                {
                    "todo_list": self.todo_list,
                    "selected_todo": self.selected_todo,
                    "selected_minute": self.selected_minute,
                    "selected_second": self.selected_second,
                    "timer_minute": self.timer_minute,
                    "timer_second": self.timer_second,
                    "timing": self.timing,
                },
                f,
            )


class VDeskScene(tk.Frame, metaclass=abc.ABCMeta):
    def __init__(self, master: "VDeskUI" = None):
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
        def _(*args, **kwargs):
            self.master.switch_scene(scene)

        return _

    def on_enter(self):
        pass

    def on_update(self):
        pass

    @abc.abstractmethod
    def create_widgets(self):
        pass


class VDeskInit(VDeskScene):
    """初始化页面"""

    def create_widgets(self):
        super().create_widgets()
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

        self.after(2000, self.switch_scene("standby"))


class VDeskCommon(VDeskScene):
    """待机页面"""

    def create_widgets(self):
        super().create_widgets()
        # # print trace
        # import traceback

        # print("\n\n".join(traceback.format_stack()))
        time_big_font = tkFont.Font(
            family="Segoe UI Light", size=108, weight="bold"
        )
        self.time_big = tk.Label(
            self,
            text="",
            background="black",
            foreground="white",
            font=time_big_font,
        )
        self.time_big.place(x=150, y=85)

        img = Image.open("./assets/logo.gif")
        self.photo_image = ImageTk.PhotoImage(img)
        self.logo = tk.Label(self, image=self.photo_image)
        self.logo.place(x=1020, y=472)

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
        self.time_small.place(x=616, y=170)

        font_motto = tkFont.Font(family="仿宋", size=18)
        self.motto = tk.Label(
            self,
            text="加载中...",
            background="black",
            foreground="white",
            font=font_motto,
            wraplength=500,
            justify="left",
        )
        self.motto.place(x=150, y=280)
        self.update_motto()

        wheather = self.get_weather()
        img_name = WHEATHER_ICON_MAP[wheather["weather"]]
        self.img = tk.PhotoImage(file=f"./assets/icon/{img_name}.gif")
        self.weather_img = tk.Label(self, image=self.img, background="black")
        self.weather_img.place(x=764, y=107)
        self.weather_name = tk.Label(
            self,
            text=wheather["weather"],
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.weather_name.place(x=794, y=207)
        self.temperature = tk.Label(
            self,
            text=f"{wheather['temperature_float']}℃",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.temperature.place(x=887, y=126)
        self.city = tk.Label(
            self,
            text=f"{wheather['province']}{wheather['city']}",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.city.place(x=867, y=205)
        self.wind_direction = tk.Label(
            self,
            text=f"{wheather['winddirection']}风",
            background="black",
            foreground="white",
            font=self.small_font,
            justify="center",
        )
        self.wind_direction.place(x=775, y=250, width=80)
        self.wind_power = tk.Label(
            self,
            text=f"{wheather['windpower']}级",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.wind_power.place(x=860, y=250)
        self.humidity = tk.Label(
            self,
            text=f"湿度:{wheather['humidity']}%",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.humidity.place(x=933, y=250)

    @staticmethod
    def get_weather():
        res = requests.get(GAODE_API_URL)
        # print(res.json())
        return res.json()["lives"][0]

    # Views

    def update_motto(self):
        self.motto.config(text=random.choice(mottos))
        self.after(15000, self.update_motto)

    # Events

    def on_update(self):
        self.time_big.config(text=datetime.datetime.now().strftime("%H:%M"))
        self.time_small.config(text=datetime.datetime.now().strftime("%S"))


class VDeskStandby(VDeskCommon):
    def create_widgets(self):
        super().create_widgets()

        self.start_button = tk.Button(
            self,
            text="开始",
            background="black",
            foreground="white",
            font=self.big_font,
            command=self.switch_scene("focus"),
        )
        self.start_button.bind("<Button-1>", self.switch_scene("home"))
        self.start_button.place(x=570, y=450)


class VDeskHome(VDeskCommon):
    """主页"""

    def create_widgets(self):
        super().create_widgets()
        self.exit_button = tk.Button(
            self,
            text="退出",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("standby"),
        )
        self.exit_button.place(x=11, y=11)

        self.focus = tk.Button(
            self,
            text="专注模式",
            background="black",
            foreground="white",
            font=self.big_font,
            command=self.switch_scene("focus"),
        )
        self.focus.place(x=300, y=400)

        self.write = tk.Button(
            self,
            text="书写模式",
            background="black",
            foreground="white",
            font=self.big_font,
            command=lambda: tkMessageBox.showerror("VDesk", "未实现"),
        )
        self.write.place(x=730, y=400)

        self.setTime = tk.Button(
            self,
            text="设置番茄钟",
            background="black",
            foreground="white",
            font=self.big_font,
            command=self.switch_scene("translate"),
        )
        self.setTime.place(x=300, y=550)

        self.browser = tk.Button(
            self,
            text="浏览器",
            background="black",
            foreground="white",
            font=self.big_font,
            command=lambda: os.system("chromium-browser --start-maximized"),
        )
        self.browser.place(x=730, y=550)


class VDeskTopRightTime(VDeskScene):
    """右上角有时间"""

    def create_widgets(self):
        super().create_widgets()
        self.clock = tk.Label(
            self,
            text="23:00",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.clock.place(x=1120, y=5)

    def on_update(self):
        self.clock.config(text=datetime.datetime.now().strftime("%H:%M"))


class VDeskFocus(VDeskTopRightTime):
    """专注页"""

    # Views

    def create_widgets(self):
        super().create_widgets()
        self.exit_button = tk.Button(
            self,
            text="退出",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("home"),
        )
        self.exit_button.place(x=11, y=11)
        self.write_button = tk.Button(
            self,
            text="书写模式",
            background="black",
            foreground="white",
            font=self.small_font,
            command=lambda: tkMessageBox.showerror("VDesk", "未实现"),
        )
        self.write_button.place(x=120, y=11)

        self.timer = tk.Button(
            self,
            background="black",
            foreground="white",
            font=self.big_font,
            command=self.on_timer,
        )
        self.timer.place(x=585, y=5)

        self.todo = tk.Label(
            self,
            text="待办事项",
            background="black",
            foreground="white",
            font=self.small_font,
        )
        self.todo.place(x=3, y=160)

        self.finish = tk.Button(
            self,
            text="完成",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.on_finish,
        )
        self.finish.place(x=226, y=160)

        self.edit = tk.Button(
            self,
            text="编辑",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("set_todo"),
        )
        self.edit.place(x=306, y=160)

    def on_timer(self):
        if self.master.state.timing:
            res = tkMessageBox.askquestion("VDesk", "是否要重置计时器?")
            if res == "yes":
                self.master.state.timing = False
                self.switch_scene("set_time")()
        else:
            self.switch_scene("set_time")()

    def on_update(self):
        super().on_update()
        if self.master.state.timing:
            text = (
                f"{self.master.state.timer_minute:02d}"
                ":"
                f"{self.master.state.timer_second:02d}"
            )
            self.timer.config(text=text)
            # 倒计时
            self.master.state.timer_second -= 1
            if self.master.state.timer_second < 0:
                self.master.state.timer_second = 59
                self.master.state.timer_minute -= 1
                if self.master.state.timer_minute < 0:
                    self.master.state.timer_minute = 0
                    self.master.state.timing = False
                    # 时间到
                    self.flash()(10)
        else:
            self.timer.config(text="计时")

    def flash(self):
        def f(x):
            if x < 0:
                return
            if x % 2 == 0:
                self.config(background="black")
            else:
                self.config(background="red")
            self.after(300, f, x - 1)

        return f

    def create_todo_list(self):
        self.todo_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.small_font,
            height=10,
            width=25,
            activestyle="none",
        )
        self.list_view = [
            name for name, did in self.master.state.todo_list if not did
        ]
        # print(self.list_view)
        for name in self.list_view:
            self.todo_list.insert("end", name)
        if len(self.todo_list.curselection()) == 0:
            self.todo_list.selection_set(0)
            self.on_select(None)
        if len(self.list_view) != 0:
            index = self.list_view.index(self.master.state.selected_todo)
            self.todo_list.selection_set(index)
        else:
            self.master.state.selected_todo = None
        self.todo_list.bind("<<ListboxSelect>>", self.on_select)
        self.todo_list.place(x=5, y=220)

    # Events

    def on_enter(self):
        self.create_todo_list()

    def on_select(self, event):
        curselection = self.todo_list.curselection()
        if (
            isinstance(curselection, bool)
            or len(self.todo_list.curselection()) == 0
        ):
            return
        self.master.state.selected_todo = self.list_view[curselection[0]]

    def on_finish(self):
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        self.master.state.todo_list[index] = (
            self.master.state.todo_list[index][0],
            True,
        )
        # print(self.master.state.todo_list[index][0])
        if len(self.todo_list.curselection()) == 0:
            self.master.state.selected_todo = None
            return
        self.master.state.selected_todo = self.master.state.todo_list[0][0]
        self.create_todo_list()
        self.todo_list.selection_set(0)


class VDeskSetTime(VDeskTopRightTime):
    """设置时间"""

    MINUTES = [i for i in range(60)]
    SECONDS = [i for i in range(0, 60, 5)]

    def create_widgets(self):
        super().create_widgets()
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
            command=self.switch_scene("focus"),
        )
        self.exit_button.place(x=11, y=11)

        self.title = tk.Label(
            self,
            text="番茄钟设置",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.title.place(x=520, y=20)

        self.minute_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.large_font,
            activestyle="none",
            yscrollcommand=self.on_minute_scroll,
            height=3,
            width=2,
        )
        self.minute_list.insert("end", "<first>")
        self.minute_list.insert("end", self.MINUTES[-1])
        for i in self.MINUTES:
            self.minute_list.insert("end", f"{i:02d}")
        self.minute_list.insert("end", "00")
        self.minute_list.insert("end", "<last>")
        self.minute_list.place(x=530, y=160)
        self.minute_list.bind("<<ListboxSelect>>", self.on_minute_select)

        self.second_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.large_font,
            activestyle="none",
            yscrollcommand=self.on_second_scroll,
            height=3,
            width=2,
        )
        self.second_list.insert("end", "<first>")
        self.second_list.insert("end", self.SECONDS[-1])
        for i in self.SECONDS:
            self.second_list.insert("end", f"{i:02d}")
        self.second_list.insert("end", "00")
        self.second_list.insert("end", "<last>")
        self.second_list.place(x=665, y=160)
        self.second_list.bind("<<ListboxSelect>>", self.on_second_select)

        self.colon = tk.Label(
            self,
            text=":",
            background="black",
            foreground="white",
            font=self.large_font,
        )
        self.colon.place(x=630, y=250)

        self.start = tk.Button(
            self,
            text="开始",
            background="black",
            foreground="white",
            font=self.small_font,
            width=14,
            command=self.on_start,
        )
        self.start.place(x=525, y=550)

    def on_start(self):
        self.master.state.timer_minute = self.master.state.selected_minute
        self.master.state.timer_second = self.master.state.selected_second
        self.master.state.timing = True
        self.switch_scene("focus")()

    def on_minute_scroll(self, start_y, end_y):
        start_index = round(float(start_y) * (4 + len(self.MINUTES)))
        end_index = round(float(end_y) * (4 + len(self.MINUTES)))
        assert end_index == start_index + 3
        self.minute_list.selection_clear(0, "end")
        self.minute_list.selection_set(start_index + 1)
        self.on_minute_select(None)

    def on_second_scroll(self, start_y, end_y):
        start_index = round(float(start_y) * (4 + len(self.SECONDS)))
        end_index = round(float(end_y) * (4 + len(self.SECONDS)))
        assert end_index == start_index + 3
        self.second_list.selection_clear(0, "end")
        self.second_list.selection_set(start_index + 1)
        self.on_second_select(None)

    def on_minute_select(self, event):
        if (
            isinstance(self.minute_list.curselection(), bool)
            or len(self.minute_list.curselection()) == 0
        ):
            return
        index = self.minute_list.curselection()[0]
        # 00 and <last>
        if index == len(self.MINUTES) + 2 or index == len(self.MINUTES) + 3:
            self.minute_list.selection_clear(0, "end")
            self.minute_list.selection_set(1)
            index = 2
        # 59 and <first>
        elif index == 0 or index == 1:
            self.minute_list.selection_clear(0, "end")
            self.minute_list.selection_set(len(self.MINUTES))
            index = len(self.MINUTES) + 1
        self.master.state.selected_minute = self.MINUTES[index - 2]
        self.minute_list.yview(index - 1)

    def on_second_select(self, event):
        if (
            isinstance(self.second_list.curselection(), bool)
            or len(self.second_list.curselection()) == 0
        ):
            return
        index = self.second_list.curselection()[0]
        # 00 and <last>
        if index == len(self.SECONDS) + 2 or index == len(self.SECONDS) + 3:
            self.second_list.selection_clear(0, "end")
            self.second_list.selection_set(0)
            index = 2
        # 59 and <first>
        elif index == 0 or index == 1:
            self.second_list.selection_clear(0, "end")
            self.second_list.selection_set(len(self.SECONDS))
            index = len(self.SECONDS) + 1
        self.master.state.selected_second = self.SECONDS[index - 2]
        self.second_list.yview(index - 1)

    def on_enter(self):
        self.minute_list.yview(self.master.state.selected_minute)
        self.second_list.yview(self.master.state.selected_second)


class VDeskSetTodo(VDeskTopRightTime):
    """设置时间"""

    def create_widgets(self):
        super().create_widgets()
        self.title = tk.Label(
            self,
            text="待办事项",
            background="black",
            foreground="white",
            font=self.big_font,
        )
        self.title.place(x=540, y=20)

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
            command=self.switch_scene("focus"),
        )
        self.exit_button.place(x=11, y=11)

        self.change_status_button = tk.Button(
            self,
            text="状态",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.on_change_status,
        )
        self.change_status_button.place(x=833, y=133)
        self.edit_button = tk.Button(
            self,
            text="修改",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.on_edit,
        )
        self.edit_button.place(x=833, y=183)
        self.delete_button = tk.Button(
            self,
            text="删除",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.on_delete,
        )
        self.delete_button.place(x=833, y=233)
        self.delete_button = tk.Button(
            self,
            text="添加",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.on_create,
        )
        self.delete_button.place(x=833, y=583)

    def on_enter(self):
        self.create_todo_list()

    def on_select(self, _):
        curselection = self.todo_list.curselection()
        if (
            isinstance(curselection, bool)
            or len(self.todo_list.curselection()) == 0
        ):
            return
        self.master.state.selected_todo = self.master.state.todo_list[
            curselection[0]
        ][0]
        # print(self.master.state.selected_todo)
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        if self.master.state.todo_list[index][1]:
            self.change_status_button.config(text="未完成")
        else:
            self.change_status_button.config(text="已完成")

    def on_change_status(self):
        # print(self.master.state.selected_todo)
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        self.master.state.todo_list[index] = (
            self.master.state.todo_list[index][0],
            not self.master.state.todo_list[index][1],
        )
        # print(self.master.state.todo_list[index])
        self.create_todo_list()

    def on_edit(self):
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        name = tkSimpleDialog.askstring(
            "修改待办事项",
            "请输入新的待办事项",
            initialvalue=self.master.state.selected_todo,
        )
        if name is None:
            return
        if name.strip() == "":
            tkMessageBox.showerror("VDesk", "不能为空")
            return
        if name in [
            item[0]
            for item in self.master.state.todo_list
            if item[0] != self.master.state.selected_todo
        ]:
            tkMessageBox.showerror("VDesk", "不能重复添加")
            return
        self.master.state.todo_list[index] = (
            name,
            self.master.state.todo_list[index][1],
        )
        self.master.state.selected_todo = name
        self.create_todo_list()

    def on_create(self):
        name = tkSimpleDialog.askstring(
            "添加待办事项",
            "请输入新的待办事项",
        )
        if name is None:
            return
        if name.strip() == "":
            tkMessageBox.showerror("VDesk", "不能为空")
            return
        if name in [item[0] for item in self.master.state.todo_list]:
            tkMessageBox.showerror("VDesk", "不能重复添加")
            return
        self.master.state.todo_list.append((name, False))
        self.master.state.selected_todo = name
        self.create_todo_list()

    def on_delete(self):
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        self.master.state.todo_list.pop(index)
        if len(self.master.state.todo_list) > 0:
            self.master.state.selected_todo = self.master.state.todo_list[0][0]
        self.create_todo_list()

    def create_todo_list(self):
        self.todo_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.small_font,
            height=15,
            width=25,
            activestyle="none",
        )

        for i, (name, did) in enumerate(self.master.state.todo_list):
            self.todo_list.insert(i, f"({'' if did else '未'}完成){name}")
        self.todo_list.selection_set(0)
        self.todo_list.place(x=420, y=150)
        if len(self.todo_list.curselection()) != 1:
            self.todo_list.selection_clear(0, "end")
            self.todo_list.selection_set(0)
            self.on_select(None)
        self.todo_list.selection_clear(0, "end")
        if (
            self.master.state.selected_todo is not None
            and len(self.master.state.todo_list) > 0
        ):
            index = [
                id
                for id, (name, did) in enumerate(self.master.state.todo_list)
                if name == self.master.state.selected_todo
            ][0]
            self.todo_list.selection_set(index)
        self.todo_list.bind("<<ListboxSelect>>", self.on_select)
        self.todo_list.place(x=434, y=133)
        self.on_select(None)


import translate


class VDeskTranslate(VDeskTopRightTime):
    def create_widgets(self):
        self.exit_button = tk.Button(
            self,
            text="退出",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("standby"),
        )
        self.exit_button.place(x=11, y=11)
        super().create_widgets()
        img = Image.open("./camera.png")
        img = translate.translate(img)
        img.save("./camera_translated.png")
        self.camera_image = tk.PhotoImage(file="./camera_translated.png")
        self.camera_image_label = tk.Label(self, image=self.camera_image)
        self.camera_image_label.place(x=100, y=100)
        self.app.after(1000, self.refresh)

    def refresh(self):
        img = Image.open("./camera.png")
        img = translate.translate(img)


class VDeskUI(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self["width"] = WIDTH
        self["height"] = HEIGHT
        self["background"] = "black"
        self.state = VDeskState()
        self.scenes = {
            "init": VDeskInit(self),
            "standby": VDeskStandby(self),
            "home": VDeskHome(self),
            "focus": VDeskFocus(self),
            "set_time": VDeskSetTime(self),
            "set_todo": VDeskSetTodo(self),
            "translate": VDeskTranslate(self),
        }
        self.create_widgets()

    def switch_scene(self, frame_name):
        frame = self.scenes[frame_name]
        frame.on_enter()
        frame.tkraise()

    def create_widgets(self):
        for frame_name in self.scenes:
            frame = self.scenes[frame_name]
            frame.place(x=0, y=0)
        self.master.bind("<Destroy>", self.on_quit)
        self.on_update()

    # Events

    def on_quit(self, event):
        self.state.save()

    def on_update(self):
        for frame_name in self.scenes:
            self.scenes[frame_name].on_update()
        self.after(1000, self.on_update)


def mouse_move(event):
    x = event.x_root
    y = event.y_root
    print(x, y)
    # move `foo.w` to (x, y)
    if hasattr(foo, "w"):
        foo.w.place(x=x, y=y)


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry(f"{WIDTH}x{HEIGHT}+0+0")
    root["background"] = "black"
    app = VDeskUI(root)
    app.switch_scene("init")
    # 全屏
    # root.attributes("-fullscreen", True)
    root.bind("<Motion>", mouse_move)
    app.state.load()
    root.mainloop()
