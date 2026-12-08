# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Image Acquisition Toolbox/From_Video_Device.md
"""块描述：From Video Device（Image Acquisition Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "From Video Device"
TITLE = "From Video Device"
TOOLBOX = "Image Acquisition Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Image Acquisition Toolbox/From_Video_Device.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从图像采集设备捕获实时图像数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "From Video Device 模块可用于从图像采集设备（例如相机和帧捕获器）捕获图像和视频数据流，以便将图像数据引入 Simulink® 模型。该模块还可用于直接在 Simulink 中配置和预览采集。 From Video Device 模块会打开、初始化、配置并控制采集设备。该模块仅在模型执行开始时打开、初始化和配置一次。选中 Read All Frames 选项后，该模块会将传入的图像帧排队到 FIFO（先进先出）缓冲区中，并在每个仿真时间步提供一个图像帧。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "视频输出信号 m -by- n -by-3 matrix"),
    ("R, G, B", "output", "RGB 视频输出信号 m -by- n matrix"),
    ("Y, Cb, Cr", "output", "YCbCr 视频输出信号 m -by- n matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Device", "Device", "图像采集设备 available devices", "value", None),
    ("Video format", "Video format", "设备支持的视频格式 available video formats", "value", None),
    ("Video source", "Video source", "设备支持的视频输入源 available video input sources", "value", None),
    ("Edit properties...", "Edit properties...", "视频源属性 button", "action", None),
    ("Enable hardware triggering", "Enable hardware triggering", "硬件触发采集", "toggle", "off"),
    ("ROI position", "ROI position", "视频图像中的感兴趣区域", "choice", "[0, 0, maximum height, maximum width]"),
    ("Output color space", "Output color space", "视频输出颜色空间", "choice", "rgb"),
    ("Preview...", "Preview...", "实时视频数据预览 button", "action", None),
    ("Block sample time", "Block sample time", "模块采样率", "choice", "1/30"),
    ("Ports mode", "Ports mode", "视频输出信号类型", "choice", "One multidimensional signal"),
    ("Data type", "Data type", "视频输出数据类型", "value", "single"),
    ("Read All Frames", "Read All Frames", "捕获所有可用的图像帧", "toggle", "off"),
    ("Metadata Output Ports", "Metadata Output Ports", "Kinect ® for Windows ® 输出端口", "value", None),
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
        parts.append("图像采集设备 available devices = " + _one(_v))
    # Video format：要填值或数据，取实例值或占位符
    _v = _get(values, "Video format")
    if _v not in (None, ''):
        parts.append("设备支持的视频格式 available video formats = " + _one(_v))
    # Video source：要填值或数据，取实例值或占位符
    _v = _get(values, "Video source")
    if _v not in (None, ''):
        parts.append("设备支持的视频输入源 available video input sources = " + _one(_v))
    # Edit properties...：按钮型，只有帮助说明
    parts.append("视频源属性")
    # Enable hardware triggering：开关量，if/else 分支
    _v = _get(values, "Enable hardware triggering")
    if _v is None:
        parts.append("硬件触发采集 = 关")
    elif _on(_v):
        parts.append("硬件触发采集 = 开")
    else:
        parts.append("硬件触发采集 = 关")
    # ROI position：选择量，按文档取值分支
    _v = _get(values, "ROI position")
    if _v is None:
        parts.append("视频图像中的感兴趣区域 = [0, 0, maximum height, maximum width]")
    elif _same(_v, "[0, 0, maximum height, maximum width]"):
        parts.append("视频图像中的感兴趣区域 = [0, 0, maximum height, maximum width]")
    elif _same(_v, "[row, column, height, width]"):
        parts.append("视频图像中的感兴趣区域 = [row, column, height, width]")
    else:
        parts.append("视频图像中的感兴趣区域 = " + _one(_v))
    # Output color space：选择量，按文档取值分支
    _v = _get(values, "Output color space")
    if _v is None:
        parts.append("视频输出颜色空间 = rgb")
    elif _same(_v, "rgb"):
        parts.append("视频输出颜色空间 = rgb")
    elif _same(_v, "grayscale"):
        parts.append("视频输出颜色空间 = grayscale")
    elif _same(_v, "YCbCr"):
        parts.append("视频输出颜色空间 = YCbCr")
    elif _same(_v, "bayer"):
        parts.append("视频输出颜色空间 = bayer")
    else:
        parts.append("视频输出颜色空间 = " + _one(_v))
    # Preview...：按钮型，只有帮助说明
    parts.append("实时视频数据预览")
    # Block sample time：选择量，按文档取值分支
    _v = _get(values, "Block sample time")
    if _v is None:
        parts.append("模块采样率 = 1/30")
    elif _same(_v, "1/30"):
        parts.append("模块采样率 = 1/30")
    elif _same(_v, "numeric"):
        parts.append("模块采样率 = numeric")
    else:
        parts.append("模块采样率 = " + _one(_v))
    # Ports mode：选择量，按文档取值分支
    _v = _get(values, "Ports mode")
    if _v is None:
        parts.append("视频输出信号类型 = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("视频输出信号类型 = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("视频输出信号类型 = Separate color signals")
    else:
        parts.append("视频输出信号类型 = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("视频输出数据类型 = single")
    else:
        parts.append("视频输出数据类型 = " + _one(_v))
    # Read All Frames：开关量，if/else 分支
    _v = _get(values, "Read All Frames")
    if _v is None:
        parts.append("捕获所有可用的图像帧 = 关")
    elif _on(_v):
        parts.append("捕获所有可用的图像帧 = 开")
    else:
        parts.append("捕获所有可用的图像帧 = 关")
    # Metadata Output Ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Metadata Output Ports")
    if _v not in (None, ''):
        parts.append("Kinect ® for Windows ® 输出端口 = " + _one(_v))

