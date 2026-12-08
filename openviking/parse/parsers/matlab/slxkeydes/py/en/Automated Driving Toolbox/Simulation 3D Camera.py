# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Camera.md
"""块描述：Simulation 3D Camera（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Camera"
TITLE = "Simulation 3D Camera"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Camera.md",
    "Robotics System Toolbox/Simulation 3D/Simulation_3D_Camera.md",
    "UAV Toolbox/Simulation 3D/Simulation_3D_Camera.md",
    "Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Camera.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Camera sensor model with lens in 3D simulation environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Camera block requires Simulink® 3D Animation™. The Simulation 3D Camera block provides an interface to a camera with a lens in a 3D simulation environment."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Rel Translation", "input", "Relative translation of sensor from mounting point (m) [0 0 0] | real-valued 1-by-3 vector of form [ X Y Z ]"),
    ("Rel Rotation", "input", "Relative rotation of sensor from mounting point (deg) [0 0 0] | real-valued 1-by-3 vector of form [ Roll Pitch Yaw ]"),
    ("Image", "output", "3D output camera image m -by- n -by-3 array of RGB triplet values"),
    ("Depth", "output", "Object depth from 0 m to 1000 m m -by- n array of object depths"),
    ("Labels", "output", "Label identifiers m -by- n array of label identifiers"),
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
    ("Focal length (pixels)", "Focal length (pixels)", "Focal length of camera", "value", "[1109, 1109]"),
    ("Optical center (pixels)", "Optical center (pixels)", "Optical center of camera", "value", "[640, 360]"),
    ("Image size (pixels)", "Image size (pixels)", "Image size produced by camera", "value", "[720, 1280]"),
    ("Radial distortion coefficients", "Radial distortion coefficients", "Radial distortion coefficients", "value", "[0, 0]"),
    ("Tangential distortion coefficients", "Tangential distortion coefficients", "Tangential distortion coefficients", "value", "[0, 0]"),
    ("Axis skew", "Axis skew", "Skew angle of camera axes", "value", "0"),
    ("Visualize field of view", "Visualize field of view", "Option to visualize camera field of view", "toggle", "off"),
    ("Field of view range (m)", "Field of view range (m)", "Visualization range", "value", "61"),
    ("Output depth", "Output depth", "Output depth map", "toggle", "off"),
    ("Output semantic segmentation", "Output semantic segmentation", "Output semantic segmentation map of label IDs", "toggle", "off"),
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
    # Focal length (pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Focal length (pixels)")
    if _v in (None, ''):
        parts.append("Focal length of camera = [1109, 1109]")
    else:
        parts.append("Focal length of camera = " + _one(_v))
    # Optical center (pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Optical center (pixels)")
    if _v in (None, ''):
        parts.append("Optical center of camera = [640, 360]")
    else:
        parts.append("Optical center of camera = " + _one(_v))
    # Image size (pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Image size (pixels)")
    if _v in (None, ''):
        parts.append("Image size produced by camera = [720, 1280]")
    else:
        parts.append("Image size produced by camera = " + _one(_v))
    # Radial distortion coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Radial distortion coefficients")
    if _v in (None, ''):
        parts.append("Radial distortion coefficients = [0, 0]")
    else:
        parts.append("Radial distortion coefficients = " + _one(_v))
    # Tangential distortion coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Tangential distortion coefficients")
    if _v in (None, ''):
        parts.append("Tangential distortion coefficients = [0, 0]")
    else:
        parts.append("Tangential distortion coefficients = " + _one(_v))
    # Axis skew：要填值或数据，取实例值或占位符
    _v = _get(values, "Axis skew")
    if _v in (None, ''):
        parts.append("Skew angle of camera axes = 0")
    else:
        parts.append("Skew angle of camera axes = " + _one(_v))
    # Visualize field of view：开关量，if/else 分支
    _v = _get(values, "Visualize field of view")
    if _v is None:
        parts.append("Option to visualize camera field of view = off")
    elif _on(_v):
        parts.append("Option to visualize camera field of view = on")
    else:
        parts.append("Option to visualize camera field of view = off")
    # Field of view range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field of view range (m)")
    if _v in (None, ''):
        parts.append("Visualization range = 61")
    else:
        parts.append("Visualization range = " + _one(_v))
    # Output depth：开关量，if/else 分支
    _v = _get(values, "Output depth")
    if _v is None:
        parts.append("Output depth map = off")
    elif _on(_v):
        parts.append("Output depth map = on")
    else:
        parts.append("Output depth map = off")
    # Output semantic segmentation：开关量，if/else 分支
    _v = _get(values, "Output semantic segmentation")
    if _v is None:
        parts.append("Output semantic segmentation map of label IDs = off")
    elif _on(_v):
        parts.append("Output semantic segmentation map of label IDs = on")
    else:
        parts.append("Output semantic segmentation map of label IDs = off")
    # Output location (m) and orientation (rad)：开关量，if/else 分支
    _v = _get(values, "Output location (m) and orientation (rad)")
    if _v is None:
        parts.append("Output location and orientation of sensor = off")
    elif _on(_v):
        parts.append("Output location and orientation of sensor = on")
    else:
        parts.append("Output location and orientation of sensor = off")

