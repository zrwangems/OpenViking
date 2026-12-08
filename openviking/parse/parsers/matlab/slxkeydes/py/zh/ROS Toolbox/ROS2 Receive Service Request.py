# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/ROS Toolbox/ROS 2/Receive_Service_Request.md
"""块描述：ROS2 Receive Service Request（ROS Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ROS2 Receive Service Request"
TITLE = "Receive Service Request"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "ROS Toolbox/ROS 2/Receive_Service_Request.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 ROS 2 网络接收服务请求"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "在同一模型中使用 Receive Service Request 和 Send Service Response 模块，以在 Simulink® 中实现 ROS 2 服务服务器。Receive Service Request 模块使您能够从服务客户端接收 ROS 2 服务请求消息，在模型中处理该消息以构造适当的响应，然后使用 Send Service Response 模块将响应发送回客户端。该服务服务器与 Simulink 模型的 ROS 2 节点关联。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("IsNew", "output", "新服务请求指示符 0 | 1"),
    ("Req", "output", "服务请求消息 non-virtual bus"),
    ("DefaultResp", "output", "默认响应消息 non-virtual bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Name", "Name", "服务名称 character vector", "value", None),
    ("Type", "Type", "服务类型 character vector", "value", None),
    ("Paired Send Response Block", "Paired Send Response Block", "配对 Send Service Response 模块的路径 block path", "value", None),
    ("Sample time", "Sample time", "输出之间的间隔", "value", "–1"),
    ("Show Default Response output port", "Show Default Response output port", "启用默认响应输出端口", "toggle", "on"),
    ("History", "History", "在队列中存储请求的模式", "choice", "Keep last"),
    ("Depth", "Depth", "请求队列的大小", "value", "1"),
    ("Reliability", "Reliability", "请求的传递保证", "choice", "Reliable"),
    ("Durability", "Durability", "请求的持久性", "choice", "Volatile"),
    ("Deadline", "Deadline", "接收服务请求与发送响应之间允许的最长时间", "value", "Inf"),
    ("Lifespan", "Lifespan", "服务请求被视为有效的时间长度", "value", "Inf"),
    ("Liveliness", "Liveliness", "该模块提供的、并期望服务客户端提供的活跃性报告级别 automatic", "value", None),
    ("Lease Duration", "Lease Duration", "已连接服务客户端必须在此之前声明活跃性的最长时间", "value", "Inf"),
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
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v not in (None, ''):
        parts.append("服务名称 character vector = " + _one(_v))
    # Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Type")
    if _v not in (None, ''):
        parts.append("服务类型 character vector = " + _one(_v))
    # Paired Send Response Block：要填值或数据，取实例值或占位符
    _v = _get(values, "Paired Send Response Block")
    if _v not in (None, ''):
        parts.append("配对 Send Service Response 模块的路径 block path = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出之间的间隔 = –1")
    else:
        parts.append("输出之间的间隔 = " + _one(_v))
    # Show Default Response output port：开关量，if/else 分支
    _v = _get(values, "Show Default Response output port")
    if _v is None:
        parts.append("启用默认响应输出端口 = 开")
    elif _on(_v):
        parts.append("启用默认响应输出端口 = 开")
    else:
        parts.append("启用默认响应输出端口 = 关")
    # History：选择量，按文档取值分支
    _v = _get(values, "History")
    if _v is None:
        parts.append("在队列中存储请求的模式 = Keep last")
    elif _same(_v, "Keep last"):
        parts.append("在队列中存储请求的模式 = Keep last")
    elif _same(_v, "Keep all"):
        parts.append("在队列中存储请求的模式 = Keep all")
    else:
        parts.append("在队列中存储请求的模式 = " + _one(_v))
    # Depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Depth")
    if _v in (None, ''):
        parts.append("请求队列的大小 = 1")
    else:
        parts.append("请求队列的大小 = " + _one(_v))
    # Reliability：选择量，按文档取值分支
    _v = _get(values, "Reliability")
    if _v is None:
        parts.append("请求的传递保证 = Reliable")
    elif _same(_v, "Reliable"):
        parts.append("请求的传递保证 = Reliable")
    elif _same(_v, "Best effort"):
        parts.append("请求的传递保证 = Best effort")
    else:
        parts.append("请求的传递保证 = " + _one(_v))
    # Durability：选择量，按文档取值分支
    _v = _get(values, "Durability")
    if _v is None:
        parts.append("请求的持久性 = Volatile")
    elif _same(_v, "Volatile"):
        parts.append("请求的持久性 = Volatile")
    elif _same(_v, "Transient local"):
        parts.append("请求的持久性 = Transient local")
    else:
        parts.append("请求的持久性 = " + _one(_v))
    # Deadline：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadline")
    if _v in (None, ''):
        parts.append("接收服务请求与发送响应之间允许的最长时间 = Inf")
    else:
        parts.append("接收服务请求与发送响应之间允许的最长时间 = " + _one(_v))
    # Lifespan：要填值或数据，取实例值或占位符
    _v = _get(values, "Lifespan")
    if _v in (None, ''):
        parts.append("服务请求被视为有效的时间长度 = Inf")
    else:
        parts.append("服务请求被视为有效的时间长度 = " + _one(_v))
    # Liveliness：要填值或数据，取实例值或占位符
    _v = _get(values, "Liveliness")
    if _v not in (None, ''):
        parts.append("该模块提供的、并期望服务客户端提供的活跃性报告级别 automatic = " + _one(_v))
    # Lease Duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Lease Duration")
    if _v in (None, ''):
        parts.append("已连接服务客户端必须在此之前声明活跃性的最长时间 = Inf")
    else:
        parts.append("已连接服务客户端必须在此之前声明活跃性的最长时间 = " + _one(_v))

