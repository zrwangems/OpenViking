# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Controls/Controllers/I_F_Controller.md
"""块描述：I-F Controller（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "I-F Controller"
TITLE = "I-F Controller"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/I_F_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement I-F control for a three-phase permanent magnet synchronous motor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The I-F Controller block implements I-F control based sensorless startup algorithm for a three-phase permanent magnet synchronous motor (PMSM)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Enable", "input", "Option to enable block algorithm scalar"),
    ("θ e", "input", "Electrical position of motor scalar"),
    ("ω m ref", "input", "Reference motor mechanical speed scalar"),
    ("ω m", "input", "Motor mechanical speed scalar"),
    ("I q", "input", "Q -axis stator current scalar"),
    ("V q", "input", "Q -axis stator voltage scalar"),
    ("ParameterBus", "input", "Computed parameters for I-F controller bus"),
    ("I d ref", "output", "Reference d -axis current scalar"),
    ("I q ref", "output", "Reference q -axis current scalar"),
    ("θ e ref", "output", "Generated reference electrical position of motor scalar"),
    ("Status", "output", "I-F control status scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable speed damping", "Enable speed damping", "Option to enable block to apply speed oscillation damping compensation", "toggle", "off"),
    ("Use input port for computed parameters (run-time motor swap)", "Use input port for computed parameters (run-time motor swap)", "Option to enable input port to accept computed parameters", "toggle", "off"),
    ("Number of pole pairs", "Number of pole pairs", "Number of pole pairs available in motor", "value", "4"),
    ("Position unit", "Position unit", "Unit of electrical position", "choice", "Degrees"),
    ("Speed unit", "Speed unit", "Unit of the speed inputs", "choice", "Degrees/Sec"),
    ("Per unit speed (RPM)", "Per unit speed (RPM)", "Speed corresponding to one per-unit", "value", "6000"),
    ("Current unit", "Current unit", "Unit of motor currents", "choice", "SI unit"),
    ("Base current (A)", "Base current (A)", "Nominal current corresponding to one per-unit", "value", "21.4286"),
    ("Discrete step size (s)", "Discrete step size (s)", "Interval between consecutive block executions", "value", "50e-6"),
    ("Speed to exit I-F controller (RPM), ω1", "Speed to exit I-F controller (RPM), ω1", "Speed", "value", "(after motor starts) at which I-F control stops 410.7"),
    ("Speed to re-enter I-F controller (RPM), ω2", "Speed to re-enter I-F controller (RPM), ω2", "Speed required to re-enter", "value", "I-F control 287.49"),
    ("Maximum current (A), Imax", "Maximum current (A), Imax", "Maximum motor current during", "value", "I-F control 6.39"),
    ("Maximum rate of speed change (RPM/s)", "Maximum rate of speed change (RPM/s)", "Maximum rate of speed change during", "value", "I-F control 960"),
    ("Maximum current decay rate (A/s)", "Maximum current decay rate (A/s)", "Maximum rate of current decay during", "value", "I-F control 111.8250"),
    ("Idle time (s)", "Idle time (s)", "Time of constant speed and current", "value", "1"),
    ("Minimum allowed position error for transition (rad)", "Minimum allowed position error for transition (rad)", "Threshold error for closed-loop transition", "value", "0.1745"),
    ("Voltage unit", "Voltage unit", "Unit of stator voltages", "choice", "SI unit"),
    ("Base voltage (V)", "Base voltage (V)", "Nominal voltage corresponding to one per-unit", "value", "13.8564"),
    ("Damping coefficient, ζ", "Damping coefficient, ζ", "Speed oscillation damping coefficient value", "value", "2.6172"),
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
    # Enable speed damping：开关量，if/else 分支
    _v = _get(values, "Enable speed damping")
    if _v is None:
        parts.append("Option to enable block to apply speed oscillation damping compensation = off")
    elif _on(_v):
        parts.append("Option to enable block to apply speed oscillation damping compensation = on")
    else:
        parts.append("Option to enable block to apply speed oscillation damping compensation = off")
    # Use input port for computed parameters (run-time motor swap)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("Option to enable input port to accept computed parameters = off")
    elif _on(_v):
        parts.append("Option to enable input port to accept computed parameters = on")
    else:
        parts.append("Option to enable input port to accept computed parameters = off")
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Number of pole pairs available in motor = 4")
    else:
        parts.append("Number of pole pairs available in motor = " + _one(_v))
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of electrical position = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("Unit of electrical position = Degrees")
    elif _same(_v, "Radians"):
        parts.append("Unit of electrical position = Radians")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of electrical position = Per-unit")
    else:
        parts.append("Unit of electrical position = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("Unit of the speed inputs = Degrees/Sec")
    elif _same(_v, "Degrees/Sec"):
        parts.append("Unit of the speed inputs = Degrees/Sec")
    elif _same(_v, "Radians/Sec"):
        parts.append("Unit of the speed inputs = Radians/Sec")
    elif _same(_v, "RPM"):
        parts.append("Unit of the speed inputs = RPM")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of the speed inputs = Per-unit")
    else:
        parts.append("Unit of the speed inputs = " + _one(_v))
    # Per unit speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit speed (RPM)")
    if _v in (None, ''):
        parts.append("Speed corresponding to one per-unit = 6000")
    else:
        parts.append("Speed corresponding to one per-unit = " + _one(_v))
    # Current unit：选择量，按文档取值分支
    _v = _get(values, "Current unit")
    if _v is None:
        parts.append("Unit of motor currents = SI unit")
    elif _same(_v, "SI unit"):
        parts.append("Unit of motor currents = SI unit")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of motor currents = Per-unit")
    else:
        parts.append("Unit of motor currents = " + _one(_v))
    # Base current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("Nominal current corresponding to one per-unit = 21.4286")
    else:
        parts.append("Nominal current corresponding to one per-unit = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Interval between consecutive block executions = 50e-6")
    else:
        parts.append("Interval between consecutive block executions = " + _one(_v))
    # Speed to exit I-F controller (RPM), ω1：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed to exit I-F controller (RPM), ω1")
    if _v in (None, ''):
        parts.append("Speed = (after motor starts) at which I-F control stops 410.7")
    else:
        parts.append("Speed = " + _one(_v))
    # Speed to re-enter I-F controller (RPM), ω2：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed to re-enter I-F controller (RPM), ω2")
    if _v in (None, ''):
        parts.append("Speed required to re-enter = I-F control 287.49")
    else:
        parts.append("Speed required to re-enter = " + _one(_v))
    # Maximum current (A), Imax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current (A), Imax")
    if _v in (None, ''):
        parts.append("Maximum motor current during = I-F control 6.39")
    else:
        parts.append("Maximum motor current during = " + _one(_v))
    # Maximum rate of speed change (RPM/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rate of speed change (RPM/s)")
    if _v in (None, ''):
        parts.append("Maximum rate of speed change during = I-F control 960")
    else:
        parts.append("Maximum rate of speed change during = " + _one(_v))
    # Maximum current decay rate (A/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current decay rate (A/s)")
    if _v in (None, ''):
        parts.append("Maximum rate of current decay during = I-F control 111.8250")
    else:
        parts.append("Maximum rate of current decay during = " + _one(_v))
    # Idle time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle time (s)")
    if _v in (None, ''):
        parts.append("Time of constant speed and current = 1")
    else:
        parts.append("Time of constant speed and current = " + _one(_v))
    # Minimum allowed position error for transition (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowed position error for transition (rad)")
    if _v in (None, ''):
        parts.append("Threshold error for closed-loop transition = 0.1745")
    else:
        parts.append("Threshold error for closed-loop transition = " + _one(_v))
    # Voltage unit：选择量，按文档取值分支
    _v = _get(values, "Voltage unit")
    if _v is None:
        parts.append("Unit of stator voltages = SI unit")
    elif _same(_v, "SI unit"):
        parts.append("Unit of stator voltages = SI unit")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of stator voltages = Per-unit")
    else:
        parts.append("Unit of stator voltages = " + _one(_v))
    # Base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("Nominal voltage corresponding to one per-unit = 13.8564")
    else:
        parts.append("Nominal voltage corresponding to one per-unit = " + _one(_v))
    # Damping coefficient, ζ：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping coefficient, ζ")
    if _v in (None, ''):
        parts.append("Speed oscillation damping coefficient value = 2.6172")
    else:
        parts.append("Speed oscillation damping coefficient value = " + _one(_v))

