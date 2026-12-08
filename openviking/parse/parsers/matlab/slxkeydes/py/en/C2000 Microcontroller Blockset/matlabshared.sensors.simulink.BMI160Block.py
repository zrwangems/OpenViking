# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Sensors/BMI160.md
"""块描述：matlabshared.sensors.simulink.BMI160Block（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.BMI160Block"
TITLE = "BMI160"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/BMI160.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure linear acceleration, angular rate, and temperature from BMI160 sensor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The BMI160 block outputs the values of linear acceleration and angular rate along x-, y- and z- axes as measured by the BMI160 sensor connected to TI's C2000™ board. The block also outputs the temperature as read by the BMI160 sensor."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Acceleration", "output", "Linear acceleration measured by BMI160 sensor row vector"),
    ("Angular Rate", "output", "Angular rate measured by BMI160 sensor row vector"),
    ("Magnetic Field", "output", "Magnetic field strength measured by a secondary BMM150 sensor row vector"),
    ("Temperature", "output", "Temperature measured by BMI160 sensor scalar"),
    ("Acceleration Status", "output", "Status of acceleration value 0 | 1"),
    ("Angular Rate Status", "output", "Status of angular rate value 0 | 1"),
    ("Magnetic Field Status", "output", "Status of magnetic field value 0 | 1"),
    ("Interrupt Source", "output", "Status of interrupt source 0 | 1 | -1"),
    ("Tap event Source", "output", "Status of tap event source row vector"),
    ("High g event Source", "output", "Status of high g event source row vector"),
    ("Any motion event Source", "output", "Status of any motion event source row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C module", "I2C module", "Module for communication I2C_A", "value", None),
    ("BMI160 I2C address", "BMI160 I2C address", "I2C address of", "choice", "BMI160 sensor 0x69"),
    ("Enable secondary magnetometer", "Enable secondary magnetometer", "Enable read data from BMM150 connected as a secondary sensor to BMI160", "toggle", "on"),
    ("BMM150 I2C address", "BMM150 I2C address", "I2C address of", "choice", "BMM150 sensor 0x13"),
    ("Acceleration (m/s 2 )", "Acceleration (m/s 2 )", "Set output port for reading acceleration", "toggle", "on"),
    ("Angular rate (rad/s)", "Angular rate (rad/s)", "Set output port for reading angular rate", "toggle", "on"),
    ("Magnetic Field (µT)", "Magnetic Field (µT)", "Set output port for reading magnetic field", "toggle", "on"),
    ("Temperature (℃)", "Temperature (℃)", "Set output port for reading temperature", "toggle", "off"),
    ("Acceleration status", "Acceleration status", "Set output port for obtaining acceleration status", "toggle", "off"),
    ("Angular rate status", "Angular rate status", "Set output port for obtaining angular rate status", "toggle", "off"),
    ("Magnetic Field Status", "Magnetic Field Status", "Set output port for obtaining magnetic field status", "toggle", "off"),
    ("Interrupt source", "Interrupt source", "Set output port for obtaining interrupt source status", "toggle", "off"),
    ("Tap source", "Tap source", "Set output port for obtaining tap event status", "toggle", "off"),
    ("High g source", "High g source", "Set output port for obtaining high g event status", "toggle", "off"),
    ("Any motion source", "Any motion source", "Set output port for obtaining any motion event status", "toggle", "off"),
    ("Data type", "Data type", "Output data type for values from", "choice", "BMI160 sensor single"),
    ("Sample time", "Sample time", "Time interval to read data", "value", "-1"),
    ("Accelerometer range", "Accelerometer range", "Full scale for measuring linear acceleration", "choice", "±2g"),
    ("Accelerometer output data rate", "Accelerometer output data rate", "Rate at which accelerometer data is sampled 12.5", "value", "Hz"),
    ("Enable low pass filter", "Enable low pass filter", "Enable low pass filter to read accelerometer data from BMI160 sensor", "toggle", "off"),
    ("Accelerometer filter mode", "Accelerometer filter mode", "Select the filter mode for low pass filter for accelerometer values", "choice", "Normal"),
    ("Gyroscope range", "Gyroscope range", "Full scale for measuring angular rate 125", "choice", "dps"),
    ("Gyroscope output data rate", "Gyroscope output data rate", "Rate at which gyroscope data is sampled 25", "value", "Hz"),
    ("Gyroscope filter mode", "Gyroscope filter mode", "Select the filter mode for low pass filter for gyroscope values", "choice", "Normal"),
    ("Magnetometer output data rate", "Magnetometer output data rate", "Rate at which magnetometer data is sampled 25", "value", "Hz"),
    ("Single tap", "Single tap", "Enable interrupt when single tap is triggered", "toggle", "off"),
    ("Quiet Time threshold", "Quiet Time threshold", "Quiet time duration 30", "choice", "ms"),
    ("Shock Time threshold", "Shock Time threshold", "Shock time duration 50", "choice", "ms"),
    ("Amplitude threshold", "Amplitude threshold", "Amplitude threshold for detecting a tap 0.1", "value", None),
    ("Interrupt generate pin", "Interrupt generate pin", "Pin to generate single tap interrupt", "choice", "INT1"),
    ("Double tap", "Double tap", "Enable interrupt when double tap is triggered", "toggle", "off"),
    ("Duration Time threshold", "Duration Time threshold", "Time threshold for second tap 50", "value", "ms"),
    ("High g detection", "High g detection", "Enable interrupt when high g detection is triggered", "toggle", "off"),
    ("Time threshold(2.5 ms to 640 ms)", "Time threshold(2.5 ms to 640 ms)", "Time duration for high g detection", "choice", "2.5"),
    ("Any motion", "Any motion", "Enable interrupt when any motion interrupt is triggered", "toggle", "off"),
    ("Time threshold", "Time threshold", "Time duration for any motion detection", "choice", "1"),
    ("Slow motion", "Slow motion", "Enable interrupt when slow motion interrupt is triggered", "toggle", "off"),
    ("Flat detection", "Flat detection", "Enable interrupt when flat detection interrupt is triggered", "value", "-1"),
    ("Theta threshold (0.7 ° to 44.8 ° )", "Theta threshold (0.7 ° to 44.8 ° )", "Theta threshold for detecting flat detection interrupt 5", "value", None),
    ("Data ready", "Data ready", "Enable interrupt when data is ready", "toggle", "off"),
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
        parts.append("Module for communication I2C_A = " + _one(_v))
    # BMI160 I2C address：选择量，按文档取值分支
    _v = _get(values, "BMI160 I2C address")
    if _v is None:
        parts.append("I2C address of = BMI160 sensor 0x69")
    elif _same(_v, "BMI160 sensor 0x69"):
        parts.append("I2C address of = BMI160 sensor 0x69")
    elif _same(_v, "0x68"):
        parts.append("I2C address of = 0x68")
    else:
        parts.append("I2C address of = " + _one(_v))
    # Enable secondary magnetometer：开关量，if/else 分支
    _v = _get(values, "Enable secondary magnetometer")
    if _v is None:
        parts.append("Enable read data from BMM150 connected as a secondary sensor to BMI160 = on")
    elif _on(_v):
        parts.append("Enable read data from BMM150 connected as a secondary sensor to BMI160 = on")
    else:
        parts.append("Enable read data from BMM150 connected as a secondary sensor to BMI160 = off")
    # BMM150 I2C address：选择量，按文档取值分支
    _v = _get(values, "BMM150 I2C address")
    if _v is None:
        parts.append("I2C address of = BMM150 sensor 0x13")
    elif _same(_v, "BMM150 sensor 0x13"):
        parts.append("I2C address of = BMM150 sensor 0x13")
    elif _same(_v, "0x10"):
        parts.append("I2C address of = 0x10")
    elif _same(_v, "0x11"):
        parts.append("I2C address of = 0x11")
    elif _same(_v, "0x12"):
        parts.append("I2C address of = 0x12")
    else:
        parts.append("I2C address of = " + _one(_v))
    # Acceleration (m/s 2 )：开关量，if/else 分支
    _v = _get(values, "Acceleration (m/s 2 )")
    if _v is None:
        parts.append("Set output port for reading acceleration = on")
    elif _on(_v):
        parts.append("Set output port for reading acceleration = on")
    else:
        parts.append("Set output port for reading acceleration = off")
    # Angular rate (rad/s)：开关量，if/else 分支
    _v = _get(values, "Angular rate (rad/s)")
    if _v is None:
        parts.append("Set output port for reading angular rate = on")
    elif _on(_v):
        parts.append("Set output port for reading angular rate = on")
    else:
        parts.append("Set output port for reading angular rate = off")
    # Magnetic Field (µT)：开关量，if/else 分支
    _v = _get(values, "Magnetic Field (µT)")
    if _v is None:
        parts.append("Set output port for reading magnetic field = on")
    elif _on(_v):
        parts.append("Set output port for reading magnetic field = on")
    else:
        parts.append("Set output port for reading magnetic field = off")
    # Temperature (℃)：开关量，if/else 分支
    _v = _get(values, "Temperature (℃)")
    if _v is None:
        parts.append("Set output port for reading temperature = off")
    elif _on(_v):
        parts.append("Set output port for reading temperature = on")
    else:
        parts.append("Set output port for reading temperature = off")
    # Acceleration status：开关量，if/else 分支
    _v = _get(values, "Acceleration status")
    if _v is None:
        parts.append("Set output port for obtaining acceleration status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining acceleration status = on")
    else:
        parts.append("Set output port for obtaining acceleration status = off")
    # Angular rate status：开关量，if/else 分支
    _v = _get(values, "Angular rate status")
    if _v is None:
        parts.append("Set output port for obtaining angular rate status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining angular rate status = on")
    else:
        parts.append("Set output port for obtaining angular rate status = off")
    # Magnetic Field Status：开关量，if/else 分支
    _v = _get(values, "Magnetic Field Status")
    if _v is None:
        parts.append("Set output port for obtaining magnetic field status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining magnetic field status = on")
    else:
        parts.append("Set output port for obtaining magnetic field status = off")
    # Interrupt source：开关量，if/else 分支
    _v = _get(values, "Interrupt source")
    if _v is None:
        parts.append("Set output port for obtaining interrupt source status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining interrupt source status = on")
    else:
        parts.append("Set output port for obtaining interrupt source status = off")
    # Tap source：开关量，if/else 分支
    _v = _get(values, "Tap source")
    if _v is None:
        parts.append("Set output port for obtaining tap event status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining tap event status = on")
    else:
        parts.append("Set output port for obtaining tap event status = off")
    # High g source：开关量，if/else 分支
    _v = _get(values, "High g source")
    if _v is None:
        parts.append("Set output port for obtaining high g event status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining high g event status = on")
    else:
        parts.append("Set output port for obtaining high g event status = off")
    # Any motion source：开关量，if/else 分支
    _v = _get(values, "Any motion source")
    if _v is None:
        parts.append("Set output port for obtaining any motion event status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining any motion event status = on")
    else:
        parts.append("Set output port for obtaining any motion event status = off")
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Output data type for values from = BMI160 sensor single")
    elif _same(_v, "BMI160 sensor single"):
        parts.append("Output data type for values from = BMI160 sensor single")
    elif _same(_v, "double"):
        parts.append("Output data type for values from = double")
    else:
        parts.append("Output data type for values from = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Time interval to read data = -1")
    else:
        parts.append("Time interval to read data = " + _one(_v))
    # Accelerometer range：选择量，按文档取值分支
    _v = _get(values, "Accelerometer range")
    if _v is None:
        parts.append("Full scale for measuring linear acceleration = ±2g")
    elif _same(_v, "±2g"):
        parts.append("Full scale for measuring linear acceleration = ±2g")
    elif _same(_v, "±4g"):
        parts.append("Full scale for measuring linear acceleration = ±4g")
    elif _same(_v, "±8g"):
        parts.append("Full scale for measuring linear acceleration = ±8g")
    elif _same(_v, "±16g"):
        parts.append("Full scale for measuring linear acceleration = ±16g")
    else:
        parts.append("Full scale for measuring linear acceleration = " + _one(_v))
    # Accelerometer output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer output data rate")
    if _v in (None, ''):
        parts.append("Rate at which accelerometer data is sampled 12.5 = Hz")
    else:
        parts.append("Rate at which accelerometer data is sampled 12.5 = " + _one(_v))
    # Enable low pass filter：开关量，if/else 分支
    _v = _get(values, "Enable low pass filter")
    if _v is None:
        parts.append("Enable low pass filter to read accelerometer data from BMI160 sensor = off")
    elif _on(_v):
        parts.append("Enable low pass filter to read accelerometer data from BMI160 sensor = on")
    else:
        parts.append("Enable low pass filter to read accelerometer data from BMI160 sensor = off")
    # Accelerometer filter mode：选择量，按文档取值分支
    _v = _get(values, "Accelerometer filter mode")
    if _v is None:
        parts.append("Select the filter mode for low pass filter for accelerometer values = Normal")
    elif _same(_v, "Normal"):
        parts.append("Select the filter mode for low pass filter for accelerometer values = Normal")
    elif _same(_v, "OSR2"):
        parts.append("Select the filter mode for low pass filter for accelerometer values = OSR2")
    elif _same(_v, "OSR4"):
        parts.append("Select the filter mode for low pass filter for accelerometer values = OSR4")
    else:
        parts.append("Select the filter mode for low pass filter for accelerometer values = " + _one(_v))
    # Gyroscope range：选择量，按文档取值分支
    _v = _get(values, "Gyroscope range")
    if _v is None:
        parts.append("Full scale for measuring angular rate 125 = dps")
    elif _same(_v, "dps"):
        parts.append("Full scale for measuring angular rate 125 = dps")
    elif _same(_v, "250 dps"):
        parts.append("Full scale for measuring angular rate 125 = 250 dps")
    elif _same(_v, "500 dps"):
        parts.append("Full scale for measuring angular rate 125 = 500 dps")
    elif _same(_v, "1000 dps"):
        parts.append("Full scale for measuring angular rate 125 = 1000 dps")
    elif _same(_v, "2000 dps"):
        parts.append("Full scale for measuring angular rate 125 = 2000 dps")
    else:
        parts.append("Full scale for measuring angular rate 125 = " + _one(_v))
    # Gyroscope output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyroscope output data rate")
    if _v in (None, ''):
        parts.append("Rate at which gyroscope data is sampled 25 = Hz")
    else:
        parts.append("Rate at which gyroscope data is sampled 25 = " + _one(_v))
    # Gyroscope filter mode：选择量，按文档取值分支
    _v = _get(values, "Gyroscope filter mode")
    if _v is None:
        parts.append("Select the filter mode for low pass filter for gyroscope values = Normal")
    elif _same(_v, "Normal"):
        parts.append("Select the filter mode for low pass filter for gyroscope values = Normal")
    elif _same(_v, "OSR2"):
        parts.append("Select the filter mode for low pass filter for gyroscope values = OSR2")
    elif _same(_v, "OSR4"):
        parts.append("Select the filter mode for low pass filter for gyroscope values = OSR4")
    else:
        parts.append("Select the filter mode for low pass filter for gyroscope values = " + _one(_v))
    # Magnetometer output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetometer output data rate")
    if _v in (None, ''):
        parts.append("Rate at which magnetometer data is sampled 25 = Hz")
    else:
        parts.append("Rate at which magnetometer data is sampled 25 = " + _one(_v))
    # Single tap：开关量，if/else 分支
    _v = _get(values, "Single tap")
    if _v is None:
        parts.append("Enable interrupt when single tap is triggered = off")
    elif _on(_v):
        parts.append("Enable interrupt when single tap is triggered = on")
    else:
        parts.append("Enable interrupt when single tap is triggered = off")
    # Quiet Time threshold：选择量，按文档取值分支
    _v = _get(values, "Quiet Time threshold")
    if _v is None:
        parts.append("Quiet time duration 30 = ms")
    elif _same(_v, "ms"):
        parts.append("Quiet time duration 30 = ms")
    elif _same(_v, "20 ms"):
        parts.append("Quiet time duration 30 = 20 ms")
    else:
        parts.append("Quiet time duration 30 = " + _one(_v))
    # Shock Time threshold：选择量，按文档取值分支
    _v = _get(values, "Shock Time threshold")
    if _v is None:
        parts.append("Shock time duration 50 = ms")
    elif _same(_v, "ms"):
        parts.append("Shock time duration 50 = ms")
    elif _same(_v, "75 ms"):
        parts.append("Shock time duration 50 = 75 ms")
    else:
        parts.append("Shock time duration 50 = " + _one(_v))
    # Amplitude threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude threshold")
    if _v not in (None, ''):
        parts.append("Amplitude threshold for detecting a tap 0.1 = " + _one(_v))
    # Interrupt generate pin：选择量，按文档取值分支
    _v = _get(values, "Interrupt generate pin")
    if _v is None:
        parts.append("Pin to generate single tap interrupt = INT1")
    elif _same(_v, "INT1"):
        parts.append("Pin to generate single tap interrupt = INT1")
    elif _same(_v, "INT2"):
        parts.append("Pin to generate single tap interrupt = INT2")
    else:
        parts.append("Pin to generate single tap interrupt = " + _one(_v))
    # Double tap：开关量，if/else 分支
    _v = _get(values, "Double tap")
    if _v is None:
        parts.append("Enable interrupt when double tap is triggered = off")
    elif _on(_v):
        parts.append("Enable interrupt when double tap is triggered = on")
    else:
        parts.append("Enable interrupt when double tap is triggered = off")
    # Duration Time threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Duration Time threshold")
    if _v in (None, ''):
        parts.append("Time threshold for second tap 50 = ms")
    else:
        parts.append("Time threshold for second tap 50 = " + _one(_v))
    # High g detection：开关量，if/else 分支
    _v = _get(values, "High g detection")
    if _v is None:
        parts.append("Enable interrupt when high g detection is triggered = off")
    elif _on(_v):
        parts.append("Enable interrupt when high g detection is triggered = on")
    else:
        parts.append("Enable interrupt when high g detection is triggered = off")
    # Time threshold(2.5 ms to 640 ms)：选择量，按文档取值分支
    _v = _get(values, "Time threshold(2.5 ms to 640 ms)")
    if _v is None:
        parts.append("Time duration for high g detection = 2.5")
    elif _same(_v, "2.5"):
        parts.append("Time duration for high g detection = 2.5")
    else:
        parts.append("Time duration for high g detection = " + _one(_v))
    # Any motion：开关量，if/else 分支
    _v = _get(values, "Any motion")
    if _v is None:
        parts.append("Enable interrupt when any motion interrupt is triggered = off")
    elif _on(_v):
        parts.append("Enable interrupt when any motion interrupt is triggered = on")
    else:
        parts.append("Enable interrupt when any motion interrupt is triggered = off")
    # Time threshold：选择量，按文档取值分支
    _v = _get(values, "Time threshold")
    if _v is None:
        parts.append("Time duration for any motion detection = 1")
    elif _same(_v, "1"):
        parts.append("Time duration for any motion detection = 1")
    elif _same(_v, "2"):
        parts.append("Time duration for any motion detection = 2")
    elif _same(_v, "3"):
        parts.append("Time duration for any motion detection = 3")
    elif _same(_v, "4"):
        parts.append("Time duration for any motion detection = 4")
    else:
        parts.append("Time duration for any motion detection = " + _one(_v))
    # Slow motion：开关量，if/else 分支
    _v = _get(values, "Slow motion")
    if _v is None:
        parts.append("Enable interrupt when slow motion interrupt is triggered = off")
    elif _on(_v):
        parts.append("Enable interrupt when slow motion interrupt is triggered = on")
    else:
        parts.append("Enable interrupt when slow motion interrupt is triggered = off")
    # Flat detection：要填值或数据，取实例值或占位符
    _v = _get(values, "Flat detection")
    if _v in (None, ''):
        parts.append("Enable interrupt when flat detection interrupt is triggered = -1")
    else:
        parts.append("Enable interrupt when flat detection interrupt is triggered = " + _one(_v))
    # Theta threshold (0.7 ° to 44.8 ° )：要填值或数据，取实例值或占位符
    _v = _get(values, "Theta threshold (0.7 ° to 44.8 ° )")
    if _v not in (None, ''):
        parts.append("Theta threshold for detecting flat detection interrupt 5 = " + _one(_v))
    # Data ready：开关量，if/else 分支
    _v = _get(values, "Data ready")
    if _v is None:
        parts.append("Enable interrupt when data is ready = off")
    elif _on(_v):
        parts.append("Enable interrupt when data is ready = on")
    else:
        parts.append("Enable interrupt when data is ready = off")

