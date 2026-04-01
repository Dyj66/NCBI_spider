from datetime import datetime


def outputtime():
    # 获取当前时间
    current_time = datetime.now()

    # 格式化输出
    formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")
    return formatted_time

