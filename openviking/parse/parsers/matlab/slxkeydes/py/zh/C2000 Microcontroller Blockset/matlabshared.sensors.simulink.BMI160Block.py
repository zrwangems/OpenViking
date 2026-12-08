# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Sensors/BMI160.md
"""块描述：matlabshared.sensors.simulink.BMI160Block（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.BMI160Block"
TITLE = "BMI160"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/BMI160.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量 BMI160 传感器的线性加速度、角速率和温度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "BMI160 模块输出由连接到 TI 的 C2000™ 板的 BMI160 传感器测得的沿 x、y 和 z 轴的线性加速度和角速率值。该模块还输出 BMI160 传感器读取的温度。如果将 BMM150 作为辅助传感器连接到 BMI160，则 BMI160 模块还会输出由 BMM150 传感器测得的沿 x、y 和 z 轴的磁场。 该模块支持单次轻触、双击、高 g 检测、任意运动、慢速运动、平面检测和数据就绪中断。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Acceleration", "output", "BMI160 传感器测得的线性加速度 row vector"),
    ("Angular Rate", "output", "BMI160 传感器测得的角速率 row vector"),
    ("Magnetic Field", "output", "由辅助 BMM150 传感器测得的磁场强度 row vector"),
    ("Temperature", "output", "BMI160 传感器测得的温度 scalar"),
    ("Acceleration Status", "output", "加速度值的状态 0 | 1"),
    ("Angular Rate Status", "output", "角速率值的状态 0 | 1"),
    ("Magnetic Field Status", "output", "磁场值的状态 0 | 1"),
    ("Interrupt Source", "output", "中断源的状态 0 | 1 | -1"),
    ("Tap event Source", "output", "轻触事件源的状态 row vector"),
    ("High g event Source", "output", "高 g 事件源的状态 row vector"),
    ("Any motion event Source", "output", "任意运动事件源的状态 row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C module", "I2C module", "用于通信的模块 I2C_A", "value", None),
    ("BMI160 I2C address", "BMI160 I2C address", "BMI160 传感器的", "choice", "BMI160 sensor 0x69"),
    ("Enable secondary magnetometer", "Enable secondary magnetometer", "启用从作为 BMI160 次级传感器连接的 BMM150 读取数据", "toggle", "on"),
    ("BMM150 I2C address", "BMM150 I2C address", "BMM150 传感器的", "choice", "BMM150 sensor 0x13"),
    ("Acceleration (m/s 2 )", "Acceleration (m/s 2 )", "设置用于读取加速度的输出端口", "toggle", "on"),
    ("Angular rate (rad/s)", "Angular rate (rad/s)", "设置用于读取角速率的输出端口", "toggle", "on"),
    ("Magnetic Field (µT)", "Magnetic Field (µT)", "设置用于读取磁场的输出端口", "toggle", "on"),
    ("Temperature (℃)", "Temperature (℃)", "设置用于读取温度的输出端口", "toggle", "off"),
    ("Acceleration status", "Acceleration status", "设置用于获取加速度状态的输出端口", "toggle", "off"),
    ("Angular rate status", "Angular rate status", "设置用于获取角速率状态的输出端口", "toggle", "off"),
    ("Magnetic Field Status", "Magnetic Field Status", "设置用于获取磁场状态的输出端口", "toggle", "off"),
    ("Interrupt source", "Interrupt source", "设置用于获取中断源状态的输出端口", "toggle", "off"),
    ("Tap source", "Tap source", "设置用于获取轻触事件状态的输出端口", "toggle", "off"),
    ("High g source", "High g source", "设置用于获取高 g 事件状态的输出端口", "toggle", "off"),
    ("Any motion source", "Any motion source", "设置用于获取任意运动事件状态的输出端口", "toggle", "off"),
    ("Data type", "Data type", "BMI160 传感器值的输出数据类型", "choice", "BMI160 sensor single"),
    ("Sample time", "Sample time", "读取数据的时间间隔", "value", "-1"),
    ("Accelerometer range", "Accelerometer range", "测量线性加速度的满量程", "choice", "±2g"),
    ("Accelerometer output data rate", "Accelerometer output data rate", "加速度计数据的采样速率 12.5", "value", "Hz"),
    ("Enable low pass filter", "Enable low pass filter", "启用低通滤波器以从 BMI160 传感器读取加速度计数据", "toggle", "off"),
    ("Accelerometer filter mode", "Accelerometer filter mode", "选择加速度计值低通滤波器的滤波器模式", "choice", "Normal"),
    ("Gyroscope range", "Gyroscope range", "测量角速率的满量程 125", "choice", "dps"),
    ("Gyroscope output data rate", "Gyroscope output data rate", "陀螺仪数据的采样速率 25", "value", "Hz"),
    ("Gyroscope filter mode", "Gyroscope filter mode", "选择陀螺仪值低通滤波器的滤波器模式", "choice", "Normal"),
    ("Magnetometer output data rate", "Magnetometer output data rate", "磁力计数据的采样速率 25", "value", "Hz"),
    ("Single tap", "Single tap", "启用单次轻触触发时的中断", "toggle", "off"),
    ("Quiet Time threshold", "Quiet Time threshold", "静默时间持续时间 30", "choice", "ms"),
    ("Shock Time threshold", "Shock Time threshold", "冲击时间持续时间 50", "choice", "ms"),
    ("Amplitude threshold", "Amplitude threshold", "检测轻触的幅度阈值 0.1", "value", None),
    ("Interrupt generate pin", "Interrupt generate pin", "用于生成单次轻触中断的引脚", "choice", "INT1"),
    ("Double tap", "Double tap", "启用双击触发时的中断", "toggle", "off"),
    ("Duration Time threshold", "Duration Time threshold", "第二次轻触的时间阈值 50", "value", "ms"),
    ("High g detection", "High g detection", "启用高 g 检测触发时的中断", "toggle", "off"),
    ("Time threshold(2.5 ms to 640 ms)", "Time threshold(2.5 ms to 640 ms)", "高 g 检测的持续时间", "choice", "2.5"),
    ("Any motion", "Any motion", "当触发任何运动中断时使能中断", "toggle", "off"),
    ("Time threshold", "Time threshold", "任何运动检测的持续时间", "choice", "1"),
    ("Slow motion", "Slow motion", "当触发慢速运动中断时使能中断", "toggle", "off"),
    ("Flat detection", "Flat detection", "当触发平面检测中断时使能中断", "value", "-1"),
    ("Theta threshold (0.7 ° to 44.8 ° )", "Theta threshold (0.7 ° to 44.8 ° )", "检测平面检测中断的 Theta 阈值 5", "value", None),
    ("Data ready", "Data ready", "数据就绪时启用中断", "toggle", "off"),
)


def _get(values, name):
    """取实例参数值：参数名大小写、空白不敏感；没有就返回 None。"""
    for key, value in (values or {}).items():
        if str(key).strip().casefold() == name.casefold():
            return value
    return None


def _on(value):
    """开关量：实例里可能写 on/off、true/false、1/0。"""
    return value is True or str(value).strip().casefold() in ("on", "1", "true", "yes", "开")


def _same(value, wanted):
    """选择量比较：忽略空白和大小写，Slx 与对话框的写法可能有空格差。"""
    return "".join(str(value).split()).casefold() == "".join(wanted.split()).casefold()


def _one(value):
    """一个取值写进句子：压成一行，避免长表格把描述撑爆。"""
    text = " ".join(str(value).split())
    return text[:120].rstrip() + "…" if len(text) > 120 else text


def _ports_text():
    """端口一句：几个口、名字、方向与帮助原文的说明。"""
    if not PORTS:
        return "块无外部端口" if LANG == "zh" else "No external ports"
    if LANG == "zh":
        sides = {"input": "输入", "output": "输出", "conn": "连接输入", "lconn": "连接输入", "rconn": "连接输出"}
        head = f"{len(PORTS)} 个端口"
        joiner = "、"; sep = "；"
    else:
        sides = {"input": "input", "output": "output", "conn": "connection", "lconn": "connection", "rconn": "connection"}
        head = f"{len(PORTS)} port(s)"
        joiner = ", "; sep = "; "
    groups = []
    for name, direction, summary in PORTS:
        text = _cut(summary.split(" | ")[0].rstrip("，,、;； "))
        mark = (direction, text)
        if groups and groups[-1][0] == mark:
            groups[-1][1].append(name)
        else:
            groups.append([mark, [name]])
    detail = []
    for (direction, text), names in groups:
        side = sides.get(direction, direction)
        label = "、".join(names)
        if text:
            detail.append(f"{label}（{side}，{text}）" if LANG == "zh" else f"{label} ({side}: {text})")
        else:
            detail.append(f"{label}（{side}）" if LANG == "zh" else f"{label} ({side})")
    return head + sep + joiner.join(detail)


def _cut(text):
    """端口说明取头一段，超长按词边界截断，不从词中间切。"""
    if len(text) <= PORT_LIMIT:
        return text
    cut = text[:PORT_LIMIT]
    space = cut.rfind(" ")
    return cut[:space] if space > 12 else cut


def _traits_text():
    """特性一句：帮助页「模块特性」表里与行为有关的项。"""
    if not TRAITS:
        return ""
    return ("特性：" if LANG == "zh" else "Characteristics: ") + ("、".join(TRAITS) if LANG == "zh" else ", ".join(TRAITS))


def describe(values=None):
    """按这一实例的参数值返回模块表达式（一段话）。"""
    values = values or {}
    parts = []
    if SUMMARY:
        parts.append(SUMMARY)
    if ABOUT and ABOUT != SUMMARY:
        parts.append(ABOUT)
    parts.append(_ports_text())
    traits = _traits_text()
    if traits:
        parts.append(traits)
    _describe_params(values, parts)
    return _join(parts)


def _join(parts):
    """句间用分号，去掉重复的句末标点，压成一行。"""
    cleaned = []
    for part in parts:
        text = " ".join(str(part or "").split())
        for mark in "。！？；，、：":
            text = text.replace(mark + " ", mark)
        if text and text[-1] in "。．.;；,，、":
            if " = " not in text or text[-1] in "。．；，、":
                text = text[:-1].rstrip()
        if text:
            cleaned.append(text)
    if not cleaned:
        return ""
    sep = "；" if LANG == "zh" else "; "
    end = "。" if LANG == "zh" else "."
    return sep.join(cleaned) + end


def _describe_params(values, parts):
    """每个参数一段：开关量与选择量走文档取值分支，要填值的取实例值。"""
    # I2C module：要填值或数据，取实例值或占位符
    _v = _get(values, "I2C module")
    if _v not in (None, ''):
        parts.append("用于通信的模块 I2C_A = " + _one(_v))
    # BMI160 I2C address：选择量，按文档取值分支
    _v = _get(values, "BMI160 I2C address")
    if _v is None:
        parts.append("BMI160 传感器的 = I2C 地址 0x69")
    elif _same(_v, "BMI160 sensor 0x69"):
        parts.append("BMI160 传感器的 = I2C 地址 0x69")
    elif _same(_v, "0x68"):
        parts.append("BMI160 传感器的 = 0x68")
    else:
        parts.append("BMI160 传感器的 = " + _one(_v))
    # Enable secondary magnetometer：开关量，if/else 分支
    _v = _get(values, "Enable secondary magnetometer")
    if _v is None:
        parts.append("启用从作为 BMI160 次级传感器连接的 BMM150 读取数据 = 开")
    elif _on(_v):
        parts.append("启用从作为 BMI160 次级传感器连接的 BMM150 读取数据 = 开")
    else:
        parts.append("启用从作为 BMI160 次级传感器连接的 BMM150 读取数据 = 关")
    # BMM150 I2C address：选择量，按文档取值分支
    _v = _get(values, "BMM150 I2C address")
    if _v is None:
        parts.append("BMM150 传感器的 = I2C 地址 0x13")
    elif _same(_v, "BMM150 sensor 0x13"):
        parts.append("BMM150 传感器的 = I2C 地址 0x13")
    elif _same(_v, "0x10"):
        parts.append("BMM150 传感器的 = 0x10")
    elif _same(_v, "0x11"):
        parts.append("BMM150 传感器的 = 0x11")
    elif _same(_v, "0x12"):
        parts.append("BMM150 传感器的 = 0x12")
    else:
        parts.append("BMM150 传感器的 = " + _one(_v))
    # Acceleration (m/s 2 )：开关量，if/else 分支
    _v = _get(values, "Acceleration (m/s 2 )")
    if _v is None:
        parts.append("设置用于读取加速度的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取加速度的输出端口 = 开")
    else:
        parts.append("设置用于读取加速度的输出端口 = 关")
    # Angular rate (rad/s)：开关量，if/else 分支
    _v = _get(values, "Angular rate (rad/s)")
    if _v is None:
        parts.append("设置用于读取角速率的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取角速率的输出端口 = 开")
    else:
        parts.append("设置用于读取角速率的输出端口 = 关")
    # Magnetic Field (µT)：开关量，if/else 分支
    _v = _get(values, "Magnetic Field (µT)")
    if _v is None:
        parts.append("设置用于读取磁场的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取磁场的输出端口 = 开")
    else:
        parts.append("设置用于读取磁场的输出端口 = 关")
    # Temperature (℃)：开关量，if/else 分支
    _v = _get(values, "Temperature (℃)")
    if _v is None:
        parts.append("设置用于读取温度的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于读取温度的输出端口 = 开")
    else:
        parts.append("设置用于读取温度的输出端口 = 关")
    # Acceleration status：开关量，if/else 分支
    _v = _get(values, "Acceleration status")
    if _v is None:
        parts.append("设置用于获取加速度状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取加速度状态的输出端口 = 开")
    else:
        parts.append("设置用于获取加速度状态的输出端口 = 关")
    # Angular rate status：开关量，if/else 分支
    _v = _get(values, "Angular rate status")
    if _v is None:
        parts.append("设置用于获取角速率状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取角速率状态的输出端口 = 开")
    else:
        parts.append("设置用于获取角速率状态的输出端口 = 关")
    # Magnetic Field Status：开关量，if/else 分支
    _v = _get(values, "Magnetic Field Status")
    if _v is None:
        parts.append("设置用于获取磁场状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取磁场状态的输出端口 = 开")
    else:
        parts.append("设置用于获取磁场状态的输出端口 = 关")
    # Interrupt source：开关量，if/else 分支
    _v = _get(values, "Interrupt source")
    if _v is None:
        parts.append("设置用于获取中断源状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取中断源状态的输出端口 = 开")
    else:
        parts.append("设置用于获取中断源状态的输出端口 = 关")
    # Tap source：开关量，if/else 分支
    _v = _get(values, "Tap source")
    if _v is None:
        parts.append("设置用于获取轻触事件状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取轻触事件状态的输出端口 = 开")
    else:
        parts.append("设置用于获取轻触事件状态的输出端口 = 关")
    # High g source：开关量，if/else 分支
    _v = _get(values, "High g source")
    if _v is None:
        parts.append("设置用于获取高 g 事件状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取高 g 事件状态的输出端口 = 开")
    else:
        parts.append("设置用于获取高 g 事件状态的输出端口 = 关")
    # Any motion source：开关量，if/else 分支
    _v = _get(values, "Any motion source")
    if _v is None:
        parts.append("设置用于获取任意运动事件状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取任意运动事件状态的输出端口 = 开")
    else:
        parts.append("设置用于获取任意运动事件状态的输出端口 = 关")
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("BMI160 传感器值的输出数据类型 = single")
    elif _same(_v, "BMI160 sensor single"):
        parts.append("BMI160 传感器值的输出数据类型 = single")
    elif _same(_v, "double"):
        parts.append("BMI160 传感器值的输出数据类型 = double")
    else:
        parts.append("BMI160 传感器值的输出数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("读取数据的时间间隔 = -1")
    else:
        parts.append("读取数据的时间间隔 = " + _one(_v))
    # Accelerometer range：选择量，按文档取值分支
    _v = _get(values, "Accelerometer range")
    if _v is None:
        parts.append("测量线性加速度的满量程 = ±2g")
    elif _same(_v, "±2g"):
        parts.append("测量线性加速度的满量程 = ±2g")
    elif _same(_v, "±4g"):
        parts.append("测量线性加速度的满量程 = ±4g")
    elif _same(_v, "±8g"):
        parts.append("测量线性加速度的满量程 = ±8g")
    elif _same(_v, "±16g"):
        parts.append("测量线性加速度的满量程 = ±16g")
    else:
        parts.append("测量线性加速度的满量程 = " + _one(_v))
    # Accelerometer output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer output data rate")
    if _v in (None, ''):
        parts.append("加速度计数据的采样速率 12.5 = Hz")
    else:
        parts.append("加速度计数据的采样速率 12.5 = " + _one(_v))
    # Enable low pass filter：开关量，if/else 分支
    _v = _get(values, "Enable low pass filter")
    if _v is None:
        parts.append("启用低通滤波器以从 BMI160 传感器读取加速度计数据 = 关")
    elif _on(_v):
        parts.append("启用低通滤波器以从 BMI160 传感器读取加速度计数据 = 开")
    else:
        parts.append("启用低通滤波器以从 BMI160 传感器读取加速度计数据 = 关")
    # Accelerometer filter mode：选择量，按文档取值分支
    _v = _get(values, "Accelerometer filter mode")
    if _v is None:
        parts.append("选择加速度计值低通滤波器的滤波器模式 = Normal")
    elif _same(_v, "Normal"):
        parts.append("选择加速度计值低通滤波器的滤波器模式 = Normal")
    elif _same(_v, "OSR2"):
        parts.append("选择加速度计值低通滤波器的滤波器模式 = OSR2")
    elif _same(_v, "OSR4"):
        parts.append("选择加速度计值低通滤波器的滤波器模式 = OSR4")
    else:
        parts.append("选择加速度计值低通滤波器的滤波器模式 = " + _one(_v))
    # Gyroscope range：选择量，按文档取值分支
    _v = _get(values, "Gyroscope range")
    if _v is None:
        parts.append("测量角速率的满量程 125 = dps")
    elif _same(_v, "dps"):
        parts.append("测量角速率的满量程 125 = dps")
    elif _same(_v, "250 dps"):
        parts.append("测量角速率的满量程 125 = 250 dps")
    elif _same(_v, "500 dps"):
        parts.append("测量角速率的满量程 125 = 500 dps")
    elif _same(_v, "1000 dps"):
        parts.append("测量角速率的满量程 125 = 1000 dps")
    elif _same(_v, "2000 dps"):
        parts.append("测量角速率的满量程 125 = 2000 dps")
    else:
        parts.append("测量角速率的满量程 125 = " + _one(_v))
    # Gyroscope output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyroscope output data rate")
    if _v in (None, ''):
        parts.append("陀螺仪数据的采样速率 25 = Hz")
    else:
        parts.append("陀螺仪数据的采样速率 25 = " + _one(_v))
    # Gyroscope filter mode：选择量，按文档取值分支
    _v = _get(values, "Gyroscope filter mode")
    if _v is None:
        parts.append("选择陀螺仪值低通滤波器的滤波器模式 = Normal")
    elif _same(_v, "Normal"):
        parts.append("选择陀螺仪值低通滤波器的滤波器模式 = Normal")
    elif _same(_v, "OSR2"):
        parts.append("选择陀螺仪值低通滤波器的滤波器模式 = OSR2")
    elif _same(_v, "OSR4"):
        parts.append("选择陀螺仪值低通滤波器的滤波器模式 = OSR4")
    else:
        parts.append("选择陀螺仪值低通滤波器的滤波器模式 = " + _one(_v))
    # Magnetometer output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetometer output data rate")
    if _v in (None, ''):
        parts.append("磁力计数据的采样速率 25 = Hz")
    else:
        parts.append("磁力计数据的采样速率 25 = " + _one(_v))
    # Single tap：开关量，if/else 分支
    _v = _get(values, "Single tap")
    if _v is None:
        parts.append("启用单次轻触触发时的中断 = 关")
    elif _on(_v):
        parts.append("启用单次轻触触发时的中断 = 开")
    else:
        parts.append("启用单次轻触触发时的中断 = 关")
    # Quiet Time threshold：选择量，按文档取值分支
    _v = _get(values, "Quiet Time threshold")
    if _v is None:
        parts.append("静默时间持续时间 30 = ms")
    elif _same(_v, "ms"):
        parts.append("静默时间持续时间 30 = ms")
    elif _same(_v, "20 ms"):
        parts.append("静默时间持续时间 30 = 20 ms")
    else:
        parts.append("静默时间持续时间 30 = " + _one(_v))
    # Shock Time threshold：选择量，按文档取值分支
    _v = _get(values, "Shock Time threshold")
    if _v is None:
        parts.append("冲击时间持续时间 50 = ms")
    elif _same(_v, "ms"):
        parts.append("冲击时间持续时间 50 = ms")
    elif _same(_v, "75 ms"):
        parts.append("冲击时间持续时间 50 = 75 ms")
    else:
        parts.append("冲击时间持续时间 50 = " + _one(_v))
    # Amplitude threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude threshold")
    if _v not in (None, ''):
        parts.append("检测轻触的幅度阈值 0.1 = " + _one(_v))
    # Interrupt generate pin：选择量，按文档取值分支
    _v = _get(values, "Interrupt generate pin")
    if _v is None:
        parts.append("用于生成单次轻触中断的引脚 = INT1")
    elif _same(_v, "INT1"):
        parts.append("用于生成单次轻触中断的引脚 = INT1")
    elif _same(_v, "INT2"):
        parts.append("用于生成单次轻触中断的引脚 = INT2")
    else:
        parts.append("用于生成单次轻触中断的引脚 = " + _one(_v))
    # Double tap：开关量，if/else 分支
    _v = _get(values, "Double tap")
    if _v is None:
        parts.append("启用双击触发时的中断 = 关")
    elif _on(_v):
        parts.append("启用双击触发时的中断 = 开")
    else:
        parts.append("启用双击触发时的中断 = 关")
    # Duration Time threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Duration Time threshold")
    if _v in (None, ''):
        parts.append("第二次轻触的时间阈值 50 = ms")
    else:
        parts.append("第二次轻触的时间阈值 50 = " + _one(_v))
    # High g detection：开关量，if/else 分支
    _v = _get(values, "High g detection")
    if _v is None:
        parts.append("启用高 g 检测触发时的中断 = 关")
    elif _on(_v):
        parts.append("启用高 g 检测触发时的中断 = 开")
    else:
        parts.append("启用高 g 检测触发时的中断 = 关")
    # Time threshold(2.5 ms to 640 ms)：选择量，按文档取值分支
    _v = _get(values, "Time threshold(2.5 ms to 640 ms)")
    if _v is None:
        parts.append("高 g 检测的持续时间 = 2.5")
    elif _same(_v, "2.5"):
        parts.append("高 g 检测的持续时间 = 2.5")
    else:
        parts.append("高 g 检测的持续时间 = " + _one(_v))
    # Any motion：开关量，if/else 分支
    _v = _get(values, "Any motion")
    if _v is None:
        parts.append("当触发任何运动中断时使能中断 = 关")
    elif _on(_v):
        parts.append("当触发任何运动中断时使能中断 = 开")
    else:
        parts.append("当触发任何运动中断时使能中断 = 关")
    # Time threshold：选择量，按文档取值分支
    _v = _get(values, "Time threshold")
    if _v is None:
        parts.append("任何运动检测的持续时间 = 1")
    elif _same(_v, "1"):
        parts.append("任何运动检测的持续时间 = 1")
    elif _same(_v, "2"):
        parts.append("任何运动检测的持续时间 = 2")
    elif _same(_v, "3"):
        parts.append("任何运动检测的持续时间 = 3")
    elif _same(_v, "4"):
        parts.append("任何运动检测的持续时间 = 4")
    else:
        parts.append("任何运动检测的持续时间 = " + _one(_v))
    # Slow motion：开关量，if/else 分支
    _v = _get(values, "Slow motion")
    if _v is None:
        parts.append("当触发慢速运动中断时使能中断 = 关")
    elif _on(_v):
        parts.append("当触发慢速运动中断时使能中断 = 开")
    else:
        parts.append("当触发慢速运动中断时使能中断 = 关")
    # Flat detection：要填值或数据，取实例值或占位符
    _v = _get(values, "Flat detection")
    if _v in (None, ''):
        parts.append("当触发平面检测中断时使能中断 = -1")
    else:
        parts.append("当触发平面检测中断时使能中断 = " + _one(_v))
    # Theta threshold (0.7 ° to 44.8 ° )：要填值或数据，取实例值或占位符
    _v = _get(values, "Theta threshold (0.7 ° to 44.8 ° )")
    if _v not in (None, ''):
        parts.append("检测平面检测中断的 Theta 阈值 5 = " + _one(_v))
    # Data ready：开关量，if/else 分支
    _v = _get(values, "Data ready")
    if _v is None:
        parts.append("数据就绪时启用中断 = 关")
    elif _on(_v):
        parts.append("数据就绪时启用中断 = 开")
    else:
        parts.append("数据就绪时启用中断 = 关")

