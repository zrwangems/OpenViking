# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Drivetrain/Couplings/Gearbox.md
"""块描述：Gearbox（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Gearbox"
TITLE = "Gearbox"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Couplings/Gearbox.md",
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Couplings/Gearbox.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Ideal rotational gearbox"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Gearbox block implements an ideal rotational gearbox. The block uses the gear inertias and damping to calculate the velocity response to the base and follower gear pair input torques."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BTrq", "input", "Base gear input torque scalar"),
    ("FTrq", "input", "Follower gear output torque scalar"),
    ("B", "input", "Base gear angular velocity and torque two-way connector port"),
    ("AirTemp", "input", "Ambient air temperature scalar"),
    ("Info", "output", "Bus signal bus"),
    ("BSpd", "output", "Input gear angular velocity scalar"),
    ("FSpd", "output", "Output gear angular velocity scalar"),
    ("F", "output", "Output gear angular velocity and torque two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port Configuration", "Port Configuration", "Specify configuration", "choice", "Simulink"),
    ("Efficiency factors", "Efficiency factors", "Specify configuration", "choice", "Constant"),
    ("Interpolation method", "Interpolation method", "Method", "choice", "Flat"),
    ("Output shaft rotates in same direction as input", "Output shaft rotates in same direction as input", "Rotation", "toggle", "off"),
    ("Input ambient temperature", "Input ambient temperature", "Create input port", "toggle", "off"),
    ("Input to output gear ratio, N", "Input to output gear ratio, N", "Ratio", "value", "2"),
    ("Input shaft inertia, J1", "Input shaft inertia, J1", "Inertia", "value", ".01"),
    ("Output shaft inertia, J2", "Output shaft inertia, J2", "Inertia", "value", ".01"),
    ("Input shaft damping, b1", "Input shaft damping, b1", "Damping", "value", ".001"),
    ("Output shaft damping, b2", "Output shaft damping, b2", "Damping", "value", ".001"),
    ("Input shaft initial velocity, w1_o", "Input shaft initial velocity, w1_o", "Initial velocity", "value", "0"),
    ("Constant efficiency factor, eta", "Constant efficiency factor, eta", "Efficiency", "value", "1"),
    ("Efficiency lookup table, eta_tbl", "Efficiency lookup table, eta_tbl", "Lookup table M -by- N -by- L array", "value", None),
    ("Efficiency torque breakpoints, Trq_bpts", "Efficiency torque breakpoints, Trq_bpts", "Torque breakpoints", "value", "[25, 50, 75, 100, 150, 200, 250]"),
    ("Efficiency speed breakpoints, omega_bpts", "Efficiency speed breakpoints, omega_bpts", "Speed breakpoints", "value", "[52.4 78.5 105 131 157 183 209 262 314 419 524]"),
    ("Efficiency temperature breakpoints, Temp_bpts", "Efficiency temperature breakpoints, Temp_bpts", "Temperature breakpoints", "value", "[290 358]"),
    ("Air temperature, Tair", "Air temperature, Tair", "Ambient air temperature", "value", "297.15"),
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
    # Port Configuration：选择量，按文档取值分支
    _v = _get(values, "Port Configuration")
    if _v is None:
        parts.append("Specify configuration = Simulink")
    elif _same(_v, "Simulink"):
        parts.append("Specify configuration = Simulink")
    elif _same(_v, "Two-way connection"):
        parts.append("Specify configuration = Two-way connection")
    else:
        parts.append("Specify configuration = " + _one(_v))
    # Efficiency factors：选择量，按文档取值分支
    _v = _get(values, "Efficiency factors")
    if _v is None:
        parts.append("Specify configuration = Constant")
    elif _same(_v, "Constant"):
        parts.append("Specify configuration = Constant")
    elif _same(_v, "Driveshaft torque, speed and temperature"):
        parts.append("Specify configuration = Driveshaft torque, speed and temperature")
    else:
        parts.append("Specify configuration = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Method = Flat")
    elif _same(_v, "Flat"):
        parts.append("Method = Flat")
    elif _same(_v, "Nearest"):
        parts.append("Method = Nearest")
    elif _same(_v, "Linear point-slope"):
        parts.append("Method = Linear point-slope")
    elif _same(_v, "Linear Lagrange"):
        parts.append("Method = Linear Lagrange")
    elif _same(_v, "Cubic spline"):
        parts.append("Method = Cubic spline")
    else:
        parts.append("Method = " + _one(_v))
    # Output shaft rotates in same direction as input：开关量，if/else 分支
    _v = _get(values, "Output shaft rotates in same direction as input")
    if _v is None:
        parts.append("Rotation = off")
    elif _on(_v):
        parts.append("Rotation = on")
    else:
        parts.append("Rotation = off")
    # Input ambient temperature：开关量，if/else 分支
    _v = _get(values, "Input ambient temperature")
    if _v is None:
        parts.append("Create input port = off")
    elif _on(_v):
        parts.append("Create input port = on")
    else:
        parts.append("Create input port = off")
    # Input to output gear ratio, N：要填值或数据，取实例值或占位符
    _v = _get(values, "Input to output gear ratio, N")
    if _v in (None, ''):
        parts.append("Ratio = 2")
    else:
        parts.append("Ratio = " + _one(_v))
    # Input shaft inertia, J1：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft inertia, J1")
    if _v in (None, ''):
        parts.append("Inertia = .01")
    else:
        parts.append("Inertia = " + _one(_v))
    # Output shaft inertia, J2：要填值或数据，取实例值或占位符
    _v = _get(values, "Output shaft inertia, J2")
    if _v in (None, ''):
        parts.append("Inertia = .01")
    else:
        parts.append("Inertia = " + _one(_v))
    # Input shaft damping, b1：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft damping, b1")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Output shaft damping, b2：要填值或数据，取实例值或占位符
    _v = _get(values, "Output shaft damping, b2")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Input shaft initial velocity, w1_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft initial velocity, w1_o")
    if _v in (None, ''):
        parts.append("Initial velocity = 0")
    else:
        parts.append("Initial velocity = " + _one(_v))
    # Constant efficiency factor, eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant efficiency factor, eta")
    if _v in (None, ''):
        parts.append("Efficiency = 1")
    else:
        parts.append("Efficiency = " + _one(_v))
    # Efficiency lookup table, eta_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency lookup table, eta_tbl")
    if _v not in (None, ''):
        parts.append("Lookup table M -by- N -by- L array = " + _one(_v))
    # Efficiency torque breakpoints, Trq_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency torque breakpoints, Trq_bpts")
    if _v in (None, ''):
        parts.append("Torque breakpoints = [25, 50, 75, 100, 150, 200, 250]")
    else:
        parts.append("Torque breakpoints = " + _one(_v))
    # Efficiency speed breakpoints, omega_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency speed breakpoints, omega_bpts")
    if _v in (None, ''):
        parts.append("Speed breakpoints = [52.4 78.5 105 131 157 183 209 262 314 419 524]")
    else:
        parts.append("Speed breakpoints = " + _one(_v))
    # Efficiency temperature breakpoints, Temp_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency temperature breakpoints, Temp_bpts")
    if _v in (None, ''):
        parts.append("Temperature breakpoints = [290 358]")
    else:
        parts.append("Temperature breakpoints = " + _one(_v))
    # Air temperature, Tair：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, Tair")
    if _v in (None, ''):
        parts.append("Ambient air temperature = 297.15")
    else:
        parts.append("Ambient air temperature = " + _one(_v))

