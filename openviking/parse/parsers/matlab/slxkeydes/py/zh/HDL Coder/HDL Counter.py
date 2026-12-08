# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Coder/Sources/HDL_Counter.md
"""块描述：HDL Counter（HDL Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "HDL Counter"
TITLE = "HDL Counter"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Coder/Sources/HDL_Counter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "自由运行或计数受限的硬件计数器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "HDL Counter 模块对自由运行、计数受限或模硬件计数器进行建模，支持有符号和无符号整数及定点数据类型。计数器输出当前采样时间的值。在仿真期间，此模块不会因溢出回绕而报告警告或错误。要报告这些警告，请参阅 Simulink.restoreDiagnostic。 默认情况下，计数器没有输入端口。计数器根据 Counter type、Count to value 和 Word length 从初始值向上计数到阈值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("rst", "input", "局部复位端口 scalar"),
    ("load", "input", "加载端口 scalar"),
    ("load_val", "input", "加载端口值 scalar"),
    ("enb", "input", "计数使能端口 scalar"),
    ("dir", "input", "计数方向端口 scalar"),
    ("count", "output", "计数值 scalar"),
    ("count_hit", "output", "计数器限值指示 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Counter type", "Counter type", "计数器行为", "choice", "Free running"),
    ("Initial value", "Initial value", "复位后的计数值 0", "value", None),
    ("Step value", "Step value", "计数的步长值 1", "value", None),
    ("Count to value", "Count to value", "阈值计数值 25", "value", None),
    ("Count from", "Count from", "Count from value 的条件", "choice", "Initial value"),
    ("Count from value", "Count from value", "计数的初始值 0", "value", None),
    ("Local reset port", "Local reset port", "用于复位计数器的局部端口", "toggle", "off"),
    ("Load ports", "Load ports", "用于加载值的端口", "toggle", "off"),
    ("Count enable port", "Count enable port", "用于使能计数的端口", "toggle", "off"),
    ("Count direction port", "Count direction port", "用于计数方向的端口", "toggle", "off"),
    ("Count hit output port", "Count hit output port", "用于计数限值的端口", "toggle", "off"),
    ("Counter output data is", "Counter output data is", "输出数据类型的符号性", "choice", "Unsigned"),
    ("Word length", "Word length", "计数器字长 8", "value", None),
    ("Fraction length", "Fraction length", "计数器小数长度 0", "value", None),
    ("Sample time", "Sample time", "计数器采样时间 1", "value", None),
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
        parts.append("计数器行为 = Free running")
    elif _same(_v, "Free running"):
        parts.append("计数器行为 = Free running")
    elif _same(_v, "Count limited"):
        parts.append("计数器行为 = Count limited")
    elif _same(_v, "Modulo"):
        parts.append("计数器行为 = Modulo")
    else:
        parts.append("计数器行为 = " + _one(_v))
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v not in (None, ''):
        parts.append("复位后的计数值 0 = " + _one(_v))
    # Step value：要填值或数据，取实例值或占位符
    _v = _get(values, "Step value")
    if _v not in (None, ''):
        parts.append("计数的步长值 1 = " + _one(_v))
    # Count to value：要填值或数据，取实例值或占位符
    _v = _get(values, "Count to value")
    if _v not in (None, ''):
        parts.append("阈值计数值 25 = " + _one(_v))
    # Count from：选择量，按文档取值分支
    _v = _get(values, "Count from")
    if _v is None:
        parts.append("Count from value 的条件 = Initial value")
    elif _same(_v, "Initial value"):
        parts.append("Count from value 的条件 = Initial value")
    elif _same(_v, "Specify"):
        parts.append("Count from value 的条件 = Specify")
    else:
        parts.append("Count from value 的条件 = " + _one(_v))
    # Count from value：要填值或数据，取实例值或占位符
    _v = _get(values, "Count from value")
    if _v not in (None, ''):
        parts.append("计数的初始值 0 = " + _one(_v))
    # Local reset port：开关量，if/else 分支
    _v = _get(values, "Local reset port")
    if _v is None:
        parts.append("用于复位计数器的局部端口 = 关")
    elif _on(_v):
        parts.append("用于复位计数器的局部端口 = 开")
    else:
        parts.append("用于复位计数器的局部端口 = 关")
    # Load ports：开关量，if/else 分支
    _v = _get(values, "Load ports")
    if _v is None:
        parts.append("用于加载值的端口 = 关")
    elif _on(_v):
        parts.append("用于加载值的端口 = 开")
    else:
        parts.append("用于加载值的端口 = 关")
    # Count enable port：开关量，if/else 分支
    _v = _get(values, "Count enable port")
    if _v is None:
        parts.append("用于使能计数的端口 = 关")
    elif _on(_v):
        parts.append("用于使能计数的端口 = 开")
    else:
        parts.append("用于使能计数的端口 = 关")
    # Count direction port：开关量，if/else 分支
    _v = _get(values, "Count direction port")
    if _v is None:
        parts.append("用于计数方向的端口 = 关")
    elif _on(_v):
        parts.append("用于计数方向的端口 = 开")
    else:
        parts.append("用于计数方向的端口 = 关")
    # Count hit output port：开关量，if/else 分支
    _v = _get(values, "Count hit output port")
    if _v is None:
        parts.append("用于计数限值的端口 = 关")
    elif _on(_v):
        parts.append("用于计数限值的端口 = 开")
    else:
        parts.append("用于计数限值的端口 = 关")
    # Counter output data is：选择量，按文档取值分支
    _v = _get(values, "Counter output data is")
    if _v is None:
        parts.append("输出数据类型的符号性 = Unsigned")
    elif _same(_v, "Unsigned"):
        parts.append("输出数据类型的符号性 = Unsigned")
    elif _same(_v, "Signed"):
        parts.append("输出数据类型的符号性 = Signed")
    else:
        parts.append("输出数据类型的符号性 = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v not in (None, ''):
        parts.append("计数器字长 8 = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v not in (None, ''):
        parts.append("计数器小数长度 0 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("计数器采样时间 1 = " + _one(_v))

