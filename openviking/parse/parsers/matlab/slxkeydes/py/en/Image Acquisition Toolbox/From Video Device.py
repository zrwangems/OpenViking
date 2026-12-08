# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Image Acquisition Toolbox/From_Video_Device.md
"""块描述：From Video Device（Image Acquisition Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "From Video Device"
TITLE = "From Video Device"
TOOLBOX = "Image Acquisition Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Image Acquisition Toolbox/From_Video_Device.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Capture live image data from image acquisition device"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The From Video Device block lets you capture image and video data streams from image acquisition devices, such as cameras and frame grabbers, in order to bring the image data into a Simulink® model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "Video output signal m -by- n -by-3 matrix"),
    ("R, G, B", "output", "RGB video output signal m -by- n matrix"),
    ("Y, Cb, Cr", "output", "YCbCr video output signal m -by- n matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Device", "Device", "Image acquisition device available devices", "value", None),
    ("Video format", "Video format", "Video formats supported by device available video formats", "value", None),
    ("Video source", "Video source", "Video input sources supported by device available video input sources", "value", None),
    ("Edit properties...", "Edit properties...", "Video source properties button", "action", None),
    ("Enable hardware triggering", "Enable hardware triggering", "Hardware-triggered acquisition", "toggle", "off"),
    ("ROI position", "ROI position", "Region of interest in video image", "choice", "[0, 0, maximum height, maximum width]"),
    ("Output color space", "Output color space", "Video output color space", "choice", "rgb"),
    ("Preview...", "Preview...", "Preview of live video data button", "action", None),
    ("Block sample time", "Block sample time", "Block sampling rate", "choice", "1/30"),
    ("Ports mode", "Ports mode", "Type of video output signal", "choice", "One multidimensional signal"),
    ("Data type", "Data type", "Video output data type", "value", "single"),
    ("Read All Frames", "Read All Frames", "All available image frames captured", "toggle", "off"),
    ("Metadata Output Ports", "Metadata Output Ports", "Kinect ® for Windows ® output ports", "value", None),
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
    # Device：要填值或数据，取实例值或占位符
    _v = _get(values, "Device")
    if _v not in (None, ''):
        parts.append("Image acquisition device available devices = " + _one(_v))
    # Video format：要填值或数据，取实例值或占位符
    _v = _get(values, "Video format")
    if _v not in (None, ''):
        parts.append("Video formats supported by device available video formats = " + _one(_v))
    # Video source：要填值或数据，取实例值或占位符
    _v = _get(values, "Video source")
    if _v not in (None, ''):
        parts.append("Video input sources supported by device available video input sources = " + _one(_v))
    # Edit properties...：按钮型，只有帮助说明
    parts.append("Video source properties")
    # Enable hardware triggering：开关量，if/else 分支
    _v = _get(values, "Enable hardware triggering")
    if _v is None:
        parts.append("Hardware-triggered acquisition = off")
    elif _on(_v):
        parts.append("Hardware-triggered acquisition = on")
    else:
        parts.append("Hardware-triggered acquisition = off")
    # ROI position：选择量，按文档取值分支
    _v = _get(values, "ROI position")
    if _v is None:
        parts.append("Region of interest in video image = [0, 0, maximum height, maximum width]")
    elif _same(_v, "[0, 0, maximum height, maximum width]"):
        parts.append("Region of interest in video image = [0, 0, maximum height, maximum width]")
    elif _same(_v, "[row, column, height, width]"):
        parts.append("Region of interest in video image = [row, column, height, width]")
    else:
        parts.append("Region of interest in video image = " + _one(_v))
    # Output color space：选择量，按文档取值分支
    _v = _get(values, "Output color space")
    if _v is None:
        parts.append("Video output color space = rgb")
    elif _same(_v, "rgb"):
        parts.append("Video output color space = rgb")
    elif _same(_v, "grayscale"):
        parts.append("Video output color space = grayscale")
    elif _same(_v, "YCbCr"):
        parts.append("Video output color space = YCbCr")
    elif _same(_v, "bayer"):
        parts.append("Video output color space = bayer")
    else:
        parts.append("Video output color space = " + _one(_v))
    # Preview...：按钮型，只有帮助说明
    parts.append("Preview of live video data")
    # Block sample time：选择量，按文档取值分支
    _v = _get(values, "Block sample time")
    if _v is None:
        parts.append("Block sampling rate = 1/30")
    elif _same(_v, "1/30"):
        parts.append("Block sampling rate = 1/30")
    elif _same(_v, "numeric"):
        parts.append("Block sampling rate = numeric")
    else:
        parts.append("Block sampling rate = " + _one(_v))
    # Ports mode：选择量，按文档取值分支
    _v = _get(values, "Ports mode")
    if _v is None:
        parts.append("Type of video output signal = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("Type of video output signal = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("Type of video output signal = Separate color signals")
    else:
        parts.append("Type of video output signal = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Video output data type = single")
    else:
        parts.append("Video output data type = " + _one(_v))
    # Read All Frames：开关量，if/else 分支
    _v = _get(values, "Read All Frames")
    if _v is None:
        parts.append("All available image frames captured = off")
    elif _on(_v):
        parts.append("All available image frames captured = on")
    else:
        parts.append("All available image frames captured = off")
    # Metadata Output Ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Metadata Output Ports")
    if _v not in (None, ''):
        parts.append("Kinect ® for Windows ® output ports = " + _one(_v))

