# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Sinks/Write_Binary_File.md
"""块描述：Write Binary File（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Write Binary File"
TITLE = "Write Binary File"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sinks/Write_Binary_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将二进制视频数据写入文件"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Write Binary File 模块从 Simulink® 模型获取视频数据，并将其导出到二进制文件。 此模块生成无头信息的原始二进制文件。它不包含用于提供数据类型、帧率或维度的编码信息。此模块的视频数据采用行主序格式。 注意 此模块仅对具有可用文件 I/O 的平台支持代码生成。此模块不支持使用 Simulink Desktop Real-Time™ 或 Simulink Real-Time™ 进行代码生成。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Y'", "input", "输入视频流的亮度分量 scalar | vector | matrix"),
    ("Cb", "input", "输入视频流的蓝色差分量 scalar | vector | matrix"),
    ("Cr", "input", "输入视频流的红色差分量 scalar | vector | matrix"),
    ("A", "input", "输入视频流的 Alpha 分量 scalar | vector | matrix"),
    ("T", "input", "输入视频流的透明度分量 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "二进制文件的名称", "choice", "output.bin"),
    ("Video format", "Video format", "视频数据的格式", "choice", "Four character codes"),
    ("Four character code", "Four character code", "二进制文件的格式", "value", "I420"),
    ("Line ordering", "Line ordering", "二进制文件的填充方向", "choice", "Top line first"),
    ("Bit stream format", "Bit stream format", "二进制文件的数据格式", "choice", "Planar"),
    ("Number of inputs", "Number of inputs", "输入视频流中的分量数", "choice", "3"),
    ("Inherit size of components from input data type", "Inherit size of components from input data type", "所有分量具有相同的位数", "toggle", "on"),
    ("Component1", "Component1", "亮度分量输入端口的名称", "choice", "Y'"),
    ("Component2", "Component2", "蓝色差分量的名称", "choice", "Cb"),
    ("Component3", "Component3", "红色差分量的名称", "choice", "Cr"),
    ("Component4", "Component4", "Alpha 分量的名称", "choice", "Alpha"),
    ("Bits1", "Bits1", "亮度分量的大小", "choice", "8"),
    ("Bits2", "Bits2", "蓝色差分量的大小", "choice", "8"),
    ("Bits3", "Bits3", "红色差分量的大小", "choice", "8"),
    ("Bits4", "Bits4", "Alpha 分量的大小", "choice", "8"),
    ("Component order in binary file", "Component order in binary file", "二进制文件中分量的排列方式", "value", "[ 1 2 3 ]"),
    ("Interlaced video", "Interlaced video", "以隔行方式读取视频数据", "toggle", "off"),
    ("Write signed data to output file", "Write signed data to output file", "将有符号数据写入输出二进制文件", "toggle", "off"),
    ("Byte order in binary file", "Byte order in binary file", "输出二进制文件中的字节顺序", "choice", "Little endian"),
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
        parts.append("二进制文件的名称 = output.bin")
    elif _same(_v, "output.bin"):
        parts.append("二进制文件的名称 = output.bin")
    elif _same(_v, "file name"):
        parts.append("二进制文件的名称 = file name")
    else:
        parts.append("二进制文件的名称 = " + _one(_v))
    # Video format：选择量，按文档取值分支
    _v = _get(values, "Video format")
    if _v is None:
        parts.append("视频数据的格式 = Four character codes")
    elif _same(_v, "Four character codes"):
        parts.append("视频数据的格式 = Four character codes")
    elif _same(_v, "Custom"):
        parts.append("视频数据的格式 = Custom")
    else:
        parts.append("视频数据的格式 = " + _one(_v))
    # Four character code：要填值或数据，取实例值或占位符
    _v = _get(values, "Four character code")
    if _v in (None, ''):
        parts.append("二进制文件的格式 = I420")
    else:
        parts.append("二进制文件的格式 = " + _one(_v))
    # Line ordering：选择量，按文档取值分支
    _v = _get(values, "Line ordering")
    if _v is None:
        parts.append("二进制文件的填充方向 = Top line first")
    elif _same(_v, "Top line first"):
        parts.append("二进制文件的填充方向 = Top line first")
    elif _same(_v, "Bottom line first"):
        parts.append("二进制文件的填充方向 = Bottom line first")
    else:
        parts.append("二进制文件的填充方向 = " + _one(_v))
    # Bit stream format：选择量，按文档取值分支
    _v = _get(values, "Bit stream format")
    if _v is None:
        parts.append("二进制文件的数据格式 = Planar")
    elif _same(_v, "Planar"):
        parts.append("二进制文件的数据格式 = Planar")
    elif _same(_v, "Packed"):
        parts.append("二进制文件的数据格式 = Packed")
    else:
        parts.append("二进制文件的数据格式 = " + _one(_v))
    # Number of inputs：选择量，按文档取值分支
    _v = _get(values, "Number of inputs")
    if _v is None:
        parts.append("输入视频流中的分量数 = 3")
    elif _same(_v, "3"):
        parts.append("输入视频流中的分量数 = 3")
    elif _same(_v, "1"):
        parts.append("输入视频流中的分量数 = 1")
    elif _same(_v, "2"):
        parts.append("输入视频流中的分量数 = 2")
    elif _same(_v, "4"):
        parts.append("输入视频流中的分量数 = 4")
    else:
        parts.append("输入视频流中的分量数 = " + _one(_v))
    # Inherit size of components from input data type：开关量，if/else 分支
    _v = _get(values, "Inherit size of components from input data type")
    if _v is None:
        parts.append("所有分量具有相同的位数 = 开")
    elif _on(_v):
        parts.append("所有分量具有相同的位数 = 开")
    else:
        parts.append("所有分量具有相同的位数 = 关")
    # Component1：选择量，按文档取值分支
    _v = _get(values, "Component1")
    if _v is None:
        parts.append("亮度分量输入端口的名称 = Y'")
    elif _same(_v, "Y'"):
        parts.append("亮度分量输入端口的名称 = Y'")
    elif _same(_v, "component name"):
        parts.append("亮度分量输入端口的名称 = component name")
    else:
        parts.append("亮度分量输入端口的名称 = " + _one(_v))
    # Component2：选择量，按文档取值分支
    _v = _get(values, "Component2")
    if _v is None:
        parts.append("蓝色差分量的名称 = Cb")
    elif _same(_v, "Cb"):
        parts.append("蓝色差分量的名称 = Cb")
    elif _same(_v, "component name"):
        parts.append("蓝色差分量的名称 = component name")
    else:
        parts.append("蓝色差分量的名称 = " + _one(_v))
    # Component3：选择量，按文档取值分支
    _v = _get(values, "Component3")
    if _v is None:
        parts.append("红色差分量的名称 = Cr")
    elif _same(_v, "Cr"):
        parts.append("红色差分量的名称 = Cr")
    elif _same(_v, "component name"):
        parts.append("红色差分量的名称 = component name")
    else:
        parts.append("红色差分量的名称 = " + _one(_v))
    # Component4：选择量，按文档取值分支
    _v = _get(values, "Component4")
    if _v is None:
        parts.append("Alpha 分量的名称 = Alpha")
    elif _same(_v, "Alpha"):
        parts.append("Alpha 分量的名称 = Alpha")
    elif _same(_v, "component name"):
        parts.append("Alpha 分量的名称 = component name")
    else:
        parts.append("Alpha 分量的名称 = " + _one(_v))
    # Bits1：选择量，按文档取值分支
    _v = _get(values, "Bits1")
    if _v is None:
        parts.append("亮度分量的大小 = 8")
    elif _same(_v, "8"):
        parts.append("亮度分量的大小 = 8")
    elif _same(_v, "0"):
        parts.append("亮度分量的大小 = 0")
    elif _same(_v, "16"):
        parts.append("亮度分量的大小 = 16")
    elif _same(_v, "24"):
        parts.append("亮度分量的大小 = 24")
    elif _same(_v, "32"):
        parts.append("亮度分量的大小 = 32")
    else:
        parts.append("亮度分量的大小 = " + _one(_v))
    # Bits2：选择量，按文档取值分支
    _v = _get(values, "Bits2")
    if _v is None:
        parts.append("蓝色差分量的大小 = 8")
    elif _same(_v, "8"):
        parts.append("蓝色差分量的大小 = 8")
    elif _same(_v, "0"):
        parts.append("蓝色差分量的大小 = 0")
    elif _same(_v, "16"):
        parts.append("蓝色差分量的大小 = 16")
    elif _same(_v, "24"):
        parts.append("蓝色差分量的大小 = 24")
    elif _same(_v, "32"):
        parts.append("蓝色差分量的大小 = 32")
    else:
        parts.append("蓝色差分量的大小 = " + _one(_v))
    # Bits3：选择量，按文档取值分支
    _v = _get(values, "Bits3")
    if _v is None:
        parts.append("红色差分量的大小 = 8")
    elif _same(_v, "8"):
        parts.append("红色差分量的大小 = 8")
    elif _same(_v, "0"):
        parts.append("红色差分量的大小 = 0")
    elif _same(_v, "16"):
        parts.append("红色差分量的大小 = 16")
    elif _same(_v, "24"):
        parts.append("红色差分量的大小 = 24")
    elif _same(_v, "32"):
        parts.append("红色差分量的大小 = 32")
    else:
        parts.append("红色差分量的大小 = " + _one(_v))
    # Bits4：选择量，按文档取值分支
    _v = _get(values, "Bits4")
    if _v is None:
        parts.append("Alpha 分量的大小 = 8")
    elif _same(_v, "8"):
        parts.append("Alpha 分量的大小 = 8")
    elif _same(_v, "0"):
        parts.append("Alpha 分量的大小 = 0")
    elif _same(_v, "16"):
        parts.append("Alpha 分量的大小 = 16")
    elif _same(_v, "24"):
        parts.append("Alpha 分量的大小 = 24")
    elif _same(_v, "32"):
        parts.append("Alpha 分量的大小 = 32")
    else:
        parts.append("Alpha 分量的大小 = " + _one(_v))
    # Component order in binary file：要填值或数据，取实例值或占位符
    _v = _get(values, "Component order in binary file")
    if _v in (None, ''):
        parts.append("二进制文件中分量的排列方式 = [ 1 2 3 ]")
    else:
        parts.append("二进制文件中分量的排列方式 = " + _one(_v))
    # Interlaced video：开关量，if/else 分支
    _v = _get(values, "Interlaced video")
    if _v is None:
        parts.append("以隔行方式读取视频数据 = 关")
    elif _on(_v):
        parts.append("以隔行方式读取视频数据 = 开")
    else:
        parts.append("以隔行方式读取视频数据 = 关")
    # Write signed data to output file：开关量，if/else 分支
    _v = _get(values, "Write signed data to output file")
    if _v is None:
        parts.append("将有符号数据写入输出二进制文件 = 关")
    elif _on(_v):
        parts.append("将有符号数据写入输出二进制文件 = 开")
    else:
        parts.append("将有符号数据写入输出二进制文件 = 关")
    # Byte order in binary file：选择量，按文档取值分支
    _v = _get(values, "Byte order in binary file")
    if _v is None:
        parts.append("输出二进制文件中的字节顺序 = Little endian")
    elif _same(_v, "Little endian"):
        parts.append("输出二进制文件中的字节顺序 = Little endian")
    elif _same(_v, "Big endian"):
        parts.append("输出二进制文件中的字节顺序 = Big endian")
    else:
        parts.append("输出二进制文件中的字节顺序 = " + _one(_v))

