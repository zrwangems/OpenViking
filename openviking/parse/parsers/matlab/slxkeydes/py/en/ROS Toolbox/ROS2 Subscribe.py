# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/ROS Toolbox/ROS 2/Subscribe.md
"""块描述：ROS2 Subscribe（ROS Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ROS2 Subscribe"
TITLE = "Subscribe"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "ROS Toolbox/ROS 2/Subscribe.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive messages from ROS 2 network"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Subscribe block creates a Simulink® non-virtual bus that corresponds to the specified ROS 2 message type. The block uses the node of the Simulink model to create a ROS 2 subscriber for a specific topic."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("IsNew", "output", "New message indicator 0 | 1"),
    ("Msg", "output", "ROS 2 message non-virtual bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Topic source", "Topic source", "Source for specifying topic name Select from", "choice", "ROS network"),
    ("Topic", "Topic", "Topic name to subscribe to string", "value", None),
    ("Message type", "Message type", "ROS 2 message type string", "value", None),
    ("Sample time", "Sample time", "Interval between outputs", "value", "–1"),
    ("History", "History", "Mode of storing messages in the queue", "choice", "Keep last"),
    ("Depth", "Depth", "Size of the message queue", "value", "10"),
    ("Reliability", "Reliability", "Delivery guarantee of messages", "choice", "Reliable"),
    ("Durability", "Durability", "Persistence of messages", "choice", "Volatile"),
    ("Deadline", "Deadline", "Expected interval between consecutive message receptions", "value", "Inf"),
    ("Lifespan", "Lifespan", "Message validity window between publishing and reception", "value", "Inf"),
    ("Liveliness", "Liveliness", "Publisher aliveness asserting protocol \"automatic\"", "value", None),
    ("Lease Duration", "Lease Duration", "Maximum time window between liveliness assertions", "value", "Inf"),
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
    # Topic source：选择量，按文档取值分支
    _v = _get(values, "Topic source")
    if _v is None:
        parts.append("Source for specifying topic name Select from = ROS network")
    elif _same(_v, "ROS network"):
        parts.append("Source for specifying topic name Select from = ROS network")
    elif _same(_v, "Specify your own"):
        parts.append("Source for specifying topic name Select from = Specify your own")
    else:
        parts.append("Source for specifying topic name Select from = " + _one(_v))
    # Topic：要填值或数据，取实例值或占位符
    _v = _get(values, "Topic")
    if _v not in (None, ''):
        parts.append("Topic name to subscribe to string = " + _one(_v))
    # Message type：要填值或数据，取实例值或占位符
    _v = _get(values, "Message type")
    if _v not in (None, ''):
        parts.append("ROS 2 message type string = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Interval between outputs = –1")
    else:
        parts.append("Interval between outputs = " + _one(_v))
    # History：选择量，按文档取值分支
    _v = _get(values, "History")
    if _v is None:
        parts.append("Mode of storing messages in the queue = Keep last")
    elif _same(_v, "Keep last"):
        parts.append("Mode of storing messages in the queue = Keep last")
    elif _same(_v, "Keep all"):
        parts.append("Mode of storing messages in the queue = Keep all")
    else:
        parts.append("Mode of storing messages in the queue = " + _one(_v))
    # Depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Depth")
    if _v in (None, ''):
        parts.append("Size of the message queue = 10")
    else:
        parts.append("Size of the message queue = " + _one(_v))
    # Reliability：选择量，按文档取值分支
    _v = _get(values, "Reliability")
    if _v is None:
        parts.append("Delivery guarantee of messages = Reliable")
    elif _same(_v, "Reliable"):
        parts.append("Delivery guarantee of messages = Reliable")
    elif _same(_v, "Best effort"):
        parts.append("Delivery guarantee of messages = Best effort")
    else:
        parts.append("Delivery guarantee of messages = " + _one(_v))
    # Durability：选择量，按文档取值分支
    _v = _get(values, "Durability")
    if _v is None:
        parts.append("Persistence of messages = Volatile")
    elif _same(_v, "Volatile"):
        parts.append("Persistence of messages = Volatile")
    elif _same(_v, "Transient local"):
        parts.append("Persistence of messages = Transient local")
    else:
        parts.append("Persistence of messages = " + _one(_v))
    # Deadline：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadline")
    if _v in (None, ''):
        parts.append("Expected interval between consecutive message receptions = Inf")
    else:
        parts.append("Expected interval between consecutive message receptions = " + _one(_v))
    # Lifespan：要填值或数据，取实例值或占位符
    _v = _get(values, "Lifespan")
    if _v in (None, ''):
        parts.append("Message validity window between publishing and reception = Inf")
    else:
        parts.append("Message validity window between publishing and reception = " + _one(_v))
    # Liveliness：要填值或数据，取实例值或占位符
    _v = _get(values, "Liveliness")
    if _v not in (None, ''):
        parts.append("Publisher aliveness asserting protocol \"automatic\" = " + _one(_v))
    # Lease Duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Lease Duration")
    if _v in (None, ''):
        parts.append("Maximum time window between liveliness assertions = Inf")
    else:
        parts.append("Maximum time window between liveliness assertions = " + _one(_v))

