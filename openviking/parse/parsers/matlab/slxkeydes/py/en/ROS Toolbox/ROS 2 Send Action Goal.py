# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/ROS Toolbox/ROS 2/Send_Action_Goal.md
"""块描述：ROS 2 Send Action Goal（ROS Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ROS 2 Send Action Goal"
TITLE = "Send Action Goal"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "ROS Toolbox/ROS 2/Send_Action_Goal.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Send action goal messages to ROS 2 network"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Send Action Goal block enables you to send action goal messages to an action server available in a ROS 2 network. It takes in a simulink non-virtual bus as its Goal input, that corresponds to the specified ROS 2 action type."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Goal", "input", "ROS 2 action goal message input non-virtual bus"),
    ("Enable", "input", "Boolean value to send action goal if there is no goal running true | false"),
    ("UUID", "output", "Unique ID dedicated to any goal message non-virtual bus"),
    ("ErrorCode", "output", "Error conditions for send action goal request integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source", "Source", "Source for specifying action name Select from", "choice", "ROS network"),
    ("Name", "Name", "ROS 2 action name character vector", "value", None),
    ("Type", "Type", "ROS 2 action type character vector", "value", None),
    ("Paired Monitor Action Goal Block", "Paired Monitor Action Goal Block", "Path to paired Monitor Action Goal block block path", "value", None),
    ("Show ErrorCode output port", "Show ErrorCode output port", "Enable error code output port", "toggle", "off"),
    ("History", "History", "Mode of storing goal requests in the queue", "choice", "Keep last"),
    ("Depth", "Depth", "Size of the goal request queue", "value", "1"),
    ("Reliability", "Reliability", "Delivery guarantee of goal requests", "choice", "Reliable"),
    ("Durability", "Durability", "Persistence of action goal requests", "choice", "Volatile"),
    ("Deadline", "Deadline", "Maximum amount of time allowed between receiving a goal request and sending goal result", "value", "Inf"),
    ("Lifespan", "Lifespan", "Length of time a goal request is considered valid", "value", "Inf"),
    ("Liveliness", "Liveliness", "Liveliness check of action server by action client automatic", "value", None),
    ("Lease Duration", "Lease Duration", "Maximum amount of time before an action client has to assert liveliness", "value", "Inf"),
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
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("Source for specifying action name Select from = ROS network")
    elif _same(_v, "ROS network"):
        parts.append("Source for specifying action name Select from = ROS network")
    elif _same(_v, "Specify your own"):
        parts.append("Source for specifying action name Select from = Specify your own")
    else:
        parts.append("Source for specifying action name Select from = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v not in (None, ''):
        parts.append("ROS 2 action name character vector = " + _one(_v))
    # Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Type")
    if _v not in (None, ''):
        parts.append("ROS 2 action type character vector = " + _one(_v))
    # Paired Monitor Action Goal Block：要填值或数据，取实例值或占位符
    _v = _get(values, "Paired Monitor Action Goal Block")
    if _v not in (None, ''):
        parts.append("Path to paired Monitor Action Goal block block path = " + _one(_v))
    # Show ErrorCode output port：开关量，if/else 分支
    _v = _get(values, "Show ErrorCode output port")
    if _v is None:
        parts.append("Enable error code output port = off")
    elif _on(_v):
        parts.append("Enable error code output port = on")
    else:
        parts.append("Enable error code output port = off")
    # History：选择量，按文档取值分支
    _v = _get(values, "History")
    if _v is None:
        parts.append("Mode of storing goal requests in the queue = Keep last")
    elif _same(_v, "Keep last"):
        parts.append("Mode of storing goal requests in the queue = Keep last")
    elif _same(_v, "Keep all"):
        parts.append("Mode of storing goal requests in the queue = Keep all")
    else:
        parts.append("Mode of storing goal requests in the queue = " + _one(_v))
    # Depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Depth")
    if _v in (None, ''):
        parts.append("Size of the goal request queue = 1")
    else:
        parts.append("Size of the goal request queue = " + _one(_v))
    # Reliability：选择量，按文档取值分支
    _v = _get(values, "Reliability")
    if _v is None:
        parts.append("Delivery guarantee of goal requests = Reliable")
    elif _same(_v, "Reliable"):
        parts.append("Delivery guarantee of goal requests = Reliable")
    elif _same(_v, "Best effort"):
        parts.append("Delivery guarantee of goal requests = Best effort")
    else:
        parts.append("Delivery guarantee of goal requests = " + _one(_v))
    # Durability：选择量，按文档取值分支
    _v = _get(values, "Durability")
    if _v is None:
        parts.append("Persistence of action goal requests = Volatile")
    elif _same(_v, "Volatile"):
        parts.append("Persistence of action goal requests = Volatile")
    elif _same(_v, "Transient local"):
        parts.append("Persistence of action goal requests = Transient local")
    else:
        parts.append("Persistence of action goal requests = " + _one(_v))
    # Deadline：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadline")
    if _v in (None, ''):
        parts.append("Maximum amount of time allowed between receiving a goal request and sending goal result = Inf")
    else:
        parts.append("Maximum amount of time allowed between receiving a goal request and sending goal result = " + _one(_v))
    # Lifespan：要填值或数据，取实例值或占位符
    _v = _get(values, "Lifespan")
    if _v in (None, ''):
        parts.append("Length of time a goal request is considered valid = Inf")
    else:
        parts.append("Length of time a goal request is considered valid = " + _one(_v))
    # Liveliness：要填值或数据，取实例值或占位符
    _v = _get(values, "Liveliness")
    if _v not in (None, ''):
        parts.append("Liveliness check of action server by action client automatic = " + _one(_v))
    # Lease Duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Lease Duration")
    if _v in (None, ''):
        parts.append("Maximum amount of time before an action client has to assert liveliness = Inf")
    else:
        parts.append("Maximum amount of time before an action client has to assert liveliness = " + _one(_v))

