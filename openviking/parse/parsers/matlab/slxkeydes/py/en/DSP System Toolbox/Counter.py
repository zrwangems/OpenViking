# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Management/Switches and Counters/Counter.md
"""块描述：Counter（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Counter"
TITLE = "Counter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Management/Switches and Counters/Counter.md",
    "Simscape/Electrical/Control/General Control/Counter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Count up or down through specified range of numbers"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Counter block counts up or down through a specified range of numbers. The block enables the Inc (increment) port when you set the Count direction parameter to Up."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Inc/Dec", "input", "Input signal to trigger count event scalar | vector"),
    ("Rst", "input", "Reset signal scalar"),
    ("Max", "input", "Maximum counter size scalar"),
    ("Cnt", "output", "Current value of counter scalar | vector"),
    ("Hit", "output", "Hit status scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Count direction", "Count direction", "Count up or down", "choice", "Up"),
    ("Count event", "Count event", "Type of trigger event", "choice", "Rising edge"),
    ("Counter size", "Counter size", "Range of integer values to count through 8", "choice", "bits"),
    ("Maximum count", "Maximum count", "Maximum value of counter", "value", "255"),
    ("Initial count", "Initial count", "Initial value of counter", "value", "0"),
    ("Output", "Output", "Output count value, hit value, or both", "choice", "Count"),
    ("Hit values", "Hit values", "Count values to flag", "value", "32"),
    ("Reset input", "Reset input", "Enable Rst input port", "toggle", "on"),
    ("Samples per output frame", "Samples per output frame", "Number of samples in each output vector", "value", "1"),
    ("Sample time", "Sample time", "Sample time in Free", "value", "Running mode 1"),
    ("Count data type", "Count data type", "Data type of", "value", "Cnt port double"),
    ("Hit data type", "Hit data type", "Data type of Hit port", "choice", "Logical"),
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
    # Count direction：选择量，按文档取值分支
    _v = _get(values, "Count direction")
    if _v is None:
        parts.append("Count up or down = Up")
    elif _same(_v, "Up"):
        parts.append("Count up or down = Up")
    elif _same(_v, "Down"):
        parts.append("Count up or down = Down")
    else:
        parts.append("Count up or down = " + _one(_v))
    # Count event：选择量，按文档取值分支
    _v = _get(values, "Count event")
    if _v is None:
        parts.append("Type of trigger event = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Type of trigger event = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Type of trigger event = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("Type of trigger event = Either edge")
    elif _same(_v, "Non-zero sample"):
        parts.append("Type of trigger event = Non-zero sample")
    elif _same(_v, "Free running"):
        parts.append("Type of trigger event = Free running")
    else:
        parts.append("Type of trigger event = " + _one(_v))
    # Counter size：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("Range of integer values to count through 8 = bits")
    elif _same(_v, "bits"):
        parts.append("Range of integer values to count through 8 = bits")
    elif _same(_v, "16 bits"):
        parts.append("Range of integer values to count through 8 = 16 bits")
    elif _same(_v, "32 bits"):
        parts.append("Range of integer values to count through 8 = 32 bits")
    elif _same(_v, "User defined"):
        parts.append("Range of integer values to count through 8 = User defined")
    elif _same(_v, "Specify via input port"):
        parts.append("Range of integer values to count through 8 = Specify via input port")
    else:
        parts.append("Range of integer values to count through 8 = " + _one(_v))
    # Maximum count：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum count")
    if _v in (None, ''):
        parts.append("Maximum value of counter = 255")
    else:
        parts.append("Maximum value of counter = " + _one(_v))
    # Initial count：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial count")
    if _v in (None, ''):
        parts.append("Initial value of counter = 0")
    else:
        parts.append("Initial value of counter = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output count value, hit value, or both = Count")
    elif _same(_v, "Count"):
        parts.append("Output count value, hit value, or both = Count")
    elif _same(_v, "Hit"):
        parts.append("Output count value, hit value, or both = Hit")
    elif _same(_v, "Count and Hit"):
        parts.append("Output count value, hit value, or both = Count and Hit")
    else:
        parts.append("Output count value, hit value, or both = " + _one(_v))
    # Hit values：要填值或数据，取实例值或占位符
    _v = _get(values, "Hit values")
    if _v in (None, ''):
        parts.append("Count values to flag = 32")
    else:
        parts.append("Count values to flag = " + _one(_v))
    # Reset input：开关量，if/else 分支
    _v = _get(values, "Reset input")
    if _v is None:
        parts.append("Enable Rst input port = on")
    elif _on(_v):
        parts.append("Enable Rst input port = on")
    else:
        parts.append("Enable Rst input port = off")
    # Samples per output frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per output frame")
    if _v in (None, ''):
        parts.append("Number of samples in each output vector = 1")
    else:
        parts.append("Number of samples in each output vector = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time in Free = Running mode 1")
    else:
        parts.append("Sample time in Free = " + _one(_v))
    # Count data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Count data type")
    if _v in (None, ''):
        parts.append("Data type of = Cnt port double")
    else:
        parts.append("Data type of = " + _one(_v))
    # Hit data type：选择量，按文档取值分支
    _v = _get(values, "Hit data type")
    if _v is None:
        parts.append("Data type of Hit port = Logical")
    elif _same(_v, "Logical"):
        parts.append("Data type of Hit port = Logical")
    elif _same(_v, "Boolean"):
        parts.append("Data type of Hit port = Boolean")
    else:
        parts.append("Data type of Hit port = " + _one(_v))

