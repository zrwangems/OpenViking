# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Management/Switches and Counters/Counter.md
"""块描述：Counter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Counter"
TITLE = "Counter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Management/Switches and Counters/Counter.md",
    "Simscape/Electrical/Control/General Control/Counter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在指定数字范围内向上或向下计数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Counter 模块在指定数字范围内向上或向下计数。当您将 Count direction 参数设置为 Up 时，模块启用 Inc（增量）端口。当您将 Count direction 参数设置为 Down 时，模块启用 Dec（减量）端口。如果将 Count event 参数设置为 Free running，模块禁用 Inc 或 Dec 端口，并以恒定时间间隔计数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Inc/Dec", "input", "用于触发计数事件的输入信号 scalar | vector"),
    ("Rst", "input", "重置信号 scalar"),
    ("Max", "input", "最大计数器大小 scalar"),
    ("Cnt", "output", "计数器的当前值 scalar | vector"),
    ("Hit", "output", "命中状态 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Count direction", "Count direction", "递增计数或递减计数", "choice", "Up"),
    ("Count event", "Count event", "触发事件的类型", "choice", "Rising edge"),
    ("Counter size", "Counter size", "要计数的整数值范围 8", "choice", "bits"),
    ("Maximum count", "Maximum count", "计数器的最大值", "value", "255"),
    ("Initial count", "Initial count", "计数器的初始值", "value", "0"),
    ("Output", "Output", "输出计数值、命中值或二者", "choice", "Count"),
    ("Hit values", "Hit values", "要标记的计数值", "value", "32"),
    ("Reset input", "Reset input", "启用 Rst 输入端口", "toggle", "on"),
    ("Samples per output frame", "Samples per output frame", "每个输出向量中的样本数", "value", "1"),
    ("Sample time", "Sample time", "Free", "value", "Running mode 1"),
    ("Count data type", "Count data type", "Cnt 端口的数据类型", "value", "Cnt port double"),
    ("Hit data type", "Hit data type", "Hit 端口的数据类型", "choice", "Logical"),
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
        parts.append("递增计数或递减计数 = Up")
    elif _same(_v, "Up"):
        parts.append("递增计数或递减计数 = Up")
    elif _same(_v, "Down"):
        parts.append("递增计数或递减计数 = Down")
    else:
        parts.append("递增计数或递减计数 = " + _one(_v))
    # Count event：选择量，按文档取值分支
    _v = _get(values, "Count event")
    if _v is None:
        parts.append("触发事件的类型 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("触发事件的类型 = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("触发事件的类型 = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("触发事件的类型 = Either edge")
    elif _same(_v, "Non-zero sample"):
        parts.append("触发事件的类型 = Non-zero sample")
    elif _same(_v, "Free running"):
        parts.append("触发事件的类型 = Free running")
    else:
        parts.append("触发事件的类型 = " + _one(_v))
    # Counter size：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("要计数的整数值范围 8 = bits")
    elif _same(_v, "bits"):
        parts.append("要计数的整数值范围 8 = bits")
    elif _same(_v, "16 bits"):
        parts.append("要计数的整数值范围 8 = 16 bits")
    elif _same(_v, "32 bits"):
        parts.append("要计数的整数值范围 8 = 32 bits")
    elif _same(_v, "User defined"):
        parts.append("要计数的整数值范围 8 = User defined")
    elif _same(_v, "Specify via input port"):
        parts.append("要计数的整数值范围 8 = Specify via input port")
    else:
        parts.append("要计数的整数值范围 8 = " + _one(_v))
    # Maximum count：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum count")
    if _v in (None, ''):
        parts.append("计数器的最大值 = 255")
    else:
        parts.append("计数器的最大值 = " + _one(_v))
    # Initial count：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial count")
    if _v in (None, ''):
        parts.append("计数器的初始值 = 0")
    else:
        parts.append("计数器的初始值 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出计数值、命中值或二者 = Count")
    elif _same(_v, "Count"):
        parts.append("输出计数值、命中值或二者 = Count")
    elif _same(_v, "Hit"):
        parts.append("输出计数值、命中值或二者 = Hit")
    elif _same(_v, "Count and Hit"):
        parts.append("输出计数值、命中值或二者 = Count and Hit")
    else:
        parts.append("输出计数值、命中值或二者 = " + _one(_v))
    # Hit values：要填值或数据，取实例值或占位符
    _v = _get(values, "Hit values")
    if _v in (None, ''):
        parts.append("要标记的计数值 = 32")
    else:
        parts.append("要标记的计数值 = " + _one(_v))
    # Reset input：开关量，if/else 分支
    _v = _get(values, "Reset input")
    if _v is None:
        parts.append("启用 Rst 输入端口 = 开")
    elif _on(_v):
        parts.append("启用 Rst 输入端口 = 开")
    else:
        parts.append("启用 Rst 输入端口 = 关")
    # Samples per output frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per output frame")
    if _v in (None, ''):
        parts.append("每个输出向量中的样本数 = 1")
    else:
        parts.append("每个输出向量中的样本数 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Free = Running 模式下的采样时间 1")
    else:
        parts.append("Free = " + _one(_v))
    # Count data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Count data type")
    if _v in (None, ''):
        parts.append("Cnt 端口的数据类型 = double")
    else:
        parts.append("Cnt 端口的数据类型 = " + _one(_v))
    # Hit data type：选择量，按文档取值分支
    _v = _get(values, "Hit data type")
    if _v is None:
        parts.append("Hit 端口的数据类型 = Logical")
    elif _same(_v, "Logical"):
        parts.append("Hit 端口的数据类型 = Logical")
    elif _same(_v, "Boolean"):
        parts.append("Hit 端口的数据类型 = Boolean")
    else:
        parts.append("Hit 端口的数据类型 = " + _one(_v))

