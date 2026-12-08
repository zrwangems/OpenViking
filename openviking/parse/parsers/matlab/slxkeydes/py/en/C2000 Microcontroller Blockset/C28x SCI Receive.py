# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2802x/SCI_Receive.md
"""块描述：C28x SCI Receive（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x SCI Receive"
TITLE = "SCI Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2803x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C280x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C281x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28p55x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/SCI_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive data on target via serial communication interface (SCI) from host"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SCI Receive block supports asynchronous serial digital communication between the processor and other asynchronous peripherals. This block receives scalar or vector data using the specified SCI hardware module."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Length", "input", "Data length received from input port scalar"),
    ("Data", "output", "Data received from serial bus scalar | vector"),
    ("status", "output", "Status of serial communication scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("SCI module", "SCI module", "SCI module for communication", "choice", "A"),
    ("Additional package header", "Additional package header", "Indicates start of data", "choice", "'S'"),
    ("Additional package terminator", "Additional package terminator", "Indicates end of data", "choice", "'E'"),
    ("Number of retries for header receive check", "Number of retries for header receive check", "Custom retrial count for header receive check", "value", "16"),
    ("Data type", "Data type", "Data type of output data", "value", "uint8"),
    ("Data length option", "Data length option", "Data length the block receives", "choice", "Length via dialog"),
    ("Data length", "Data length", "Number of data types the block receives", "value", "1"),
    ("Max data length", "Max data length", "Maximum number of data types the block receives", "value", "1"),
    ("Initial output", "Initial output", "Default value output from block", "value", "0"),
    ("Action taken when connection times out", "Action taken when connection times out", "Select type of output when connection times out", "choice", "Output the last received value"),
    ("Output value when connection times out", "Output value when connection times out", "Custom output value from block when connection times out", "value", "0"),
    ("Sample time", "Sample time", "Frequency at which data is read from", "value", "SCI device 0.1"),
    ("Wait until data received", "Wait until data received", "Wait until requested data is available", "toggle", "off"),
    ("Timeout", "Timeout", "Amount of time in seconds the block waits until data is received", "value", "inf"),
    ("Output receiving status", "Output receiving status", "Status of serial communication", "toggle", "off"),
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
    # SCI module：选择量，按文档取值分支
    _v = _get(values, "SCI module")
    if _v is None:
        parts.append("SCI module for communication = A")
    elif _same(_v, "A"):
        parts.append("SCI module for communication = A")
    elif _same(_v, "B"):
        parts.append("SCI module for communication = B")
    elif _same(_v, "C"):
        parts.append("SCI module for communication = C")
    elif _same(_v, "D"):
        parts.append("SCI module for communication = D")
    else:
        parts.append("SCI module for communication = " + _one(_v))
    # Additional package header：选择量，按文档取值分支
    _v = _get(values, "Additional package header")
    if _v is None:
        parts.append("Indicates start of data = 'S'")
    elif _same(_v, "'S'"):
        parts.append("Indicates start of data = 'S'")
    elif _same(_v, "string"):
        parts.append("Indicates start of data = string")
    elif _same(_v, "char"):
        parts.append("Indicates start of data = char")
    elif _same(_v, "number from 0 to 255"):
        parts.append("Indicates start of data = number from 0 to 255")
    else:
        parts.append("Indicates start of data = " + _one(_v))
    # Additional package terminator：选择量，按文档取值分支
    _v = _get(values, "Additional package terminator")
    if _v is None:
        parts.append("Indicates end of data = 'E'")
    elif _same(_v, "'E'"):
        parts.append("Indicates end of data = 'E'")
    elif _same(_v, "string"):
        parts.append("Indicates end of data = string")
    elif _same(_v, "char"):
        parts.append("Indicates end of data = char")
    elif _same(_v, "number from 0 to 255"):
        parts.append("Indicates end of data = number from 0 to 255")
    else:
        parts.append("Indicates end of data = " + _one(_v))
    # Number of retries for header receive check：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of retries for header receive check")
    if _v in (None, ''):
        parts.append("Custom retrial count for header receive check = 16")
    else:
        parts.append("Custom retrial count for header receive check = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Data type of output data = uint8")
    else:
        parts.append("Data type of output data = " + _one(_v))
    # Data length option：选择量，按文档取值分支
    _v = _get(values, "Data length option")
    if _v is None:
        parts.append("Data length the block receives = Length via dialog")
    elif _same(_v, "Length via dialog"):
        parts.append("Data length the block receives = Length via dialog")
    elif _same(_v, "Length via input port"):
        parts.append("Data length the block receives = Length via input port")
    elif _same(_v, "Variable length"):
        parts.append("Data length the block receives = Variable length")
    else:
        parts.append("Data length the block receives = " + _one(_v))
    # Data length：要填值或数据，取实例值或占位符
    _v = _get(values, "Data length")
    if _v in (None, ''):
        parts.append("Number of data types the block receives = 1")
    else:
        parts.append("Number of data types the block receives = " + _one(_v))
    # Max data length：要填值或数据，取实例值或占位符
    _v = _get(values, "Max data length")
    if _v in (None, ''):
        parts.append("Maximum number of data types the block receives = 1")
    else:
        parts.append("Maximum number of data types the block receives = " + _one(_v))
    # Initial output：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("Default value output from block = 0")
    else:
        parts.append("Default value output from block = " + _one(_v))
    # Action taken when connection times out：选择量，按文档取值分支
    _v = _get(values, "Action taken when connection times out")
    if _v is None:
        parts.append("Select type of output when connection times out = Output the last received value")
    elif _same(_v, "Output the last received value"):
        parts.append("Select type of output when connection times out = Output the last received value")
    elif _same(_v, "Output custom value"):
        parts.append("Select type of output when connection times out = Output custom value")
    else:
        parts.append("Select type of output when connection times out = " + _one(_v))
    # Output value when connection times out：要填值或数据，取实例值或占位符
    _v = _get(values, "Output value when connection times out")
    if _v in (None, ''):
        parts.append("Custom output value from block when connection times out = 0")
    else:
        parts.append("Custom output value from block when connection times out = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Frequency at which data is read from = SCI device 0.1")
    else:
        parts.append("Frequency at which data is read from = " + _one(_v))
    # Wait until data received：开关量，if/else 分支
    _v = _get(values, "Wait until data received")
    if _v is None:
        parts.append("Wait until requested data is available = off")
    elif _on(_v):
        parts.append("Wait until requested data is available = on")
    else:
        parts.append("Wait until requested data is available = off")
    # Timeout：要填值或数据，取实例值或占位符
    _v = _get(values, "Timeout")
    if _v in (None, ''):
        parts.append("Amount of time in seconds the block waits until data is received = inf")
    else:
        parts.append("Amount of time in seconds the block waits until data is received = " + _one(_v))
    # Output receiving status：开关量，if/else 分支
    _v = _get(values, "Output receiving status")
    if _v is None:
        parts.append("Status of serial communication = off")
    elif _on(_v):
        parts.append("Status of serial communication = on")
    else:
        parts.append("Status of serial communication = off")

