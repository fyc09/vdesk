import tkinter as tk
import tkinter.font as tkFont
import tkinter.simpledialog as tkSimpleDialog
from PIL import Image, ImageTk
import requests
import os
import abc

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


class VDeskState:
    def __init__(self):
        self.todo_list: list[tuple[str, bool]] = []
        self.selected_todo: str | None = None
        self.selected_minute: int = 0
        self.selected_second: int = 0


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

    @abc.abstractmethod
    def create_widgets(self):
        pass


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


class VDeskCommon(VDeskScene):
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
        self.start_button.bind("<Button-1>", self.switch_scene("focus"))
        self.start_button.place(x=570, y=450)


class VDeskHome(VDeskCommon):
    """主页"""

    pass


class VDeskFocus(VDeskScene):
    """专注页"""

    # Views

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
        self.clock.place(x=1120, y=5)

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
        self.finish.place(x=200, y=160)

        self.edit = tk.Button(
            self,
            text="编辑",
            background="black",
            foreground="white",
            font=self.small_font,
            command=self.switch_scene("set_todo"),
        )
        self.edit.place(x=280, y=160)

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
        print(self.list_view)
        for name in self.list_view:
            self.todo_list.insert('end', name)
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
        # index = self.todo_list.curselection()[0]
        # name = self.master.state.todo_list[index][0]
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        self.master.state.todo_list[index] = (
            self.master.state.todo_list[index][0],
            True,
        )
        print(self.master.state.todo_list[index][0])
        if len(self.todo_list.curselection()) == 0:
            self.master.state.selected_todo = None
            return
        self.master.state.selected_todo = self.master.state.todo_list[0][0]
        self.create_todo_list()
        self.todo_list.selection_set(0)


class VDeskSetTime(VDeskScene):
    """设置时间"""

    MINUTES = [i for i in range(60)]
    SECONDS = [i for i in range(0, 60, 5)]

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

        up_img = Image.open("./assets/button_up.gif")
        self.up_image = ImageTk.PhotoImage(up_img)
        down_img = Image.open("./assets/button_down.gif")
        self.down_image = ImageTk.PhotoImage(down_img)

        self.minute_list = tk.Listbox(
            self,
            foreground="white",
            background="black",
            font=self.large_font,
            yscrollcommand=self.on_minute_scroll,
            height=3,
            width=2,
        )
        self.minute_list.insert("end", self.MINUTES[-1])
        for i in self.MINUTES:
            self.minute_list.insert("end", f"{i:02d}")
        self.minute_list.insert("end", "00")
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
        self.second_list.insert("end", self.SECONDS[-1])
        for i in self.SECONDS:
            self.second_list.insert("end", f"{i:02d}")
        self.second_list.insert("end", "00")
        self.second_list.place(x=645, y=160)
        self.second_list.bind("<<ListboxSelect>>", self.on_second_select)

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
            command=self.switch_scene("focus"),
        )
        self.ok_button.place(x=525, y=550)

    def on_minute_scroll(self, start_y, end_y):
        print(start_y, end_y)
        start_index = round(float(start_y) * (2 + len(self.MINUTES)))
        end_index = round(float(end_y) * (2 + len(self.MINUTES)))
        print(start_index, end_index)
        assert end_index == start_index + 3
        self.minute_list.selection_clear(0, "end")
        self.minute_list.selection_set(start_index + 1)
        self.on_minute_select(None)

    def on_second_scroll(self, start_y, end_y):
        start_index = round(float(start_y) * (2 + len(self.SECONDS)))
        end_index = round(float(end_y) * (2 + len(self.SECONDS)))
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
        if index == len(self.MINUTES) + 1:
            self.minute_list.selection_clear(0, "end")
            self.minute_list.selection_set(1)
            index = 1
        if index == 0:
            self.minute_list.selection_clear(0, "end")
            self.minute_list.selection_set(len(self.MINUTES))
            index = len(self.MINUTES)
        index -= 1
        self.master.state.selected_minute = self.MINUTES[index]
        self.minute_list.yview(index)

    def on_second_select(self, event):
        if (
            isinstance(self.second_list.curselection(), bool)
            or len(self.second_list.curselection()) == 0
        ):
            return
        index = self.second_list.curselection()[0]
        if index == len(self.SECONDS) + 1:
            self.second_list.selection_clear(0, "end")
            self.second_list.selection_set(0)
            index = 0
        if index == 0:
            self.second_list.selection_clear(0, "end")
            self.second_list.selection_set(len(self.SECONDS))
            index = len(self.SECONDS)
        index -= 1
        self.master.state.selected_second = self.SECONDS[index]
        self.second_list.yview(index)

    def on_enter(self):
        self.minute_list.yview(self.master.state.selected_minute)
        self.second_list.yview(self.master.state.selected_second)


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
        self.delete_button.place(x=833, y=600)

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
        print(self.master.state.selected_todo)

    def on_change_status(self):
        print(self.master.state.selected_todo)
        index = [
            id
            for id, (name, did) in enumerate(self.master.state.todo_list)
            if name == self.master.state.selected_todo
        ][0]
        self.master.state.todo_list[index] = (
            self.master.state.todo_list[index][0],
            not self.master.state.todo_list[index][1],
        )
        print(self.master.state.todo_list[index])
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
        self.todo_list.place(x=464, y=133)


class VDeskUI(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self["width"] = WIDTH
        self["height"] = HEIGHT
        self["background"] = "black"
        self.state = VDeskState()
        self.state.todo_list = [
            ("阅读课外书", False),
            ("阅读wikipedia", True),
            ("查询资料", False),
            ("学习", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
            ("打游戏", False),
        ]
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
        frame.on_enter()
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
    if hasattr(foo, "w"):
        foo.w.place(x=x, y=y)


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry(f"{WIDTH}x{HEIGHT}+0+0")
    root["background"] = "black"
    app = VDeskUI(root)
    app.switch_scene("set_time")
    # 全屏
    # root.overrideredirect(True)
    root.bind("<Motion>", mouse_move)
    root.mainloop()
