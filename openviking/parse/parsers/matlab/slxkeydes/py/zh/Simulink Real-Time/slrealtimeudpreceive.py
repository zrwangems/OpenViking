# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Real-Time/IP/UDP_Receive.md
"""块描述：slrealtimeudpreceive（Simulink Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "slrealtimeudpreceive"
TITLE = "UDP Receive"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Real-Time/IP/UDP_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过 UDP 网络从远程设备接收数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "UDP Receive 模块通过 UDP 网络从远程设备接收数据。它可通过连接 MATLAB® 开发计算机与 Speedgoat® 目标计算机的通道接收数据，或通过专用以太网卡实现数据接收。若使用专用以太网卡，请使用 Speedgoat 配置工具来配置专用以太网板。 参数 Local IP address 在以下两种情况下生效：当模块在目标计算机上的实时应用程序中执行时，或在开发计算机上的模型仿真中执行时。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "接收到的数据 向量"),
    ("Length", "output", "接收的字节数 双精度"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use host-target connection", "Use host-target connection", "在开发计算机和目标计算机之间使用以太网连接", "choice", "'off'"),
    ("Local IP address", "Local IP address", "接收数据的目标 IP 地址 Use host-target connection", "value", None),
    ("Local port", "Local port", "接收数据的目标 UDP 端口 1–65535", "value", None),
    ("Receive width", "Receive width", "Data 输出向量的宽度 1–65504", "value", None),
    ("Receive from any source", "Receive from any source", "使接收方接受来自任何 IP 地址的数据", "toggle", "on"),
    ("From IP address", "From IP address", "接收数据的来源 x.x.x.x", "value", None),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "choice", "-1"),
    ("Enable Simulink messages", "Enable Simulink messages", "数据作为消息", "toggle", "off"),
    ("Maximum messages per timestep", "Maximum messages per timestep", "消息限值", "choice", "1"),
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
    # Use host-target connection：选择量，按文档取值分支
    _v = _get(values, "Use host-target connection")
    if _v is None:
        parts.append("在开发计算机和目标计算机之间使用以太网连接 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("在开发计算机和目标计算机之间使用以太网连接 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("在开发计算机和目标计算机之间使用以太网连接 = 'on'")
    else:
        parts.append("在开发计算机和目标计算机之间使用以太网连接 = " + _one(_v))
    # Local IP address：要填值或数据，取实例值或占位符
    _v = _get(values, "Local IP address")
    if _v not in (None, ''):
        parts.append("接收数据的目标 IP 地址 Use host-target connection = " + _one(_v))
    # Local port：要填值或数据，取实例值或占位符
    _v = _get(values, "Local port")
    if _v not in (None, ''):
        parts.append("接收数据的目标 UDP 端口 1–65535 = " + _one(_v))
    # Receive width：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive width")
    if _v not in (None, ''):
        parts.append("Data 输出向量的宽度 1–65504 = " + _one(_v))
    # Receive from any source：开关量，if/else 分支
    _v = _get(values, "Receive from any source")
    if _v is None:
        parts.append("使接收方接受来自任何 IP 地址的数据 = 开")
    elif _on(_v):
        parts.append("使接收方接受来自任何 IP 地址的数据 = 开")
    else:
        parts.append("使接收方接受来自任何 IP 地址的数据 = 关")
    # From IP address：要填值或数据，取实例值或占位符
    _v = _get(values, "From IP address")
    if _v not in (None, ''):
        parts.append("接收数据的来源 x.x.x.x = " + _one(_v))
    # Sample time (-1 for inherited)：选择量，按文档取值分支
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v is None:
        parts.append("模块采样时间 = -1")
    elif _same(_v, "-1"):
        parts.append("模块采样时间 = -1")
    elif _same(_v, "numeric"):
        parts.append("模块采样时间 = 数值")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Enable Simulink messages：开关量，if/else 分支
    _v = _get(values, "Enable Simulink messages")
    if _v is None:
        parts.append("数据作为消息 = 关")
    elif _on(_v):
        parts.append("数据作为消息 = 开")
    else:
        parts.append("数据作为消息 = 关")
    # Maximum messages per timestep：选择量，按文档取值分支
    _v = _get(values, "Maximum messages per timestep")
    if _v is None:
        parts.append("消息限值 = 1")
    elif _same(_v, "1"):
        parts.append("消息限值 = 1")
    elif _same(_v, "int"):
        parts.append("消息限值 = int")
    else:
        parts.append("消息限值 = " + _one(_v))

