# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Ultrasonic_Array.md
"""块描述：Simulation 3D Ultrasonic Array（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Ultrasonic Array"
TITLE = "Simulation 3D Ultrasonic Array"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Ultrasonic_Array.md",
    "Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Ultrasonic_Array.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Ultrasonic sensor model with tunable acoustic parameters in 3D simulation environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Ultrasonic Array block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "output", "Object detections Simulink bus containing MATLAB ® structure"),
    ("Has object", "output", "Flag indicating whether any detectable object is present in the sensor field-of-view true | false"),
    ("Has range", "output", "Flag indicating whether range measurement is possible for any object present in the sensor field-of-view true | false"),
    ("Range", "output", "Distance measurement to the closest object nonnegative scalar"),
    ("Translation", "output", "Sensor location real-valued 1-by-3 vector"),
    ("Rotation", "output", "Sensor orientation real-valued 1-by-3 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor identifier", "Sensor identifier", "Unique sensor identifier", "value", "1"),
    ("Parent name", "Parent name", "Name of parent vehicle Scene", "choice", "Origin"),
    ("Mounting location", "Mounting location", "Sensor mounting location", "value", "Origin"),
    ("Specify offset", "Specify offset", "Specify offset from mounting location", "toggle", "off"),
    ("Relative translation [X, Y, Z] (m)", "Relative translation [X, Y, Z] (m)", "Translation offset relative to mounting location", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw] (deg)", "Relative rotation [Roll, Pitch, Yaw] (deg)", "Rotational offset relative to mounting location", "value", "[0, 0, 0]"),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Relative mounting locations (m)", "Relative mounting locations (m)", "Relative mounting locations of individual sensors in the ultrasonic array", "value", "[[0, -0.67, 0]; [0, -0.22, 0]; [0, 0.22, 0]; [0, 0.67, 0]]"),
    ("Relative mounting rotations (deg)", "Relative mounting rotations (deg)", "Relative mounting rotations of individual sensors in the ultrasonic array", "value", "zeros(4,3)"),
    ("Horizontal Field of view (deg)", "Horizontal Field of view (deg)", "Horizontal field of view of ultrasonic array", "value", "70"),
    ("Vertical field of view (deg)", "Vertical field of view (deg)", "Vertical field of view of ultrasonic array", "value", "35"),
    ("Detection ranges (m)", "Detection ranges (m)", "Detection range vector of ultrasonic array", "value", "(m) [0.03 0.15 5.5]"),
    ("Acoustic frequency (kHz)", "Acoustic frequency (kHz)", "Frequency of sound waves used by all sensor emitters in ultrasonic array", "value", "50"),
    ("Sampling frequency (kHz)", "Sampling frequency (kHz)", "Sampling frequency of all sensor receivers in ultrasonic array", "value", "500"),
    ("Pulse width (s)", "Pulse width (s)", "Pulse width of ultrasonic waves used by all sensors in ultrasonic array", "value", "1e-6"),
    ("Gain", "Gain", "Vector gain for sound signal used by sensors in ultrasonic array", "value", "[1, 0]"),
    ("Sound speed (m/s)", "Sound speed (m/s)", "Speed of sound in environment", "value", "330"),
    ("Use bus output", "Use bus output", "Select to output signals together as bus signal", "toggle", "on"),
    ("Output location (m) and orientation (rad)", "Output location (m) and orientation (rad)", "Output location and orientation of sensor", "toggle", "off"),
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
    # Sensor identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor identifier")
    if _v in (None, ''):
        parts.append("Unique sensor identifier = 1")
    else:
        parts.append("Unique sensor identifier = " + _one(_v))
    # Parent name：选择量，按文档取值分支
    _v = _get(values, "Parent name")
    if _v is None:
        parts.append("Name of parent vehicle Scene = Origin")
    elif _same(_v, "Origin"):
        parts.append("Name of parent vehicle Scene = Origin")
    elif _same(_v, "vehicle name"):
        parts.append("Name of parent vehicle Scene = vehicle name")
    else:
        parts.append("Name of parent vehicle Scene = " + _one(_v))
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v in (None, ''):
        parts.append("Sensor mounting location = Origin")
    else:
        parts.append("Sensor mounting location = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("Specify offset from mounting location = off")
    elif _on(_v):
        parts.append("Specify offset from mounting location = on")
    else:
        parts.append("Specify offset from mounting location = off")
    # Relative translation [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("Translation offset relative to mounting location = [0, 0, 0]")
    else:
        parts.append("Translation offset relative to mounting location = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Rotational offset relative to mounting location = [0, 0, 0]")
    else:
        parts.append("Rotational offset relative to mounting location = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Relative mounting locations (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative mounting locations (m)")
    if _v in (None, ''):
        parts.append("Relative mounting locations of individual sensors in the ultrasonic array = [[0, -0.67, 0]; [0, -0.22, 0]; [0, 0.22, 0]; [0, 0.67, 0]]")
    else:
        parts.append("Relative mounting locations of individual sensors in the ultrasonic array = " + _one(_v))
    # Relative mounting rotations (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative mounting rotations (deg)")
    if _v in (None, ''):
        parts.append("Relative mounting rotations of individual sensors in the ultrasonic array = zeros(4,3)")
    else:
        parts.append("Relative mounting rotations of individual sensors in the ultrasonic array = " + _one(_v))
    # Horizontal Field of view (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal Field of view (deg)")
    if _v in (None, ''):
        parts.append("Horizontal field of view of ultrasonic array = 70")
    else:
        parts.append("Horizontal field of view of ultrasonic array = " + _one(_v))
    # Vertical field of view (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical field of view (deg)")
    if _v in (None, ''):
        parts.append("Vertical field of view of ultrasonic array = 35")
    else:
        parts.append("Vertical field of view of ultrasonic array = " + _one(_v))
    # Detection ranges (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection ranges (m)")
    if _v in (None, ''):
        parts.append("Detection range vector of ultrasonic array = (m) [0.03 0.15 5.5]")
    else:
        parts.append("Detection range vector of ultrasonic array = " + _one(_v))
    # Acoustic frequency (kHz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Acoustic frequency (kHz)")
    if _v in (None, ''):
        parts.append("Frequency of sound waves used by all sensor emitters in ultrasonic array = 50")
    else:
        parts.append("Frequency of sound waves used by all sensor emitters in ultrasonic array = " + _one(_v))
    # Sampling frequency (kHz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampling frequency (kHz)")
    if _v in (None, ''):
        parts.append("Sampling frequency of all sensor receivers in ultrasonic array = 500")
    else:
        parts.append("Sampling frequency of all sensor receivers in ultrasonic array = " + _one(_v))
    # Pulse width (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse width (s)")
    if _v in (None, ''):
        parts.append("Pulse width of ultrasonic waves used by all sensors in ultrasonic array = 1e-6")
    else:
        parts.append("Pulse width of ultrasonic waves used by all sensors in ultrasonic array = " + _one(_v))
    # Gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain")
    if _v in (None, ''):
        parts.append("Vector gain for sound signal used by sensors in ultrasonic array = [1, 0]")
    else:
        parts.append("Vector gain for sound signal used by sensors in ultrasonic array = " + _one(_v))
    # Sound speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sound speed (m/s)")
    if _v in (None, ''):
        parts.append("Speed of sound in environment = 330")
    else:
        parts.append("Speed of sound in environment = " + _one(_v))
    # Use bus output：开关量，if/else 分支
    _v = _get(values, "Use bus output")
    if _v is None:
        parts.append("Select to output signals together as bus signal = on")
    elif _on(_v):
        parts.append("Select to output signals together as bus signal = on")
    else:
        parts.append("Select to output signals together as bus signal = off")
    # Output location (m) and orientation (rad)：开关量，if/else 分支
    _v = _get(values, "Output location (m) and orientation (rad)")
    if _v is None:
        parts.append("Output location and orientation of sensor = off")
    elif _on(_v):
        parts.append("Output location and orientation of sensor = on")
    else:
        parts.append("Output location and orientation of sensor = off")

