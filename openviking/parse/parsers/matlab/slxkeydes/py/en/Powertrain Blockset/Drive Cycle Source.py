# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Vehicle Scenario Builder/Drive_Cycle_Source.md
"""块描述：Drive Cycle Source（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Drive Cycle Source"
TITLE = "Drive Cycle Source"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Scenario Builder/Drive_Cycle_Source.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Drive_Cycle_Source.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Wide_Open_Throttle.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Standard or specified longitudinal drive cycle"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Drive Cycle Source block generates a standard or user-specified longitudinal drive cycle. The block output is the vehicle longitudinal reference speed as a function of time, along with gear shift schedule if applicable."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VelFdbk", "input", "Vehicle longitudinal speed scalar"),
    ("Info", "output", "Bus signal bus"),
    ("RefSpd", "output", "Vehicle reference speed scalar"),
    ("RefAcc", "output", "Vehicle reference acceleration scalar"),
    ("Gear", "output", "Vehicle gear scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Drive cycle source", "Drive cycle source", "Select the drive cycle source", "value", "FTP75"),
    ("From workspace", "From workspace", "Workspace variable", "value", None),
    ("Drive cycle source file", "Drive cycle source file", "File name .mat,.xls,.xlsx or.txt", "value", None),
    ("Repeat cyclically", "Repeat cyclically", "Repeat drive cycle", "toggle", "off"),
    ("Output acceleration", "Output acceleration", "Output the acceleration off", "value", None),
    ("Output gear shift data", "Output gear shift data", "Output the gear", "toggle", "off"),
    ("Start time, t_wot1", "Start time, t_wot1", "Drive cycle start time", "value", "5"),
    ("Initial reference speed, xdot_woto", "Initial reference speed, xdot_woto", "Speed", "value", "0"),
    ("Nominal reference speed, xdot_wot1", "Nominal reference speed, xdot_wot1", "Speed", "value", "30"),
    ("Time to start deceleration, t_wot2", "Time to start deceleration, t_wot2", "Time", "value", "20"),
    ("Final reference speed, xdot_wot2", "Final reference speed, xdot_wot2", "Speed", "value", "0"),
    ("WOT simulation time, t_wotend", "WOT simulation time, t_wotend", "Time duration of simulation", "value", "30"),
    ("Source velocity units", "Source velocity units", "Specify velocity units m/s", "value", None),
    ("Output velocity units", "Output velocity units", "Specify velocity units m/s", "value", None),
    ("Output acceleration units", "Output acceleration units", "Specify acceleration units m/s^2", "value", None),
    ("Output sample period (0 for continuous), dt", "Output sample period (0 for continuous), dt", "Period between samples", "value", "0"),
    ("Enable fault tracking", "Enable fault tracking", "Enable fault tracking", "toggle", "off"),
    ("Speed tolerance, velBnd", "Speed tolerance, velBnd", "Drive cycle speed tolerance", "value", "2.0"),
    ("Speed tolerance units, velBndUnit", "Speed tolerance units, velBndUnit", "Set units mph", "value", None),
    ("Velocity feedback units, inUnit", "Velocity feedback units, inUnit", "Set velocity feedback units m/s", "value", None),
    ("Time tolerance, timeBnd", "Time tolerance, timeBnd", "Time tolerance", "value", "1.0"),
    ("Enable Failure Tracking", "Enable Failure Tracking", "Enable failure tracking", "toggle", "off"),
    ("Stop simulation when trace fails", "Stop simulation when trace fails", "Stop simulation when trace fails", "toggle", "off"),
    ("Maximum number of faults, maxFaultCnt", "Maximum number of faults, maxFaultCnt", "Maximum number of faults allowed", "value", "10"),
    ("Maximum single fault time, maxFaultTime", "Maximum single fault time, maxFaultTime", "Maximum allowed duration of single fault", "value", "2.0"),
    ("Maximum total fault time, maxTotFaultTime", "Maximum total fault time, maxTotFaultTime", "Maximum total fault time", "value", "15.0"),
    ("Display simulation trace", "Display simulation trace", "Display velocity trace", "toggle", "off"),
    ("Simulation trace update rate, dtTrace", "Simulation trace update rate, dtTrace", "Trace update period", "value", "1"),
    ("Simulation trace display window, traceWindow", "Simulation trace display window, traceWindow", "Trace window update rate", "value", "10"),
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
    # Drive cycle source：要填值或数据，取实例值或占位符
    _v = _get(values, "Drive cycle source")
    if _v in (None, ''):
        parts.append("Select the drive cycle source = FTP75")
    else:
        parts.append("Select the drive cycle source = " + _one(_v))
    # From workspace：要填值或数据，取实例值或占位符
    _v = _get(values, "From workspace")
    if _v not in (None, ''):
        parts.append("Workspace variable = " + _one(_v))
    # Drive cycle source file：要填值或数据，取实例值或占位符
    _v = _get(values, "Drive cycle source file")
    if _v not in (None, ''):
        parts.append("File name .mat,.xls,.xlsx or.txt = " + _one(_v))
    # Repeat cyclically：开关量，if/else 分支
    _v = _get(values, "Repeat cyclically")
    if _v is None:
        parts.append("Repeat drive cycle = off")
    elif _on(_v):
        parts.append("Repeat drive cycle = on")
    else:
        parts.append("Repeat drive cycle = off")
    # Output acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Output acceleration")
    if _v not in (None, ''):
        parts.append("Output the acceleration off = " + _one(_v))
    # Output gear shift data：开关量，if/else 分支
    _v = _get(values, "Output gear shift data")
    if _v is None:
        parts.append("Output the gear = off")
    elif _on(_v):
        parts.append("Output the gear = on")
    else:
        parts.append("Output the gear = off")
    # Start time, t_wot1：要填值或数据，取实例值或占位符
    _v = _get(values, "Start time, t_wot1")
    if _v in (None, ''):
        parts.append("Drive cycle start time = 5")
    else:
        parts.append("Drive cycle start time = " + _one(_v))
    # Initial reference speed, xdot_woto：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial reference speed, xdot_woto")
    if _v in (None, ''):
        parts.append("Speed = 0")
    else:
        parts.append("Speed = " + _one(_v))
    # Nominal reference speed, xdot_wot1：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal reference speed, xdot_wot1")
    if _v in (None, ''):
        parts.append("Speed = 30")
    else:
        parts.append("Speed = " + _one(_v))
    # Time to start deceleration, t_wot2：要填值或数据，取实例值或占位符
    _v = _get(values, "Time to start deceleration, t_wot2")
    if _v in (None, ''):
        parts.append("Time = 20")
    else:
        parts.append("Time = " + _one(_v))
    # Final reference speed, xdot_wot2：要填值或数据，取实例值或占位符
    _v = _get(values, "Final reference speed, xdot_wot2")
    if _v in (None, ''):
        parts.append("Speed = 0")
    else:
        parts.append("Speed = " + _one(_v))
    # WOT simulation time, t_wotend：要填值或数据，取实例值或占位符
    _v = _get(values, "WOT simulation time, t_wotend")
    if _v in (None, ''):
        parts.append("Time duration of simulation = 30")
    else:
        parts.append("Time duration of simulation = " + _one(_v))
    # Source velocity units：要填值或数据，取实例值或占位符
    _v = _get(values, "Source velocity units")
    if _v not in (None, ''):
        parts.append("Specify velocity units m/s = " + _one(_v))
    # Output velocity units：要填值或数据，取实例值或占位符
    _v = _get(values, "Output velocity units")
    if _v not in (None, ''):
        parts.append("Specify velocity units m/s = " + _one(_v))
    # Output acceleration units：要填值或数据，取实例值或占位符
    _v = _get(values, "Output acceleration units")
    if _v not in (None, ''):
        parts.append("Specify acceleration units m/s^2 = " + _one(_v))
    # Output sample period (0 for continuous), dt：要填值或数据，取实例值或占位符
    _v = _get(values, "Output sample period (0 for continuous), dt")
    if _v in (None, ''):
        parts.append("Period between samples = 0")
    else:
        parts.append("Period between samples = " + _one(_v))
    # Enable fault tracking：开关量，if/else 分支
    _v = _get(values, "Enable fault tracking")
    if _v is None:
        parts.append("Enable fault tracking = off")
    elif _on(_v):
        parts.append("Enable fault tracking = on")
    else:
        parts.append("Enable fault tracking = off")
    # Speed tolerance, velBnd：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed tolerance, velBnd")
    if _v in (None, ''):
        parts.append("Drive cycle speed tolerance = 2.0")
    else:
        parts.append("Drive cycle speed tolerance = " + _one(_v))
    # Speed tolerance units, velBndUnit：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed tolerance units, velBndUnit")
    if _v not in (None, ''):
        parts.append("Set units mph = " + _one(_v))
    # Velocity feedback units, inUnit：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity feedback units, inUnit")
    if _v not in (None, ''):
        parts.append("Set velocity feedback units m/s = " + _one(_v))
    # Time tolerance, timeBnd：要填值或数据，取实例值或占位符
    _v = _get(values, "Time tolerance, timeBnd")
    if _v in (None, ''):
        parts.append("Time tolerance = 1.0")
    else:
        parts.append("Time tolerance = " + _one(_v))
    # Enable Failure Tracking：开关量，if/else 分支
    _v = _get(values, "Enable Failure Tracking")
    if _v is None:
        parts.append("Enable failure tracking = off")
    elif _on(_v):
        parts.append("Enable failure tracking = on")
    else:
        parts.append("Enable failure tracking = off")
    # Stop simulation when trace fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when trace fails")
    if _v is None:
        parts.append("Stop simulation when trace fails = off")
    elif _on(_v):
        parts.append("Stop simulation when trace fails = on")
    else:
        parts.append("Stop simulation when trace fails = off")
    # Maximum number of faults, maxFaultCnt：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of faults, maxFaultCnt")
    if _v in (None, ''):
        parts.append("Maximum number of faults allowed = 10")
    else:
        parts.append("Maximum number of faults allowed = " + _one(_v))
    # Maximum single fault time, maxFaultTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum single fault time, maxFaultTime")
    if _v in (None, ''):
        parts.append("Maximum allowed duration of single fault = 2.0")
    else:
        parts.append("Maximum allowed duration of single fault = " + _one(_v))
    # Maximum total fault time, maxTotFaultTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum total fault time, maxTotFaultTime")
    if _v in (None, ''):
        parts.append("Maximum total fault time = 15.0")
    else:
        parts.append("Maximum total fault time = " + _one(_v))
    # Display simulation trace：开关量，if/else 分支
    _v = _get(values, "Display simulation trace")
    if _v is None:
        parts.append("Display velocity trace = off")
    elif _on(_v):
        parts.append("Display velocity trace = on")
    else:
        parts.append("Display velocity trace = off")
    # Simulation trace update rate, dtTrace：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation trace update rate, dtTrace")
    if _v in (None, ''):
        parts.append("Trace update period = 1")
    else:
        parts.append("Trace update period = " + _one(_v))
    # Simulation trace display window, traceWindow：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation trace display window, traceWindow")
    if _v in (None, ''):
        parts.append("Trace window update rate = 10")
    else:
        parts.append("Trace window update rate = " + _one(_v))

