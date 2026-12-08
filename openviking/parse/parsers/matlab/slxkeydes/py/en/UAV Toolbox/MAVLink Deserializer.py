# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/UAV Toolbox/MAVLink/MAVLink_Deserializer.md
"""块描述：MAVLink Deserializer（UAV Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MAVLink Deserializer"
TITLE = "MAVLink Deserializer"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "UAV Toolbox/MAVLink/MAVLink_Deserializer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Convert serialized uint8 MAVLink data stream to Simulink nonvirtual bus"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The MAVLink Deserializer block receives a uint8 buffer and decodes the buffer for MAVLink messages."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "input", "MAVLink data stream vector"),
    ("Length", "input", "Length of valid MAVLink data at Data input port scalar"),
    ("IsNew", "output", "New message indicator 0 | 1"),
    ("Msg", "output", "MAVLink packet nonvirtual bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("MAVLink dialect source", "MAVLink dialect source", "Source for specifying the MAVLink message definition Select from standard", "choice", "MAVLink dialects"),
    ("MAVLink dialect", "MAVLink dialect", "Message definition to parse for", "choice", "MAVLink messages common.xml"),
    ("MAVLink version", "MAVLink version", "MAVLink protocol version", "choice", "2"),
    ("MAVLink Message type", "MAVLink Message type", "MAVLink message HEARTBEAT", "value", None),
    ("Input data stream length is available", "Input data stream length is available", "Length of valid MAVLink data in the input byte stream is known", "toggle", "off"),
    ("Filter output MAVLink messages by System ID", "Filter output MAVLink messages by System ID", "Filter received messages by System ID", "toggle", "off"),
    ("System ID", "System ID", "System", "value", "ID value 1"),
    ("Filter output MAVLink messages by Component ID", "Filter output MAVLink messages by Component ID", "Filter received messages by System ID and Component ID", "toggle", "off"),
    ("Component ID", "Component ID", "Component", "choice", "ID value 1"),
    ("Queue MAVLink messages in output", "Queue MAVLink messages in output", "Enable queuing of the received MAVLink messages", "toggle", "off"),
    ("Number of messages to be queued", "Number of messages to be queued", "Size of", "value", "MAVLink message queue 50"),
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
    # MAVLink dialect source：选择量，按文档取值分支
    _v = _get(values, "MAVLink dialect source")
    if _v is None:
        parts.append("Source for specifying the MAVLink message definition Select from standard = MAVLink dialects")
    elif _same(_v, "MAVLink dialects"):
        parts.append("Source for specifying the MAVLink message definition Select from standard = MAVLink dialects")
    elif _same(_v, "Specify your own"):
        parts.append("Source for specifying the MAVLink message definition Select from standard = Specify your own")
    else:
        parts.append("Source for specifying the MAVLink message definition Select from standard = " + _one(_v))
    # MAVLink dialect：选择量，按文档取值分支
    _v = _get(values, "MAVLink dialect")
    if _v is None:
        parts.append("Message definition to parse for = MAVLink messages common.xml")
    elif _same(_v, "MAVLink messages common.xml"):
        parts.append("Message definition to parse for = MAVLink messages common.xml")
    elif _same(_v, "string"):
        parts.append("Message definition to parse for = string")
    else:
        parts.append("Message definition to parse for = " + _one(_v))
    # MAVLink version：选择量，按文档取值分支
    _v = _get(values, "MAVLink version")
    if _v is None:
        parts.append("MAVLink protocol version = 2")
    elif _same(_v, "2"):
        parts.append("MAVLink protocol version = 2")
    elif _same(_v, "1"):
        parts.append("MAVLink protocol version = 1")
    else:
        parts.append("MAVLink protocol version = " + _one(_v))
    # MAVLink Message type：要填值或数据，取实例值或占位符
    _v = _get(values, "MAVLink Message type")
    if _v not in (None, ''):
        parts.append("MAVLink message HEARTBEAT = " + _one(_v))
    # Input data stream length is available：开关量，if/else 分支
    _v = _get(values, "Input data stream length is available")
    if _v is None:
        parts.append("Length of valid MAVLink data in the input byte stream is known = off")
    elif _on(_v):
        parts.append("Length of valid MAVLink data in the input byte stream is known = on")
    else:
        parts.append("Length of valid MAVLink data in the input byte stream is known = off")
    # Filter output MAVLink messages by System ID：开关量，if/else 分支
    _v = _get(values, "Filter output MAVLink messages by System ID")
    if _v is None:
        parts.append("Filter received messages by System ID = off")
    elif _on(_v):
        parts.append("Filter received messages by System ID = on")
    else:
        parts.append("Filter received messages by System ID = off")
    # System ID：要填值或数据，取实例值或占位符
    _v = _get(values, "System ID")
    if _v in (None, ''):
        parts.append("System = ID value 1")
    else:
        parts.append("System = " + _one(_v))
    # Filter output MAVLink messages by Component ID：开关量，if/else 分支
    _v = _get(values, "Filter output MAVLink messages by Component ID")
    if _v is None:
        parts.append("Filter received messages by System ID and Component ID = off")
    elif _on(_v):
        parts.append("Filter received messages by System ID and Component ID = on")
    else:
        parts.append("Filter received messages by System ID and Component ID = off")
    # Component ID：选择量，按文档取值分支
    _v = _get(values, "Component ID")
    if _v is None:
        parts.append("Component = ID value 1")
    elif _same(_v, "ID value 1"):
        parts.append("Component = ID value 1")
    elif _same(_v, "[ 0,255 ]"):
        parts.append("Component = [ 0,255 ]")
    else:
        parts.append("Component = " + _one(_v))
    # Queue MAVLink messages in output：开关量，if/else 分支
    _v = _get(values, "Queue MAVLink messages in output")
    if _v is None:
        parts.append("Enable queuing of the received MAVLink messages = off")
    elif _on(_v):
        parts.append("Enable queuing of the received MAVLink messages = on")
    else:
        parts.append("Enable queuing of the received MAVLink messages = off")
    # Number of messages to be queued：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of messages to be queued")
    if _v in (None, ''):
        parts.append("Size of = MAVLink message queue 50")
    else:
        parts.append("Size of = " + _one(_v))

