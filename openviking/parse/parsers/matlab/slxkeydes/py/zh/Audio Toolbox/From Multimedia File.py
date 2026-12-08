# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Sources/From_Multimedia_File.md
"""块描述：From Multimedia File（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "From Multimedia File"
TITLE = "From Multimedia File"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Sources/From_Multimedia_File.md",
    "Computer Vision Toolbox/Sources/From_Multimedia_File.md",
    "DSP System Toolbox/Sources/From_Multimedia_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从多媒体文件流式传输"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "From Multimedia File 模块从多媒体文件中读取音频采样、视频帧或二者，并生成具有以下数据类型和幅值范围之一的信号。 该模块将文件中的数据导入 Simulink® 模型。 注意 此模块支持针对具有可用文件 I/O 的主机进行代码生成。不能将此模块与 Simulink Desktop Real-Time™ 软件一起使用，因为该产品不支持文件 I/O。此模块生成的代码依赖于预编译库文件。有关详细信息，请参阅代码生成。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "output", "彩色图像或视频帧 array"),
    ("I", "output", "灰度图像或视频帧 matrix"),
    ("R", "output", "图像或视频帧的红色分量 matrix"),
    ("G", "output", "图像或视频帧的绿色分量 matrix"),
    ("B", "output", "图像或视频帧的蓝色分量 matrix"),
    ("Y", "output", "图像或视频帧的亮度分量 matrix"),
    ("Cb", "output", "图像或视频帧的蓝色差色度分量 matrix"),
    ("Cr", "output", "图像或视频帧的红色差色度分量 matrix"),
    ("Audio", "output", "音频信号 vector | matrix"),
    ("EOF", "output", "文件末尾指示符 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "多媒体文件名称", "value", "speech_dft.mp3"),
    ("Inherit sample time from file", "Inherit sample time from file", "从文件继承采样时间", "toggle", "on"),
    ("Desired sample time", "Desired sample time", "模块采样时间", "value", "1/30"),
    ("Number of times to play file", "Number of times to play file", "播放多媒体文件的次数", "value", "inf"),
    ("Read range", "Read range", "音频样本范围", "value", "[1 Inf]"),
    ("Output end-of-file indicator", "Output end-of-file indicator", "文件末尾指示符", "toggle", "off"),
    ("Multimedia outputs", "Multimedia outputs", "媒体类型", "choice", "Audio only"),
    ("Samples per audio channel", "Samples per audio channel", "每个音频通道的样本数", "value", "1024"),
    ("Output color format", "Output color format", "视频颜色格式", "choice", "RGB"),
    ("Image signal", "Image signal", "RGB 视频的输出端口配置", "choice", "One multidimensional signal"),
    ("Audio output data type", "Audio output data type", "音频输出数据类型", "choice", "double"),
    ("Video output data type", "Video output data type", "视频输出数据类型", "value", "single"),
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
    # File name：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v in (None, ''):
        parts.append("多媒体文件名称 = speech_dft.mp3")
    else:
        parts.append("多媒体文件名称 = " + _one(_v))
    # Inherit sample time from file：开关量，if/else 分支
    _v = _get(values, "Inherit sample time from file")
    if _v is None:
        parts.append("从文件继承采样时间 = 开")
    elif _on(_v):
        parts.append("从文件继承采样时间 = 开")
    else:
        parts.append("从文件继承采样时间 = 关")
    # Desired sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Desired sample time")
    if _v in (None, ''):
        parts.append("模块采样时间 = 1/30")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Number of times to play file：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of times to play file")
    if _v in (None, ''):
        parts.append("播放多媒体文件的次数 = inf")
    else:
        parts.append("播放多媒体文件的次数 = " + _one(_v))
    # Read range：要填值或数据，取实例值或占位符
    _v = _get(values, "Read range")
    if _v in (None, ''):
        parts.append("音频样本范围 = [1 Inf]")
    else:
        parts.append("音频样本范围 = " + _one(_v))
    # Output end-of-file indicator：开关量，if/else 分支
    _v = _get(values, "Output end-of-file indicator")
    if _v is None:
        parts.append("文件末尾指示符 = 关")
    elif _on(_v):
        parts.append("文件末尾指示符 = 开")
    else:
        parts.append("文件末尾指示符 = 关")
    # Multimedia outputs：选择量，按文档取值分支
    _v = _get(values, "Multimedia outputs")
    if _v is None:
        parts.append("媒体类型 = Audio only")
    elif _same(_v, "Audio only"):
        parts.append("媒体类型 = Audio only")
    elif _same(_v, "Video and audio"):
        parts.append("媒体类型 = Video and audio")
    elif _same(_v, "Video only"):
        parts.append("媒体类型 = Video only")
    else:
        parts.append("媒体类型 = " + _one(_v))
    # Samples per audio channel：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per audio channel")
    if _v in (None, ''):
        parts.append("每个音频通道的样本数 = 1024")
    else:
        parts.append("每个音频通道的样本数 = " + _one(_v))
    # Output color format：选择量，按文档取值分支
    _v = _get(values, "Output color format")
    if _v is None:
        parts.append("视频颜色格式 = RGB")
    elif _same(_v, "RGB"):
        parts.append("视频颜色格式 = RGB")
    elif _same(_v, "Intensity"):
        parts.append("视频颜色格式 = Intensity")
    elif _same(_v, "YCbCr 4:2:2"):
        parts.append("视频颜色格式 = YCbCr 4:2:2")
    else:
        parts.append("视频颜色格式 = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("RGB 视频的输出端口配置 = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("RGB 视频的输出端口配置 = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("RGB 视频的输出端口配置 = Separate color signals")
    elif _same(_v, "Simulink image signal"):
        parts.append("RGB 视频的输出端口配置 = Simulink image signal")
    else:
        parts.append("RGB 视频的输出端口配置 = " + _one(_v))
    # Audio output data type：选择量，按文档取值分支
    _v = _get(values, "Audio output data type")
    if _v is None:
        parts.append("音频输出数据类型 = double")
    elif _same(_v, "double"):
        parts.append("音频输出数据类型 = double")
    elif _same(_v, "single"):
        parts.append("音频输出数据类型 = single")
    elif _same(_v, "int16"):
        parts.append("音频输出数据类型 = int16")
    elif _same(_v, "uint8"):
        parts.append("音频输出数据类型 = uint8")
    else:
        parts.append("音频输出数据类型 = " + _one(_v))
    # Video output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Video output data type")
    if _v in (None, ''):
        parts.append("视频输出数据类型 = single")
    else:
        parts.append("视频输出数据类型 = " + _one(_v))

