# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2803x/CAN_Receive.md
"""块描述：C28x CAN Receive（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x CAN Receive"
TITLE = "CAN Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2803x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C280x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C281x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/CAN_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Enhanced Controller Area Network receive mailbox"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CAN Receive block generates source code for receiving enhanced Controller Area Network (CAN) messages through an CAN mailbox."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("f()", "output", "Function call port scalar"),
    ("Msg", "output", "Message data port vector"),
    ("len", "output", "Length of output message scalar"),
    ("ID", "output", "Output message identifier scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "Module", "CAN module the block configures", "choice", "CAN_A"),
    ("Mailbox number(0–31)", "Mailbox number(0–31)", "Sets value of mailbox number register", "value", "(MBNR) 0"),
    ("Message identifier", "Message identifier", "Sets value of message identifier register", "choice", "(MID) bin2dec('111000111')"),
    ("Message type", "Message type", "Message identifier type Standard", "choice", "(11-bit identifier)"),
    ("Enable acceptance filter", "Enable acceptance filter", "Enable to use ID filtering", "toggle", "off"),
    ("Message identifier mask", "Message identifier mask", "identifier mask", "choice", "0"),
    ("Sample time", "Sample time", "Frequency at which mailbox is polled for new message", "value", "1"),
    ("Data type", "Data type", "Output message data type", "choice", "uint16"),
    ("Initial output", "Initial output", "Sets output before receiving data", "value", "0"),
    ("Action when message not received", "Action when message not received", "Action when no new CAN message received", "choice", "Output last message received"),
    ("Output message ID", "Output message ID", "Output message identifier status", "toggle", "off"),
    ("Output message length", "Output message length", "Output message length in bytes", "toggle", "off"),
    ("Post interrupt when message is received", "Post interrupt when message is received", "Posts asynchronous interrupt when message is received", "toggle", "off"),
    ("Interrupt line", "Interrupt line", "Interrupt line of asynchronous interrupt", "choice", "0"),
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
    # Module：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("CAN module the block configures = CAN_A")
    elif _same(_v, "CAN_A"):
        parts.append("CAN module the block configures = CAN_A")
    elif _same(_v, "CAN_B"):
        parts.append("CAN module the block configures = CAN_B")
    else:
        parts.append("CAN module the block configures = " + _one(_v))
    # Mailbox number(0–31)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mailbox number(0–31)")
    if _v in (None, ''):
        parts.append("Sets value of mailbox number register = (MBNR) 0")
    else:
        parts.append("Sets value of mailbox number register = " + _one(_v))
    # Message identifier：选择量，按文档取值分支
    _v = _get(values, "Message identifier")
    if _v is None:
        parts.append("Sets value of message identifier register = (MID) bin2dec('111000111')")
    elif _same(_v, "(MID) bin2dec('111000111')"):
        parts.append("Sets value of message identifier register = (MID) bin2dec('111000111')")
    elif _same(_v, "numeric identifier of length 11 or 29 bits"):
        parts.append("Sets value of message identifier register = numeric identifier of length 11 or 29 bits")
    else:
        parts.append("Sets value of message identifier register = " + _one(_v))
    # Message type：选择量，按文档取值分支
    _v = _get(values, "Message type")
    if _v is None:
        parts.append("Message identifier type Standard = (11-bit identifier)")
    elif _same(_v, "(11-bit identifier)"):
        parts.append("Message identifier type Standard = (11-bit identifier)")
    elif _same(_v, "Extended (29-bit identifier)"):
        parts.append("Message identifier type Standard = Extended (29-bit identifier)")
    else:
        parts.append("Message identifier type Standard = " + _one(_v))
    # Enable acceptance filter：开关量，if/else 分支
    _v = _get(values, "Enable acceptance filter")
    if _v is None:
        parts.append("Enable to use ID filtering = off")
    elif _on(_v):
        parts.append("Enable to use ID filtering = on")
    else:
        parts.append("Enable to use ID filtering = off")
    # Message identifier mask：选择量，按文档取值分支
    _v = _get(values, "Message identifier mask")
    if _v is None:
        parts.append("identifier mask = 0")
    elif _same(_v, "0"):
        parts.append("identifier mask = 0")
    elif _same(_v, "1"):
        parts.append("identifier mask = 1")
    elif _same(_v, "numeric identifier of length 11 or 29 bits"):
        parts.append("identifier mask = numeric identifier of length 11 or 29 bits")
    else:
        parts.append("identifier mask = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Frequency at which mailbox is polled for new message = 1")
    else:
        parts.append("Frequency at which mailbox is polled for new message = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Output message data type = uint16")
    elif _same(_v, "uint16"):
        parts.append("Output message data type = uint16")
    elif _same(_v, "uint8"):
        parts.append("Output message data type = uint8")
    elif _same(_v, "uint32"):
        parts.append("Output message data type = uint32")
    elif _same(_v, "CAN_MESSAGE_TYPE"):
        parts.append("Output message data type = CAN_MESSAGE_TYPE")
    else:
        parts.append("Output message data type = " + _one(_v))
    # Initial output：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("Sets output before receiving data = 0")
    else:
        parts.append("Sets output before receiving data = " + _one(_v))
    # Action when message not received：选择量，按文档取值分支
    _v = _get(values, "Action when message not received")
    if _v is None:
        parts.append("Action when no new CAN message received = Output last message received")
    elif _same(_v, "Output last message received"):
        parts.append("Action when no new CAN message received = Output last message received")
    elif _same(_v, "Reset all fields to zero"):
        parts.append("Action when no new CAN message received = Reset all fields to zero")
    else:
        parts.append("Action when no new CAN message received = " + _one(_v))
    # Output message ID：开关量，if/else 分支
    _v = _get(values, "Output message ID")
    if _v is None:
        parts.append("Output message identifier status = off")
    elif _on(_v):
        parts.append("Output message identifier status = on")
    else:
        parts.append("Output message identifier status = off")
    # Output message length：开关量，if/else 分支
    _v = _get(values, "Output message length")
    if _v is None:
        parts.append("Output message length in bytes = off")
    elif _on(_v):
        parts.append("Output message length in bytes = on")
    else:
        parts.append("Output message length in bytes = off")
    # Post interrupt when message is received：开关量，if/else 分支
    _v = _get(values, "Post interrupt when message is received")
    if _v is None:
        parts.append("Posts asynchronous interrupt when message is received = off")
    elif _on(_v):
        parts.append("Posts asynchronous interrupt when message is received = on")
    else:
        parts.append("Posts asynchronous interrupt when message is received = off")
    # Interrupt line：选择量，按文档取值分支
    _v = _get(values, "Interrupt line")
    if _v is None:
        parts.append("Interrupt line of asynchronous interrupt = 0")
    elif _same(_v, "0"):
        parts.append("Interrupt line of asynchronous interrupt = 0")
    elif _same(_v, "1"):
        parts.append("Interrupt line of asynchronous interrupt = 1")
    else:
        parts.append("Interrupt line of asynchronous interrupt = " + _one(_v))

