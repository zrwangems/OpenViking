# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Target Communication/CAN_FD_Unpack.md
"""块描述：CAN FD Unpack（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CAN FD Unpack"
TITLE = "CAN FD Unpack"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Target Communication/CAN_FD_Unpack.md",
    "Vehicle Network Toolbox/CAN FD Communication/CAN_FD_Unpack.md",
    "Simulink Real-Time/CAN/CAN-FD MSG blocks/CAN_FD_Unpack.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Unpack individual signals from CAN FD messages"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CAN FD Unpack block unpacks a CAN FD message into signal data by using the specified output parameters at every time step. Data is output as individual signals. To use this block, you also need a license for Simulink® software."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Msg", "input", "CAN FD message input CAN_FD_MESSAGE_BUS"),
    ("Data", "output", "CAN message output single | double | int8 | int16 | int32 | int64 | uint8 | uint16 | uint32 | uint64 | boolean"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data to output as", "Data to output as", "Select your data signal raw", "choice", "data"),
    ("Database file", "Database file", "ARXML or CAN database file character vector", "value", None),
    ("Message list", "Message list", "Message list array of character vectors", "value", None),
    ("Name", "Name", "Message name CAN", "value", "Msg"),
    ("Identifier type", "Identifier type", "Identifier type Standard", "choice", "(11-bit identifier)"),
    ("Identifier", "Identifier", "Message identifier", "choice", "0"),
    ("Length (bytes)", "Length (bytes)", "CAN message length", "choice", "8"),
    ("Add signal", "Add signal", "Add CAN signal", "value", None),
    ("Delete signal", "Delete signal", "Remove CAN signal", "value", None),
    ("Signals", "Signals", "Signals table table", "value", None),
    ("Output identifier", "Output identifier", "Add CAN ID output port", "toggle", "off"),
    ("Output timestamp", "Output timestamp", "Add Timestamp output port", "toggle", "off"),
    ("Output error", "Output error", "Add Error output port", "toggle", "off"),
    ("Output remote", "Output remote", "Add Remote output port", "toggle", "off"),
    ("Output length", "Output length", "Add Length output port", "toggle", "off"),
    ("Output status", "Output status", "Add Status output port", "toggle", "off"),
    ("Output Bit Rate Switch (BRS)", "Output Bit Rate Switch (BRS)", "Add BRS output port", "toggle", "off"),
    ("Output Error Status Indicator (ESI)", "Output Error Status Indicator (ESI)", "Add ESI output port", "toggle", "off"),
    ("Output Data Length Code (DLC)", "Output Data Length Code (DLC)", "Add DLC output port", "toggle", "off"),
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
    # Data to output as：选择量，按文档取值分支
    _v = _get(values, "Data to output as")
    if _v is None:
        parts.append("Select your data signal raw = data")
    elif _same(_v, "data"):
        parts.append("Select your data signal raw = data")
    elif _same(_v, "manually specify signals"):
        parts.append("Select your data signal raw = manually specify signals")
    elif _same(_v, "CANdb specified signals"):
        parts.append("Select your data signal raw = CANdb specified signals")
    elif _same(_v, "ARXML specified signals"):
        parts.append("Select your data signal raw = ARXML specified signals")
    else:
        parts.append("Select your data signal raw = " + _one(_v))
    # Database file：要填值或数据，取实例值或占位符
    _v = _get(values, "Database file")
    if _v not in (None, ''):
        parts.append("ARXML or CAN database file character vector = " + _one(_v))
    # Message list：要填值或数据，取实例值或占位符
    _v = _get(values, "Message list")
    if _v not in (None, ''):
        parts.append("Message list array of character vectors = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Message name CAN = Msg")
    else:
        parts.append("Message name CAN = " + _one(_v))
    # Identifier type：选择量，按文档取值分支
    _v = _get(values, "Identifier type")
    if _v is None:
        parts.append("Identifier type Standard = (11-bit identifier)")
    elif _same(_v, "(11-bit identifier)"):
        parts.append("Identifier type Standard = (11-bit identifier)")
    elif _same(_v, "Extended (29-bit identifier)"):
        parts.append("Identifier type Standard = Extended (29-bit identifier)")
    else:
        parts.append("Identifier type Standard = " + _one(_v))
    # Identifier：选择量，按文档取值分支
    _v = _get(values, "Identifier")
    if _v is None:
        parts.append("Message identifier = 0")
    elif _same(_v, "0"):
        parts.append("Message identifier = 0")
    elif _same(_v, "0.. 536870911"):
        parts.append("Message identifier = 0.. 536870911")
    else:
        parts.append("Message identifier = " + _one(_v))
    # Length (bytes)：选择量，按文档取值分支
    _v = _get(values, "Length (bytes)")
    if _v is None:
        parts.append("CAN message length = 8")
    elif _same(_v, "8"):
        parts.append("CAN message length = 8")
    elif _same(_v, "0.. 8"):
        parts.append("CAN message length = 0.. 8")
    else:
        parts.append("CAN message length = " + _one(_v))
    # Add signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Add signal")
    if _v not in (None, ''):
        parts.append("Add CAN signal = " + _one(_v))
    # Delete signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Delete signal")
    if _v not in (None, ''):
        parts.append("Remove CAN signal = " + _one(_v))
    # Signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Signals")
    if _v not in (None, ''):
        parts.append("Signals table table = " + _one(_v))
    # Output identifier：开关量，if/else 分支
    _v = _get(values, "Output identifier")
    if _v is None:
        parts.append("Add CAN ID output port = off")
    elif _on(_v):
        parts.append("Add CAN ID output port = on")
    else:
        parts.append("Add CAN ID output port = off")
    # Output timestamp：开关量，if/else 分支
    _v = _get(values, "Output timestamp")
    if _v is None:
        parts.append("Add Timestamp output port = off")
    elif _on(_v):
        parts.append("Add Timestamp output port = on")
    else:
        parts.append("Add Timestamp output port = off")
    # Output error：开关量，if/else 分支
    _v = _get(values, "Output error")
    if _v is None:
        parts.append("Add Error output port = off")
    elif _on(_v):
        parts.append("Add Error output port = on")
    else:
        parts.append("Add Error output port = off")
    # Output remote：开关量，if/else 分支
    _v = _get(values, "Output remote")
    if _v is None:
        parts.append("Add Remote output port = off")
    elif _on(_v):
        parts.append("Add Remote output port = on")
    else:
        parts.append("Add Remote output port = off")
    # Output length：开关量，if/else 分支
    _v = _get(values, "Output length")
    if _v is None:
        parts.append("Add Length output port = off")
    elif _on(_v):
        parts.append("Add Length output port = on")
    else:
        parts.append("Add Length output port = off")
    # Output status：开关量，if/else 分支
    _v = _get(values, "Output status")
    if _v is None:
        parts.append("Add Status output port = off")
    elif _on(_v):
        parts.append("Add Status output port = on")
    else:
        parts.append("Add Status output port = off")
    # Output Bit Rate Switch (BRS)：开关量，if/else 分支
    _v = _get(values, "Output Bit Rate Switch (BRS)")
    if _v is None:
        parts.append("Add BRS output port = off")
    elif _on(_v):
        parts.append("Add BRS output port = on")
    else:
        parts.append("Add BRS output port = off")
    # Output Error Status Indicator (ESI)：开关量，if/else 分支
    _v = _get(values, "Output Error Status Indicator (ESI)")
    if _v is None:
        parts.append("Add ESI output port = off")
    elif _on(_v):
        parts.append("Add ESI output port = on")
    else:
        parts.append("Add ESI output port = off")
    # Output Data Length Code (DLC)：开关量，if/else 分支
    _v = _get(values, "Output Data Length Code (DLC)")
    if _v is None:
        parts.append("Add DLC output port = off")
    elif _on(_v):
        parts.append("Add DLC output port = on")
    else:
        parts.append("Add DLC output port = off")

