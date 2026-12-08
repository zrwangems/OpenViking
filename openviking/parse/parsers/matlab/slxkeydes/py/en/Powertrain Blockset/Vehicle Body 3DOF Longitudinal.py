# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Vehicle Dynamics/Vehicle_Body_3DOF_Longitudinal.md
"""块描述：Vehicle Body 3DOF Longitudinal（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle Body 3DOF Longitudinal"
TITLE = "Vehicle Body 3DOF Longitudinal"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Dynamics/Vehicle_Body_3DOF_Longitudinal.md",
    "Vehicle Dynamics Blockset/Vehicle Body/Vehicle_Body_3DOF_Longitudinal.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "3DOF rigid vehicle body to calculate longitudinal, vertical, and pitch motion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Vehicle Body 3DOF Longitudinal block implements a three degrees-of-freedom (3DOF) rigid vehicle body model with configurable axle stiffness to calculate longitudinal, vertical, and pitch motion."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FExt", "input", "External force on vehicle CG array"),
    ("MExt", "input", "External moment about vehicle CG array"),
    ("FwF", "input", "Total longitudinal force on the front axle scalar"),
    ("FwR", "input", "Total longitudinal force on the rear axle scalar"),
    ("Grade", "input", "Road grade angle scalar"),
    ("FsF", "input", "Suspension force on front axle per wheel vector"),
    ("FsR", "input", "Suspension force on rear axle per wheel vector"),
    ("WindXYZ", "input", "Wind speed array"),
    ("AirTemp", "input", "Ambient air temperature scalar"),
    ("zF,R", "input", "Forward and rear axle positions vector"),
    ("zdotF,R", "input", "Forward and rear axle velocities vector"),
    ("Info", "output", "Bus signal bus"),
    ("xdot", "output", "Vehicle longitudinal velocity scalar"),
    ("FzF", "output", "Normal force on front wheels scalar"),
    ("FzR", "output", "Normal force on rear wheels scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Ground interaction type", "Ground interaction type", "Axle attachment to the vehicle", "choice", "Grade angle"),
    ("External forces", "External forces", "FExt input port", "toggle", "off"),
    ("External moments", "External moments", "MExt input port", "toggle", "off"),
    ("Air temperature", "Air temperature", "AirTemp input port", "toggle", "off"),
    ("Number of wheels on front axle, NF", "Number of wheels on front axle, NF", "Front wheel count", "value", "2"),
    ("Number of wheels on rear axle, NR", "Number of wheels on rear axle, NR", "Rear wheel count", "value", "2"),
    ("Mass, m", "Mass, m", "Vehicle mass", "value", "1200"),
    ("Horizontal distance from CG to front axle, a", "Horizontal distance from CG to front axle, a", "Front axle distance", "value", "1.4"),
    ("Horizontal distance from CG to rear axle, b", "Horizontal distance from CG to rear axle, b", "Rear axle distance", "value", "1.8"),
    ("CG height above axles, h", "CG height above axles, h", "Height", "value", "0.35"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "Drag", "value", ".3"),
    ("Frontal area, Af", "Frontal area, Af", "Area", "value", "2"),
    ("Initial position, x_o", "Initial position, x_o", "Position", "value", "0"),
    ("Initial velocity, xdot_o", "Initial velocity, xdot_o", "Velocity", "value", "0"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "Lift", "value", ".1"),
    ("Initial vertical position, z_o", "Initial vertical position, z_o", "Position", "value", "-.35"),
    ("Initial vertical velocity, zdot_o", "Initial vertical velocity, zdot_o", "Velocity", "value", "0"),
    ("Inertia, Iyy", "Inertia, Iyy", "About body y -axis", "value", "3500"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "Drag coefficient", "value", ".1"),
    ("Initial pitch angle, theta_o", "Initial pitch angle, theta_o", "Pitch", "value", "0"),
    ("Initial angular velocity, q_o", "Initial angular velocity, q_o", "Pitch velocity", "value", "0"),
    ("Front axle stiffness force data, FskF", "Front axle stiffness force data, FskF", "Force", "value", "[-50, -1, 0, 2, 3, 52].*1.5e4"),
    ("Front axle displacement data, dzsF", "Front axle displacement data, dzsF", "Displacement", "value", "[-5e-3, -1e-4, 0,.2,.2001,.2051]"),
    ("Front axle damping force data, FsbF", "Front axle damping force data, FsbF", "Damping force", "value", "[-10000 -100 -10 0 10 100 10000]"),
    ("Front axle velocity data, dzdotsF", "Front axle velocity data, dzdotsF", "Velocity", "value", "[-10 -1 -.1 0.1 1 10]"),
    ("Rear axle stiffness force data, FskR", "Rear axle stiffness force data, FskR", "Force", "value", "[-50, -1, 0, 2, 3, 52].*1e4"),
    ("Rear axle displacement data, dzsR", "Rear axle displacement data, dzsR", "Displacement", "value", "[-5e-3, -1e-4, 0,.2,.2001,.2051]"),
    ("Rear axle damping force data, FsbR", "Rear axle damping force data, FsbR", "Damping force", "value", "[-10000 -100 -10 0 10 100 10000]"),
    ("Rear axle velocity data, dzdotsR", "Rear axle velocity data, dzdotsR", "Velocity", "value", "[-10 -1 -.1 0.1 1 10]"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "Pressure", "value", "101325"),
    ("Air temperature, Tair", "Air temperature, Tair", "Ambient air temperature", "value", "273"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "Gravity 9.81", "value", None),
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
    # Ground interaction type：选择量，按文档取值分支
    _v = _get(values, "Ground interaction type")
    if _v is None:
        parts.append("Axle attachment to the vehicle = Grade angle")
    elif _same(_v, "Grade angle"):
        parts.append("Axle attachment to the vehicle = Grade angle")
    elif _same(_v, "Axle displacement, velocity"):
        parts.append("Axle attachment to the vehicle = Axle displacement, velocity")
    elif _same(_v, "External suspension"):
        parts.append("Axle attachment to the vehicle = External suspension")
    else:
        parts.append("Axle attachment to the vehicle = " + _one(_v))
    # External forces：开关量，if/else 分支
    _v = _get(values, "External forces")
    if _v is None:
        parts.append("FExt input port = off")
    elif _on(_v):
        parts.append("FExt input port = on")
    else:
        parts.append("FExt input port = off")
    # External moments：开关量，if/else 分支
    _v = _get(values, "External moments")
    if _v is None:
        parts.append("MExt input port = off")
    elif _on(_v):
        parts.append("MExt input port = on")
    else:
        parts.append("MExt input port = off")
    # Air temperature：开关量，if/else 分支
    _v = _get(values, "Air temperature")
    if _v is None:
        parts.append("AirTemp input port = off")
    elif _on(_v):
        parts.append("AirTemp input port = on")
    else:
        parts.append("AirTemp input port = off")
    # Number of wheels on front axle, NF：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on front axle, NF")
    if _v in (None, ''):
        parts.append("Front wheel count = 2")
    else:
        parts.append("Front wheel count = " + _one(_v))
    # Number of wheels on rear axle, NR：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on rear axle, NR")
    if _v in (None, ''):
        parts.append("Rear wheel count = 2")
    else:
        parts.append("Rear wheel count = " + _one(_v))
    # Mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, m")
    if _v in (None, ''):
        parts.append("Vehicle mass = 1200")
    else:
        parts.append("Vehicle mass = " + _one(_v))
    # Horizontal distance from CG to front axle, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal distance from CG to front axle, a")
    if _v in (None, ''):
        parts.append("Front axle distance = 1.4")
    else:
        parts.append("Front axle distance = " + _one(_v))
    # Horizontal distance from CG to rear axle, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal distance from CG to rear axle, b")
    if _v in (None, ''):
        parts.append("Rear axle distance = 1.8")
    else:
        parts.append("Rear axle distance = " + _one(_v))
    # CG height above axles, h：要填值或数据，取实例值或占位符
    _v = _get(values, "CG height above axles, h")
    if _v in (None, ''):
        parts.append("Height = 0.35")
    else:
        parts.append("Height = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("Drag = .3")
    else:
        parts.append("Drag = " + _one(_v))
    # Frontal area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Frontal area, Af")
    if _v in (None, ''):
        parts.append("Area = 2")
    else:
        parts.append("Area = " + _one(_v))
    # Initial position, x_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position, x_o")
    if _v in (None, ''):
        parts.append("Position = 0")
    else:
        parts.append("Position = " + _one(_v))
    # Initial velocity, xdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity, xdot_o")
    if _v in (None, ''):
        parts.append("Velocity = 0")
    else:
        parts.append("Velocity = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("Lift = .1")
    else:
        parts.append("Lift = " + _one(_v))
    # Initial vertical position, z_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial vertical position, z_o")
    if _v in (None, ''):
        parts.append("Position = -.35")
    else:
        parts.append("Position = " + _one(_v))
    # Initial vertical velocity, zdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial vertical velocity, zdot_o")
    if _v in (None, ''):
        parts.append("Velocity = 0")
    else:
        parts.append("Velocity = " + _one(_v))
    # Inertia, Iyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia, Iyy")
    if _v in (None, ''):
        parts.append("About body y -axis = 3500")
    else:
        parts.append("About body y -axis = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("Drag coefficient = .1")
    else:
        parts.append("Drag coefficient = " + _one(_v))
    # Initial pitch angle, theta_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial pitch angle, theta_o")
    if _v in (None, ''):
        parts.append("Pitch = 0")
    else:
        parts.append("Pitch = " + _one(_v))
    # Initial angular velocity, q_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial angular velocity, q_o")
    if _v in (None, ''):
        parts.append("Pitch velocity = 0")
    else:
        parts.append("Pitch velocity = " + _one(_v))
    # Front axle stiffness force data, FskF：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle stiffness force data, FskF")
    if _v in (None, ''):
        parts.append("Force = [-50, -1, 0, 2, 3, 52].*1.5e4")
    else:
        parts.append("Force = " + _one(_v))
    # Front axle displacement data, dzsF：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle displacement data, dzsF")
    if _v in (None, ''):
        parts.append("Displacement = [-5e-3, -1e-4, 0,.2,.2001,.2051]")
    else:
        parts.append("Displacement = " + _one(_v))
    # Front axle damping force data, FsbF：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle damping force data, FsbF")
    if _v in (None, ''):
        parts.append("Damping force = [-10000 -100 -10 0 10 100 10000]")
    else:
        parts.append("Damping force = " + _one(_v))
    # Front axle velocity data, dzdotsF：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle velocity data, dzdotsF")
    if _v in (None, ''):
        parts.append("Velocity = [-10 -1 -.1 0.1 1 10]")
    else:
        parts.append("Velocity = " + _one(_v))
    # Rear axle stiffness force data, FskR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle stiffness force data, FskR")
    if _v in (None, ''):
        parts.append("Force = [-50, -1, 0, 2, 3, 52].*1e4")
    else:
        parts.append("Force = " + _one(_v))
    # Rear axle displacement data, dzsR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle displacement data, dzsR")
    if _v in (None, ''):
        parts.append("Displacement = [-5e-3, -1e-4, 0,.2,.2001,.2051]")
    else:
        parts.append("Displacement = " + _one(_v))
    # Rear axle damping force data, FsbR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle damping force data, FsbR")
    if _v in (None, ''):
        parts.append("Damping force = [-10000 -100 -10 0 10 100 10000]")
    else:
        parts.append("Damping force = " + _one(_v))
    # Rear axle velocity data, dzdotsR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle velocity data, dzdotsR")
    if _v in (None, ''):
        parts.append("Velocity = [-10 -1 -.1 0.1 1 10]")
    else:
        parts.append("Velocity = " + _one(_v))
    # Absolute air pressure, Pabs：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute air pressure, Pabs")
    if _v in (None, ''):
        parts.append("Pressure = 101325")
    else:
        parts.append("Pressure = " + _one(_v))
    # Air temperature, Tair：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, Tair")
    if _v in (None, ''):
        parts.append("Ambient air temperature = 273")
    else:
        parts.append("Ambient air temperature = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v not in (None, ''):
        parts.append("Gravity 9.81 = " + _one(_v))

