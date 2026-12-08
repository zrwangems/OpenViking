# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Sensorless Estimators/Sliding_Mode_Observer.md
"""块描述：Sliding Mode Observer（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sliding Mode Observer"
TITLE = "Sliding Mode Observer"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensorless Estimators/Sliding_Mode_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute electrical position and mechanical speed of a surface-mount PMSM"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sliding Mode Observer block computes the electrical position and mechanical speed of a Surface Mount PMSM by using the voltage and current values along the α- and β-axes of the stationary αβ reference frame."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V α", "input", "α -axis voltage scalar"),
    ("V β", "input", "β -axis voltage scalar"),
    ("I α", "input", "α -axis current scalar"),
    ("I β", "input", "β -axis current scalar"),
    ("Rst", "input", "Reset the block scalar"),
    ("θ e", "output", "Electrical position of PMSM scalar"),
    ("⍵ m", "output", "Mechanical speed of PMSM scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input units", "Input units", "Unit of block inputs", "choice", "SI unit"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Stator resistance (ohm)", "Stator resistance (ohm)", "Resistance", "value", "0.36"),
    ("Stator inductance (H)", "Stator inductance (H)", "Inductance", "value", "0.2e-3"),
    ("Maximum application speed (RPM)", "Maximum application speed (RPM)", "Maximum supported mechanical speed", "value", "6000"),
    ("Number of pole pairs", "Number of pole pairs", "Number of pole pairs available in motor", "value", "4"),
    ("Base voltage (V)", "Base voltage (V)", "Nominal voltage corresponding to one per unit", "value", "13.8564"),
    ("Base current (A)", "Base current (A)", "Nominal current corresponding to one per unit", "value", "21.4286"),
    ("Back-emf observer gain", "Back-emf observer gain", "Sliding mode observer gain for back-emf", "value", "0.9"),
    ("Current observer gain", "Current observer gain", "Sliding mode observer gain for current", "value", "0.50881"),
    ("Filter cut-off frequency (Hz)", "Filter cut-off frequency (Hz)", "Cut-off frequency of internal filter", "value", "1200"),
    ("Position unit", "Position unit", "Unit of position output", "choice", "Radians"),
    ("Position data type", "Position data type", "Data type of position output", "choice", "single"),
    ("Speed unit", "Speed unit", "Unit of speed output", "choice", "RPM"),
    ("Speed data type", "Speed data type", "Data type of speed output", "choice", "single"),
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
    # Input units：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("Unit of block inputs = SI unit")
    elif _same(_v, "SI unit"):
        parts.append("Unit of block inputs = SI unit")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of block inputs = Per-unit")
    else:
        parts.append("Unit of block inputs = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Stator resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (ohm)")
    if _v in (None, ''):
        parts.append("Resistance = 0.36")
    else:
        parts.append("Resistance = " + _one(_v))
    # Stator inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator inductance (H)")
    if _v in (None, ''):
        parts.append("Inductance = 0.2e-3")
    else:
        parts.append("Inductance = " + _one(_v))
    # Maximum application speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application speed (RPM)")
    if _v in (None, ''):
        parts.append("Maximum supported mechanical speed = 6000")
    else:
        parts.append("Maximum supported mechanical speed = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Number of pole pairs available in motor = 4")
    else:
        parts.append("Number of pole pairs available in motor = " + _one(_v))
    # Base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("Nominal voltage corresponding to one per unit = 13.8564")
    else:
        parts.append("Nominal voltage corresponding to one per unit = " + _one(_v))
    # Base current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("Nominal current corresponding to one per unit = 21.4286")
    else:
        parts.append("Nominal current corresponding to one per unit = " + _one(_v))
    # Back-emf observer gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Back-emf observer gain")
    if _v in (None, ''):
        parts.append("Sliding mode observer gain for back-emf = 0.9")
    else:
        parts.append("Sliding mode observer gain for back-emf = " + _one(_v))
    # Current observer gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Current observer gain")
    if _v in (None, ''):
        parts.append("Sliding mode observer gain for current = 0.50881")
    else:
        parts.append("Sliding mode observer gain for current = " + _one(_v))
    # Filter cut-off frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter cut-off frequency (Hz)")
    if _v in (None, ''):
        parts.append("Cut-off frequency of internal filter = 1200")
    else:
        parts.append("Cut-off frequency of internal filter = " + _one(_v))
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of position output = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of position output = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of position output = Degrees")
    elif _same(_v, "Per unit"):
        parts.append("Unit of position output = Per unit")
    else:
        parts.append("Unit of position output = " + _one(_v))
    # Position data type：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("Data type of position output = single")
    elif _same(_v, "single"):
        parts.append("Data type of position output = single")
    elif _same(_v, "double"):
        parts.append("Data type of position output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of position output = fixed point")
    else:
        parts.append("Data type of position output = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("Unit of speed output = RPM")
    elif _same(_v, "RPM"):
        parts.append("Unit of speed output = RPM")
    elif _same(_v, "Degrees/sec"):
        parts.append("Unit of speed output = Degrees/sec")
    elif _same(_v, "Radians/sec"):
        parts.append("Unit of speed output = Radians/sec")
    elif _same(_v, "Per unit"):
        parts.append("Unit of speed output = Per unit")
    else:
        parts.append("Unit of speed output = " + _one(_v))
    # Speed data type：选择量，按文档取值分支
    _v = _get(values, "Speed data type")
    if _v is None:
        parts.append("Data type of speed output = single")
    elif _same(_v, "single"):
        parts.append("Data type of speed output = single")
    elif _same(_v, "double"):
        parts.append("Data type of speed output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of speed output = fixed point")
    else:
        parts.append("Data type of speed output = " + _one(_v))

