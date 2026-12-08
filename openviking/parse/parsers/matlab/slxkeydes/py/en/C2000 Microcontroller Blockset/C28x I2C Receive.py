# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2802x/I2C_Receive.md
"""块描述：C28x I2C Receive（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x I2C Receive"
TITLE = "I2C Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2803x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C280x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28p55x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/I2C_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Configure inter-integrated circuit (I2C) module to receive data from I2C bus"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The I2C Receive block configures the inter-integrated circuit (I2C) module to receive data from the two-wire I2C serial bus."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SAR", "input", "Peripheral address register value scalar"),
    ("RD", "output", "Received data from I2C bus scalar | vector"),
    ("status", "output", "I2C communication status scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "Module", "Module for communication", "choice", "I2C_A"),
    ("Addressing format", "Addressing format", "Address format for communication 7–Bit", "choice", "addressing"),
    ("Peripheral address source", "Peripheral address source", "Peripheral address source of I2C peripheral", "choice", "Specify via dialog"),
    ("Peripheral address register", "Peripheral address register", "Peripheral address register value", "value", "80"),
    ("Bit count", "Bit count", "Bit count for communication", "value", "8"),
    ("Read data length", "Read data length", "Length of received data", "value", "1"),
    ("Initial output", "Initial output", "Value of", "value", "I2C node output to model 0"),
    ("Set NACK bit", "Set NACK bit", "NACK bit during I2C acknowledge cycle", "toggle", "off"),
    ("Enable stop condition", "Enable stop condition", "Stop message to I2C Transmit block", "toggle", "off"),
    ("Output receiving status", "Output receiving status", "Indicates when I2C Receive block receives message", "toggle", "off"),
    ("Sample time", "Sample time", "Frequency at which data is read from", "value", "I2C device 0.001"),
    ("Data type", "Data type", "Type of data in data vector", "choice", "int8"),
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
        parts.append("Module for communication = I2C_A")
    elif _same(_v, "I2C_A"):
        parts.append("Module for communication = I2C_A")
    elif _same(_v, "I2C_B"):
        parts.append("Module for communication = I2C_B")
    else:
        parts.append("Module for communication = " + _one(_v))
    # Addressing format：选择量，按文档取值分支
    _v = _get(values, "Addressing format")
    if _v is None:
        parts.append("Address format for communication 7–Bit = addressing")
    elif _same(_v, "addressing"):
        parts.append("Address format for communication 7–Bit = addressing")
    elif _same(_v, "10–Bit addressing"):
        parts.append("Address format for communication 7–Bit = 10–Bit addressing")
    elif _same(_v, "Free data format"):
        parts.append("Address format for communication 7–Bit = Free data format")
    else:
        parts.append("Address format for communication 7–Bit = " + _one(_v))
    # Peripheral address source：选择量，按文档取值分支
    _v = _get(values, "Peripheral address source")
    if _v is None:
        parts.append("Peripheral address source of I2C peripheral = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Peripheral address source of I2C peripheral = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Peripheral address source of I2C peripheral = Input port")
    else:
        parts.append("Peripheral address source of I2C peripheral = " + _one(_v))
    # Peripheral address register：要填值或数据，取实例值或占位符
    _v = _get(values, "Peripheral address register")
    if _v in (None, ''):
        parts.append("Peripheral address register value = 80")
    else:
        parts.append("Peripheral address register value = " + _one(_v))
    # Bit count：要填值或数据，取实例值或占位符
    _v = _get(values, "Bit count")
    if _v in (None, ''):
        parts.append("Bit count for communication = 8")
    else:
        parts.append("Bit count for communication = " + _one(_v))
    # Read data length：要填值或数据，取实例值或占位符
    _v = _get(values, "Read data length")
    if _v in (None, ''):
        parts.append("Length of received data = 1")
    else:
        parts.append("Length of received data = " + _one(_v))
    # Initial output：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("Value of = I2C node output to model 0")
    else:
        parts.append("Value of = " + _one(_v))
    # Set NACK bit：开关量，if/else 分支
    _v = _get(values, "Set NACK bit")
    if _v is None:
        parts.append("NACK bit during I2C acknowledge cycle = off")
    elif _on(_v):
        parts.append("NACK bit during I2C acknowledge cycle = on")
    else:
        parts.append("NACK bit during I2C acknowledge cycle = off")
    # Enable stop condition：开关量，if/else 分支
    _v = _get(values, "Enable stop condition")
    if _v is None:
        parts.append("Stop message to I2C Transmit block = off")
    elif _on(_v):
        parts.append("Stop message to I2C Transmit block = on")
    else:
        parts.append("Stop message to I2C Transmit block = off")
    # Output receiving status：开关量，if/else 分支
    _v = _get(values, "Output receiving status")
    if _v is None:
        parts.append("Indicates when I2C Receive block receives message = off")
    elif _on(_v):
        parts.append("Indicates when I2C Receive block receives message = on")
    else:
        parts.append("Indicates when I2C Receive block receives message = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Frequency at which data is read from = I2C device 0.001")
    else:
        parts.append("Frequency at which data is read from = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Type of data in data vector = int8")
    elif _same(_v, "int8"):
        parts.append("Type of data in data vector = int8")
    elif _same(_v, "uint8"):
        parts.append("Type of data in data vector = uint8")
    elif _same(_v, "int16"):
        parts.append("Type of data in data vector = int16")
    elif _same(_v, "uint16"):
        parts.append("Type of data in data vector = uint16")
    elif _same(_v, "int32"):
        parts.append("Type of data in data vector = int32")
    elif _same(_v, "uint32"):
        parts.append("Type of data in data vector = uint32")
    else:
        parts.append("Type of data in data vector = " + _one(_v))

