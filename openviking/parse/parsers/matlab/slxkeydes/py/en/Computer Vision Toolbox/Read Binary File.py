# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Sources/Read_Binary_File.md
"""块描述：Read Binary File（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Read Binary File"
TITLE = "Read Binary File"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sources/Read_Binary_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read image from file location"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Image From File block reads an image from a specified file location and imports it to the Simulink® workspace. The input file can contain a binary image, grayscale image, or color image."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "output", "Output image matrix | 3-D array"),
    ("R", "output", "Red color component of image matrix"),
    ("G", "output", "Green color component of image matrix"),
    ("B", "output", "Blue color component of image matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "Input image", "choice", "peppers.png"),
    ("Sample time", "Sample time", "Sample time for block execution", "value", "inf"),
    ("Image signal", "Image signal", "Signal returned by block", "choice", "One multidimensional signal"),
    ("Output port labels", "Output port labels", "Output port labels", "choice", "R"),
    ("Output data type", "Output data type", "Data type of output image inherit from input", "value", "image"),
    ("Signed", "Signed", "Signed fixed-point data type", "toggle", "on"),
    ("Word length", "Word length", "Bits in fixed-point data type", "value", "16"),
    ("Set fraction length in output to", "Set fraction length in output to", "Scaling factor of fixed-point data type", "choice", "User-defined"),
    ("Fractional length", "Fractional length", "Fractional bits", "value", "15"),
    ("User-defined data type", "User-defined data type", "User-defined fixed-point data type", "choice", "uint(8)"),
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
    # File name：选择量，按文档取值分支
    _v = _get(values, "File name")
    if _v is None:
        parts.append("Input image = peppers.png")
    elif _same(_v, "peppers.png"):
        parts.append("Input image = peppers.png")
    elif _same(_v, "file name"):
        parts.append("Input image = file name")
    else:
        parts.append("Input image = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time for block execution = inf")
    else:
        parts.append("Sample time for block execution = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("Signal returned by block = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("Signal returned by block = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("Signal returned by block = Separate color signals")
    else:
        parts.append("Signal returned by block = " + _one(_v))
    # Output port labels：选择量，按文档取值分支
    _v = _get(values, "Output port labels")
    if _v is None:
        parts.append("Output port labels = R")
    elif _same(_v, "R"):
        parts.append("Output port labels = R")
    elif _same(_v, "G"):
        parts.append("Output port labels = G")
    elif _same(_v, "B"):
        parts.append("Output port labels = B")
    elif _same(_v, "port names"):
        parts.append("Output port labels = port names")
    else:
        parts.append("Output port labels = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Data type of output image inherit from input = image")
    else:
        parts.append("Data type of output image inherit from input = " + _one(_v))
    # Signed：开关量，if/else 分支
    _v = _get(values, "Signed")
    if _v is None:
        parts.append("Signed fixed-point data type = on")
    elif _on(_v):
        parts.append("Signed fixed-point data type = on")
    else:
        parts.append("Signed fixed-point data type = off")
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bits in fixed-point data type = 16")
    else:
        parts.append("Bits in fixed-point data type = " + _one(_v))
    # Set fraction length in output to：选择量，按文档取值分支
    _v = _get(values, "Set fraction length in output to")
    if _v is None:
        parts.append("Scaling factor of fixed-point data type = User-defined")
    elif _same(_v, "User-defined"):
        parts.append("Scaling factor of fixed-point data type = User-defined")
    elif _same(_v, "Best precision"):
        parts.append("Scaling factor of fixed-point data type = Best precision")
    else:
        parts.append("Scaling factor of fixed-point data type = " + _one(_v))
    # Fractional length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional length")
    if _v in (None, ''):
        parts.append("Fractional bits = 15")
    else:
        parts.append("Fractional bits = " + _one(_v))
    # User-defined data type：选择量，按文档取值分支
    _v = _get(values, "User-defined data type")
    if _v is None:
        parts.append("User-defined fixed-point data type = uint(8)")
    elif _same(_v, "uint(8)"):
        parts.append("User-defined fixed-point data type = uint(8)")
    elif _same(_v, "User-defined fixed-point data type"):
        parts.append("User-defined fixed-point data type = User-defined fixed-point data type")
    else:
        parts.append("User-defined fixed-point data type = " + _one(_v))

