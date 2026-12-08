# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Target Communication/Protocol_Decoder.md
"""块描述：matlabshared.embedded_utilities.blocks.ProtocolDecoderBlock（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.embedded_utilities.blocks.ProtocolDecoderBlock"
TITLE = "Protocol Decoder"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Target Communication/Protocol_Decoder.md",
    "Motor Control Blockset/Signal Management/Protocol_Decoder.md",
    "Simulink Real-Time/Utilities/Protocol_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过指定数据包结构解码 uint8 字节流"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Protocol Decoder 模块根据通信协议，按照指定的数据包结构解码 uint8 字节流。通过按顺序指定报头、终止符、数据包字段的名称及其大小，可以使用此模块将数据包解码为单独的字段。还可以使用指定的校验和逻辑验证数据包。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "input", "uint8 字节流数据包 vector"),
    ("Length", "input", "Data input 端口处数据流数据包的长度 numeric scalar"),
    ("Field1", "output", "模块解码的第一个字段 scalar"),
    ("IsNew", "output", "新数据指示符 0 | 1"),
    ("IsValid", "output", "校验和验证指示符 0 | 1"),
    ("Variable field length", "output", "最后一个可变大小字段的实际数据长度 numeric scalar"),
    ("Variable field lengths", "output", "逗号分隔变量的实际数据长度 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Parse comma separated variables", "Parse comma separated variables", "解析包含逗号分隔变量的输入数据 array", "value", None),
    ("Header", "Header", "数据包的报头 character", "value", None),
    ("Field name", "Field name", "数据包结构中字段的名称", "choice", "Field1"),
    ("Output field length", "Output field length", "数据包结构中字段依据数据类型的长度", "value", "1"),
    ("Output field data type", "Output field data type", "字段的数据类型", "value", "uint8"),
    ("Byte order", "Byte order", "数据包中字段的字节序", "choice", "Little endian"),
    ("Specify maximum length if last field has variable size", "Specify maximum length if last field has variable size", "使最后一个字段能够输出可变大小数据，并指定该字段的最大长度 numeric scalar", "value", None),
    ("Specify logic for checksum validation", "Specify logic for checksum validation", "启用校验和验证逻辑并选择该逻辑", "choice", "XOR of bytes"),
    ("Checksum size", "Checksum size", "校验和数据的字节数 numeric scalar", "value", None),
    ("File path", "File path", "用于自定义校验和逻辑的函数 (.m) 的路径 MATLAB ® path", "value", None),
    ("Terminator", "Terminator", "数据包的终止符", "choice", "packet"),
    ("Custom terminator", "Custom terminator", "数据包的自定义终止符 character array", "value", None),
    ("Is input data stream length available", "Is input data stream length available", "启用数据流长度的附加输入", "toggle", "off"),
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
    # Parse comma separated variables：要填值或数据，取实例值或占位符
    _v = _get(values, "Parse comma separated variables")
    if _v not in (None, ''):
        parts.append("解析包含逗号分隔变量的输入数据 array = " + _one(_v))
    # Header：要填值或数据，取实例值或占位符
    _v = _get(values, "Header")
    if _v not in (None, ''):
        parts.append("数据包的报头 character = " + _one(_v))
    # Field name：选择量，按文档取值分支
    _v = _get(values, "Field name")
    if _v is None:
        parts.append("数据包结构中字段的名称 = Field1")
    elif _same(_v, "Field1"):
        parts.append("数据包结构中字段的名称 = Field1")
    elif _same(_v, "string"):
        parts.append("数据包结构中字段的名称 = string")
    else:
        parts.append("数据包结构中字段的名称 = " + _one(_v))
    # Output field length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output field length")
    if _v in (None, ''):
        parts.append("数据包结构中字段依据数据类型的长度 = 1")
    else:
        parts.append("数据包结构中字段依据数据类型的长度 = " + _one(_v))
    # Output field data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output field data type")
    if _v in (None, ''):
        parts.append("字段的数据类型 = uint8")
    else:
        parts.append("字段的数据类型 = " + _one(_v))
    # Byte order：选择量，按文档取值分支
    _v = _get(values, "Byte order")
    if _v is None:
        parts.append("数据包中字段的字节序 = Little endian")
    elif _same(_v, "Little endian"):
        parts.append("数据包中字段的字节序 = Little endian")
    elif _same(_v, "Big endian"):
        parts.append("数据包中字段的字节序 = Big endian")
    else:
        parts.append("数据包中字段的字节序 = " + _one(_v))
    # Specify maximum length if last field has variable size：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify maximum length if last field has variable size")
    if _v not in (None, ''):
        parts.append("使最后一个字段能够输出可变大小数据，并指定该字段的最大长度 numeric scalar = " + _one(_v))
    # Specify logic for checksum validation：选择量，按文档取值分支
    _v = _get(values, "Specify logic for checksum validation")
    if _v is None:
        parts.append("启用校验和验证逻辑并选择该逻辑 = XOR of bytes")
    elif _same(_v, "XOR of bytes"):
        parts.append("启用校验和验证逻辑并选择该逻辑 = XOR of bytes")
    elif _same(_v, "2's complement of sum of bytes"):
        parts.append("启用校验和验证逻辑并选择该逻辑 = 2's complement of sum of bytes")
    elif _same(_v, "Custom algorithm"):
        parts.append("启用校验和验证逻辑并选择该逻辑 = Custom algorithm")
    else:
        parts.append("启用校验和验证逻辑并选择该逻辑 = " + _one(_v))
    # Checksum size：要填值或数据，取实例值或占位符
    _v = _get(values, "Checksum size")
    if _v not in (None, ''):
        parts.append("校验和数据的字节数 numeric scalar = " + _one(_v))
    # File path：要填值或数据，取实例值或占位符
    _v = _get(values, "File path")
    if _v not in (None, ''):
        parts.append("用于自定义校验和逻辑的函数 (.m) 的路径 MATLAB ® path = " + _one(_v))
    # Terminator：选择量，按文档取值分支
    _v = _get(values, "Terminator")
    if _v is None:
        parts.append("数据包的终止符 = CR ('\\r')")
    elif _same(_v, "packet"):
        parts.append("数据包的终止符 = packet")
    elif _same(_v, "CR ('\\r')"):
        parts.append("数据包的终止符 = CR ('\\r')")
    elif _same(_v, "LF ('\\n')"):
        parts.append("数据包的终止符 = LF ('\\n')")
    elif _same(_v, "CR/LF ('\\r\\n')"):
        parts.append("数据包的终止符 = CR/LF ('\\r\\n')")
    elif _same(_v, "NULL ('\\0')"):
        parts.append("数据包的终止符 = NULL ('\\0')")
    elif _same(_v, "Custom Terminator"):
        parts.append("数据包的终止符 = Custom Terminator")
    else:
        parts.append("数据包的终止符 = " + _one(_v))
    # Custom terminator：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom terminator")
    if _v not in (None, ''):
        parts.append("数据包的自定义终止符 character array = " + _one(_v))
    # Is input data stream length available：开关量，if/else 分支
    _v = _get(values, "Is input data stream length available")
    if _v is None:
        parts.append("启用数据流长度的附加输入 = 关")
    elif _on(_v):
        parts.append("启用数据流长度的附加输入 = 开")
    else:
        parts.append("启用数据流长度的附加输入 = 关")

