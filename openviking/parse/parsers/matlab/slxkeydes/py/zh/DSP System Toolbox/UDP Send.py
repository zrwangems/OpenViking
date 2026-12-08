# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Sinks/UDP_Send.md
"""块描述：UDP Send（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "UDP Send"
TITLE = "UDP Send"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Sinks/UDP_Send.md",
    "Embedded Coder/Embedded Targets/Host Communication/UDP_Send.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "发送 UDP 消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "UDP Send 模块使用用户数据报协议 (UDP) 通过网络发送数据包。UDP 是一种简单的基于消息的无连接协议，不具有端到端连接。该协议从源到目标单向发送数据包，而不验证接收方是否已准备好。该协议没有握手机制。数据包可能因多种原因被丢弃。UDP 中没有确认、重传或超时。然而，UDP 是一种非常简单的传输协议，适用于对时间敏感的应用，在这类应用中，丢弃数据包比等待因重传而延迟的数据包更可取。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "输入数据向量 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Remote IP address ('255.255.255.255' for broadcast)", "Remote IP address ('255.255.255.255' for broadcast)", "从中接受 UDP 数据包的 IP 地址", "choice", "'127.0.0.1'"),
    ("Remote IP port", "Remote IP port", "远程", "value", "IP port 25000"),
    ("Local IP port source", "Local IP port source", "本地 IP 端口的来源", "choice", "Automatically determine"),
    ("Local IP port", "Local IP port", "本地", "value", "IP port -1"),
    ("Send buffer size (bytes)", "Send buffer size (bytes)", "发送", "value", "UDP packets 8192"),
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
    # Remote IP address ('255.255.255.255' for broadcast)：选择量，按文档取值分支
    _v = _get(values, "Remote IP address ('255.255.255.255' for broadcast)")
    if _v is None:
        parts.append("从中接受 UDP 数据包的 IP 地址 = '127.0.0.1'")
    elif _same(_v, "'127.0.0.1'"):
        parts.append("从中接受 UDP 数据包的 IP 地址 = '127.0.0.1'")
    elif _same(_v, "IP address"):
        parts.append("从中接受 UDP 数据包的 IP 地址 = IP address")
    elif _same(_v, "string"):
        parts.append("从中接受 UDP 数据包的 IP 地址 = string")
    else:
        parts.append("从中接受 UDP 数据包的 IP 地址 = " + _one(_v))
    # Remote IP port：要填值或数据，取实例值或占位符
    _v = _get(values, "Remote IP port")
    if _v in (None, ''):
        parts.append("远程 = IP 端口号 25000")
    else:
        parts.append("远程 = " + _one(_v))
    # Local IP port source：选择量，按文档取值分支
    _v = _get(values, "Local IP port source")
    if _v is None:
        parts.append("本地 IP 端口的来源 = Automatically determine")
    elif _same(_v, "Automatically determine"):
        parts.append("本地 IP 端口的来源 = Automatically determine")
    elif _same(_v, "Specify via dialog"):
        parts.append("本地 IP 端口的来源 = Specify via dialog")
    else:
        parts.append("本地 IP 端口的来源 = " + _one(_v))
    # Local IP port：要填值或数据，取实例值或占位符
    _v = _get(values, "Local IP port")
    if _v in (None, ''):
        parts.append("本地 = IP 端口号 -1")
    else:
        parts.append("本地 = " + _one(_v))
    # Send buffer size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Send buffer size (bytes)")
    if _v in (None, ''):
        parts.append("发送 = UDP 数据包的缓冲区大小 8192")
    else:
        parts.append("发送 = " + _one(_v))

