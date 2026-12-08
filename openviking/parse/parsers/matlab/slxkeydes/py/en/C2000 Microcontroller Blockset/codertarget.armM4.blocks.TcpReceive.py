# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/F2838x/M4/TCP_Receive.md
"""块描述：codertarget.armM4.blocks.TcpReceive（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.armM4.blocks.TcpReceive"
TITLE = "TCP Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F2838x/M4/TCP_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive data over TCP/IP network from remote host"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The TCP Receive block receives data from a remote host or other target hardware over a network. The server must be up and running before deploying the model that contains the TCP Receive block to the target."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "Output data vector"),
    ("Status", "output", "Requested data received at given time step scalar"),
    ("Length", "output", "Receive data length scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection mode", "Connection mode", "Set the block as server or client", "choice", "Server"),
    ("Local IP Port", "Local IP Port", "IP port on receiving host from which data is received", "value", "25000"),
    ("Server IP Address", "Server IP Address", "Remote", "value", "IP address of server from which data is received 192.168.1.10"),
    ("Server IP Port", "Server IP Port", "Remote", "value", "IP port on server from which data is received 25002"),
    ("Data type", "Data type", "Data type of received data", "value", "uint8"),
    ("Enable variable length", "Enable variable length", "Enable to receive variable data length", "toggle", "off"),
    ("Data size (N)", "Data size (N)", "Number of data bytes in received data", "value", "1"),
    ("Maximum data size (N)", "Maximum data size (N)", "Maximum length of data", "value", "1"),
    ("Wait until data received", "Wait until data received", "Wait until requested data is available", "toggle", "on"),
    ("Sample time", "Sample time", "Interval at which block reads data from sending host", "value", "0.1"),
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
    # Connection mode：选择量，按文档取值分支
    _v = _get(values, "Connection mode")
    if _v is None:
        parts.append("Set the block as server or client = Server")
    elif _same(_v, "Server"):
        parts.append("Set the block as server or client = Server")
    elif _same(_v, "Client"):
        parts.append("Set the block as server or client = Client")
    else:
        parts.append("Set the block as server or client = " + _one(_v))
    # Local IP Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Local IP Port")
    if _v in (None, ''):
        parts.append("IP port on receiving host from which data is received = 25000")
    else:
        parts.append("IP port on receiving host from which data is received = " + _one(_v))
    # Server IP Address：要填值或数据，取实例值或占位符
    _v = _get(values, "Server IP Address")
    if _v in (None, ''):
        parts.append("Remote = IP address of server from which data is received 192.168.1.10")
    else:
        parts.append("Remote = " + _one(_v))
    # Server IP Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Server IP Port")
    if _v in (None, ''):
        parts.append("Remote = IP port on server from which data is received 25002")
    else:
        parts.append("Remote = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Data type of received data = uint8")
    else:
        parts.append("Data type of received data = " + _one(_v))
    # Enable variable length：开关量，if/else 分支
    _v = _get(values, "Enable variable length")
    if _v is None:
        parts.append("Enable to receive variable data length = off")
    elif _on(_v):
        parts.append("Enable to receive variable data length = on")
    else:
        parts.append("Enable to receive variable data length = off")
    # Data size (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Data size (N)")
    if _v in (None, ''):
        parts.append("Number of data bytes in received data = 1")
    else:
        parts.append("Number of data bytes in received data = " + _one(_v))
    # Maximum data size (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum data size (N)")
    if _v in (None, ''):
        parts.append("Maximum length of data = 1")
    else:
        parts.append("Maximum length of data = " + _one(_v))
    # Wait until data received：开关量，if/else 分支
    _v = _get(values, "Wait until data received")
    if _v is None:
        parts.append("Wait until requested data is available = on")
    elif _on(_v):
        parts.append("Wait until requested data is available = on")
    else:
        parts.append("Wait until requested data is available = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Interval at which block reads data from sending host = 0.1")
    else:
        parts.append("Interval at which block reads data from sending host = " + _one(_v))

