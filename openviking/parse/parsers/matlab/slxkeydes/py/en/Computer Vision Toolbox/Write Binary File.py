# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Sinks/Write_Binary_File.md
"""块描述：Write Binary File（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Write Binary File"
TITLE = "Write Binary File"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sinks/Write_Binary_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Write binary video data to file"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Write Binary File block takes the video data from a Simulink® model and exports it to a binary file. This block produces a raw binary file with no header information."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Y'", "input", "Luminance component of input video stream scalar | vector | matrix"),
    ("Cb", "input", "Blue difference component of the input video stream scalar | vector | matrix"),
    ("Cr", "input", "Red difference component of input video stream scalar | vector | matrix"),
    ("A", "input", "Alpha component of input video stream scalar | vector | matrix"),
    ("T", "input", "Transparency component of input video stream scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "Name of the binary file", "choice", "output.bin"),
    ("Video format", "Video format", "Format of the video data", "choice", "Four character codes"),
    ("Four character code", "Four character code", "Format of binary file", "value", "I420"),
    ("Line ordering", "Line ordering", "Binary file fill direction", "choice", "Top line first"),
    ("Bit stream format", "Bit stream format", "Data format of binary file", "choice", "Planar"),
    ("Number of inputs", "Number of inputs", "Number of components in input video stream", "choice", "3"),
    ("Inherit size of components from input data type", "Inherit size of components from input data type", "All components have same number of bits", "toggle", "on"),
    ("Component1", "Component1", "Name of luminance component input port", "choice", "Y'"),
    ("Component2", "Component2", "Name of blue difference component", "choice", "Cb"),
    ("Component3", "Component3", "Name of red difference component", "choice", "Cr"),
    ("Component4", "Component4", "Name of alpha component", "choice", "Alpha"),
    ("Bits1", "Bits1", "Size of luminance component", "choice", "8"),
    ("Bits2", "Bits2", "Size of blue difference component", "choice", "8"),
    ("Bits3", "Bits3", "Size of red difference component", "choice", "8"),
    ("Bits4", "Bits4", "Size of alpha component", "choice", "8"),
    ("Component order in binary file", "Component order in binary file", "Arrangement of components in binary file", "value", "[ 1 2 3 ]"),
    ("Interlaced video", "Interlaced video", "Read video data as interlaced", "toggle", "off"),
    ("Write signed data to output file", "Write signed data to output file", "Write signed data to output binary file", "toggle", "off"),
    ("Byte order in binary file", "Byte order in binary file", "Byte order in output binary file", "choice", "Little endian"),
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
        parts.append("Name of the binary file = output.bin")
    elif _same(_v, "output.bin"):
        parts.append("Name of the binary file = output.bin")
    elif _same(_v, "file name"):
        parts.append("Name of the binary file = file name")
    else:
        parts.append("Name of the binary file = " + _one(_v))
    # Video format：选择量，按文档取值分支
    _v = _get(values, "Video format")
    if _v is None:
        parts.append("Format of the video data = Four character codes")
    elif _same(_v, "Four character codes"):
        parts.append("Format of the video data = Four character codes")
    elif _same(_v, "Custom"):
        parts.append("Format of the video data = Custom")
    else:
        parts.append("Format of the video data = " + _one(_v))
    # Four character code：要填值或数据，取实例值或占位符
    _v = _get(values, "Four character code")
    if _v in (None, ''):
        parts.append("Format of binary file = I420")
    else:
        parts.append("Format of binary file = " + _one(_v))
    # Line ordering：选择量，按文档取值分支
    _v = _get(values, "Line ordering")
    if _v is None:
        parts.append("Binary file fill direction = Top line first")
    elif _same(_v, "Top line first"):
        parts.append("Binary file fill direction = Top line first")
    elif _same(_v, "Bottom line first"):
        parts.append("Binary file fill direction = Bottom line first")
    else:
        parts.append("Binary file fill direction = " + _one(_v))
    # Bit stream format：选择量，按文档取值分支
    _v = _get(values, "Bit stream format")
    if _v is None:
        parts.append("Data format of binary file = Planar")
    elif _same(_v, "Planar"):
        parts.append("Data format of binary file = Planar")
    elif _same(_v, "Packed"):
        parts.append("Data format of binary file = Packed")
    else:
        parts.append("Data format of binary file = " + _one(_v))
    # Number of inputs：选择量，按文档取值分支
    _v = _get(values, "Number of inputs")
    if _v is None:
        parts.append("Number of components in input video stream = 3")
    elif _same(_v, "3"):
        parts.append("Number of components in input video stream = 3")
    elif _same(_v, "1"):
        parts.append("Number of components in input video stream = 1")
    elif _same(_v, "2"):
        parts.append("Number of components in input video stream = 2")
    elif _same(_v, "4"):
        parts.append("Number of components in input video stream = 4")
    else:
        parts.append("Number of components in input video stream = " + _one(_v))
    # Inherit size of components from input data type：开关量，if/else 分支
    _v = _get(values, "Inherit size of components from input data type")
    if _v is None:
        parts.append("All components have same number of bits = on")
    elif _on(_v):
        parts.append("All components have same number of bits = on")
    else:
        parts.append("All components have same number of bits = off")
    # Component1：选择量，按文档取值分支
    _v = _get(values, "Component1")
    if _v is None:
        parts.append("Name of luminance component input port = Y'")
    elif _same(_v, "Y'"):
        parts.append("Name of luminance component input port = Y'")
    elif _same(_v, "component name"):
        parts.append("Name of luminance component input port = component name")
    else:
        parts.append("Name of luminance component input port = " + _one(_v))
    # Component2：选择量，按文档取值分支
    _v = _get(values, "Component2")
    if _v is None:
        parts.append("Name of blue difference component = Cb")
    elif _same(_v, "Cb"):
        parts.append("Name of blue difference component = Cb")
    elif _same(_v, "component name"):
        parts.append("Name of blue difference component = component name")
    else:
        parts.append("Name of blue difference component = " + _one(_v))
    # Component3：选择量，按文档取值分支
    _v = _get(values, "Component3")
    if _v is None:
        parts.append("Name of red difference component = Cr")
    elif _same(_v, "Cr"):
        parts.append("Name of red difference component = Cr")
    elif _same(_v, "component name"):
        parts.append("Name of red difference component = component name")
    else:
        parts.append("Name of red difference component = " + _one(_v))
    # Component4：选择量，按文档取值分支
    _v = _get(values, "Component4")
    if _v is None:
        parts.append("Name of alpha component = Alpha")
    elif _same(_v, "Alpha"):
        parts.append("Name of alpha component = Alpha")
    elif _same(_v, "component name"):
        parts.append("Name of alpha component = component name")
    else:
        parts.append("Name of alpha component = " + _one(_v))
    # Bits1：选择量，按文档取值分支
    _v = _get(values, "Bits1")
    if _v is None:
        parts.append("Size of luminance component = 8")
    elif _same(_v, "8"):
        parts.append("Size of luminance component = 8")
    elif _same(_v, "0"):
        parts.append("Size of luminance component = 0")
    elif _same(_v, "16"):
        parts.append("Size of luminance component = 16")
    elif _same(_v, "24"):
        parts.append("Size of luminance component = 24")
    elif _same(_v, "32"):
        parts.append("Size of luminance component = 32")
    else:
        parts.append("Size of luminance component = " + _one(_v))
    # Bits2：选择量，按文档取值分支
    _v = _get(values, "Bits2")
    if _v is None:
        parts.append("Size of blue difference component = 8")
    elif _same(_v, "8"):
        parts.append("Size of blue difference component = 8")
    elif _same(_v, "0"):
        parts.append("Size of blue difference component = 0")
    elif _same(_v, "16"):
        parts.append("Size of blue difference component = 16")
    elif _same(_v, "24"):
        parts.append("Size of blue difference component = 24")
    elif _same(_v, "32"):
        parts.append("Size of blue difference component = 32")
    else:
        parts.append("Size of blue difference component = " + _one(_v))
    # Bits3：选择量，按文档取值分支
    _v = _get(values, "Bits3")
    if _v is None:
        parts.append("Size of red difference component = 8")
    elif _same(_v, "8"):
        parts.append("Size of red difference component = 8")
    elif _same(_v, "0"):
        parts.append("Size of red difference component = 0")
    elif _same(_v, "16"):
        parts.append("Size of red difference component = 16")
    elif _same(_v, "24"):
        parts.append("Size of red difference component = 24")
    elif _same(_v, "32"):
        parts.append("Size of red difference component = 32")
    else:
        parts.append("Size of red difference component = " + _one(_v))
    # Bits4：选择量，按文档取值分支
    _v = _get(values, "Bits4")
    if _v is None:
        parts.append("Size of alpha component = 8")
    elif _same(_v, "8"):
        parts.append("Size of alpha component = 8")
    elif _same(_v, "0"):
        parts.append("Size of alpha component = 0")
    elif _same(_v, "16"):
        parts.append("Size of alpha component = 16")
    elif _same(_v, "24"):
        parts.append("Size of alpha component = 24")
    elif _same(_v, "32"):
        parts.append("Size of alpha component = 32")
    else:
        parts.append("Size of alpha component = " + _one(_v))
    # Component order in binary file：要填值或数据，取实例值或占位符
    _v = _get(values, "Component order in binary file")
    if _v in (None, ''):
        parts.append("Arrangement of components in binary file = [ 1 2 3 ]")
    else:
        parts.append("Arrangement of components in binary file = " + _one(_v))
    # Interlaced video：开关量，if/else 分支
    _v = _get(values, "Interlaced video")
    if _v is None:
        parts.append("Read video data as interlaced = off")
    elif _on(_v):
        parts.append("Read video data as interlaced = on")
    else:
        parts.append("Read video data as interlaced = off")
    # Write signed data to output file：开关量，if/else 分支
    _v = _get(values, "Write signed data to output file")
    if _v is None:
        parts.append("Write signed data to output binary file = off")
    elif _on(_v):
        parts.append("Write signed data to output binary file = on")
    else:
        parts.append("Write signed data to output binary file = off")
    # Byte order in binary file：选择量，按文档取值分支
    _v = _get(values, "Byte order in binary file")
    if _v is None:
        parts.append("Byte order in output binary file = Little endian")
    elif _same(_v, "Little endian"):
        parts.append("Byte order in output binary file = Little endian")
    elif _same(_v, "Big endian"):
        parts.append("Byte order in output binary file = Big endian")
    else:
        parts.append("Byte order in output binary file = " + _one(_v))

