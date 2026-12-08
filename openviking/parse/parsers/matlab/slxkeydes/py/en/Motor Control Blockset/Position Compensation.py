# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Signal Management/Position_Compensation.md
"""块描述：Position Compensation（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Position Compensation"
TITLE = "Position Compensation"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Signal Management/Position_Compensation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compensate for position offset due to different types of delays"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Position Compensation block compensates for position offset due to different types of delays in a system."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("θ in", "input", "Position input value scalar"),
    ("ϕ", "input", "Position offset scalar"),
    ("ω", "input", "Angular velocity scalar"),
    ("θ out", "output", "Position output value scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Nature of offset", "Nature of offset", "Type of offset", "choice", "Sample delay"),
    ("Offset value", "Offset value", "Position offset value", "value", "0.1"),
    ("Number of sample delay", "Number of sample delay", "Number of block execution time samples", "value", "1"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Cut-off frequency (Hz)", "Cut-off frequency (Hz)", "Filter cutoff frequency", "value", "9.578"),
    ("Position unit", "Position unit", "Unit of position input", "choice", "Radians"),
    ("Speed unit", "Speed unit", "Unit of angular velocity input", "choice", "RPM"),
    ("Maximum application speed (RPM)", "Maximum application speed (RPM)", "Upper limit of angular velocity", "value", "4000"),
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
    # Nature of offset：选择量，按文档取值分支
    _v = _get(values, "Nature of offset")
    if _v is None:
        parts.append("Type of offset = Sample delay")
    elif _same(_v, "Sample delay"):
        parts.append("Type of offset = Sample delay")
    elif _same(_v, "Constant delay"):
        parts.append("Type of offset = Constant delay")
    elif _same(_v, "External delay"):
        parts.append("Type of offset = External delay")
    elif _same(_v, "High-pass filter delay"):
        parts.append("Type of offset = High-pass filter delay")
    elif _same(_v, "Low-pass filter delay"):
        parts.append("Type of offset = Low-pass filter delay")
    else:
        parts.append("Type of offset = " + _one(_v))
    # Offset value：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset value")
    if _v in (None, ''):
        parts.append("Position offset value = 0.1")
    else:
        parts.append("Position offset value = " + _one(_v))
    # Number of sample delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sample delay")
    if _v in (None, ''):
        parts.append("Number of block execution time samples = 1")
    else:
        parts.append("Number of block execution time samples = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Cut-off frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Cut-off frequency (Hz)")
    if _v in (None, ''):
        parts.append("Filter cutoff frequency = 9.578")
    else:
        parts.append("Filter cutoff frequency = " + _one(_v))
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of position input = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of position input = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of position input = Degrees")
    elif _same(_v, "Per unit"):
        parts.append("Unit of position input = Per unit")
    else:
        parts.append("Unit of position input = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("Unit of angular velocity input = RPM")
    elif _same(_v, "RPM"):
        parts.append("Unit of angular velocity input = RPM")
    elif _same(_v, "Degrees/Sec"):
        parts.append("Unit of angular velocity input = Degrees/Sec")
    elif _same(_v, "Radians/Sec"):
        parts.append("Unit of angular velocity input = Radians/Sec")
    elif _same(_v, "Per unit"):
        parts.append("Unit of angular velocity input = Per unit")
    else:
        parts.append("Unit of angular velocity input = " + _one(_v))
    # Maximum application speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application speed (RPM)")
    if _v in (None, ''):
        parts.append("Upper limit of angular velocity = 4000")
    else:
        parts.append("Upper limit of angular velocity = " + _one(_v))

