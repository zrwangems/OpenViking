# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Target Communication/Protocol_Decoder.md
"""块描述：matlabshared.embedded_utilities.blocks.ProtocolDecoderBlock（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.embedded_utilities.blocks.ProtocolDecoderBlock"
TITLE = "Protocol Decoder"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Target Communication/Protocol_Decoder.md",
    "Motor Control Blockset/Signal Management/Protocol_Decoder.md",
    "Simulink Real-Time/Utilities/Protocol_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decode a uint8 byte stream by specifying the packet structure"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Protocol Decoder block decodes a uint8 byte stream as per the specified packet structure based on the communication protocol."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "input", "uint8 byte stream packet vector"),
    ("Length", "input", "Length of data stream packet at Data input port numeric scalar"),
    ("Field1", "output", "First field decoded by the block scalar"),
    ("IsNew", "output", "New data indicator 0 | 1"),
    ("IsValid", "output", "Checksum validation indicator 0 | 1"),
    ("Variable field length", "output", "Actual data length of the last field that is variable-size numeric scalar"),
    ("Variable field lengths", "output", "Actual data lengths of comma separated variables array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Parse comma separated variables", "Parse comma separated variables", "Parse input data that contains comma separated variables array", "value", None),
    ("Header", "Header", "Header of the packet character", "value", None),
    ("Field name", "Field name", "Name of the field in the packet structure", "choice", "Field1"),
    ("Output field length", "Output field length", "Length of the field in the packet structure as per the data type", "value", "1"),
    ("Output field data type", "Output field data type", "Data type of the field", "value", "uint8"),
    ("Byte order", "Byte order", "Endianess of the field in the packet", "choice", "Little endian"),
    ("Specify maximum length if last field has variable size", "Specify maximum length if last field has variable size", "Enable last field to output variable-size data and specify maximum length of the field numeric scalar", "value", None),
    ("Specify logic for checksum validation", "Specify logic for checksum validation", "Enable the logic for checksum validation and select the logic", "choice", "XOR of bytes"),
    ("Checksum size", "Checksum size", "Number of bytes of checksum data numeric scalar", "value", None),
    ("File path", "File path", "Path of the function (.m) used for custom checksum logic MATLAB ® path", "value", None),
    ("Terminator", "Terminator", "Terminator of the", "choice", "packet"),
    ("Custom terminator", "Custom terminator", "Custom terminator of the packet character array", "value", None),
    ("Is input data stream length available", "Is input data stream length available", "Enable additional input for data stream length", "toggle", "off"),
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
        parts.append("Parse input data that contains comma separated variables array = " + _one(_v))
    # Header：要填值或数据，取实例值或占位符
    _v = _get(values, "Header")
    if _v not in (None, ''):
        parts.append("Header of the packet character = " + _one(_v))
    # Field name：选择量，按文档取值分支
    _v = _get(values, "Field name")
    if _v is None:
        parts.append("Name of the field in the packet structure = Field1")
    elif _same(_v, "Field1"):
        parts.append("Name of the field in the packet structure = Field1")
    elif _same(_v, "string"):
        parts.append("Name of the field in the packet structure = string")
    else:
        parts.append("Name of the field in the packet structure = " + _one(_v))
    # Output field length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output field length")
    if _v in (None, ''):
        parts.append("Length of the field in the packet structure as per the data type = 1")
    else:
        parts.append("Length of the field in the packet structure as per the data type = " + _one(_v))
    # Output field data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output field data type")
    if _v in (None, ''):
        parts.append("Data type of the field = uint8")
    else:
        parts.append("Data type of the field = " + _one(_v))
    # Byte order：选择量，按文档取值分支
    _v = _get(values, "Byte order")
    if _v is None:
        parts.append("Endianess of the field in the packet = Little endian")
    elif _same(_v, "Little endian"):
        parts.append("Endianess of the field in the packet = Little endian")
    elif _same(_v, "Big endian"):
        parts.append("Endianess of the field in the packet = Big endian")
    else:
        parts.append("Endianess of the field in the packet = " + _one(_v))
    # Specify maximum length if last field has variable size：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify maximum length if last field has variable size")
    if _v not in (None, ''):
        parts.append("Enable last field to output variable-size data and specify maximum length of the field numeric scalar = " + _one(_v))
    # Specify logic for checksum validation：选择量，按文档取值分支
    _v = _get(values, "Specify logic for checksum validation")
    if _v is None:
        parts.append("Enable the logic for checksum validation and select the logic = XOR of bytes")
    elif _same(_v, "XOR of bytes"):
        parts.append("Enable the logic for checksum validation and select the logic = XOR of bytes")
    elif _same(_v, "2's complement of sum of bytes"):
        parts.append("Enable the logic for checksum validation and select the logic = 2's complement of sum of bytes")
    elif _same(_v, "Custom algorithm"):
        parts.append("Enable the logic for checksum validation and select the logic = Custom algorithm")
    else:
        parts.append("Enable the logic for checksum validation and select the logic = " + _one(_v))
    # Checksum size：要填值或数据，取实例值或占位符
    _v = _get(values, "Checksum size")
    if _v not in (None, ''):
        parts.append("Number of bytes of checksum data numeric scalar = " + _one(_v))
    # File path：要填值或数据，取实例值或占位符
    _v = _get(values, "File path")
    if _v not in (None, ''):
        parts.append("Path of the function (.m) used for custom checksum logic MATLAB ® path = " + _one(_v))
    # Terminator：选择量，按文档取值分支
    _v = _get(values, "Terminator")
    if _v is None:
        parts.append("Terminator of the = packet")
    elif _same(_v, "packet"):
        parts.append("Terminator of the = packet")
    elif _same(_v, "CR ('\\r')"):
        parts.append("Terminator of the = CR ('\\r')")
    elif _same(_v, "LF ('\\n')"):
        parts.append("Terminator of the = LF ('\\n')")
    elif _same(_v, "CR/LF ('\\r\\n')"):
        parts.append("Terminator of the = CR/LF ('\\r\\n')")
    elif _same(_v, "NULL ('\\0')"):
        parts.append("Terminator of the = NULL ('\\0')")
    elif _same(_v, "Custom Terminator"):
        parts.append("Terminator of the = Custom Terminator")
    else:
        parts.append("Terminator of the = " + _one(_v))
    # Custom terminator：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom terminator")
    if _v not in (None, ''):
        parts.append("Custom terminator of the packet character array = " + _one(_v))
    # Is input data stream length available：开关量，if/else 分支
    _v = _get(values, "Is input data stream length available")
    if _v is None:
        parts.append("Enable additional input for data stream length = off")
    elif _on(_v):
        parts.append("Enable additional input for data stream length = on")
    else:
        parts.append("Enable additional input for data stream length = off")

