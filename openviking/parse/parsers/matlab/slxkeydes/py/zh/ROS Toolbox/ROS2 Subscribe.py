# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/ROS Toolbox/ROS 2/Subscribe.md
"""块描述：ROS2 Subscribe（ROS Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ROS2 Subscribe"
TITLE = "Subscribe"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "ROS Toolbox/ROS 2/Subscribe.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 ROS 2 网络接收消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Subscribe 模块创建与指定 ROS 2 消息类型对应的 Simulink® 非虚拟总线。该模块使用 Simulink 模型的节点为特定主题创建 ROS 2 订阅者。此节点在模型运行时创建，并在模型终止时删除。如果模型没有节点，则该模块会创建一个节点。 在每个仿真步中，该模块检查特定主题上是否有新消息可用。如果有新消息可用，该模块会检索该消息并将其转换为 Simulink 总线信号。Msg 端口输出此新消息。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("IsNew", "output", "新消息指示符 0 | 1"),
    ("Msg", "output", "ROS 2 消息 non-virtual bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Topic source", "Topic source", "用于指定话题名称的来源 Select from", "choice", "ROS network"),
    ("Topic", "Topic", "要订阅的话题名称 string", "value", None),
    ("Message type", "Message type", "ROS 2 消息类型 string", "value", None),
    ("Sample time", "Sample time", "输出之间的间隔", "value", "–1"),
    ("History", "History", "在队列中存储消息的模式", "choice", "Keep last"),
    ("Depth", "Depth", "消息队列的大小", "value", "10"),
    ("Reliability", "Reliability", "消息的投递保证", "choice", "Reliable"),
    ("Durability", "Durability", "消息的持久性", "choice", "Volatile"),
    ("Deadline", "Deadline", "连续消息接收之间的预期间隔", "value", "Inf"),
    ("Lifespan", "Lifespan", "发布与接收之间的消息有效窗口", "value", "Inf"),
    ("Liveliness", "Liveliness", "发布器存活性断言协议 \"automatic\"", "value", None),
    ("Lease Duration", "Lease Duration", "存活性断言之间的最大时间窗口", "value", "Inf"),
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
        parts.append("用于指定话题名称的来源 Select from = ROS network")
    elif _same(_v, "ROS network"):
        parts.append("用于指定话题名称的来源 Select from = ROS network")
    elif _same(_v, "Specify your own"):
        parts.append("用于指定话题名称的来源 Select from = Specify your own")
    else:
        parts.append("用于指定话题名称的来源 Select from = " + _one(_v))
    # Topic：要填值或数据，取实例值或占位符
    _v = _get(values, "Topic")
    if _v not in (None, ''):
        parts.append("要订阅的话题名称 string = " + _one(_v))
    # Message type：要填值或数据，取实例值或占位符
    _v = _get(values, "Message type")
    if _v not in (None, ''):
        parts.append("ROS 2 消息类型 string = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出之间的间隔 = –1")
    else:
        parts.append("输出之间的间隔 = " + _one(_v))
    # History：选择量，按文档取值分支
    _v = _get(values, "History")
    if _v is None:
        parts.append("在队列中存储消息的模式 = Keep last")
    elif _same(_v, "Keep last"):
        parts.append("在队列中存储消息的模式 = Keep last")
    elif _same(_v, "Keep all"):
        parts.append("在队列中存储消息的模式 = Keep all")
    else:
        parts.append("在队列中存储消息的模式 = " + _one(_v))
    # Depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Depth")
    if _v in (None, ''):
        parts.append("消息队列的大小 = 10")
    else:
        parts.append("消息队列的大小 = " + _one(_v))
    # Reliability：选择量，按文档取值分支
    _v = _get(values, "Reliability")
    if _v is None:
        parts.append("消息的投递保证 = Reliable")
    elif _same(_v, "Reliable"):
        parts.append("消息的投递保证 = Reliable")
    elif _same(_v, "Best effort"):
        parts.append("消息的投递保证 = Best effort")
    else:
        parts.append("消息的投递保证 = " + _one(_v))
    # Durability：选择量，按文档取值分支
    _v = _get(values, "Durability")
    if _v is None:
        parts.append("消息的持久性 = Volatile")
    elif _same(_v, "Volatile"):
        parts.append("消息的持久性 = Volatile")
    elif _same(_v, "Transient local"):
        parts.append("消息的持久性 = Transient local")
    else:
        parts.append("消息的持久性 = " + _one(_v))
    # Deadline：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadline")
    if _v in (None, ''):
        parts.append("连续消息接收之间的预期间隔 = Inf")
    else:
        parts.append("连续消息接收之间的预期间隔 = " + _one(_v))
    # Lifespan：要填值或数据，取实例值或占位符
    _v = _get(values, "Lifespan")
    if _v in (None, ''):
        parts.append("发布与接收之间的消息有效窗口 = Inf")
    else:
        parts.append("发布与接收之间的消息有效窗口 = " + _one(_v))
    # Liveliness：要填值或数据，取实例值或占位符
    _v = _get(values, "Liveliness")
    if _v not in (None, ''):
        parts.append("发布器存活性断言协议 \"automatic\" = " + _one(_v))
    # Lease Duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Lease Duration")
    if _v in (None, ''):
        parts.append("存活性断言之间的最大时间窗口 = Inf")
    else:
        parts.append("存活性断言之间的最大时间窗口 = " + _one(_v))

