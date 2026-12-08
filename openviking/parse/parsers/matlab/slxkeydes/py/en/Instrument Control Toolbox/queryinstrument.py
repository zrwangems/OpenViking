# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Instrument Control Toolbox/Query_Instrument.md
"""块描述：queryinstrument（Instrument Control Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "queryinstrument"
TITLE = "Query Instrument"
TOOLBOX = "Instrument Control Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Instrument Control Toolbox/Query_Instrument.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Communicate with VISA resources"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The VISA block communicates with a VISA resource. You can use this block to send or receive data, as well as query the VISA resource, depending on the configuration."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Data to send vector | matrix | array"),
    ("Data", "output", "Data received vector | matrix | array"),
    ("Status", "output", "Instrument status 1 | 0"),
    ("Instrument error", "output", "Error message from instrument string"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Block sample time", "Block sample time", "Time interval between samples", "choice", "-1"),
    ("Resource name", "Resource name", "VISA resource name available VISA resources", "value", None),
    ("Vendor", "Vendor", "Instrument manufacturer Read-only: instrument manufacturer name", "value", None),
    ("Model", "Model", "Instrument model Read-only: instrument model name", "value", None),
    ("Serial Number", "Serial Number", "Unique serial number associated with instrument Read-only: instrument serial number", "value", None),
    ("VISA resource type", "VISA resource type", "Type of VISA resource to configure TCP/IP", "choice", "Socket"),
    ("Board index", "Board index", "Board index to connect to positive integer", "value", None),
    ("IP address", "IP address", "IP address to connect to IP address", "value", None),
    ("Port number", "Port number", "Port number to use for connection", "value", "4880"),
    ("Device ID", "Device ID", "ID of device to connect to positive integer", "value", None),
    ("EOI Mode", "EOI Mode", "EOI mode", "toggle", "on"),
    ("Byte order", "Byte order", "Sequential order of bytes", "choice", "little-endian"),
    ("Read terminator", "Read terminator", "Terminator character for reading data", "choice", "off"),
    ("Write terminator", "Write terminator", "Terminator character for writing data", "choice", "LF"),
    ("Data bits", "Data bits", "Number of bits to represent one character of data", "choice", "8"),
    ("Parity", "Parity", "Parity bit type", "choice", "none"),
    ("Stop bits", "Stop bits", "Pattern of bits that indicates the end of a character", "value", "1"),
    ("Flow control", "Flow control", "Mode for managing data transmission rate", "choice", "none"),
    ("Baud rate", "Baud rate", "Communication speed", "value", "9600"),
    ("Timeout", "Timeout", "Allowed time to complete operations", "choice", "10"),
    ("Instrument identification command", "Instrument identification command", "SCPI command to send to your instrument", "choice", "*IDN?"),
    ("Validate and test connection", "Validate and test connection", "VISA resource connection verification button", "action", None),
    ("Response", "Response", "Instrument query response Read-only: string scalar", "value", None),
    ("Initialization commands", "Initialization commands", "SCPI command to send to your instrument", "choice", "*RST;*CLS"),
    ("MATLAB Code", "MATLAB Code", "MATLAB ® code to send to your instrument MATLAB code", "value", None),
    ("Instrument error check command", "Instrument error check command", "SCPI command to send to your instrument", "choice", "SYSTem:ERRor?"),
    ("Upload initialization commands and check instrument error status", "Upload initialization commands and check instrument error status", "Initialization and error check commands upload button", "action", None),
    ("Instrument status", "Instrument status", "Instrument initialization response Read-only: string scalar", "value", None),
    ("SCPI Command", "SCPI Command", "SCPI command to send to your instrument SCPI command", "value", None),
    ("Binary command", "Binary command", "Binary command to send to your instrument binary values", "value", None),
    ("Binblock data", "Binblock data", "Binblock command to send to your instrument binblock values", "value", None),
    ("Data type", "Data type", "Size and format of each value", "value", "uint8"),
    ("Command header", "Command header", "SCPI command header to send with input port data SCPI command", "value", None),
    ("Numeric format", "Numeric format", "Format of numeric data Integer, signed", "value", "(%d)"),
    ("Enter numeric format", "Enter numeric format", "Custom format of numeric data", "choice", "%2f"),
    ("delimiter", "delimiter", "Delimiting character ,", "value", None),
    ("Determine data size automatically", "Determine data size automatically", "Allow block to automatically detect data size", "toggle", "on"),
    ("Data size", "Data size", "Number of values read", "value", "[1,1]"),
    ("Action when error occurs", "Action when error occurs", "Action to take when instrument errors", "choice", "Stop simulation"),
    ("Check instrument error", "Check instrument error", "Output error message", "toggle", "off"),
    ("Error check command", "Error check command", "SCPI command to send to your instrument", "choice", "SYSTem:ERRor?"),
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
    # Block sample time：选择量，按文档取值分支
    _v = _get(values, "Block sample time")
    if _v is None:
        parts.append("Time interval between samples = -1")
    elif _same(_v, "-1"):
        parts.append("Time interval between samples = -1")
    elif _same(_v, "numeric"):
        parts.append("Time interval between samples = numeric")
    else:
        parts.append("Time interval between samples = " + _one(_v))
    # Resource name：要填值或数据，取实例值或占位符
    _v = _get(values, "Resource name")
    if _v not in (None, ''):
        parts.append("VISA resource name available VISA resources = " + _one(_v))
    # Vendor：要填值或数据，取实例值或占位符
    _v = _get(values, "Vendor")
    if _v not in (None, ''):
        parts.append("Instrument manufacturer Read-only: instrument manufacturer name = " + _one(_v))
    # Model：要填值或数据，取实例值或占位符
    _v = _get(values, "Model")
    if _v not in (None, ''):
        parts.append("Instrument model Read-only: instrument model name = " + _one(_v))
    # Serial Number：要填值或数据，取实例值或占位符
    _v = _get(values, "Serial Number")
    if _v not in (None, ''):
        parts.append("Unique serial number associated with instrument Read-only: instrument serial number = " + _one(_v))
    # VISA resource type：选择量，按文档取值分支
    _v = _get(values, "VISA resource type")
    if _v is None:
        parts.append("Type of VISA resource to configure TCP/IP = Socket")
    elif _same(_v, "Socket"):
        parts.append("Type of VISA resource to configure TCP/IP = Socket")
    elif _same(_v, "TCP/IP HiSLIP"):
        parts.append("Type of VISA resource to configure TCP/IP = TCP/IP HiSLIP")
    elif _same(_v, "TCP/IP VXI-11"):
        parts.append("Type of VISA resource to configure TCP/IP = TCP/IP VXI-11")
    else:
        parts.append("Type of VISA resource to configure TCP/IP = " + _one(_v))
    # Board index：要填值或数据，取实例值或占位符
    _v = _get(values, "Board index")
    if _v not in (None, ''):
        parts.append("Board index to connect to positive integer = " + _one(_v))
    # IP address：要填值或数据，取实例值或占位符
    _v = _get(values, "IP address")
    if _v not in (None, ''):
        parts.append("IP address to connect to IP address = " + _one(_v))
    # Port number：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number")
    if _v in (None, ''):
        parts.append("Port number to use for connection = 4880")
    else:
        parts.append("Port number to use for connection = " + _one(_v))
    # Device ID：要填值或数据，取实例值或占位符
    _v = _get(values, "Device ID")
    if _v not in (None, ''):
        parts.append("ID of device to connect to positive integer = " + _one(_v))
    # EOI Mode：开关量，if/else 分支
    _v = _get(values, "EOI Mode")
    if _v is None:
        parts.append("EOI mode = on")
    elif _on(_v):
        parts.append("EOI mode = on")
    else:
        parts.append("EOI mode = off")
    # Byte order：选择量，按文档取值分支
    _v = _get(values, "Byte order")
    if _v is None:
        parts.append("Sequential order of bytes = little-endian")
    elif _same(_v, "little-endian"):
        parts.append("Sequential order of bytes = little-endian")
    elif _same(_v, "big-endian"):
        parts.append("Sequential order of bytes = big-endian")
    else:
        parts.append("Sequential order of bytes = " + _one(_v))
    # Read terminator：选择量，按文档取值分支
    _v = _get(values, "Read terminator")
    if _v is None:
        parts.append("Terminator character for reading data = off")
    elif _same(_v, "off"):
        parts.append("Terminator character for reading data = off")
    elif _same(_v, "LF"):
        parts.append("Terminator character for reading data = LF")
    elif _same(_v, "CR"):
        parts.append("Terminator character for reading data = CR")
    elif _same(_v, "CR/LF"):
        parts.append("Terminator character for reading data = CR/LF")
    elif _same(_v, "0 to 255"):
        parts.append("Terminator character for reading data = 0 to 255")
    else:
        parts.append("Terminator character for reading data = " + _one(_v))
    # Write terminator：选择量，按文档取值分支
    _v = _get(values, "Write terminator")
    if _v is None:
        parts.append("Terminator character for writing data = LF")
    elif _same(_v, "LF"):
        parts.append("Terminator character for writing data = LF")
    elif _same(_v, "CR"):
        parts.append("Terminator character for writing data = CR")
    elif _same(_v, "CR/LF"):
        parts.append("Terminator character for writing data = CR/LF")
    elif _same(_v, "0 to 255"):
        parts.append("Terminator character for writing data = 0 to 255")
    else:
        parts.append("Terminator character for writing data = " + _one(_v))
    # Data bits：选择量，按文档取值分支
    _v = _get(values, "Data bits")
    if _v is None:
        parts.append("Number of bits to represent one character of data = 8")
    elif _same(_v, "8"):
        parts.append("Number of bits to represent one character of data = 8")
    elif _same(_v, "5"):
        parts.append("Number of bits to represent one character of data = 5")
    elif _same(_v, "6"):
        parts.append("Number of bits to represent one character of data = 6")
    elif _same(_v, "7"):
        parts.append("Number of bits to represent one character of data = 7")
    else:
        parts.append("Number of bits to represent one character of data = " + _one(_v))
    # Parity：选择量，按文档取值分支
    _v = _get(values, "Parity")
    if _v is None:
        parts.append("Parity bit type = none")
    elif _same(_v, "none"):
        parts.append("Parity bit type = none")
    elif _same(_v, "even"):
        parts.append("Parity bit type = even")
    elif _same(_v, "odd"):
        parts.append("Parity bit type = odd")
    else:
        parts.append("Parity bit type = " + _one(_v))
    # Stop bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Stop bits")
    if _v in (None, ''):
        parts.append("Pattern of bits that indicates the end of a character = 1")
    else:
        parts.append("Pattern of bits that indicates the end of a character = " + _one(_v))
    # Flow control：选择量，按文档取值分支
    _v = _get(values, "Flow control")
    if _v is None:
        parts.append("Mode for managing data transmission rate = none")
    elif _same(_v, "none"):
        parts.append("Mode for managing data transmission rate = none")
    elif _same(_v, "hardware"):
        parts.append("Mode for managing data transmission rate = hardware")
    elif _same(_v, "software"):
        parts.append("Mode for managing data transmission rate = software")
    else:
        parts.append("Mode for managing data transmission rate = " + _one(_v))
    # Baud rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Baud rate")
    if _v in (None, ''):
        parts.append("Communication speed = 9600")
    else:
        parts.append("Communication speed = " + _one(_v))
    # Timeout：选择量，按文档取值分支
    _v = _get(values, "Timeout")
    if _v is None:
        parts.append("Allowed time to complete operations = 10")
    elif _same(_v, "10"):
        parts.append("Allowed time to complete operations = 10")
    elif _same(_v, "numeric"):
        parts.append("Allowed time to complete operations = numeric")
    else:
        parts.append("Allowed time to complete operations = " + _one(_v))
    # Instrument identification command：选择量，按文档取值分支
    _v = _get(values, "Instrument identification command")
    if _v is None:
        parts.append("SCPI command to send to your instrument = *IDN?")
    elif _same(_v, "*IDN?"):
        parts.append("SCPI command to send to your instrument = *IDN?")
    elif _same(_v, "SCPI command"):
        parts.append("SCPI command to send to your instrument = SCPI command")
    else:
        parts.append("SCPI command to send to your instrument = " + _one(_v))
    # Validate and test connection：按钮型，只有帮助说明
    parts.append("VISA resource connection verification")
    # Response：要填值或数据，取实例值或占位符
    _v = _get(values, "Response")
    if _v not in (None, ''):
        parts.append("Instrument query response Read-only: string scalar = " + _one(_v))
    # Initialization commands：选择量，按文档取值分支
    _v = _get(values, "Initialization commands")
    if _v is None:
        parts.append("SCPI command to send to your instrument = *RST;*CLS")
    elif _same(_v, "*RST;*CLS"):
        parts.append("SCPI command to send to your instrument = *RST;*CLS")
    elif _same(_v, "SCPI command"):
        parts.append("SCPI command to send to your instrument = SCPI command")
    else:
        parts.append("SCPI command to send to your instrument = " + _one(_v))
    # MATLAB Code：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB Code")
    if _v not in (None, ''):
        parts.append("MATLAB ® code to send to your instrument MATLAB code = " + _one(_v))
    # Instrument error check command：选择量，按文档取值分支
    _v = _get(values, "Instrument error check command")
    if _v is None:
        parts.append("SCPI command to send to your instrument = SYSTem:ERRor?")
    elif _same(_v, "SYSTem:ERRor?"):
        parts.append("SCPI command to send to your instrument = SYSTem:ERRor?")
    elif _same(_v, "SCPI command"):
        parts.append("SCPI command to send to your instrument = SCPI command")
    else:
        parts.append("SCPI command to send to your instrument = " + _one(_v))
    # Upload initialization commands and check instrument error status：按钮型，只有帮助说明
    parts.append("Initialization and error check commands upload")
    # Instrument status：要填值或数据，取实例值或占位符
    _v = _get(values, "Instrument status")
    if _v not in (None, ''):
        parts.append("Instrument initialization response Read-only: string scalar = " + _one(_v))
    # SCPI Command：要填值或数据，取实例值或占位符
    _v = _get(values, "SCPI Command")
    if _v not in (None, ''):
        parts.append("SCPI command to send to your instrument SCPI command = " + _one(_v))
    # Binary command：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary command")
    if _v not in (None, ''):
        parts.append("Binary command to send to your instrument binary values = " + _one(_v))
    # Binblock data：要填值或数据，取实例值或占位符
    _v = _get(values, "Binblock data")
    if _v not in (None, ''):
        parts.append("Binblock command to send to your instrument binblock values = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Size and format of each value = uint8")
    else:
        parts.append("Size and format of each value = " + _one(_v))
    # Command header：要填值或数据，取实例值或占位符
    _v = _get(values, "Command header")
    if _v not in (None, ''):
        parts.append("SCPI command header to send with input port data SCPI command = " + _one(_v))
    # Numeric format：要填值或数据，取实例值或占位符
    _v = _get(values, "Numeric format")
    if _v in (None, ''):
        parts.append("Format of numeric data Integer, signed = (%d)")
    else:
        parts.append("Format of numeric data Integer, signed = " + _one(_v))
    # Enter numeric format：选择量，按文档取值分支
    _v = _get(values, "Enter numeric format")
    if _v is None:
        parts.append("Custom format of numeric data = %2f")
    elif _same(_v, "%2f"):
        parts.append("Custom format of numeric data = %2f")
    elif _same(_v, "numeric formats"):
        parts.append("Custom format of numeric data = numeric formats")
    else:
        parts.append("Custom format of numeric data = " + _one(_v))
    # delimiter：要填值或数据，取实例值或占位符
    _v = _get(values, "delimiter")
    if _v not in (None, ''):
        parts.append("Delimiting character , = " + _one(_v))
    # Determine data size automatically：开关量，if/else 分支
    _v = _get(values, "Determine data size automatically")
    if _v is None:
        parts.append("Allow block to automatically detect data size = on")
    elif _on(_v):
        parts.append("Allow block to automatically detect data size = on")
    else:
        parts.append("Allow block to automatically detect data size = off")
    # Data size：要填值或数据，取实例值或占位符
    _v = _get(values, "Data size")
    if _v in (None, ''):
        parts.append("Number of values read = [1,1]")
    else:
        parts.append("Number of values read = " + _one(_v))
    # Action when error occurs：选择量，按文档取值分支
    _v = _get(values, "Action when error occurs")
    if _v is None:
        parts.append("Action to take when instrument errors = Stop simulation")
    elif _same(_v, "Stop simulation"):
        parts.append("Action to take when instrument errors = Stop simulation")
    elif _same(_v, "Continue simulation"):
        parts.append("Action to take when instrument errors = Continue simulation")
    else:
        parts.append("Action to take when instrument errors = " + _one(_v))
    # Check instrument error：开关量，if/else 分支
    _v = _get(values, "Check instrument error")
    if _v is None:
        parts.append("Output error message = off")
    elif _on(_v):
        parts.append("Output error message = on")
    else:
        parts.append("Output error message = off")
    # Error check command：选择量，按文档取值分支
    _v = _get(values, "Error check command")
    if _v is None:
        parts.append("SCPI command to send to your instrument = SYSTem:ERRor?")
    elif _same(_v, "SYSTem:ERRor?"):
        parts.append("SCPI command to send to your instrument = SYSTem:ERRor?")
    elif _same(_v, "SCPI command"):
        parts.append("SCPI command to send to your instrument = SCPI command")
    else:
        parts.append("SCPI command to send to your instrument = " + _one(_v))

