import datetime

# 计时器计时状态
is_running = False

# 计时器开始时间和持续时间（单位：秒）
start_time = 0
duration = 60

# 时间转换函数
def format_time(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

# 更新时间函数
def update_time():
    global is_running, start_time, duration
    if is_running:
        remaining_time = duration - (datetime.datetime.now() - start_time).total_seconds()
        if remaining_time <= 0:
            # 计时结束，停止计时
            is_running = False
            start_button.config(text="开始")
            time_label.config(text=format_time(0))
        else:
            # 更新计时时间
            time_label.config(text=format_time(int(remaining_time)))
            # 每隔一秒钟更新一次
            window.after(1000, update_time)

# 开始/暂停计时按钮的事件处理函数
def start_button_click():
    global is_running, start_time
    if is_running:
        # 停止计时
        is_running = False
        start_button.config(text="开始")
    else:
        # 开始计时
        is_running = True
        start_time = datetime.datetime.now()
        start_button.config(text="暂停")
        update_time()

# 绑定按钮单击事件
start_button.config(command=start_button_click)
