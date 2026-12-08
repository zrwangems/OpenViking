# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Instrument Control Toolbox/UDP_Receive.md
"""块描述：instrument.system.UDPReceive（Instrument Control Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "instrument.system.UDPReceive"
TITLE = "UDP Receive"
TOOLBOX = "Instrument Control Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Instrument Control Toolbox/UDP_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive data over UDP network from specified remote machine"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The UDP Receive block configures and opens an interface to a specified remote address using the UDP protocol. The configuration and initialization occur once at the start of the model's execution."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "Data received vector | matrix | array"),
    ("Status", "output", "New data available 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Local address", "Local address", "Local host name or", "choice", "IP address 0.0.0.0"),
    ("Local port", "Local port", "Port of local host for binding", "choice", "-1"),
    ("Enable local port sharing", "Enable local port sharing", "Allow other UDP sockets to bind to same local port", "toggle", "off"),
    ("Remote address", "Remote address", "Remote host name or address", "choice", "localhost"),
    ("Remote port", "Remote port", "Remote host port", "choice", "9090"),
    ("Verify address and port connectivity", "Verify address and port connectivity", "Remote machine connection verification button", "action", None),
    ("Output latest data", "Output latest data", "Receive latest data", "toggle", "off"),
    ("Data size", "Data size", "Number of values read", "value", "[1, 1]"),
    ("Source Data type", "Source Data type", "Output data type", "value", "uint8"),
    ("ASCII format string", "ASCII format string", "Format of string data", "choice", "%f"),
    ("Terminator", "Terminator", "Terminator", "choice", "LF"),
    ("Custom Terminator", "Custom Terminator", "Custom terminator numeric", "value", None),
    ("Byte order", "Byte order", "Sequential order of bytes", "choice", "big-endian"),
    ("Enable blocking mode", "Enable blocking mode", "Simulation waits while receiving data", "toggle", "on"),
    ("Timeout", "Timeout", "Allowed time to complete operations", "value", "10"),
    ("Block sample time", "Block sample time", "Sampling time", "value", "0.01"),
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
    # Local address：选择量，按文档取值分支
    _v = _get(values, "Local address")
    if _v is None:
        parts.append("Local host name or = IP address 0.0.0.0")
    elif _same(_v, "IP address 0.0.0.0"):
        parts.append("Local host name or = IP address 0.0.0.0")
    elif _same(_v, "local host name or IP address"):
        parts.append("Local host name or = local host name or IP address")
    else:
        parts.append("Local host name or = " + _one(_v))
    # Local port：选择量，按文档取值分支
    _v = _get(values, "Local port")
    if _v is None:
        parts.append("Port of local host for binding = -1")
    elif _same(_v, "-1"):
        parts.append("Port of local host for binding = -1")
    elif _same(_v, "local host port"):
        parts.append("Port of local host for binding = local host port")
    else:
        parts.append("Port of local host for binding = " + _one(_v))
    # Enable local port sharing：开关量，if/else 分支
    _v = _get(values, "Enable local port sharing")
    if _v is None:
        parts.append("Allow other UDP sockets to bind to same local port = off")
    elif _on(_v):
        parts.append("Allow other UDP sockets to bind to same local port = on")
    else:
        parts.append("Allow other UDP sockets to bind to same local port = off")
    # Remote address：选择量，按文档取值分支
    _v = _get(values, "Remote address")
    if _v is None:
        parts.append("Remote host name or address = localhost")
    elif _same(_v, "localhost"):
        parts.append("Remote host name or address = localhost")
    elif _same(_v, "remote host name or IP address"):
        parts.append("Remote host name or address = remote host name or IP address")
    else:
        parts.append("Remote host name or address = " + _one(_v))
    # Remote port：选择量，按文档取值分支
    _v = _get(values, "Remote port")
    if _v is None:
        parts.append("Remote host port = 9090")
    elif _same(_v, "9090"):
        parts.append("Remote host port = 9090")
    elif _same(_v, "remote host port"):
        parts.append("Remote host port = remote host port")
    else:
        parts.append("Remote host port = " + _one(_v))
    # Verify address and port connectivity：按钮型，只有帮助说明
    parts.append("Remote machine connection verification")
    # Output latest data：开关量，if/else 分支
    _v = _get(values, "Output latest data")
    if _v is None:
        parts.append("Receive latest data = off")
    elif _on(_v):
        parts.append("Receive latest data = on")
    else:
        parts.append("Receive latest data = off")
    # Data size：要填值或数据，取实例值或占位符
    _v = _get(values, "Data size")
    if _v in (None, ''):
        parts.append("Number of values read = [1, 1]")
    else:
        parts.append("Number of values read = " + _one(_v))
    # Source Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Source Data type")
    if _v in (None, ''):
        parts.append("Output data type = uint8")
    else:
        parts.append("Output data type = " + _one(_v))
    # ASCII format string：选择量，按文档取值分支
    _v = _get(values, "ASCII format string")
    if _v is None:
        parts.append("Format of string data = %f")
    elif _same(_v, "%f"):
        parts.append("Format of string data = %f")
    elif _same(_v, "numeric conversion specifiers"):
        parts.append("Format of string data = numeric conversion specifiers")
    else:
        parts.append("Format of string data = " + _one(_v))
    # Terminator：选择量，按文档取值分支
    _v = _get(values, "Terminator")
    if _v is None:
        parts.append("Terminator = LF")
    elif _same(_v, "LF"):
        parts.append("Terminator = LF")
    elif _same(_v, "CR"):
        parts.append("Terminator = CR")
    elif _same(_v, "CR/LF"):
        parts.append("Terminator = CR/LF")
    elif _same(_v, "LF/CR"):
        parts.append("Terminator = LF/CR")
    elif _same(_v, "Custom terminator"):
        parts.append("Terminator = Custom terminator")
    else:
        parts.append("Terminator = " + _one(_v))
    # Custom Terminator：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom Terminator")
    if _v not in (None, ''):
        parts.append("Custom terminator numeric = " + _one(_v))
    # Byte order：选择量，按文档取值分支
    _v = _get(values, "Byte order")
    if _v is None:
        parts.append("Sequential order of bytes = big-endian")
    elif _same(_v, "big-endian"):
        parts.append("Sequential order of bytes = big-endian")
    elif _same(_v, "little-endian"):
        parts.append("Sequential order of bytes = little-endian")
    else:
        parts.append("Sequential order of bytes = " + _one(_v))
    # Enable blocking mode：开关量，if/else 分支
    _v = _get(values, "Enable blocking mode")
    if _v is None:
        parts.append("Simulation waits while receiving data = on")
    elif _on(_v):
        parts.append("Simulation waits while receiving data = on")
    else:
        parts.append("Simulation waits while receiving data = off")
    # Timeout：要填值或数据，取实例值或占位符
    _v = _get(values, "Timeout")
    if _v in (None, ''):
        parts.append("Allowed time to complete operations = 10")
    else:
        parts.append("Allowed time to complete operations = " + _one(_v))
    # Block sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Block sample time")
    if _v in (None, ''):
        parts.append("Sampling time = 0.01")
    else:
        parts.append("Sampling time = " + _one(_v))

