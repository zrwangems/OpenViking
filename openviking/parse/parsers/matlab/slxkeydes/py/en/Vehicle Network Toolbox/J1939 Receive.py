# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Network Toolbox/J1939 Communication/J1939_Receive.md
"""块描述：J1939 Receive（Vehicle Network Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "J1939 Receive"
TITLE = "J1939 Receive"
TOOLBOX = "Vehicle Network Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Network Toolbox/J1939 Communication/J1939_Receive.md",
    "Simulink Real-Time/J1939/J1939_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive J1939 parameter group messages"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The J1939 Receive block receives a J1939 message from the configured CAN device. The J1939 database file defines the nodes and parameter groups. You specify the J1939 database by using the J1939 Network Configuration block."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "Data output double"),
    ("Msg Status", "output", "Message received status 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Config name", "Config name", "Name of the J1939 network configuration to associate", "value", "ConfigX"),
    ("Node name", "Node name", "Name of the J1939 node", "value", "NodeX"),
    ("Parameter Group", "Parameter Group", "Parameter group number (PGN) and name from database character vector", "value", None),
    ("Signals", "Signals", "Signals defined in the parameter group array of character vectors", "value", None),
    ("Source Address Filter", "Source Address Filter", "Filter messages based on source address", "choice", "Allow all"),
    ("Destination Address Filter", "Destination Address Filter", "Filter out message based on destination address global and node", "choice", "specific"),
    ("Sample time", "Sample time", "Simulation refresh rate", "choice", "0.01"),
    ("Output New Message Received status", "Output New Message Received status", "Create a Msg", "choice", "Status output 0"),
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
    # Config name：要填值或数据，取实例值或占位符
    _v = _get(values, "Config name")
    if _v in (None, ''):
        parts.append("Name of the J1939 network configuration to associate = ConfigX")
    else:
        parts.append("Name of the J1939 network configuration to associate = " + _one(_v))
    # Node name：要填值或数据，取实例值或占位符
    _v = _get(values, "Node name")
    if _v in (None, ''):
        parts.append("Name of the J1939 node = NodeX")
    else:
        parts.append("Name of the J1939 node = " + _one(_v))
    # Parameter Group：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter Group")
    if _v not in (None, ''):
        parts.append("Parameter group number (PGN) and name from database character vector = " + _one(_v))
    # Signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Signals")
    if _v not in (None, ''):
        parts.append("Signals defined in the parameter group array of character vectors = " + _one(_v))
    # Source Address Filter：选择量，按文档取值分支
    _v = _get(values, "Source Address Filter")
    if _v is None:
        parts.append("Filter messages based on source address = Allow all")
    elif _same(_v, "Allow all"):
        parts.append("Filter messages based on source address = Allow all")
    elif _same(_v, "Allow only"):
        parts.append("Filter messages based on source address = Allow only")
    else:
        parts.append("Filter messages based on source address = " + _one(_v))
    # Destination Address Filter：选择量，按文档取值分支
    _v = _get(values, "Destination Address Filter")
    if _v is None:
        parts.append("Filter out message based on destination address global and node = specific")
    elif _same(_v, "specific"):
        parts.append("Filter out message based on destination address global and node = specific")
    elif _same(_v, "global only"):
        parts.append("Filter out message based on destination address global and node = global only")
    elif _same(_v, "node specific only"):
        parts.append("Filter out message based on destination address global and node = node specific only")
    else:
        parts.append("Filter out message based on destination address global and node = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("Simulation refresh rate = 0.01")
    elif _same(_v, "0.01"):
        parts.append("Simulation refresh rate = 0.01")
    elif _same(_v, "double"):
        parts.append("Simulation refresh rate = double")
    else:
        parts.append("Simulation refresh rate = " + _one(_v))
    # Output New Message Received status：选择量，按文档取值分支
    _v = _get(values, "Output New Message Received status")
    if _v is None:
        parts.append("Create a Msg = Status output 0")
    elif _same(_v, "Status output 0"):
        parts.append("Create a Msg = Status output 0")
    elif _same(_v, "1"):
        parts.append("Create a Msg = 1")
    else:
        parts.append("Create a Msg = " + _one(_v))

