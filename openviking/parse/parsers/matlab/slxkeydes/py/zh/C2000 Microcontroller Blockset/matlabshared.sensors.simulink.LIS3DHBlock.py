# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Sensors/LIS3DH.md
"""块描述：matlabshared.sensors.simulink.LIS3DHBlock（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.LIS3DHBlock"
TITLE = "LIS3DH"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/LIS3DH.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 LIS3DH 传感器测量线性加速度、电压和温度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "LIS3DH Accelerometer Sensor 模块使用与 C2000 板连接的 LIS3DH 加速度计传感器，测量线性加速度、传感器外部输入引脚（ADC1、ADC2 和 ADC3）上的电压以及温度。 该模块还提供启用高通滤波器、FIFO 和 FIFO 中断的选项。如果选择 Generate data ready interrupt，则会生成中断。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Acceleration", "output", "加速度计测量的沿各轴的加速度 vector"),
    ("ADC1 Voltage", "output", "外部引脚 ADC1 上的电压 vector"),
    ("ADC2 Voltage", "output", "外部引脚 ADC2 上的电压 vector"),
    ("ADC3 Voltage", "output", "外部引脚 ADC3 上的电压 vector"),
    ("Temperature", "output", "LIS3DH 传感器测量的温度 scalar"),
    ("Accelration Status", "output", "加速度测量的状态 2 | 0 | 1"),
    ("Samples pending", "output", "待处理样本数 scalar"),
    ("Click status [X,Y,Z]", "output", "单击检测状态 0 | 1"),
    ("Inertial wake-up status [X,Y,Z]", "output", "惯性唤醒中断的状态 0 | 1"),
    ("Free-fall status", "output", "自由落体的状态 0 | 1"),
    ("6D position status [X, -X, Y, -Y, Z, -Z]", "output", "6D 位置的状态 0 | 1"),
    ("6D movement status [X, -X, Y, -Y, Z, -Z]", "output", "6D 运动状态 0 | 1"),
    ("4D position status [X, -X, Y, -Y]", "output", "4D 位置状态 0 | 1"),
    ("4D movement status [X, -X, Y, -Y]", "output", "4D 运动状态 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C Module", "I2C Module", "用于 I2C 通信的特定模块 I2C_A", "value", None),
    ("I2C address", "I2C address", "用于与传感器外设通信的", "choice", "0x18"),
    ("Acceleration (m/s 2 )", "Acceleration (m/s 2 )", "设置用于读取加速度的输出端口", "toggle", "on"),
    ("ADC3 input", "ADC3 input", "选择用于读取温度或电压的输出端口", "choice", "None"),
    ("Voltage (external input at ADC1)", "Voltage (external input at ADC1)", "选择用于读取电压的输出端口", "toggle", "off"),
    ("Voltage (external input at ADC2)", "Voltage (external input at ADC2)", "选择用于读取电压的输出端口", "toggle", "off"),
    ("Acceleration data ready status", "Acceleration data ready status", "设置用于获取加速度状态的输出端口", "toggle", "on"),
    ("Accelerometer resolution", "Accelerometer resolution", "数据寄存器位分辨率", "choice", "12bit"),
    ("Accelerometer output data rate (Hz)", "Accelerometer output data rate (Hz)", "加速度计数据的采样速率 400", "value", "Hz"),
    ("Accelerometer range", "Accelerometer range", "测量线性加速度的满量程", "choice", "±2g"),
    ("Enable FIFO", "Enable FIFO", "启用要读取的样本数", "toggle", "off"),
    ("Number of samples to read from FIFO (1-32)", "Number of samples to read from FIFO (1-32)", "要读取的样本数 2", "value", None),
    ("Generate FIFO overrun interrupt on INT1 pin", "Generate FIFO overrun interrupt on INT1 pin", "FIFO 缓冲区已满时生成中断", "toggle", "off"),
    ("Enable high pass filter", "Enable high pass filter", "启用加速度计数据的高通滤波器", "toggle", "off"),
    ("HPF cutoff frequency (Hz)", "HPF cutoff frequency (Hz)", "高通滤波器带宽 100", "choice", "Hz"),
    ("Generate data ready interrupt on INT1 pin", "Generate data ready interrupt on INT1 pin", "数据就绪时生成中断", "toggle", "off"),
    ("Data type", "Data type", "lis3dh 传感器值的输出数据类型", "choice", "single"),
    ("Sample time", "Sample time", "读取数据的时间间隔", "value", "-1"),
    ("Enable click detection", "Enable click detection", "启用点击检测的选项", "toggle", "off"),
    ("Type", "Type", "选择要检测的点击类型", "choice", "Single click"),
    ("Threshold (m/s 2 )", "Threshold (m/s 2 )", "检测单击或双击的阈值 1.5", "value", None),
    ("Time limit (s)", "Time limit (s)", "时间限制持续时间", "value", "0.3"),
    ("Time latency (s)", "Time latency (s)", "时间延迟持续时间", "value", "0.3"),
    ("Time window (s)", "Time window (s)", "时间窗口持续时间", "value", "0.3"),
    ("X axis", "X axis", "X 轴中的点击检测", "toggle", "on"),
    ("Y axis", "Y axis", "Y 轴中的点击检测", "toggle", "on"),
    ("Z axis", "Z axis", "Z 轴中的点击检测", "toggle", "off"),
    ("Generate click interrupt", "Generate click interrupt", "检测到点击时生成中断", "toggle", "off"),
    ("Interrupt pin", "Interrupt pin", "用于生成点击中断的引脚", "choice", "INT1"),
    ("Click status", "Click status", "设置用于获取点击检测状态的输出端口", "toggle", "off"),
    ("Configurable detections", "Configurable detections", "设置可配置检测的数量", "choice", "0"),
    ("Detect", "Detect", "选择中断", "choice", "Inertial wake-up"),
    ("-X axis", "-X axis", "-X 轴上的中断检测", "toggle", "off"),
    ("-Y axis", "-Y axis", "-Y 轴上的中断检测", "toggle", "off"),
    ("-Z axis", "-Z axis", "-Z 轴上的中断检测", "toggle", "off"),
    ("Threshold (m/s 2", "Threshold (m/s 2", "用于检测所选可配置检测的加速度阈值 1.5", "value", None),
    ("Duration (s)", "Duration (s)", "时间限制持续时间", "value", "0.3"),
    ("Generate interrupt", "Generate interrupt", "生成中断", "toggle", "off"),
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
    # I2C Module：要填值或数据，取实例值或占位符
    _v = _get(values, "I2C Module")
    if _v not in (None, ''):
        parts.append("用于 I2C 通信的特定模块 I2C_A = " + _one(_v))
    # I2C address：选择量，按文档取值分支
    _v = _get(values, "I2C address")
    if _v is None:
        parts.append("用于与传感器外设通信的 = I2C 地址 0x18")
    elif _same(_v, "0x18"):
        parts.append("用于与传感器外设通信的 = I2C 地址 0x18")
    elif _same(_v, "0x19"):
        parts.append("用于与传感器外设通信的 = 0x19")
    else:
        parts.append("用于与传感器外设通信的 = " + _one(_v))
    # Acceleration (m/s 2 )：开关量，if/else 分支
    _v = _get(values, "Acceleration (m/s 2 )")
    if _v is None:
        parts.append("设置用于读取加速度的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取加速度的输出端口 = 开")
    else:
        parts.append("设置用于读取加速度的输出端口 = 关")
    # ADC3 input：选择量，按文档取值分支
    _v = _get(values, "ADC3 input")
    if _v is None:
        parts.append("选择用于读取温度或电压的输出端口 = None")
    elif _same(_v, "None"):
        parts.append("选择用于读取温度或电压的输出端口 = None")
    elif _same(_v, "Temperature"):
        parts.append("选择用于读取温度或电压的输出端口 = Temperature")
    elif _same(_v, "Voltage (external input)"):
        parts.append("选择用于读取温度或电压的输出端口 = Voltage (external input)")
    else:
        parts.append("选择用于读取温度或电压的输出端口 = " + _one(_v))
    # Voltage (external input at ADC1)：开关量，if/else 分支
    _v = _get(values, "Voltage (external input at ADC1)")
    if _v is None:
        parts.append("选择用于读取电压的输出端口 = 关")
    elif _on(_v):
        parts.append("选择用于读取电压的输出端口 = 开")
    else:
        parts.append("选择用于读取电压的输出端口 = 关")
    # Voltage (external input at ADC2)：开关量，if/else 分支
    _v = _get(values, "Voltage (external input at ADC2)")
    if _v is None:
        parts.append("选择用于读取电压的输出端口 = 关")
    elif _on(_v):
        parts.append("选择用于读取电压的输出端口 = 开")
    else:
        parts.append("选择用于读取电压的输出端口 = 关")
    # Acceleration data ready status：开关量，if/else 分支
    _v = _get(values, "Acceleration data ready status")
    if _v is None:
        parts.append("设置用于获取加速度状态的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于获取加速度状态的输出端口 = 开")
    else:
        parts.append("设置用于获取加速度状态的输出端口 = 关")
    # Accelerometer resolution：选择量，按文档取值分支
    _v = _get(values, "Accelerometer resolution")
    if _v is None:
        parts.append("数据寄存器位分辨率 = 12bit")
    elif _same(_v, "12bit"):
        parts.append("数据寄存器位分辨率 = 12bit")
    elif _same(_v, "10bit"):
        parts.append("数据寄存器位分辨率 = 10bit")
    elif _same(_v, "8bit"):
        parts.append("数据寄存器位分辨率 = 8bit")
    else:
        parts.append("数据寄存器位分辨率 = " + _one(_v))
    # Accelerometer output data rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer output data rate (Hz)")
    if _v in (None, ''):
        parts.append("加速度计数据的采样速率 400 = Hz")
    else:
        parts.append("加速度计数据的采样速率 400 = " + _one(_v))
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
    # Enable FIFO：开关量，if/else 分支
    _v = _get(values, "Enable FIFO")
    if _v is None:
        parts.append("启用要读取的样本数 = 关")
    elif _on(_v):
        parts.append("启用要读取的样本数 = 开")
    else:
        parts.append("启用要读取的样本数 = 关")
    # Number of samples to read from FIFO (1-32)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to read from FIFO (1-32)")
    if _v not in (None, ''):
        parts.append("要读取的样本数 2 = " + _one(_v))
    # Generate FIFO overrun interrupt on INT1 pin：开关量，if/else 分支
    _v = _get(values, "Generate FIFO overrun interrupt on INT1 pin")
    if _v is None:
        parts.append("FIFO 缓冲区已满时生成中断 = 关")
    elif _on(_v):
        parts.append("FIFO 缓冲区已满时生成中断 = 开")
    else:
        parts.append("FIFO 缓冲区已满时生成中断 = 关")
    # Enable high pass filter：开关量，if/else 分支
    _v = _get(values, "Enable high pass filter")
    if _v is None:
        parts.append("启用加速度计数据的高通滤波器 = 关")
    elif _on(_v):
        parts.append("启用加速度计数据的高通滤波器 = 开")
    else:
        parts.append("启用加速度计数据的高通滤波器 = 关")
    # HPF cutoff frequency (Hz)：选择量，按文档取值分支
    _v = _get(values, "HPF cutoff frequency (Hz)")
    if _v is None:
        parts.append("高通滤波器带宽 100 = Hz")
    elif _same(_v, "Hz"):
        parts.append("高通滤波器带宽 100 = Hz")
    elif _same(_v, "12 Hz"):
        parts.append("高通滤波器带宽 100 = 12 Hz")
    elif _same(_v, "25 Hz"):
        parts.append("高通滤波器带宽 100 = 25 Hz")
    elif _same(_v, "50 Hz"):
        parts.append("高通滤波器带宽 100 = 50 Hz")
    else:
        parts.append("高通滤波器带宽 100 = " + _one(_v))
    # Generate data ready interrupt on INT1 pin：开关量，if/else 分支
    _v = _get(values, "Generate data ready interrupt on INT1 pin")
    if _v is None:
        parts.append("数据就绪时生成中断 = 关")
    elif _on(_v):
        parts.append("数据就绪时生成中断 = 开")
    else:
        parts.append("数据就绪时生成中断 = 关")
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("lis3dh 传感器值的输出数据类型 = single")
    elif _same(_v, "single"):
        parts.append("lis3dh 传感器值的输出数据类型 = single")
    elif _same(_v, "double"):
        parts.append("lis3dh 传感器值的输出数据类型 = double")
    elif _same(_v, "int16"):
        parts.append("lis3dh 传感器值的输出数据类型 = int16")
    else:
        parts.append("lis3dh 传感器值的输出数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("读取数据的时间间隔 = -1")
    else:
        parts.append("读取数据的时间间隔 = " + _one(_v))
    # Enable click detection：开关量，if/else 分支
    _v = _get(values, "Enable click detection")
    if _v is None:
        parts.append("启用点击检测的选项 = 关")
    elif _on(_v):
        parts.append("启用点击检测的选项 = 开")
    else:
        parts.append("启用点击检测的选项 = 关")
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("选择要检测的点击类型 = Single click")
    elif _same(_v, "Single click"):
        parts.append("选择要检测的点击类型 = Single click")
    elif _same(_v, "Double click"):
        parts.append("选择要检测的点击类型 = Double click")
    else:
        parts.append("选择要检测的点击类型 = " + _one(_v))
    # Threshold (m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold (m/s 2 )")
    if _v not in (None, ''):
        parts.append("检测单击或双击的阈值 1.5 = " + _one(_v))
    # Time limit (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time limit (s)")
    if _v in (None, ''):
        parts.append("时间限制持续时间 = 0.3")
    else:
        parts.append("时间限制持续时间 = " + _one(_v))
    # Time latency (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time latency (s)")
    if _v in (None, ''):
        parts.append("时间延迟持续时间 = 0.3")
    else:
        parts.append("时间延迟持续时间 = " + _one(_v))
    # Time window (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time window (s)")
    if _v in (None, ''):
        parts.append("时间窗口持续时间 = 0.3")
    else:
        parts.append("时间窗口持续时间 = " + _one(_v))
    # X axis：开关量，if/else 分支
    _v = _get(values, "X axis")
    if _v is None:
        parts.append("X 轴中的点击检测 = 开")
    elif _on(_v):
        parts.append("X 轴中的点击检测 = 开")
    else:
        parts.append("X 轴中的点击检测 = 关")
    # Y axis：开关量，if/else 分支
    _v = _get(values, "Y axis")
    if _v is None:
        parts.append("Y 轴中的点击检测 = 开")
    elif _on(_v):
        parts.append("Y 轴中的点击检测 = 开")
    else:
        parts.append("Y 轴中的点击检测 = 关")
    # Z axis：开关量，if/else 分支
    _v = _get(values, "Z axis")
    if _v is None:
        parts.append("Z 轴中的点击检测 = 关")
    elif _on(_v):
        parts.append("Z 轴中的点击检测 = 开")
    else:
        parts.append("Z 轴中的点击检测 = 关")
    # Generate click interrupt：开关量，if/else 分支
    _v = _get(values, "Generate click interrupt")
    if _v is None:
        parts.append("检测到点击时生成中断 = 关")
    elif _on(_v):
        parts.append("检测到点击时生成中断 = 开")
    else:
        parts.append("检测到点击时生成中断 = 关")
    # Interrupt pin：选择量，按文档取值分支
    _v = _get(values, "Interrupt pin")
    if _v is None:
        parts.append("用于生成点击中断的引脚 = INT1")
    elif _same(_v, "INT1"):
        parts.append("用于生成点击中断的引脚 = INT1")
    elif _same(_v, "INT2"):
        parts.append("用于生成点击中断的引脚 = INT2")
    else:
        parts.append("用于生成点击中断的引脚 = " + _one(_v))
    # Click status：开关量，if/else 分支
    _v = _get(values, "Click status")
    if _v is None:
        parts.append("设置用于获取点击检测状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取点击检测状态的输出端口 = 开")
    else:
        parts.append("设置用于获取点击检测状态的输出端口 = 关")
    # Configurable detections：选择量，按文档取值分支
    _v = _get(values, "Configurable detections")
    if _v is None:
        parts.append("设置可配置检测的数量 = 0")
    elif _same(_v, "0"):
        parts.append("设置可配置检测的数量 = 0")
    elif _same(_v, "1"):
        parts.append("设置可配置检测的数量 = 1")
    elif _same(_v, "2"):
        parts.append("设置可配置检测的数量 = 2")
    else:
        parts.append("设置可配置检测的数量 = " + _one(_v))
    # Detect：选择量，按文档取值分支
    _v = _get(values, "Detect")
    if _v is None:
        parts.append("选择中断 = Inertial wake-up")
    elif _same(_v, "Inertial wake-up"):
        parts.append("选择中断 = Inertial wake-up")
    elif _same(_v, "Free-fall"):
        parts.append("选择中断 = Free-fall")
    elif _same(_v, "6D position"):
        parts.append("选择中断 = 6D position")
    elif _same(_v, "6D movement"):
        parts.append("选择中断 = 6D movement")
    elif _same(_v, "4D position"):
        parts.append("选择中断 = 4D position")
    elif _same(_v, "4D movement"):
        parts.append("选择中断 = 4D movement")
    else:
        parts.append("选择中断 = " + _one(_v))
    # -X axis：开关量，if/else 分支
    _v = _get(values, "-X axis")
    if _v is None:
        parts.append("-X 轴上的中断检测 = 关")
    elif _on(_v):
        parts.append("-X 轴上的中断检测 = 开")
    else:
        parts.append("-X 轴上的中断检测 = 关")
    # -Y axis：开关量，if/else 分支
    _v = _get(values, "-Y axis")
    if _v is None:
        parts.append("-Y 轴上的中断检测 = 关")
    elif _on(_v):
        parts.append("-Y 轴上的中断检测 = 开")
    else:
        parts.append("-Y 轴上的中断检测 = 关")
    # -Z axis：开关量，if/else 分支
    _v = _get(values, "-Z axis")
    if _v is None:
        parts.append("-Z 轴上的中断检测 = 关")
    elif _on(_v):
        parts.append("-Z 轴上的中断检测 = 开")
    else:
        parts.append("-Z 轴上的中断检测 = 关")
    # Threshold (m/s 2：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold (m/s 2")
    if _v not in (None, ''):
        parts.append("用于检测所选可配置检测的加速度阈值 1.5 = " + _one(_v))
    # Duration (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Duration (s)")
    if _v in (None, ''):
        parts.append("时间限制持续时间 = 0.3")
    else:
        parts.append("时间限制持续时间 = " + _one(_v))
    # Generate interrupt：开关量，if/else 分支
    _v = _get(values, "Generate interrupt")
    if _v is None:
        parts.append("生成中断 = 关")
    elif _on(_v):
        parts.append("生成中断 = 开")
    else:
        parts.append("生成中断 = 关")

