# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2802x/SCI_Transmit.md
"""块描述：C28x SCI Transmit（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x SCI Transmit"
TITLE = "SCI Transmit"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C2803x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C2805x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C2806x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C280x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C281x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C2833x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/C2834x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F280013x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F280015x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28002x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28003x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28004x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F2807x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F2837xD/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F2837xS/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28p55x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28p65x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/SCI_Transmit.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/SCI_Transmit.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Transmit data from target via serial communication interface (SCI) to host"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SCI Transmit block transmits scalar or vector data using the specified SCI hardware module. The sampling rate and data type are inherited from the input port. A model can only contain one SCI Transmit block for each module."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "input", "Data written to serial bus scalar | vector"),
    ("Status", "output", "Data transmitted at given time step scalar"),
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
    ("Frame size", "Frame size", "Specify length of data to be received", "value", "600"),
    ("Wait until previous data transmitted", "Wait until previous data transmitted", "Wait until data received in previous time step is sent", "toggle", "on"),
    ("Output status", "Output status", "Option to display the transmit status during data transmission", "toggle", "off"),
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
    # Frame size：要填值或数据，取实例值或占位符
    _v = _get(values, "Frame size")
    if _v in (None, ''):
        parts.append("Specify length of data to be received = 600")
    else:
        parts.append("Specify length of data to be received = " + _one(_v))
    # Wait until previous data transmitted：开关量，if/else 分支
    _v = _get(values, "Wait until previous data transmitted")
    if _v is None:
        parts.append("Wait until data received in previous time step is sent = on")
    elif _on(_v):
        parts.append("Wait until data received in previous time step is sent = on")
    else:
        parts.append("Wait until data received in previous time step is sent = off")
    # Output status：开关量，if/else 分支
    _v = _get(values, "Output status")
    if _v is None:
        parts.append("Option to display the transmit status during data transmission = off")
    elif _on(_v):
        parts.append("Option to display the transmit status during data transmission = on")
    else:
        parts.append("Option to display the transmit status during data transmission = off")

