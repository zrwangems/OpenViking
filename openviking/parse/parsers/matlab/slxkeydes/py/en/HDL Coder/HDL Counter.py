# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/HDL Coder/Sources/HDL_Counter.md
"""块描述：HDL Counter（HDL Coder，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "HDL Counter"
TITLE = "HDL Counter"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "HDL Coder/Sources/HDL_Counter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Free-running or count-limited hardware counter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The HDL Counter block models a free-running, count-limited, or modulo hardware counter that supports signed and unsigned integer and fixed-point data types. The counter emits its value for the current sample time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("rst", "input", "Local reset port scalar"),
    ("load", "input", "Load port scalar"),
    ("load_val", "input", "Load port value scalar"),
    ("enb", "input", "Count enable port scalar"),
    ("dir", "input", "Count direction port scalar"),
    ("count", "output", "Counter value scalar"),
    ("count_hit", "output", "Counter limit indicator scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Counter type", "Counter type", "Counter behavior", "choice", "Free running"),
    ("Initial value", "Initial value", "Counter value after reset 0", "value", None),
    ("Step value", "Step value", "Step value for count 1", "value", None),
    ("Count to value", "Count to value", "Threshold count value 25", "value", None),
    ("Count from", "Count from", "Criteria for count from value", "choice", "Initial value"),
    ("Count from value", "Count from value", "Initial value to count from 0", "value", None),
    ("Local reset port", "Local reset port", "Local port to reset counter", "toggle", "off"),
    ("Load ports", "Load ports", "Port for load value", "toggle", "off"),
    ("Count enable port", "Count enable port", "Port to enable counting", "toggle", "off"),
    ("Count direction port", "Count direction port", "Port for count direction", "toggle", "off"),
    ("Count hit output port", "Count hit output port", "Port for count limit", "toggle", "off"),
    ("Counter output data is", "Counter output data is", "Output data type signedness", "choice", "Unsigned"),
    ("Word length", "Word length", "Counter word length 8", "value", None),
    ("Fraction length", "Fraction length", "Counter fraction length 0", "value", None),
    ("Sample time", "Sample time", "Counter sample time 1", "value", None),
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
    # Counter type：选择量，按文档取值分支
    _v = _get(values, "Counter type")
    if _v is None:
        parts.append("Counter behavior = Free running")
    elif _same(_v, "Free running"):
        parts.append("Counter behavior = Free running")
    elif _same(_v, "Count limited"):
        parts.append("Counter behavior = Count limited")
    elif _same(_v, "Modulo"):
        parts.append("Counter behavior = Modulo")
    else:
        parts.append("Counter behavior = " + _one(_v))
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v not in (None, ''):
        parts.append("Counter value after reset 0 = " + _one(_v))
    # Step value：要填值或数据，取实例值或占位符
    _v = _get(values, "Step value")
    if _v not in (None, ''):
        parts.append("Step value for count 1 = " + _one(_v))
    # Count to value：要填值或数据，取实例值或占位符
    _v = _get(values, "Count to value")
    if _v not in (None, ''):
        parts.append("Threshold count value 25 = " + _one(_v))
    # Count from：选择量，按文档取值分支
    _v = _get(values, "Count from")
    if _v is None:
        parts.append("Criteria for count from value = Initial value")
    elif _same(_v, "Initial value"):
        parts.append("Criteria for count from value = Initial value")
    elif _same(_v, "Specify"):
        parts.append("Criteria for count from value = Specify")
    else:
        parts.append("Criteria for count from value = " + _one(_v))
    # Count from value：要填值或数据，取实例值或占位符
    _v = _get(values, "Count from value")
    if _v not in (None, ''):
        parts.append("Initial value to count from 0 = " + _one(_v))
    # Local reset port：开关量，if/else 分支
    _v = _get(values, "Local reset port")
    if _v is None:
        parts.append("Local port to reset counter = off")
    elif _on(_v):
        parts.append("Local port to reset counter = on")
    else:
        parts.append("Local port to reset counter = off")
    # Load ports：开关量，if/else 分支
    _v = _get(values, "Load ports")
    if _v is None:
        parts.append("Port for load value = off")
    elif _on(_v):
        parts.append("Port for load value = on")
    else:
        parts.append("Port for load value = off")
    # Count enable port：开关量，if/else 分支
    _v = _get(values, "Count enable port")
    if _v is None:
        parts.append("Port to enable counting = off")
    elif _on(_v):
        parts.append("Port to enable counting = on")
    else:
        parts.append("Port to enable counting = off")
    # Count direction port：开关量，if/else 分支
    _v = _get(values, "Count direction port")
    if _v is None:
        parts.append("Port for count direction = off")
    elif _on(_v):
        parts.append("Port for count direction = on")
    else:
        parts.append("Port for count direction = off")
    # Count hit output port：开关量，if/else 分支
    _v = _get(values, "Count hit output port")
    if _v is None:
        parts.append("Port for count limit = off")
    elif _on(_v):
        parts.append("Port for count limit = on")
    else:
        parts.append("Port for count limit = off")
    # Counter output data is：选择量，按文档取值分支
    _v = _get(values, "Counter output data is")
    if _v is None:
        parts.append("Output data type signedness = Unsigned")
    elif _same(_v, "Unsigned"):
        parts.append("Output data type signedness = Unsigned")
    elif _same(_v, "Signed"):
        parts.append("Output data type signedness = Signed")
    else:
        parts.append("Output data type signedness = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v not in (None, ''):
        parts.append("Counter word length 8 = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v not in (None, ''):
        parts.append("Counter fraction length 0 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("Counter sample time 1 = " + _one(_v))

