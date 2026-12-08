# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/F28M35x/M3/UDP_Receive.md
"""块描述：UdpReceive（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "UdpReceive"
TITLE = "UDP Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F28M35x/M3/UDP_Receive.md",
    "C2000 Microcontroller Blockset/F28M36x/M3/UDP_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 UDP 主机接收 UDP 数据包"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "UDP Receive 模块从 UDP 主机接收 UDP 数据包。可将该模块用于无状态且无连接的数据交换。 在每个采样中，模块将 UDP 数据包的内容输出为数据向量，其大小由 Data size (N) 参数指定。 模块使用 Local IP Port 参数指定的端口号，从 Remote IP address (0.0.0.0 for accepting all) 参数指定的 IP 地址接收数据包。 您可以选择以阻塞或非阻塞模式接收 UDP 数据包。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "从发送 UDP 主机接收的 UDP 数据包 vector"),
    ("Status", "output", "确定在给定时步是否接收到请求的数据 scalar"),
    ("Length", "output", "可变长度 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Local IP Port", "Local IP Port", "接收 UDP 主机上的", "value", "UDP host 25000"),
    ("Remote IP address (0.0.0.0 for accepting all)", "Remote IP address (0.0.0.0 for accepting all)", "模块从其接收 UDP 数据包的", "choice", "UDP packets 192.1.168.10"),
    ("Data type", "Data type", "UDP 数据包中元素的数据类型", "value", "UDP packets uint8"),
    ("Data size (N)", "Data size (N)", "每个 UDP 数据包中的数据元素数量 1", "value", None),
    ("Enable variable length", "Enable variable length", "可变长度", "toggle", "off"),
    ("Maximum data size (N)", "Maximum data size (N)", "数据最大长度", "value", "1"),
    ("Wait until data received", "Wait until data received", "等待请求的数据可用", "toggle", "on"),
    ("Sample time", "Sample time", "此模块从发送 UDP 主机读取数据包的频率 0.1", "value", None),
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
    # Local IP Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Local IP Port")
    if _v in (None, ''):
        parts.append("接收 UDP 主机上的 = IP 端口 25000")
    else:
        parts.append("接收 UDP 主机上的 = " + _one(_v))
    # Remote IP address (0.0.0.0 for accepting all)：选择量，按文档取值分支
    _v = _get(values, "Remote IP address (0.0.0.0 for accepting all)")
    if _v is None:
        parts.append("模块从其接收 UDP 数据包的 = IP 地址 192.1.168.10")
    elif _same(_v, "UDP packets 192.1.168.10"):
        parts.append("模块从其接收 UDP 数据包的 = IP 地址 192.1.168.10")
    elif _same(_v, "0.0.0.0"):
        parts.append("模块从其接收 UDP 数据包的 = 0.0.0.0")
    else:
        parts.append("模块从其接收 UDP 数据包的 = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("UDP 数据包中元素的数据类型 = uint8")
    else:
        parts.append("UDP 数据包中元素的数据类型 = " + _one(_v))
    # Data size (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Data size (N)")
    if _v not in (None, ''):
        parts.append("每个 UDP 数据包中的数据元素数量 1 = " + _one(_v))
    # Enable variable length：开关量，if/else 分支
    _v = _get(values, "Enable variable length")
    if _v is None:
        parts.append("可变长度 = 关")
    elif _on(_v):
        parts.append("可变长度 = 开")
    else:
        parts.append("可变长度 = 关")
    # Maximum data size (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum data size (N)")
    if _v in (None, ''):
        parts.append("数据最大长度 = 1")
    else:
        parts.append("数据最大长度 = " + _one(_v))
    # Wait until data received：开关量，if/else 分支
    _v = _get(values, "Wait until data received")
    if _v is None:
        parts.append("等待请求的数据可用 = 开")
    elif _on(_v):
        parts.append("等待请求的数据可用 = 开")
    else:
        parts.append("等待请求的数据可用 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("此模块从发送 UDP 主机读取数据包的频率 0.1 = " + _one(_v))

