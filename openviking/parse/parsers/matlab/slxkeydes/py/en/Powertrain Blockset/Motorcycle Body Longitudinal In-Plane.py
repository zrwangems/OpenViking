# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Vehicle Dynamics/Motorcycle_Body_Longitudinal_In_Plane.md
"""块描述：Motorcycle Body Longitudinal In-Plane（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Motorcycle Body Longitudinal In-Plane"
TITLE = "Motorcycle Body Longitudinal In-Plane"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Dynamics/Motorcycle_Body_Longitudinal_In_Plane.md",
    "Vehicle Dynamics Blockset/Vehicle Body/Motorcycle_Body_Longitudinal_In_Plane.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Longitudinal in-plane motorcycle vehicle motion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Motorcycle Body Longitudinal In-Plane block implements a longitudinal in-plane motorcycle body model to calculate longitudinal, vertical, and pitch motion."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FCpF", "input", "Longitudinal and vertical forces at front wheel contact patch vector"),
    ("FCpR", "input", "Longitudinal and vertical forces at rear wheel contact patch vector"),
    ("MDrvArmR", "input", "Drive chain moment at rear arm scalar"),
    ("MDrvFrm", "input", "Drive chain moment at frame scalar"),
    ("FExt", "input", "External longitudinal and vertical forces at frame vector"),
    ("MExt", "input", "External moment about frame scalar"),
    ("MBrkF", "input", "Brake moment at front wheel scalar"),
    ("MBrkR", "input", "Brake moment at rear wheel scalar"),
    ("MWhlF", "input", "External moment at front wheel scalar"),
    ("MWhlR", "input", "External moment at rear wheel scalar"),
    ("FSuspF", "input", "External suspension force at upper fork scalar"),
    ("MSuspR", "input", "External suspension moment at rear arm scalar"),
    ("Grade", "input", "Road grade angle scalar"),
    ("WindXYZ", "input", "Wind speed array"),
    ("Temp", "input", "Ambient air temperature scalar"),
    ("Info", "output", "Bus signal bus"),
    ("VCpF", "output", "Longitudinal, lateral, and vertical velocity at front wheel contact patch vector"),
    ("PCpF", "output", "Longitudinal, lateral, and vertical position at front wheel contact patch vector"),
    ("VCpR", "output", "Longitudinal, lateral, and vertical velocity at rear wheel contact patch vector"),
    ("PCpR", "output", "Longitudinal, lateral, and vertical position at rear wheel contact patch vector"),
    ("ThetaFrm", "output", "Main frame pitch angle scalar"),
    ("ThetaArmR", "output", "Rear arm pitch angle scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Suspension type", "Suspension type", "Type of suspension", "choice", "Simple"),
    ("External forces", "External forces", "FExt input port", "toggle", "off"),
    ("External moments", "External moments", "MExt input port", "toggle", "off"),
    ("External front wheel moment", "External front wheel moment", "MWhlF input port", "toggle", "off"),
    ("External rear wheel moment", "External rear wheel moment", "MWhlR input port", "toggle", "off"),
    ("Grade angle", "Grade angle", "Grade input port", "toggle", "on"),
    ("Wind velocity", "Wind velocity", "WindXYZ input port", "toggle", "on"),
    ("Ambient temperature", "Ambient temperature", "Temp input port", "toggle", "off"),
    ("Center of mass location, FrmCmPxz", "Center of mass location, FrmCmPxz", "Frame location", "value", "[0.255, -0.02]"),
    ("Mass, FrmMass", "Mass, FrmMass", "Frame mass", "value", "223"),
    ("Mass moment of inertia, FrmIyy", "Mass moment of inertia, FrmIyy", "Frame inertia", "value", "26.2"),
    ("Length, FrmLen", "Length, FrmLen", "Frame length", "value", "0.730"),
    ("Center of mass location, RdrCmPxz", "Center of mass location, RdrCmPxz", "Rider location", "value", "[0.275, -0.61]"),
    ("Mass, RdrMass", "Mass, RdrMass", "Rider mass", "value", "78"),
    ("Mass moment of inertia, RdrIyy", "Mass moment of inertia, RdrIyy", "Rider inertia", "value", "26.2"),
    ("Position, FrkUpCmPxz", "Position, FrkUpCmPxz", "Upper fork location", "value", "[0.023, -0.098]"),
    ("Mass, FrkUpMass", "Mass, FrkUpMass", "Upper fork mass", "value", "8.8"),
    ("Mass moment of inertia, FrkUpIyy", "Mass moment of inertia, FrkUpIyy", "Upper fork inertia", "value", "0.14"),
    ("Offset, FrkOfs", "Offset, FrkOfs", "Upper fork offset", "value", "0.034"),
    ("Position, FrkLwCmPxz", "Position, FrkLwCmPxz", "Lower fork location", "value", "[-0.029, -0.189]"),
    ("Mass, FrkLwMass", "Mass, FrkLwMass", "Lower fork mass", "value", "7.0"),
    ("Mass moment of inertia, FrkLwIyy", "Mass moment of inertia, FrkLwIyy", "Lower fork inertia", "value", "0.18"),
    ("Position, ArmRrCmPxz", "Position, ArmRrCmPxz", "Rear arm location", "value", "[0.275, -0.052]"),
    ("Mass, ArmRrMass", "Mass, ArmRrMass", "Rear arm mass", "value", "10"),
    ("Mass moment of inertia, ArmRrIyy", "Mass moment of inertia, ArmRrIyy", "Rear arm inertia", "value", "0.8"),
    ("Length, ArmRrLen", "Length, ArmRrLen", "Rear arm length", "value", "0.535"),
    ("Mass, WhlFrMass", "Mass, WhlFrMass", "Front wheel mass", "value", "12"),
    ("Radius, WhlFrR", "Radius, WhlFrR", "Front wheel radius", "value", "0.3"),
    ("Mass, WhlRrMass", "Mass, WhlRrMass", "Rear wheel mass", "value", "16.2"),
    ("Radius, WhlRrR", "Radius, WhlRrR", "Rear wheel radius", "value", "0.33"),
    ("Stiffness, SuspFrK", "Stiffness, SuspFrK", "Front suspension stiffness", "value", "25e3"),
    ("Damping, SuspFrC", "Damping, SuspFrC", "Front suspension damping", "value", "1250"),
    ("Equilibrium length, FrkLwL0", "Equilibrium length, FrkLwL0", "Front suspension equilibrium length", "value", "0.473"),
    ("Stiffness, SuspRrK", "Stiffness, SuspRrK", "Rear arm suspension stiffness", "value", "1500"),
    ("Damping, SuspRrC", "Damping, SuspRrC", "Rear arm suspension damping", "value", "150"),
    ("Equilibrium angle, ShkRrAng0", "Equilibrium angle, ShkRrAng0", "Rear suspension equilibrium angle", "value", "0"),
    ("Longitudinal drag area, Af", "Longitudinal drag area, Af", "Area", "value", "2"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "Drag", "value", ".2"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "Lift", "value", ".1"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "Pitch drag", "value", ".1"),
    ("Pitch moment length, Lcpm", "Pitch moment length, Lcpm", "Pitch drag", "value", "2"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "Gravity", "value", "9.80665"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "Pressure", "value", "101325"),
    ("Air temperature, Tair", "Air temperature, Tair", "Ambient air temperature", "value", "273"),
    ("Rear contact patch longitudinal coordinate, CpRrX0", "Rear contact patch longitudinal coordinate, CpRrX0", "Longitudinal coordinate", "value", "0"),
    ("Rear contact patch vertical coordinate, CpRrZ0", "Rear contact patch vertical coordinate, CpRrZ0", "Vertical coordinate", "value", "0"),
    ("Pitch angle of rear arm, ArmRrAng0", "Pitch angle of rear arm, ArmRrAng0", "Rear arm angle", "value", "0.0590379"),
    ("Pitch angle of main frame, FrmAng0", "Pitch angle of main frame, FrmAng0", "Angle length", "value", "0.377024"),
    ("Fork length, FrkFrL0", "Fork length, FrkFrL0", "Fork length", "value", "0.4262193"),
    ("Longitudinal velocity of rear contact patch", "Longitudinal velocity of rear contact patch", "Longitudinal velocity", "value", "0"),
    ("Vertical velocity of rear contact patch, CpRrVz0", "Vertical velocity of rear contact patch, CpRrVz0", "Vertical velocity", "value", "0"),
    ("Pitch rate of rear arm, ArmRrAngV0", "Pitch rate of rear arm, ArmRrAngV0", "Pitch rate", "value", "0"),
    ("Pitch rate of main frame, FrmAngV0", "Pitch rate of main frame, FrmAngV0", "Pitch rate", "value", "0"),
    ("Lower fork deformation velocity, FrkLwV0", "Lower fork deformation velocity, FrkLwV0", "Deformation velocity", "value", "0"),
    ("Longitudinal offset, longOff", "Longitudinal offset, longOff", "Longitudinal offset", "value", "0"),
    ("Lateral offset, latOff", "Lateral offset, latOff", "Lateral offset", "value", "0"),
    ("Vertical offset, vertOff", "Vertical offset, vertOff", "Vertical offset", "value", "0"),
    ("Roll offset, pitchOff", "Roll offset, pitchOff", "Roll offset", "value", "0"),
    ("Pitch offset, pitchOff", "Pitch offset, pitchOff", "Pitch offset", "value", "0"),
    ("Yaw offset, pitchOff", "Yaw offset, pitchOff", "Yaw offset", "value", "0"),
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
    # Suspension type：选择量，按文档取值分支
    _v = _get(values, "Suspension type")
    if _v is None:
        parts.append("Type of suspension = Simple")
    elif _same(_v, "Simple"):
        parts.append("Type of suspension = Simple")
    elif _same(_v, "User-defined"):
        parts.append("Type of suspension = User-defined")
    else:
        parts.append("Type of suspension = " + _one(_v))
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
    # External front wheel moment：开关量，if/else 分支
    _v = _get(values, "External front wheel moment")
    if _v is None:
        parts.append("MWhlF input port = off")
    elif _on(_v):
        parts.append("MWhlF input port = on")
    else:
        parts.append("MWhlF input port = off")
    # External rear wheel moment：开关量，if/else 分支
    _v = _get(values, "External rear wheel moment")
    if _v is None:
        parts.append("MWhlR input port = off")
    elif _on(_v):
        parts.append("MWhlR input port = on")
    else:
        parts.append("MWhlR input port = off")
    # Grade angle：开关量，if/else 分支
    _v = _get(values, "Grade angle")
    if _v is None:
        parts.append("Grade input port = on")
    elif _on(_v):
        parts.append("Grade input port = on")
    else:
        parts.append("Grade input port = off")
    # Wind velocity：开关量，if/else 分支
    _v = _get(values, "Wind velocity")
    if _v is None:
        parts.append("WindXYZ input port = on")
    elif _on(_v):
        parts.append("WindXYZ input port = on")
    else:
        parts.append("WindXYZ input port = off")
    # Ambient temperature：开关量，if/else 分支
    _v = _get(values, "Ambient temperature")
    if _v is None:
        parts.append("Temp input port = off")
    elif _on(_v):
        parts.append("Temp input port = on")
    else:
        parts.append("Temp input port = off")
    # Center of mass location, FrmCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Center of mass location, FrmCmPxz")
    if _v in (None, ''):
        parts.append("Frame location = [0.255, -0.02]")
    else:
        parts.append("Frame location = " + _one(_v))
    # Mass, FrmMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, FrmMass")
    if _v in (None, ''):
        parts.append("Frame mass = 223")
    else:
        parts.append("Frame mass = " + _one(_v))
    # Mass moment of inertia, FrmIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, FrmIyy")
    if _v in (None, ''):
        parts.append("Frame inertia = 26.2")
    else:
        parts.append("Frame inertia = " + _one(_v))
    # Length, FrmLen：要填值或数据，取实例值或占位符
    _v = _get(values, "Length, FrmLen")
    if _v in (None, ''):
        parts.append("Frame length = 0.730")
    else:
        parts.append("Frame length = " + _one(_v))
    # Center of mass location, RdrCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Center of mass location, RdrCmPxz")
    if _v in (None, ''):
        parts.append("Rider location = [0.275, -0.61]")
    else:
        parts.append("Rider location = " + _one(_v))
    # Mass, RdrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, RdrMass")
    if _v in (None, ''):
        parts.append("Rider mass = 78")
    else:
        parts.append("Rider mass = " + _one(_v))
    # Mass moment of inertia, RdrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, RdrIyy")
    if _v in (None, ''):
        parts.append("Rider inertia = 26.2")
    else:
        parts.append("Rider inertia = " + _one(_v))
    # Position, FrkUpCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Position, FrkUpCmPxz")
    if _v in (None, ''):
        parts.append("Upper fork location = [0.023, -0.098]")
    else:
        parts.append("Upper fork location = " + _one(_v))
    # Mass, FrkUpMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, FrkUpMass")
    if _v in (None, ''):
        parts.append("Upper fork mass = 8.8")
    else:
        parts.append("Upper fork mass = " + _one(_v))
    # Mass moment of inertia, FrkUpIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, FrkUpIyy")
    if _v in (None, ''):
        parts.append("Upper fork inertia = 0.14")
    else:
        parts.append("Upper fork inertia = " + _one(_v))
    # Offset, FrkOfs：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset, FrkOfs")
    if _v in (None, ''):
        parts.append("Upper fork offset = 0.034")
    else:
        parts.append("Upper fork offset = " + _one(_v))
    # Position, FrkLwCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Position, FrkLwCmPxz")
    if _v in (None, ''):
        parts.append("Lower fork location = [-0.029, -0.189]")
    else:
        parts.append("Lower fork location = " + _one(_v))
    # Mass, FrkLwMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, FrkLwMass")
    if _v in (None, ''):
        parts.append("Lower fork mass = 7.0")
    else:
        parts.append("Lower fork mass = " + _one(_v))
    # Mass moment of inertia, FrkLwIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, FrkLwIyy")
    if _v in (None, ''):
        parts.append("Lower fork inertia = 0.18")
    else:
        parts.append("Lower fork inertia = " + _one(_v))
    # Position, ArmRrCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Position, ArmRrCmPxz")
    if _v in (None, ''):
        parts.append("Rear arm location = [0.275, -0.052]")
    else:
        parts.append("Rear arm location = " + _one(_v))
    # Mass, ArmRrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, ArmRrMass")
    if _v in (None, ''):
        parts.append("Rear arm mass = 10")
    else:
        parts.append("Rear arm mass = " + _one(_v))
    # Mass moment of inertia, ArmRrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, ArmRrIyy")
    if _v in (None, ''):
        parts.append("Rear arm inertia = 0.8")
    else:
        parts.append("Rear arm inertia = " + _one(_v))
    # Length, ArmRrLen：要填值或数据，取实例值或占位符
    _v = _get(values, "Length, ArmRrLen")
    if _v in (None, ''):
        parts.append("Rear arm length = 0.535")
    else:
        parts.append("Rear arm length = " + _one(_v))
    # Mass, WhlFrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, WhlFrMass")
    if _v in (None, ''):
        parts.append("Front wheel mass = 12")
    else:
        parts.append("Front wheel mass = " + _one(_v))
    # Radius, WhlFrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, WhlFrR")
    if _v in (None, ''):
        parts.append("Front wheel radius = 0.3")
    else:
        parts.append("Front wheel radius = " + _one(_v))
    # Mass, WhlRrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, WhlRrMass")
    if _v in (None, ''):
        parts.append("Rear wheel mass = 16.2")
    else:
        parts.append("Rear wheel mass = " + _one(_v))
    # Radius, WhlRrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, WhlRrR")
    if _v in (None, ''):
        parts.append("Rear wheel radius = 0.33")
    else:
        parts.append("Rear wheel radius = " + _one(_v))
    # Stiffness, SuspFrK：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness, SuspFrK")
    if _v in (None, ''):
        parts.append("Front suspension stiffness = 25e3")
    else:
        parts.append("Front suspension stiffness = " + _one(_v))
    # Damping, SuspFrC：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping, SuspFrC")
    if _v in (None, ''):
        parts.append("Front suspension damping = 1250")
    else:
        parts.append("Front suspension damping = " + _one(_v))
    # Equilibrium length, FrkLwL0：要填值或数据，取实例值或占位符
    _v = _get(values, "Equilibrium length, FrkLwL0")
    if _v in (None, ''):
        parts.append("Front suspension equilibrium length = 0.473")
    else:
        parts.append("Front suspension equilibrium length = " + _one(_v))
    # Stiffness, SuspRrK：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness, SuspRrK")
    if _v in (None, ''):
        parts.append("Rear arm suspension stiffness = 1500")
    else:
        parts.append("Rear arm suspension stiffness = " + _one(_v))
    # Damping, SuspRrC：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping, SuspRrC")
    if _v in (None, ''):
        parts.append("Rear arm suspension damping = 150")
    else:
        parts.append("Rear arm suspension damping = " + _one(_v))
    # Equilibrium angle, ShkRrAng0：要填值或数据，取实例值或占位符
    _v = _get(values, "Equilibrium angle, ShkRrAng0")
    if _v in (None, ''):
        parts.append("Rear suspension equilibrium angle = 0")
    else:
        parts.append("Rear suspension equilibrium angle = " + _one(_v))
    # Longitudinal drag area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag area, Af")
    if _v in (None, ''):
        parts.append("Area = 2")
    else:
        parts.append("Area = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("Drag = .2")
    else:
        parts.append("Drag = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("Lift = .1")
    else:
        parts.append("Lift = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("Pitch drag = .1")
    else:
        parts.append("Pitch drag = " + _one(_v))
    # Pitch moment length, Lcpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch moment length, Lcpm")
    if _v in (None, ''):
        parts.append("Pitch drag = 2")
    else:
        parts.append("Pitch drag = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("Gravity = 9.80665")
    else:
        parts.append("Gravity = " + _one(_v))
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
    # Rear contact patch longitudinal coordinate, CpRrX0：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear contact patch longitudinal coordinate, CpRrX0")
    if _v in (None, ''):
        parts.append("Longitudinal coordinate = 0")
    else:
        parts.append("Longitudinal coordinate = " + _one(_v))
    # Rear contact patch vertical coordinate, CpRrZ0：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear contact patch vertical coordinate, CpRrZ0")
    if _v in (None, ''):
        parts.append("Vertical coordinate = 0")
    else:
        parts.append("Vertical coordinate = " + _one(_v))
    # Pitch angle of rear arm, ArmRrAng0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of rear arm, ArmRrAng0")
    if _v in (None, ''):
        parts.append("Rear arm angle = 0.0590379")
    else:
        parts.append("Rear arm angle = " + _one(_v))
    # Pitch angle of main frame, FrmAng0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of main frame, FrmAng0")
    if _v in (None, ''):
        parts.append("Angle length = 0.377024")
    else:
        parts.append("Angle length = " + _one(_v))
    # Fork length, FrkFrL0：要填值或数据，取实例值或占位符
    _v = _get(values, "Fork length, FrkFrL0")
    if _v in (None, ''):
        parts.append("Fork length = 0.4262193")
    else:
        parts.append("Fork length = " + _one(_v))
    # Longitudinal velocity of rear contact patch：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity of rear contact patch")
    if _v in (None, ''):
        parts.append("Longitudinal velocity = 0")
    else:
        parts.append("Longitudinal velocity = " + _one(_v))
    # Vertical velocity of rear contact patch, CpRrVz0：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical velocity of rear contact patch, CpRrVz0")
    if _v in (None, ''):
        parts.append("Vertical velocity = 0")
    else:
        parts.append("Vertical velocity = " + _one(_v))
    # Pitch rate of rear arm, ArmRrAngV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch rate of rear arm, ArmRrAngV0")
    if _v in (None, ''):
        parts.append("Pitch rate = 0")
    else:
        parts.append("Pitch rate = " + _one(_v))
    # Pitch rate of main frame, FrmAngV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch rate of main frame, FrmAngV0")
    if _v in (None, ''):
        parts.append("Pitch rate = 0")
    else:
        parts.append("Pitch rate = " + _one(_v))
    # Lower fork deformation velocity, FrkLwV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower fork deformation velocity, FrkLwV0")
    if _v in (None, ''):
        parts.append("Deformation velocity = 0")
    else:
        parts.append("Deformation velocity = " + _one(_v))
    # Longitudinal offset, longOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal offset, longOff")
    if _v in (None, ''):
        parts.append("Longitudinal offset = 0")
    else:
        parts.append("Longitudinal offset = " + _one(_v))
    # Lateral offset, latOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral offset, latOff")
    if _v in (None, ''):
        parts.append("Lateral offset = 0")
    else:
        parts.append("Lateral offset = " + _one(_v))
    # Vertical offset, vertOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical offset, vertOff")
    if _v in (None, ''):
        parts.append("Vertical offset = 0")
    else:
        parts.append("Vertical offset = " + _one(_v))
    # Roll offset, pitchOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll offset, pitchOff")
    if _v in (None, ''):
        parts.append("Roll offset = 0")
    else:
        parts.append("Roll offset = " + _one(_v))
    # Pitch offset, pitchOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch offset, pitchOff")
    if _v in (None, ''):
        parts.append("Pitch offset = 0")
    else:
        parts.append("Pitch offset = " + _one(_v))
    # Yaw offset, pitchOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw offset, pitchOff")
    if _v in (None, ''):
        parts.append("Yaw offset = 0")
    else:
        parts.append("Yaw offset = " + _one(_v))

