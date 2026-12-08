# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Embedded Coder/Embedded Targets/Host Communication/UDP_Receive.md
"""块描述：UDP Receive（Embedded Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "UDP Receive"
TITLE = "UDP Receive"
TOOLBOX = "Embedded Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Embedded Coder/Embedded Targets/Host Communication/UDP_Receive.md",
    "DSP System Toolbox/Sources/UDP_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "接收 UDP 数据包"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "UDP Receive 模块从 IP 网络端口接收 UDP 数据包，并将其保存到其缓冲区。由于 UDP 传输协议的特性，接收方不保证能收到您使用 UDP Send 模块发送的所有数据包。在每个采样中，该模块将单个 UDP 数据包的内容作为数据向量输出。 该模块接收 UDP 数据包所用的本地 IP 端口号在生成的代码中是可调的。此模块生成的代码依赖于预构建的 .dll 文件。您可以在 MATLAB® 环境之外运行此代码或重新部署它，但必须考虑额外的 .dll 文件。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "UDP 数据包 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Local IP port", "Local IP port", "IP 端口号", "value", "IP port 25000"),
    ("Remote IP address ('0.0.0.0' to accept all)", "Remote IP address ('0.0.0.0' to accept all)", "接受数据包的 IP 地址", "choice", "'0.0.0.0'"),
    ("Receive buffer size (bytes)", "Receive buffer size (bytes)", "接收", "value", "UDP packets 8192"),
    ("Maximum length for Message", "Maximum length for Message", "输出数据的最大长度", "value", "255"),
    ("Data type for Message", "Data type for Message", "消息的数据类型", "value", "uint8"),
    ("Message is complex", "Message is complex", "消息数据复杂度", "toggle", "off"),
    ("Output variable-size signal", "Output variable-size signal", "长度可变的消息输出", "toggle", "on"),
    ("Blocking time (seconds)", "Blocking time (seconds)", "等待", "value", "UDP packet inf"),
    ("Sample time (seconds)", "Sample time (seconds)", "调用模块的频率", "value", "0.01"),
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
    # Local IP port：要填值或数据，取实例值或占位符
    _v = _get(values, "Local IP port")
    if _v in (None, ''):
        parts.append("IP 端口号 = 25000")
    else:
        parts.append("IP 端口号 = " + _one(_v))
    # Remote IP address ('0.0.0.0' to accept all)：选择量，按文档取值分支
    _v = _get(values, "Remote IP address ('0.0.0.0' to accept all)")
    if _v is None:
        parts.append("接受数据包的 IP 地址 = '0.0.0.0'")
    elif _same(_v, "'0.0.0.0'"):
        parts.append("接受数据包的 IP 地址 = '0.0.0.0'")
    elif _same(_v, "IP address"):
        parts.append("接受数据包的 IP 地址 = IP address")
    else:
        parts.append("接受数据包的 IP 地址 = " + _one(_v))
    # Receive buffer size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive buffer size (bytes)")
    if _v in (None, ''):
        parts.append("接收 = UDP 数据包的缓冲区大小 8192")
    else:
        parts.append("接收 = " + _one(_v))
    # Maximum length for Message：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum length for Message")
    if _v in (None, ''):
        parts.append("输出数据的最大长度 = 255")
    else:
        parts.append("输出数据的最大长度 = " + _one(_v))
    # Data type for Message：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type for Message")
    if _v in (None, ''):
        parts.append("消息的数据类型 = uint8")
    else:
        parts.append("消息的数据类型 = " + _one(_v))
    # Message is complex：开关量，if/else 分支
    _v = _get(values, "Message is complex")
    if _v is None:
        parts.append("消息数据复杂度 = 关")
    elif _on(_v):
        parts.append("消息数据复杂度 = 开")
    else:
        parts.append("消息数据复杂度 = 关")
    # Output variable-size signal：开关量，if/else 分支
    _v = _get(values, "Output variable-size signal")
    if _v is None:
        parts.append("长度可变的消息输出 = 开")
    elif _on(_v):
        parts.append("长度可变的消息输出 = 开")
    else:
        parts.append("长度可变的消息输出 = 关")
    # Blocking time (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Blocking time (seconds)")
    if _v in (None, ''):
        parts.append("等待 = UDP 数据包的秒数 inf")
    else:
        parts.append("等待 = " + _one(_v))
    # Sample time (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (seconds)")
    if _v in (None, ''):
        parts.append("调用模块的频率 = 0.01")
    else:
        parts.append("调用模块的频率 = " + _one(_v))

