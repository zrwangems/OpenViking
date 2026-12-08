# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Sensors/LIS3DH.md
"""块描述：matlabshared.sensors.simulink.LIS3DHBlock（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.LIS3DHBlock"
TITLE = "LIS3DH"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/LIS3DH.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure linear acceleration, voltage, and temperature from LIS3DH sensor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The LIS3DH Accelerometer Sensor block measures linear acceleration, voltages on external input pins (ADC1, ADC2 and ADC3) of the sensor, and temperature using the LIS3DH Accelerometer sensor interfaced with the C2000 board."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Acceleration", "output", "Acceleration along each axis as measured by accelerometer vector"),
    ("ADC1 Voltage", "output", "Voltage on external pin ADC1 vector"),
    ("ADC2 Voltage", "output", "Voltage on external pin ADC2 vector"),
    ("ADC3 Voltage", "output", "Voltage on external pin ADC3 vector"),
    ("Temperature", "output", "Temperature measured by LIS3DH sensor scalar"),
    ("Accelration Status", "output", "Status of acceleration measurement 2 | 0 | 1"),
    ("Samples pending", "output", "Number of pending samples scalar"),
    ("Click status [X,Y,Z]", "output", "Click detection status 0 | 1"),
    ("Inertial wake-up status [X,Y,Z]", "output", "Status of inertial wake-up interrupt 0 | 1"),
    ("Free-fall status", "output", "Status of free-fall 0 | 1"),
    ("6D position status [X, -X, Y, -Y, Z, -Z]", "output", "Status of 6D position 0 | 1"),
    ("6D movement status [X, -X, Y, -Y, Z, -Z]", "output", "Status of 6D movement 0 | 1"),
    ("4D position status [X, -X, Y, -Y]", "output", "Status of 4D position 0 | 1"),
    ("4D movement status [X, -X, Y, -Y]", "output", "Status of 4D movement 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C Module", "I2C Module", "Specific module used for I2C communication I2C_A", "value", None),
    ("I2C address", "I2C address", "I2C addresses to communicate with sensor peripherals", "choice", "0x18"),
    ("Acceleration (m/s 2 )", "Acceleration (m/s 2 )", "Set output port for reading acceleration", "toggle", "on"),
    ("ADC3 input", "ADC3 input", "Select output port for reading temperature or voltage", "choice", "None"),
    ("Voltage (external input at ADC1)", "Voltage (external input at ADC1)", "Select output port for reading voltage", "toggle", "off"),
    ("Voltage (external input at ADC2)", "Voltage (external input at ADC2)", "Select output port for reading voltage", "toggle", "off"),
    ("Acceleration data ready status", "Acceleration data ready status", "Set output port for obtaining acceleration status", "toggle", "on"),
    ("Accelerometer resolution", "Accelerometer resolution", "Data register bit resolution", "choice", "12bit"),
    ("Accelerometer output data rate (Hz)", "Accelerometer output data rate (Hz)", "Rate at which accelerometer data is sampled 400", "value", "Hz"),
    ("Accelerometer range", "Accelerometer range", "Full scale for measuring linear acceleration", "choice", "±2g"),
    ("Enable FIFO", "Enable FIFO", "Enable number of samples to read", "toggle", "off"),
    ("Number of samples to read from FIFO (1-32)", "Number of samples to read from FIFO (1-32)", "Number of samples to read 2", "value", None),
    ("Generate FIFO overrun interrupt on INT1 pin", "Generate FIFO overrun interrupt on INT1 pin", "Generate interrupt when FIFO buffer is full", "toggle", "off"),
    ("Enable high pass filter", "Enable high pass filter", "Enable high pass filter for accelerometer data", "toggle", "off"),
    ("HPF cutoff frequency (Hz)", "HPF cutoff frequency (Hz)", "Bandwidth of high pass filter 100", "choice", "Hz"),
    ("Generate data ready interrupt on INT1 pin", "Generate data ready interrupt on INT1 pin", "Generate interrupt when data is ready", "toggle", "off"),
    ("Data type", "Data type", "Output data type for values from lis3dh sensor", "choice", "single"),
    ("Sample time", "Sample time", "Time interval to read data", "value", "-1"),
    ("Enable click detection", "Enable click detection", "Option for enabling click detection", "toggle", "off"),
    ("Type", "Type", "Select type of click to be detected", "choice", "Single click"),
    ("Threshold (m/s 2 )", "Threshold (m/s 2 )", "Threshold for detecting single or double click 1.5", "value", None),
    ("Time limit (s)", "Time limit (s)", "Time limit duration", "value", "0.3"),
    ("Time latency (s)", "Time latency (s)", "Time latency duration", "value", "0.3"),
    ("Time window (s)", "Time window (s)", "Time window duration", "value", "0.3"),
    ("X axis", "X axis", "Click detection in X axis", "toggle", "on"),
    ("Y axis", "Y axis", "Click detection in Y axis", "toggle", "on"),
    ("Z axis", "Z axis", "Click detection in Z axis", "toggle", "off"),
    ("Generate click interrupt", "Generate click interrupt", "Generate interrupt when click is detected", "toggle", "off"),
    ("Interrupt pin", "Interrupt pin", "Pin to generate click interrupt", "choice", "INT1"),
    ("Click status", "Click status", "Set output port for obtaining click detection status", "toggle", "off"),
    ("Configurable detections", "Configurable detections", "Set number of configurable detections", "choice", "0"),
    ("Detect", "Detect", "Select interrupt", "choice", "Inertial wake-up"),
    ("-X axis", "-X axis", "Interrupt detection in -X axis", "toggle", "off"),
    ("-Y axis", "-Y axis", "Interrupt detection in -Y axis", "toggle", "off"),
    ("-Z axis", "-Z axis", "Interrupt detection in -Z axis", "toggle", "off"),
    ("Threshold (m/s 2", "Threshold (m/s 2", "Acceleration threshold for detecting the selected configurable detection 1.5", "value", None),
    ("Duration (s)", "Duration (s)", "Time limit duration", "value", "0.3"),
    ("Generate interrupt", "Generate interrupt", "Generate interrupt", "toggle", "off"),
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
        parts.append("Specific module used for I2C communication I2C_A = " + _one(_v))
    # I2C address：选择量，按文档取值分支
    _v = _get(values, "I2C address")
    if _v is None:
        parts.append("I2C addresses to communicate with sensor peripherals = 0x18")
    elif _same(_v, "0x18"):
        parts.append("I2C addresses to communicate with sensor peripherals = 0x18")
    elif _same(_v, "0x19"):
        parts.append("I2C addresses to communicate with sensor peripherals = 0x19")
    else:
        parts.append("I2C addresses to communicate with sensor peripherals = " + _one(_v))
    # Acceleration (m/s 2 )：开关量，if/else 分支
    _v = _get(values, "Acceleration (m/s 2 )")
    if _v is None:
        parts.append("Set output port for reading acceleration = on")
    elif _on(_v):
        parts.append("Set output port for reading acceleration = on")
    else:
        parts.append("Set output port for reading acceleration = off")
    # ADC3 input：选择量，按文档取值分支
    _v = _get(values, "ADC3 input")
    if _v is None:
        parts.append("Select output port for reading temperature or voltage = None")
    elif _same(_v, "None"):
        parts.append("Select output port for reading temperature or voltage = None")
    elif _same(_v, "Temperature"):
        parts.append("Select output port for reading temperature or voltage = Temperature")
    elif _same(_v, "Voltage (external input)"):
        parts.append("Select output port for reading temperature or voltage = Voltage (external input)")
    else:
        parts.append("Select output port for reading temperature or voltage = " + _one(_v))
    # Voltage (external input at ADC1)：开关量，if/else 分支
    _v = _get(values, "Voltage (external input at ADC1)")
    if _v is None:
        parts.append("Select output port for reading voltage = off")
    elif _on(_v):
        parts.append("Select output port for reading voltage = on")
    else:
        parts.append("Select output port for reading voltage = off")
    # Voltage (external input at ADC2)：开关量，if/else 分支
    _v = _get(values, "Voltage (external input at ADC2)")
    if _v is None:
        parts.append("Select output port for reading voltage = off")
    elif _on(_v):
        parts.append("Select output port for reading voltage = on")
    else:
        parts.append("Select output port for reading voltage = off")
    # Acceleration data ready status：开关量，if/else 分支
    _v = _get(values, "Acceleration data ready status")
    if _v is None:
        parts.append("Set output port for obtaining acceleration status = on")
    elif _on(_v):
        parts.append("Set output port for obtaining acceleration status = on")
    else:
        parts.append("Set output port for obtaining acceleration status = off")
    # Accelerometer resolution：选择量，按文档取值分支
    _v = _get(values, "Accelerometer resolution")
    if _v is None:
        parts.append("Data register bit resolution = 12bit")
    elif _same(_v, "12bit"):
        parts.append("Data register bit resolution = 12bit")
    elif _same(_v, "10bit"):
        parts.append("Data register bit resolution = 10bit")
    elif _same(_v, "8bit"):
        parts.append("Data register bit resolution = 8bit")
    else:
        parts.append("Data register bit resolution = " + _one(_v))
    # Accelerometer output data rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer output data rate (Hz)")
    if _v in (None, ''):
        parts.append("Rate at which accelerometer data is sampled 400 = Hz")
    else:
        parts.append("Rate at which accelerometer data is sampled 400 = " + _one(_v))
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
    # Enable FIFO：开关量，if/else 分支
    _v = _get(values, "Enable FIFO")
    if _v is None:
        parts.append("Enable number of samples to read = off")
    elif _on(_v):
        parts.append("Enable number of samples to read = on")
    else:
        parts.append("Enable number of samples to read = off")
    # Number of samples to read from FIFO (1-32)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to read from FIFO (1-32)")
    if _v not in (None, ''):
        parts.append("Number of samples to read 2 = " + _one(_v))
    # Generate FIFO overrun interrupt on INT1 pin：开关量，if/else 分支
    _v = _get(values, "Generate FIFO overrun interrupt on INT1 pin")
    if _v is None:
        parts.append("Generate interrupt when FIFO buffer is full = off")
    elif _on(_v):
        parts.append("Generate interrupt when FIFO buffer is full = on")
    else:
        parts.append("Generate interrupt when FIFO buffer is full = off")
    # Enable high pass filter：开关量，if/else 分支
    _v = _get(values, "Enable high pass filter")
    if _v is None:
        parts.append("Enable high pass filter for accelerometer data = off")
    elif _on(_v):
        parts.append("Enable high pass filter for accelerometer data = on")
    else:
        parts.append("Enable high pass filter for accelerometer data = off")
    # HPF cutoff frequency (Hz)：选择量，按文档取值分支
    _v = _get(values, "HPF cutoff frequency (Hz)")
    if _v is None:
        parts.append("Bandwidth of high pass filter 100 = Hz")
    elif _same(_v, "Hz"):
        parts.append("Bandwidth of high pass filter 100 = Hz")
    elif _same(_v, "12 Hz"):
        parts.append("Bandwidth of high pass filter 100 = 12 Hz")
    elif _same(_v, "25 Hz"):
        parts.append("Bandwidth of high pass filter 100 = 25 Hz")
    elif _same(_v, "50 Hz"):
        parts.append("Bandwidth of high pass filter 100 = 50 Hz")
    else:
        parts.append("Bandwidth of high pass filter 100 = " + _one(_v))
    # Generate data ready interrupt on INT1 pin：开关量，if/else 分支
    _v = _get(values, "Generate data ready interrupt on INT1 pin")
    if _v is None:
        parts.append("Generate interrupt when data is ready = off")
    elif _on(_v):
        parts.append("Generate interrupt when data is ready = on")
    else:
        parts.append("Generate interrupt when data is ready = off")
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Output data type for values from lis3dh sensor = single")
    elif _same(_v, "single"):
        parts.append("Output data type for values from lis3dh sensor = single")
    elif _same(_v, "double"):
        parts.append("Output data type for values from lis3dh sensor = double")
    elif _same(_v, "int16"):
        parts.append("Output data type for values from lis3dh sensor = int16")
    else:
        parts.append("Output data type for values from lis3dh sensor = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Time interval to read data = -1")
    else:
        parts.append("Time interval to read data = " + _one(_v))
    # Enable click detection：开关量，if/else 分支
    _v = _get(values, "Enable click detection")
    if _v is None:
        parts.append("Option for enabling click detection = off")
    elif _on(_v):
        parts.append("Option for enabling click detection = on")
    else:
        parts.append("Option for enabling click detection = off")
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Select type of click to be detected = Single click")
    elif _same(_v, "Single click"):
        parts.append("Select type of click to be detected = Single click")
    elif _same(_v, "Double click"):
        parts.append("Select type of click to be detected = Double click")
    else:
        parts.append("Select type of click to be detected = " + _one(_v))
    # Threshold (m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold (m/s 2 )")
    if _v not in (None, ''):
        parts.append("Threshold for detecting single or double click 1.5 = " + _one(_v))
    # Time limit (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time limit (s)")
    if _v in (None, ''):
        parts.append("Time limit duration = 0.3")
    else:
        parts.append("Time limit duration = " + _one(_v))
    # Time latency (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time latency (s)")
    if _v in (None, ''):
        parts.append("Time latency duration = 0.3")
    else:
        parts.append("Time latency duration = " + _one(_v))
    # Time window (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time window (s)")
    if _v in (None, ''):
        parts.append("Time window duration = 0.3")
    else:
        parts.append("Time window duration = " + _one(_v))
    # X axis：开关量，if/else 分支
    _v = _get(values, "X axis")
    if _v is None:
        parts.append("Click detection in X axis = on")
    elif _on(_v):
        parts.append("Click detection in X axis = on")
    else:
        parts.append("Click detection in X axis = off")
    # Y axis：开关量，if/else 分支
    _v = _get(values, "Y axis")
    if _v is None:
        parts.append("Click detection in Y axis = on")
    elif _on(_v):
        parts.append("Click detection in Y axis = on")
    else:
        parts.append("Click detection in Y axis = off")
    # Z axis：开关量，if/else 分支
    _v = _get(values, "Z axis")
    if _v is None:
        parts.append("Click detection in Z axis = off")
    elif _on(_v):
        parts.append("Click detection in Z axis = on")
    else:
        parts.append("Click detection in Z axis = off")
    # Generate click interrupt：开关量，if/else 分支
    _v = _get(values, "Generate click interrupt")
    if _v is None:
        parts.append("Generate interrupt when click is detected = off")
    elif _on(_v):
        parts.append("Generate interrupt when click is detected = on")
    else:
        parts.append("Generate interrupt when click is detected = off")
    # Interrupt pin：选择量，按文档取值分支
    _v = _get(values, "Interrupt pin")
    if _v is None:
        parts.append("Pin to generate click interrupt = INT1")
    elif _same(_v, "INT1"):
        parts.append("Pin to generate click interrupt = INT1")
    elif _same(_v, "INT2"):
        parts.append("Pin to generate click interrupt = INT2")
    else:
        parts.append("Pin to generate click interrupt = " + _one(_v))
    # Click status：开关量，if/else 分支
    _v = _get(values, "Click status")
    if _v is None:
        parts.append("Set output port for obtaining click detection status = off")
    elif _on(_v):
        parts.append("Set output port for obtaining click detection status = on")
    else:
        parts.append("Set output port for obtaining click detection status = off")
    # Configurable detections：选择量，按文档取值分支
    _v = _get(values, "Configurable detections")
    if _v is None:
        parts.append("Set number of configurable detections = 0")
    elif _same(_v, "0"):
        parts.append("Set number of configurable detections = 0")
    elif _same(_v, "1"):
        parts.append("Set number of configurable detections = 1")
    elif _same(_v, "2"):
        parts.append("Set number of configurable detections = 2")
    else:
        parts.append("Set number of configurable detections = " + _one(_v))
    # Detect：选择量，按文档取值分支
    _v = _get(values, "Detect")
    if _v is None:
        parts.append("Select interrupt = Inertial wake-up")
    elif _same(_v, "Inertial wake-up"):
        parts.append("Select interrupt = Inertial wake-up")
    elif _same(_v, "Free-fall"):
        parts.append("Select interrupt = Free-fall")
    elif _same(_v, "6D position"):
        parts.append("Select interrupt = 6D position")
    elif _same(_v, "6D movement"):
        parts.append("Select interrupt = 6D movement")
    elif _same(_v, "4D position"):
        parts.append("Select interrupt = 4D position")
    elif _same(_v, "4D movement"):
        parts.append("Select interrupt = 4D movement")
    else:
        parts.append("Select interrupt = " + _one(_v))
    # -X axis：开关量，if/else 分支
    _v = _get(values, "-X axis")
    if _v is None:
        parts.append("Interrupt detection in -X axis = off")
    elif _on(_v):
        parts.append("Interrupt detection in -X axis = on")
    else:
        parts.append("Interrupt detection in -X axis = off")
    # -Y axis：开关量，if/else 分支
    _v = _get(values, "-Y axis")
    if _v is None:
        parts.append("Interrupt detection in -Y axis = off")
    elif _on(_v):
        parts.append("Interrupt detection in -Y axis = on")
    else:
        parts.append("Interrupt detection in -Y axis = off")
    # -Z axis：开关量，if/else 分支
    _v = _get(values, "-Z axis")
    if _v is None:
        parts.append("Interrupt detection in -Z axis = off")
    elif _on(_v):
        parts.append("Interrupt detection in -Z axis = on")
    else:
        parts.append("Interrupt detection in -Z axis = off")
    # Threshold (m/s 2：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold (m/s 2")
    if _v not in (None, ''):
        parts.append("Acceleration threshold for detecting the selected configurable detection 1.5 = " + _one(_v))
    # Duration (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Duration (s)")
    if _v in (None, ''):
        parts.append("Time limit duration = 0.3")
    else:
        parts.append("Time limit duration = " + _one(_v))
    # Generate interrupt：开关量，if/else 分支
    _v = _get(values, "Generate interrupt")
    if _v is None:
        parts.append("Generate interrupt = off")
    elif _on(_v):
        parts.append("Generate interrupt = on")
    else:
        parts.append("Generate interrupt = off")

