# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Vehicle Dynamics/Motorcycle_Body_Longitudinal_In_Plane.md
"""块描述：Motorcycle Body Longitudinal In-Plane（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Motorcycle Body Longitudinal In-Plane"
TITLE = "Motorcycle Body Longitudinal In-Plane"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Dynamics/Motorcycle_Body_Longitudinal_In_Plane.md",
    "Vehicle Dynamics Blockset/Vehicle Body/Motorcycle_Body_Longitudinal_In_Plane.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "摩托车纵向平面内运动"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Motorcycle Body Longitudinal In-Plane 模块实现纵向平面内摩托车车身模型，用于计算纵向、垂向和俯仰运动。该模块考虑： 车架、后摇臂、前叉上部、前叉下部、前轮和后轮的质量、车架、前叉下部、前轮、后轮、后悬架、前悬架、后轮减振器、后摇臂和链条的平面内动态效应、外力、外力矩和空气动力阻力、道路坡度、因加速度引起的各车轴之间的重量分配。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FCpF", "input", "前轮接地点处的纵向力和垂向力 vector"),
    ("FCpR", "input", "后轮接地点处的纵向力和垂向力 vector"),
    ("MDrvArmR", "input", "后摇臂处的驱动链力矩 scalar"),
    ("MDrvFrm", "input", "车架处的驱动链力矩 scalar"),
    ("FExt", "input", "车架处的外部纵向力和垂向力 vector"),
    ("MExt", "input", "绕车架的外部力矩 scalar"),
    ("MBrkF", "input", "前轮制动力矩 scalar"),
    ("MBrkR", "input", "后轮制动力矩 scalar"),
    ("MWhlF", "input", "前轮处的外部力矩 scalar"),
    ("MWhlR", "input", "后轮处的外部力矩 scalar"),
    ("FSuspF", "input", "上叉处的外部悬架力 scalar"),
    ("MSuspR", "input", "后臂处的外部悬架力矩 scalar"),
    ("Grade", "input", "道路坡度角 scalar"),
    ("WindXYZ", "input", "风速 array"),
    ("Temp", "input", "环境空气温度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("VCpF", "output", "前轮接地点处的纵向、横向和垂向速度 vector"),
    ("PCpF", "output", "前轮接地点处的纵向、横向和垂向位置 vector"),
    ("VCpR", "output", "后轮接地点处的纵向、横向和垂向速度 vector"),
    ("PCpR", "output", "后轮接地点处的纵向、横向和垂向位置 vector"),
    ("ThetaFrm", "output", "主车架俯仰角 scalar"),
    ("ThetaArmR", "output", "后摇臂俯仰角 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Suspension type", "Suspension type", "悬架类型", "choice", "Simple"),
    ("External forces", "External forces", "FExt 输入端口", "toggle", "off"),
    ("External moments", "External moments", "MExt 输入端口", "toggle", "off"),
    ("External front wheel moment", "External front wheel moment", "MWhlF 输入端口", "toggle", "off"),
    ("External rear wheel moment", "External rear wheel moment", "MWhlR 输入端口", "toggle", "off"),
    ("Grade angle", "Grade angle", "Grade 输入端口", "toggle", "on"),
    ("Wind velocity", "Wind velocity", "WindXYZ 输入端口", "toggle", "on"),
    ("Ambient temperature", "Ambient temperature", "Temp 输入端口", "toggle", "off"),
    ("Center of mass location, FrmCmPxz", "Center of mass location, FrmCmPxz", "车架位置", "value", "[0.255, -0.02]"),
    ("Mass, FrmMass", "Mass, FrmMass", "车架质量", "value", "223"),
    ("Mass moment of inertia, FrmIyy", "Mass moment of inertia, FrmIyy", "车架惯量", "value", "26.2"),
    ("Length, FrmLen", "Length, FrmLen", "车架长度", "value", "0.730"),
    ("Center of mass location, RdrCmPxz", "Center of mass location, RdrCmPxz", "骑手位置", "value", "[0.275, -0.61]"),
    ("Mass, RdrMass", "Mass, RdrMass", "骑手质量", "value", "78"),
    ("Mass moment of inertia, RdrIyy", "Mass moment of inertia, RdrIyy", "骑手惯量", "value", "26.2"),
    ("Position, FrkUpCmPxz", "Position, FrkUpCmPxz", "上叉位置", "value", "[0.023, -0.098]"),
    ("Mass, FrkUpMass", "Mass, FrkUpMass", "上叉质量", "value", "8.8"),
    ("Mass moment of inertia, FrkUpIyy", "Mass moment of inertia, FrkUpIyy", "上叉惯量", "value", "0.14"),
    ("Offset, FrkOfs", "Offset, FrkOfs", "上叉偏移", "value", "0.034"),
    ("Position, FrkLwCmPxz", "Position, FrkLwCmPxz", "下叉位置", "value", "[-0.029, -0.189]"),
    ("Mass, FrkLwMass", "Mass, FrkLwMass", "下叉质量", "value", "7.0"),
    ("Mass moment of inertia, FrkLwIyy", "Mass moment of inertia, FrkLwIyy", "下叉惯量", "value", "0.18"),
    ("Position, ArmRrCmPxz", "Position, ArmRrCmPxz", "后臂位置", "value", "[0.275, -0.052]"),
    ("Mass, ArmRrMass", "Mass, ArmRrMass", "后臂质量", "value", "10"),
    ("Mass moment of inertia, ArmRrIyy", "Mass moment of inertia, ArmRrIyy", "后臂惯量", "value", "0.8"),
    ("Length, ArmRrLen", "Length, ArmRrLen", "后臂长度", "value", "0.535"),
    ("Mass, WhlFrMass", "Mass, WhlFrMass", "前轮质量", "value", "12"),
    ("Radius, WhlFrR", "Radius, WhlFrR", "前轮半径", "value", "0.3"),
    ("Mass, WhlRrMass", "Mass, WhlRrMass", "后轮质量", "value", "16.2"),
    ("Radius, WhlRrR", "Radius, WhlRrR", "后轮半径", "value", "0.33"),
    ("Stiffness, SuspFrK", "Stiffness, SuspFrK", "前悬架刚度", "value", "25e3"),
    ("Damping, SuspFrC", "Damping, SuspFrC", "前悬架阻尼", "value", "1250"),
    ("Equilibrium length, FrkLwL0", "Equilibrium length, FrkLwL0", "前悬架平衡长度", "value", "0.473"),
    ("Stiffness, SuspRrK", "Stiffness, SuspRrK", "后臂悬架刚度", "value", "1500"),
    ("Damping, SuspRrC", "Damping, SuspRrC", "后臂悬架阻尼", "value", "150"),
    ("Equilibrium angle, ShkRrAng0", "Equilibrium angle, ShkRrAng0", "后悬架平衡角度", "value", "0"),
    ("Longitudinal drag area, Af", "Longitudinal drag area, Af", "面积", "value", "2"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "阻力", "value", ".2"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "升力", "value", ".1"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "俯仰阻力", "value", ".1"),
    ("Pitch moment length, Lcpm", "Pitch moment length, Lcpm", "俯仰阻力", "value", "2"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "重力", "value", "9.80665"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "压力", "value", "101325"),
    ("Air temperature, Tair", "Air temperature, Tair", "环境空气温度", "value", "273"),
    ("Rear contact patch longitudinal coordinate, CpRrX0", "Rear contact patch longitudinal coordinate, CpRrX0", "纵向坐标", "value", "0"),
    ("Rear contact patch vertical coordinate, CpRrZ0", "Rear contact patch vertical coordinate, CpRrZ0", "垂直坐标", "value", "0"),
    ("Pitch angle of rear arm, ArmRrAng0", "Pitch angle of rear arm, ArmRrAng0", "后臂角度", "value", "0.0590379"),
    ("Pitch angle of main frame, FrmAng0", "Pitch angle of main frame, FrmAng0", "角度长度", "value", "0.377024"),
    ("Fork length, FrkFrL0", "Fork length, FrkFrL0", "前叉长度", "value", "0.4262193"),
    ("Longitudinal velocity of rear contact patch", "Longitudinal velocity of rear contact patch", "纵向速度", "value", "0"),
    ("Vertical velocity of rear contact patch, CpRrVz0", "Vertical velocity of rear contact patch, CpRrVz0", "垂直速度", "value", "0"),
    ("Pitch rate of rear arm, ArmRrAngV0", "Pitch rate of rear arm, ArmRrAngV0", "俯仰角速率", "value", "0"),
    ("Pitch rate of main frame, FrmAngV0", "Pitch rate of main frame, FrmAngV0", "俯仰角速率", "value", "0"),
    ("Lower fork deformation velocity, FrkLwV0", "Lower fork deformation velocity, FrkLwV0", "变形速度", "value", "0"),
    ("Longitudinal offset, longOff", "Longitudinal offset, longOff", "纵向偏移", "value", "0"),
    ("Lateral offset, latOff", "Lateral offset, latOff", "侧向偏移", "value", "0"),
    ("Vertical offset, vertOff", "Vertical offset, vertOff", "垂直偏移", "value", "0"),
    ("Roll offset, pitchOff", "Roll offset, pitchOff", "侧倾偏移", "value", "0"),
    ("Pitch offset, pitchOff", "Pitch offset, pitchOff", "俯仰偏移", "value", "0"),
    ("Yaw offset, pitchOff", "Yaw offset, pitchOff", "横摆偏移", "value", "0"),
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
        parts.append("悬架类型 = Simple")
    elif _same(_v, "Simple"):
        parts.append("悬架类型 = Simple")
    elif _same(_v, "User-defined"):
        parts.append("悬架类型 = User-defined")
    else:
        parts.append("悬架类型 = " + _one(_v))
    # External forces：开关量，if/else 分支
    _v = _get(values, "External forces")
    if _v is None:
        parts.append("FExt 输入端口 = 关")
    elif _on(_v):
        parts.append("FExt 输入端口 = 开")
    else:
        parts.append("FExt 输入端口 = 关")
    # External moments：开关量，if/else 分支
    _v = _get(values, "External moments")
    if _v is None:
        parts.append("MExt 输入端口 = 关")
    elif _on(_v):
        parts.append("MExt 输入端口 = 开")
    else:
        parts.append("MExt 输入端口 = 关")
    # External front wheel moment：开关量，if/else 分支
    _v = _get(values, "External front wheel moment")
    if _v is None:
        parts.append("MWhlF 输入端口 = 关")
    elif _on(_v):
        parts.append("MWhlF 输入端口 = 开")
    else:
        parts.append("MWhlF 输入端口 = 关")
    # External rear wheel moment：开关量，if/else 分支
    _v = _get(values, "External rear wheel moment")
    if _v is None:
        parts.append("MWhlR 输入端口 = 关")
    elif _on(_v):
        parts.append("MWhlR 输入端口 = 开")
    else:
        parts.append("MWhlR 输入端口 = 关")
    # Grade angle：开关量，if/else 分支
    _v = _get(values, "Grade angle")
    if _v is None:
        parts.append("Grade 输入端口 = 开")
    elif _on(_v):
        parts.append("Grade 输入端口 = 开")
    else:
        parts.append("Grade 输入端口 = 关")
    # Wind velocity：开关量，if/else 分支
    _v = _get(values, "Wind velocity")
    if _v is None:
        parts.append("WindXYZ 输入端口 = 开")
    elif _on(_v):
        parts.append("WindXYZ 输入端口 = 开")
    else:
        parts.append("WindXYZ 输入端口 = 关")
    # Ambient temperature：开关量，if/else 分支
    _v = _get(values, "Ambient temperature")
    if _v is None:
        parts.append("Temp 输入端口 = 关")
    elif _on(_v):
        parts.append("Temp 输入端口 = 开")
    else:
        parts.append("Temp 输入端口 = 关")
    # Center of mass location, FrmCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Center of mass location, FrmCmPxz")
    if _v in (None, ''):
        parts.append("车架位置 = [0.255, -0.02]")
    else:
        parts.append("车架位置 = " + _one(_v))
    # Mass, FrmMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, FrmMass")
    if _v in (None, ''):
        parts.append("车架质量 = 223")
    else:
        parts.append("车架质量 = " + _one(_v))
    # Mass moment of inertia, FrmIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, FrmIyy")
    if _v in (None, ''):
        parts.append("车架惯量 = 26.2")
    else:
        parts.append("车架惯量 = " + _one(_v))
    # Length, FrmLen：要填值或数据，取实例值或占位符
    _v = _get(values, "Length, FrmLen")
    if _v in (None, ''):
        parts.append("车架长度 = 0.730")
    else:
        parts.append("车架长度 = " + _one(_v))
    # Center of mass location, RdrCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Center of mass location, RdrCmPxz")
    if _v in (None, ''):
        parts.append("骑手位置 = [0.275, -0.61]")
    else:
        parts.append("骑手位置 = " + _one(_v))
    # Mass, RdrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, RdrMass")
    if _v in (None, ''):
        parts.append("骑手质量 = 78")
    else:
        parts.append("骑手质量 = " + _one(_v))
    # Mass moment of inertia, RdrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, RdrIyy")
    if _v in (None, ''):
        parts.append("骑手惯量 = 26.2")
    else:
        parts.append("骑手惯量 = " + _one(_v))
    # Position, FrkUpCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Position, FrkUpCmPxz")
    if _v in (None, ''):
        parts.append("上叉位置 = [0.023, -0.098]")
    else:
        parts.append("上叉位置 = " + _one(_v))
    # Mass, FrkUpMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, FrkUpMass")
    if _v in (None, ''):
        parts.append("上叉质量 = 8.8")
    else:
        parts.append("上叉质量 = " + _one(_v))
    # Mass moment of inertia, FrkUpIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, FrkUpIyy")
    if _v in (None, ''):
        parts.append("上叉惯量 = 0.14")
    else:
        parts.append("上叉惯量 = " + _one(_v))
    # Offset, FrkOfs：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset, FrkOfs")
    if _v in (None, ''):
        parts.append("上叉偏移 = 0.034")
    else:
        parts.append("上叉偏移 = " + _one(_v))
    # Position, FrkLwCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Position, FrkLwCmPxz")
    if _v in (None, ''):
        parts.append("下叉位置 = [-0.029, -0.189]")
    else:
        parts.append("下叉位置 = " + _one(_v))
    # Mass, FrkLwMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, FrkLwMass")
    if _v in (None, ''):
        parts.append("下叉质量 = 7.0")
    else:
        parts.append("下叉质量 = " + _one(_v))
    # Mass moment of inertia, FrkLwIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, FrkLwIyy")
    if _v in (None, ''):
        parts.append("下叉惯量 = 0.18")
    else:
        parts.append("下叉惯量 = " + _one(_v))
    # Position, ArmRrCmPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Position, ArmRrCmPxz")
    if _v in (None, ''):
        parts.append("后臂位置 = [0.275, -0.052]")
    else:
        parts.append("后臂位置 = " + _one(_v))
    # Mass, ArmRrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, ArmRrMass")
    if _v in (None, ''):
        parts.append("后臂质量 = 10")
    else:
        parts.append("后臂质量 = " + _one(_v))
    # Mass moment of inertia, ArmRrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, ArmRrIyy")
    if _v in (None, ''):
        parts.append("后臂惯量 = 0.8")
    else:
        parts.append("后臂惯量 = " + _one(_v))
    # Length, ArmRrLen：要填值或数据，取实例值或占位符
    _v = _get(values, "Length, ArmRrLen")
    if _v in (None, ''):
        parts.append("后臂长度 = 0.535")
    else:
        parts.append("后臂长度 = " + _one(_v))
    # Mass, WhlFrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, WhlFrMass")
    if _v in (None, ''):
        parts.append("前轮质量 = 12")
    else:
        parts.append("前轮质量 = " + _one(_v))
    # Radius, WhlFrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, WhlFrR")
    if _v in (None, ''):
        parts.append("前轮半径 = 0.3")
    else:
        parts.append("前轮半径 = " + _one(_v))
    # Mass, WhlRrMass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, WhlRrMass")
    if _v in (None, ''):
        parts.append("后轮质量 = 16.2")
    else:
        parts.append("后轮质量 = " + _one(_v))
    # Radius, WhlRrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, WhlRrR")
    if _v in (None, ''):
        parts.append("后轮半径 = 0.33")
    else:
        parts.append("后轮半径 = " + _one(_v))
    # Stiffness, SuspFrK：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness, SuspFrK")
    if _v in (None, ''):
        parts.append("前悬架刚度 = 25e3")
    else:
        parts.append("前悬架刚度 = " + _one(_v))
    # Damping, SuspFrC：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping, SuspFrC")
    if _v in (None, ''):
        parts.append("前悬架阻尼 = 1250")
    else:
        parts.append("前悬架阻尼 = " + _one(_v))
    # Equilibrium length, FrkLwL0：要填值或数据，取实例值或占位符
    _v = _get(values, "Equilibrium length, FrkLwL0")
    if _v in (None, ''):
        parts.append("前悬架平衡长度 = 0.473")
    else:
        parts.append("前悬架平衡长度 = " + _one(_v))
    # Stiffness, SuspRrK：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness, SuspRrK")
    if _v in (None, ''):
        parts.append("后臂悬架刚度 = 1500")
    else:
        parts.append("后臂悬架刚度 = " + _one(_v))
    # Damping, SuspRrC：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping, SuspRrC")
    if _v in (None, ''):
        parts.append("后臂悬架阻尼 = 150")
    else:
        parts.append("后臂悬架阻尼 = " + _one(_v))
    # Equilibrium angle, ShkRrAng0：要填值或数据，取实例值或占位符
    _v = _get(values, "Equilibrium angle, ShkRrAng0")
    if _v in (None, ''):
        parts.append("后悬架平衡角度 = 0")
    else:
        parts.append("后悬架平衡角度 = " + _one(_v))
    # Longitudinal drag area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag area, Af")
    if _v in (None, ''):
        parts.append("面积 = 2")
    else:
        parts.append("面积 = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("阻力 = .2")
    else:
        parts.append("阻力 = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("升力 = .1")
    else:
        parts.append("升力 = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("俯仰阻力 = .1")
    else:
        parts.append("俯仰阻力 = " + _one(_v))
    # Pitch moment length, Lcpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch moment length, Lcpm")
    if _v in (None, ''):
        parts.append("俯仰阻力 = 2")
    else:
        parts.append("俯仰阻力 = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("重力 = 9.80665")
    else:
        parts.append("重力 = " + _one(_v))
    # Absolute air pressure, Pabs：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute air pressure, Pabs")
    if _v in (None, ''):
        parts.append("压力 = 101325")
    else:
        parts.append("压力 = " + _one(_v))
    # Air temperature, Tair：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, Tair")
    if _v in (None, ''):
        parts.append("环境空气温度 = 273")
    else:
        parts.append("环境空气温度 = " + _one(_v))
    # Rear contact patch longitudinal coordinate, CpRrX0：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear contact patch longitudinal coordinate, CpRrX0")
    if _v in (None, ''):
        parts.append("纵向坐标 = 0")
    else:
        parts.append("纵向坐标 = " + _one(_v))
    # Rear contact patch vertical coordinate, CpRrZ0：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear contact patch vertical coordinate, CpRrZ0")
    if _v in (None, ''):
        parts.append("垂直坐标 = 0")
    else:
        parts.append("垂直坐标 = " + _one(_v))
    # Pitch angle of rear arm, ArmRrAng0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of rear arm, ArmRrAng0")
    if _v in (None, ''):
        parts.append("后臂角度 = 0.0590379")
    else:
        parts.append("后臂角度 = " + _one(_v))
    # Pitch angle of main frame, FrmAng0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of main frame, FrmAng0")
    if _v in (None, ''):
        parts.append("角度长度 = 0.377024")
    else:
        parts.append("角度长度 = " + _one(_v))
    # Fork length, FrkFrL0：要填值或数据，取实例值或占位符
    _v = _get(values, "Fork length, FrkFrL0")
    if _v in (None, ''):
        parts.append("前叉长度 = 0.4262193")
    else:
        parts.append("前叉长度 = " + _one(_v))
    # Longitudinal velocity of rear contact patch：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity of rear contact patch")
    if _v in (None, ''):
        parts.append("纵向速度 = 0")
    else:
        parts.append("纵向速度 = " + _one(_v))
    # Vertical velocity of rear contact patch, CpRrVz0：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical velocity of rear contact patch, CpRrVz0")
    if _v in (None, ''):
        parts.append("垂直速度 = 0")
    else:
        parts.append("垂直速度 = " + _one(_v))
    # Pitch rate of rear arm, ArmRrAngV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch rate of rear arm, ArmRrAngV0")
    if _v in (None, ''):
        parts.append("俯仰角速率 = 0")
    else:
        parts.append("俯仰角速率 = " + _one(_v))
    # Pitch rate of main frame, FrmAngV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch rate of main frame, FrmAngV0")
    if _v in (None, ''):
        parts.append("俯仰角速率 = 0")
    else:
        parts.append("俯仰角速率 = " + _one(_v))
    # Lower fork deformation velocity, FrkLwV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower fork deformation velocity, FrkLwV0")
    if _v in (None, ''):
        parts.append("变形速度 = 0")
    else:
        parts.append("变形速度 = " + _one(_v))
    # Longitudinal offset, longOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal offset, longOff")
    if _v in (None, ''):
        parts.append("纵向偏移 = 0")
    else:
        parts.append("纵向偏移 = " + _one(_v))
    # Lateral offset, latOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral offset, latOff")
    if _v in (None, ''):
        parts.append("侧向偏移 = 0")
    else:
        parts.append("侧向偏移 = " + _one(_v))
    # Vertical offset, vertOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical offset, vertOff")
    if _v in (None, ''):
        parts.append("垂直偏移 = 0")
    else:
        parts.append("垂直偏移 = " + _one(_v))
    # Roll offset, pitchOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll offset, pitchOff")
    if _v in (None, ''):
        parts.append("侧倾偏移 = 0")
    else:
        parts.append("侧倾偏移 = " + _one(_v))
    # Pitch offset, pitchOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch offset, pitchOff")
    if _v in (None, ''):
        parts.append("俯仰偏移 = 0")
    else:
        parts.append("俯仰偏移 = " + _one(_v))
    # Yaw offset, pitchOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw offset, pitchOff")
    if _v in (None, ''):
        parts.append("横摆偏移 = 0")
    else:
        parts.append("横摆偏移 = " + _one(_v))

