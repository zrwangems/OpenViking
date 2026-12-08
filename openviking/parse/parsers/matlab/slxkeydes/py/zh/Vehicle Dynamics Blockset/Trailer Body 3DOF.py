# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Body/Trailer_Body_3DOF.md
"""块描述：Trailer Body 3DOF（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Trailer Body 3DOF"
TITLE = "Trailer Body 3DOF"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Body/Trailer_Body_3DOF.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "具有纵向、横向和横摆运动的挂车车身"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Trailer Body 3DOF 模块实现刚性单轴、双轴或三轴挂车车身模型，以计算纵向、横向和横摆运动。为单轨或双轨配置该模块。该模块考虑由挂车加速度、空气阻力和转向引起的车轴与牵引装置反作用力。 在车辆动力学和自动驾驶研究中，当车辆俯仰、侧倾和垂向运动不显著时，使用此模块对非完整车辆运动建模。 使用 Vehicle track 参数指定车轮数量。 使用 Axle forces 参数指定力的类型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WhlAngF", "input", "前轮转向角 scalar | array"),
    ("WhlAngM", "input", "中轮转向角 scalar | array"),
    ("WhlAngR", "input", "后轮转向角 scalar | array"),
    ("xdotin", "input", "纵向速度 scalar"),
    ("FwF", "input", "前轮上的总力 scalar | array"),
    ("FwM", "input", "中间轮上的总力 scalar | array"),
    ("FwR", "input", "后轮上的总力 scalar | array"),
    ("FExt", "input", "车辆质心上的外部力 array"),
    ("MExt", "input", "绕车辆质心的外力矩 array"),
    ("FhF", "input", "作用于车身的前挂钩力 array"),
    ("MhF", "input", "绕车身的前挂钩力矩 array"),
    ("FhR", "input", "作用于车身的后挂钩力 array"),
    ("MhR", "input", "绕车身的后挂钩力矩 array"),
    ("WindXYZ", "input", "风速 array"),
    ("Mu", "input", "轮胎摩擦系数 array"),
    ("AirTemp", "input", "环境空气温度 scalar"),
    ("X_o", "input", "初始纵向位置 scalar"),
    ("Y_o", "input", "初始横向位置 scalar"),
    ("xdot_o", "input", "初始纵向位置 scalar"),
    ("ydot_o", "input", "初始横向位置 scalar"),
    ("psi_o", "input", "初始偏航角 scalar"),
    ("r_o", "input", "初始偏航角速度 scalar"),
    ("Info", "output", "挂车数据 bus"),
    ("xdot", "output", "挂车纵向速度 scalar"),
    ("ydot", "output", "挂车横向速度 scalar"),
    ("psi", "output", "偏航 scalar"),
    ("r", "output", "偏航角速率 scalar"),
    ("FzF", "output", "前轮上的法向力 scalar | array"),
    ("FzM", "output", "中间轮上的法向力 scalar | array"),
    ("FzR", "output", "后轮上的法向力 scalar | array"),
    ("Fhz", "output", "作用在车身上的挂钩力的法向分量 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Vehicle track", "Vehicle track", "车辆轨迹类型", "choice", "Dual 2-axle"),
    ("Axle forces", "Axle forces", "车轴力类型", "choice", "External forces"),
    ("Front wheel steering", "Front wheel steering", "WhlAngF 输入端口", "toggle", "off"),
    ("Middle wheel steering", "Middle wheel steering", "WhlAngM 输入端口", "toggle", "off"),
    ("Rear wheel steering", "Rear wheel steering", "WhlAngR 输入端口", "toggle", "off"),
    ("External wind", "External wind", "WindXYZ 输入端口", "toggle", "off"),
    ("External friction", "External friction", "Mu 输入端口", "toggle", "off"),
    ("External forces", "External forces", "FExt 输入端口", "toggle", "off"),
    ("External moments", "External moments", "MExt 输入端口", "toggle", "off"),
    ("Front hitch forces", "Front hitch forces", "FhF 输入端口", "toggle", "on"),
    ("Front hitch moments", "Front hitch moments", "MhF 输入端口", "toggle", "on"),
    ("Rear hitch forces", "Rear hitch forces", "FhR 输入端口", "toggle", "off"),
    ("Rear hitch moments", "Rear hitch moments", "MhR 输入端口", "toggle", "off"),
    ("Initial longitudinal position", "Initial longitudinal position", "X_o 输入端口", "toggle", "off"),
    ("Initial yaw angle", "Initial yaw angle", "psi_o 输入端口", "toggle", "off"),
    ("Initial longitudinal velocity", "Initial longitudinal velocity", "xdot_o 输入端口", "toggle", "off"),
    ("Initial yaw rate", "Initial yaw rate", "r_o 输入端口", "toggle", "off"),
    ("Initial lateral position", "Initial lateral position", "Y_o 输入端口", "toggle", "off"),
    ("Air temperature", "Air temperature", "AirTemp 输入端口", "toggle", "off"),
    ("Initial lateral velocity", "Initial lateral velocity", "ydot_o 输入端口", "toggle", "off"),
    ("Number of wheels on front axle, NF", "Number of wheels on front axle, NF", "前轮数量", "value", "2"),
    ("Number of wheels on middle axle, NM", "Number of wheels on middle axle, NM", "中间轮数量", "value", "2"),
    ("Number of wheels on rear axle, NR", "Number of wheels on rear axle, NR", "后轮数量", "value", "2"),
    ("Vehicle mass, m", "Vehicle mass, m", "车辆质量", "value", "26000"),
    ("Longitudinal distance from center of mass to front axle, a", "Longitudinal distance from center of mass to front axle, a", "从", "value", "CM to front axle 4"),
    ("Longitudinal distance from center of mass to middle axle, b", "Longitudinal distance from center of mass to middle axle, b", "从", "value", "CM to middle axle 4.5"),
    ("Longitudinal distance from center of mass to rear axle, c", "Longitudinal distance from center of mass to rear axle, c", "从", "value", "CM to rear axle 5"),
    ("Vertical distance from center of mass to axle plane, h", "Vertical distance from center of mass to axle plane, h", "从", "value", "CM to axle plane 2"),
    ("Longitudinal distance from center of mass to front hitch, dh_f", "Longitudinal distance from center of mass to front hitch, dh_f", "到前挂钩的距离", "value", "7.5"),
    ("Vertical distance from front hitch to axle plane, hh_f", "Vertical distance from front hitch to axle plane, hh_f", "从前挂钩到车轴平面的距离", "value", "0.6"),
    ("Longitudinal distance from center of mass to rear hitch, dh_r", "Longitudinal distance from center of mass to rear hitch, dh_r", "到前挂钩的距离", "value", "7.5"),
    ("Vertical distance from front hitch to axle plane, hh_r", "Vertical distance from front hitch to axle plane, hh_r", "从后挂钩到车轴平面的距离", "value", "0.6"),
    ("Initial inertial frame longitudinal position, X_o", "Initial inertial frame longitudinal position, X_o", "初始惯性", "value", "X location 0"),
    ("Initial longitudinal velocity, xdot_o", "Initial longitudinal velocity, xdot_o", "初始速度", "value", "0"),
    ("Mapped corner stiffness", "Mapped corner stiffness", "选择", "toggle", "off"),
    ("Include relaxation length dynamics", "Include relaxation length dynamics", "启用松弛长度动态特性", "toggle", "on"),
    ("Lateral distance from geometric centerline to center of mass, d", "Lateral distance from geometric centerline to center of mass, d", "从中心线到质心的距离", "value", "CM 0"),
    ("Lateral distance from geometric centerline to front hitch, hl_f", "Lateral distance from geometric centerline to front hitch, hl_f", "从中心线到前牵引钩的距离", "value", "0"),
    ("Lateral distance from geometric centerline to rear hitch, hl_r", "Lateral distance from geometric centerline to rear hitch, hl_r", "从中心线到后牵引钩的距离", "value", "0"),
    ("Front track width, w_f", "Front track width, w_f", "前轮距", "value", "1.82"),
    ("Middle track width, w_m", "Middle track width, w_m", "中轮距", "value", "1.82"),
    ("Rear track width, w_r", "Rear track width, w_r", "后轮距", "value", "1.82"),
    ("Front axle tire corner stiffness, Cy_f", "Front axle tire corner stiffness, Cy_f", "前轴轮胎刚度", "value", "12.3"),
    ("Middle axle tire corner stiffness, Cy_m", "Middle axle tire corner stiffness, Cy_m", "中轴轮胎刚度", "value", "11.3"),
    ("Rear axle tire corner stiffness, Cy_r", "Rear axle tire corner stiffness, Cy_r", "后轴轮胎刚度", "value", "11.3"),
    ("Front tire(s) relaxation length, sigma_f", "Front tire(s) relaxation length, sigma_f", "Relaxation length", "value", ".1"),
    ("Middle tire(s) relaxation length, sigma_m", "Middle tire(s) relaxation length, sigma_m", "Relaxation length", "value", ".1"),
    ("Rear tire(s) relaxation length, sigma_r", "Rear tire(s) relaxation length, sigma_r", "Relaxation length", "value", ".1"),
    ("Front axle slip angle breakpoints, alpha_f_brk", "Front axle slip angle breakpoints, alpha_f_brk", "断点", "value", "[-.1.1]"),
    ("Front axle corner data, Cy_f_data", "Front axle corner data, Cy_f_data", "断点", "value", "[-9e3 9e3]"),
    ("Middle axle slip angle breakpoints, alpha_m_brk", "Middle axle slip angle breakpoints, alpha_m_brk", "断点", "value", "[-.1.1]"),
    ("Middle axle corner data, Cy_m_data", "Middle axle corner data, Cy_m_data", "断点", "value", "[-9e3 9e3]"),
    ("Rear axle slip angle breakpoints, alpha_r_brk", "Rear axle slip angle breakpoints, alpha_r_brk", "断点", "value", "[-.1.1]"),
    ("Rear axle corner data, Cy_r_data", "Rear axle corner data, Cy_r_data", "数据", "value", "[-9e3 9e3]"),
    ("Initial inertial frame lateral displacement, Y_o", "Initial inertial frame lateral displacement, Y_o", "位置", "value", "0"),
    ("Initial lateral velocity, ydot_o", "Initial lateral velocity, ydot_o", "速度", "value", "0"),
    ("Yaw polar inertia, Izz", "Yaw polar inertia, Izz", "惯性", "value", "4000"),
    ("Initial yaw angle, psi_o", "Initial yaw angle, psi_o", "Psi 旋转", "value", "0"),
    ("Initial yaw rate, r_o", "Initial yaw rate, r_o", "偏航角速率", "value", "0"),
    ("Longitudinal drag area, Af", "Longitudinal drag area, Af", "车辆有效横截面积", "value", "2"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "空气阻力系数", "value", ".3"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "空气升力系数", "value", ".1"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "俯仰阻力", "value", ".1"),
    ("Relative wind angle vector, beta_w", "Relative wind angle vector, beta_w", "风向角", "value", "[0:0.01:0.3]"),
    ("Side force coefficient vector, Cs", "Side force coefficient vector, Cs", "侧向力系数", "value", "[0:0.03:0.9]"),
    ("Yaw moment coefficient vector, Cym", "Yaw moment coefficient vector, Cym", "横摆力矩阻力", "value", "[0:0.01:0.3]"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "压力", "value", "101325"),
    ("Air temperature, Tair", "Air temperature, Tair", "温度", "value", "273"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "重力", "value", "9.81"),
    ("Nominal friction scaling factor, mu", "Nominal friction scaling factor, mu", "摩擦比例因子", "value", "1"),
    ("Longitudinal velocity tolerance, xdot_tol", "Longitudinal velocity tolerance, xdot_tol", "容差", "value", ".01"),
    ("Nominal normal force, Fznom", "Nominal normal force, Fznom", "法向力", "value", "5000"),
    ("Geometric longitudinal offset from axle plane, longOff", "Geometric longitudinal offset from axle plane, longOff", "纵向偏移", "value", "0"),
    ("Geometric lateral offset from center plane, latOff", "Geometric lateral offset from center plane, latOff", "侧向偏移", "value", "0"),
    ("Geometric vertical offset from axle plane, vertOff", "Geometric vertical offset from axle plane, vertOff", "垂直偏移", "value", "0"),
    ("Wrap Euler angles, wrapAng", "Wrap Euler angles, wrapAng", "将欧拉角环绕到区间", "choice", "[-pi, pi] off"),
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
    # Vehicle track：选择量，按文档取值分支
    _v = _get(values, "Vehicle track")
    if _v is None:
        parts.append("车辆轨迹类型 = Dual 2-axle")
    elif _same(_v, "Dual 2-axle"):
        parts.append("车辆轨迹类型 = Dual 2-axle")
    elif _same(_v, "Single 1-axle"):
        parts.append("车辆轨迹类型 = Single 1-axle")
    elif _same(_v, "Dual 1-axle"):
        parts.append("车辆轨迹类型 = Dual 1-axle")
    elif _same(_v, "Single 2-axle"):
        parts.append("车辆轨迹类型 = Single 2-axle")
    elif _same(_v, "Dual 3-axle"):
        parts.append("车辆轨迹类型 = Dual 3-axle")
    else:
        parts.append("车辆轨迹类型 = " + _one(_v))
    # Axle forces：选择量，按文档取值分支
    _v = _get(values, "Axle forces")
    if _v is None:
        parts.append("车轴力类型 = External forces")
    elif _same(_v, "External forces"):
        parts.append("车轴力类型 = External forces")
    elif _same(_v, "External longitudinal velocity"):
        parts.append("车轴力类型 = External longitudinal velocity")
    elif _same(_v, "External longitudinal forces"):
        parts.append("车轴力类型 = External longitudinal forces")
    else:
        parts.append("车轴力类型 = " + _one(_v))
    # Front wheel steering：开关量，if/else 分支
    _v = _get(values, "Front wheel steering")
    if _v is None:
        parts.append("WhlAngF 输入端口 = 关")
    elif _on(_v):
        parts.append("WhlAngF 输入端口 = 开")
    else:
        parts.append("WhlAngF 输入端口 = 关")
    # Middle wheel steering：开关量，if/else 分支
    _v = _get(values, "Middle wheel steering")
    if _v is None:
        parts.append("WhlAngM 输入端口 = 关")
    elif _on(_v):
        parts.append("WhlAngM 输入端口 = 开")
    else:
        parts.append("WhlAngM 输入端口 = 关")
    # Rear wheel steering：开关量，if/else 分支
    _v = _get(values, "Rear wheel steering")
    if _v is None:
        parts.append("WhlAngR 输入端口 = 关")
    elif _on(_v):
        parts.append("WhlAngR 输入端口 = 开")
    else:
        parts.append("WhlAngR 输入端口 = 关")
    # External wind：开关量，if/else 分支
    _v = _get(values, "External wind")
    if _v is None:
        parts.append("WindXYZ 输入端口 = 关")
    elif _on(_v):
        parts.append("WindXYZ 输入端口 = 开")
    else:
        parts.append("WindXYZ 输入端口 = 关")
    # External friction：开关量，if/else 分支
    _v = _get(values, "External friction")
    if _v is None:
        parts.append("Mu 输入端口 = 关")
    elif _on(_v):
        parts.append("Mu 输入端口 = 开")
    else:
        parts.append("Mu 输入端口 = 关")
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
    # Front hitch forces：开关量，if/else 分支
    _v = _get(values, "Front hitch forces")
    if _v is None:
        parts.append("FhF 输入端口 = 开")
    elif _on(_v):
        parts.append("FhF 输入端口 = 开")
    else:
        parts.append("FhF 输入端口 = 关")
    # Front hitch moments：开关量，if/else 分支
    _v = _get(values, "Front hitch moments")
    if _v is None:
        parts.append("MhF 输入端口 = 开")
    elif _on(_v):
        parts.append("MhF 输入端口 = 开")
    else:
        parts.append("MhF 输入端口 = 关")
    # Rear hitch forces：开关量，if/else 分支
    _v = _get(values, "Rear hitch forces")
    if _v is None:
        parts.append("FhR 输入端口 = 关")
    elif _on(_v):
        parts.append("FhR 输入端口 = 开")
    else:
        parts.append("FhR 输入端口 = 关")
    # Rear hitch moments：开关量，if/else 分支
    _v = _get(values, "Rear hitch moments")
    if _v is None:
        parts.append("MhR 输入端口 = 关")
    elif _on(_v):
        parts.append("MhR 输入端口 = 开")
    else:
        parts.append("MhR 输入端口 = 关")
    # Initial longitudinal position：开关量，if/else 分支
    _v = _get(values, "Initial longitudinal position")
    if _v is None:
        parts.append("X_o 输入端口 = 关")
    elif _on(_v):
        parts.append("X_o 输入端口 = 开")
    else:
        parts.append("X_o 输入端口 = 关")
    # Initial yaw angle：开关量，if/else 分支
    _v = _get(values, "Initial yaw angle")
    if _v is None:
        parts.append("psi_o 输入端口 = 关")
    elif _on(_v):
        parts.append("psi_o 输入端口 = 开")
    else:
        parts.append("psi_o 输入端口 = 关")
    # Initial longitudinal velocity：开关量，if/else 分支
    _v = _get(values, "Initial longitudinal velocity")
    if _v is None:
        parts.append("xdot_o 输入端口 = 关")
    elif _on(_v):
        parts.append("xdot_o 输入端口 = 开")
    else:
        parts.append("xdot_o 输入端口 = 关")
    # Initial yaw rate：开关量，if/else 分支
    _v = _get(values, "Initial yaw rate")
    if _v is None:
        parts.append("r_o 输入端口 = 关")
    elif _on(_v):
        parts.append("r_o 输入端口 = 开")
    else:
        parts.append("r_o 输入端口 = 关")
    # Initial lateral position：开关量，if/else 分支
    _v = _get(values, "Initial lateral position")
    if _v is None:
        parts.append("Y_o 输入端口 = 关")
    elif _on(_v):
        parts.append("Y_o 输入端口 = 开")
    else:
        parts.append("Y_o 输入端口 = 关")
    # Air temperature：开关量，if/else 分支
    _v = _get(values, "Air temperature")
    if _v is None:
        parts.append("AirTemp 输入端口 = 关")
    elif _on(_v):
        parts.append("AirTemp 输入端口 = 开")
    else:
        parts.append("AirTemp 输入端口 = 关")
    # Initial lateral velocity：开关量，if/else 分支
    _v = _get(values, "Initial lateral velocity")
    if _v is None:
        parts.append("ydot_o 输入端口 = 关")
    elif _on(_v):
        parts.append("ydot_o 输入端口 = 开")
    else:
        parts.append("ydot_o 输入端口 = 关")
    # Number of wheels on front axle, NF：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on front axle, NF")
    if _v in (None, ''):
        parts.append("前轮数量 = 2")
    else:
        parts.append("前轮数量 = " + _one(_v))
    # Number of wheels on middle axle, NM：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on middle axle, NM")
    if _v in (None, ''):
        parts.append("中间轮数量 = 2")
    else:
        parts.append("中间轮数量 = " + _one(_v))
    # Number of wheels on rear axle, NR：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on rear axle, NR")
    if _v in (None, ''):
        parts.append("后轮数量 = 2")
    else:
        parts.append("后轮数量 = " + _one(_v))
    # Vehicle mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass, m")
    if _v in (None, ''):
        parts.append("车辆质量 = 26000")
    else:
        parts.append("车辆质量 = " + _one(_v))
    # Longitudinal distance from center of mass to front axle, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to front axle, a")
    if _v in (None, ''):
        parts.append("从 = CM 到前轴的距离 4")
    else:
        parts.append("从 = " + _one(_v))
    # Longitudinal distance from center of mass to middle axle, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to middle axle, b")
    if _v in (None, ''):
        parts.append("从 = CM 到中间轴的距离 4.5")
    else:
        parts.append("从 = " + _one(_v))
    # Longitudinal distance from center of mass to rear axle, c：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to rear axle, c")
    if _v in (None, ''):
        parts.append("从 = CM 到后轴的距离 5")
    else:
        parts.append("从 = " + _one(_v))
    # Vertical distance from center of mass to axle plane, h：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from center of mass to axle plane, h")
    if _v in (None, ''):
        parts.append("从 = CM 到车轴平面的距离 2")
    else:
        parts.append("从 = " + _one(_v))
    # Longitudinal distance from center of mass to front hitch, dh_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to front hitch, dh_f")
    if _v in (None, ''):
        parts.append("到前挂钩的距离 = 7.5")
    else:
        parts.append("到前挂钩的距离 = " + _one(_v))
    # Vertical distance from front hitch to axle plane, hh_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from front hitch to axle plane, hh_f")
    if _v in (None, ''):
        parts.append("从前挂钩到车轴平面的距离 = 0.6")
    else:
        parts.append("从前挂钩到车轴平面的距离 = " + _one(_v))
    # Longitudinal distance from center of mass to rear hitch, dh_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to rear hitch, dh_r")
    if _v in (None, ''):
        parts.append("到前挂钩的距离 = 7.5")
    else:
        parts.append("到前挂钩的距离 = " + _one(_v))
    # Vertical distance from front hitch to axle plane, hh_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from front hitch to axle plane, hh_r")
    if _v in (None, ''):
        parts.append("从后挂钩到车轴平面的距离 = 0.6")
    else:
        parts.append("从后挂钩到车轴平面的距离 = " + _one(_v))
    # Initial inertial frame longitudinal position, X_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial inertial frame longitudinal position, X_o")
    if _v in (None, ''):
        parts.append("初始惯性 = X 位置 0")
    else:
        parts.append("初始惯性 = " + _one(_v))
    # Initial longitudinal velocity, xdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial longitudinal velocity, xdot_o")
    if _v in (None, ''):
        parts.append("初始速度 = 0")
    else:
        parts.append("初始速度 = " + _one(_v))
    # Mapped corner stiffness：开关量，if/else 分支
    _v = _get(values, "Mapped corner stiffness")
    if _v is None:
        parts.append("选择 = 关")
    elif _on(_v):
        parts.append("选择 = 开")
    else:
        parts.append("选择 = 关")
    # Include relaxation length dynamics：开关量，if/else 分支
    _v = _get(values, "Include relaxation length dynamics")
    if _v is None:
        parts.append("启用松弛长度动态特性 = 开")
    elif _on(_v):
        parts.append("启用松弛长度动态特性 = 开")
    else:
        parts.append("启用松弛长度动态特性 = 关")
    # Lateral distance from geometric centerline to center of mass, d：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to center of mass, d")
    if _v in (None, ''):
        parts.append("从中心线到质心的距离 = 0")
    else:
        parts.append("从中心线到质心的距离 = " + _one(_v))
    # Lateral distance from geometric centerline to front hitch, hl_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to front hitch, hl_f")
    if _v in (None, ''):
        parts.append("从中心线到前牵引钩的距离 = 0")
    else:
        parts.append("从中心线到前牵引钩的距离 = " + _one(_v))
    # Lateral distance from geometric centerline to rear hitch, hl_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to rear hitch, hl_r")
    if _v in (None, ''):
        parts.append("从中心线到后牵引钩的距离 = 0")
    else:
        parts.append("从中心线到后牵引钩的距离 = " + _one(_v))
    # Front track width, w_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front track width, w_f")
    if _v in (None, ''):
        parts.append("前轮距 = 1.82")
    else:
        parts.append("前轮距 = " + _one(_v))
    # Middle track width, w_m：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle track width, w_m")
    if _v in (None, ''):
        parts.append("中轮距 = 1.82")
    else:
        parts.append("中轮距 = " + _one(_v))
    # Rear track width, w_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear track width, w_r")
    if _v in (None, ''):
        parts.append("后轮距 = 1.82")
    else:
        parts.append("后轮距 = " + _one(_v))
    # Front axle tire corner stiffness, Cy_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle tire corner stiffness, Cy_f")
    if _v in (None, ''):
        parts.append("前轴轮胎刚度 = 12.3")
    else:
        parts.append("前轴轮胎刚度 = " + _one(_v))
    # Middle axle tire corner stiffness, Cy_m：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle axle tire corner stiffness, Cy_m")
    if _v in (None, ''):
        parts.append("中轴轮胎刚度 = 11.3")
    else:
        parts.append("中轴轮胎刚度 = " + _one(_v))
    # Rear axle tire corner stiffness, Cy_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle tire corner stiffness, Cy_r")
    if _v in (None, ''):
        parts.append("后轴轮胎刚度 = 11.3")
    else:
        parts.append("后轴轮胎刚度 = " + _one(_v))
    # Front tire(s) relaxation length, sigma_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire(s) relaxation length, sigma_f")
    if _v in (None, ''):
        parts.append("Relaxation length = .1")
    else:
        parts.append("Relaxation length = " + _one(_v))
    # Middle tire(s) relaxation length, sigma_m：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle tire(s) relaxation length, sigma_m")
    if _v in (None, ''):
        parts.append("Relaxation length = .1")
    else:
        parts.append("Relaxation length = " + _one(_v))
    # Rear tire(s) relaxation length, sigma_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear tire(s) relaxation length, sigma_r")
    if _v in (None, ''):
        parts.append("Relaxation length = .1")
    else:
        parts.append("Relaxation length = " + _one(_v))
    # Front axle slip angle breakpoints, alpha_f_brk：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle slip angle breakpoints, alpha_f_brk")
    if _v in (None, ''):
        parts.append("断点 = [-.1.1]")
    else:
        parts.append("断点 = " + _one(_v))
    # Front axle corner data, Cy_f_data：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle corner data, Cy_f_data")
    if _v in (None, ''):
        parts.append("断点 = [-9e3 9e3]")
    else:
        parts.append("断点 = " + _one(_v))
    # Middle axle slip angle breakpoints, alpha_m_brk：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle axle slip angle breakpoints, alpha_m_brk")
    if _v in (None, ''):
        parts.append("断点 = [-.1.1]")
    else:
        parts.append("断点 = " + _one(_v))
    # Middle axle corner data, Cy_m_data：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle axle corner data, Cy_m_data")
    if _v in (None, ''):
        parts.append("断点 = [-9e3 9e3]")
    else:
        parts.append("断点 = " + _one(_v))
    # Rear axle slip angle breakpoints, alpha_r_brk：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle slip angle breakpoints, alpha_r_brk")
    if _v in (None, ''):
        parts.append("断点 = [-.1.1]")
    else:
        parts.append("断点 = " + _one(_v))
    # Rear axle corner data, Cy_r_data：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle corner data, Cy_r_data")
    if _v in (None, ''):
        parts.append("数据 = [-9e3 9e3]")
    else:
        parts.append("数据 = " + _one(_v))
    # Initial inertial frame lateral displacement, Y_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial inertial frame lateral displacement, Y_o")
    if _v in (None, ''):
        parts.append("位置 = 0")
    else:
        parts.append("位置 = " + _one(_v))
    # Initial lateral velocity, ydot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial lateral velocity, ydot_o")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))
    # Yaw polar inertia, Izz：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw polar inertia, Izz")
    if _v in (None, ''):
        parts.append("惯性 = 4000")
    else:
        parts.append("惯性 = " + _one(_v))
    # Initial yaw angle, psi_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial yaw angle, psi_o")
    if _v in (None, ''):
        parts.append("Psi 旋转 = 0")
    else:
        parts.append("Psi 旋转 = " + _one(_v))
    # Initial yaw rate, r_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial yaw rate, r_o")
    if _v in (None, ''):
        parts.append("偏航角速率 = 0")
    else:
        parts.append("偏航角速率 = " + _one(_v))
    # Longitudinal drag area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag area, Af")
    if _v in (None, ''):
        parts.append("车辆有效横截面积 = 2")
    else:
        parts.append("车辆有效横截面积 = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("空气阻力系数 = .3")
    else:
        parts.append("空气阻力系数 = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("空气升力系数 = .1")
    else:
        parts.append("空气升力系数 = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("俯仰阻力 = .1")
    else:
        parts.append("俯仰阻力 = " + _one(_v))
    # Relative wind angle vector, beta_w：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative wind angle vector, beta_w")
    if _v in (None, ''):
        parts.append("风向角 = [0:0.01:0.3]")
    else:
        parts.append("风向角 = " + _one(_v))
    # Side force coefficient vector, Cs：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force coefficient vector, Cs")
    if _v in (None, ''):
        parts.append("侧向力系数 = [0:0.03:0.9]")
    else:
        parts.append("侧向力系数 = " + _one(_v))
    # Yaw moment coefficient vector, Cym：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw moment coefficient vector, Cym")
    if _v in (None, ''):
        parts.append("横摆力矩阻力 = [0:0.01:0.3]")
    else:
        parts.append("横摆力矩阻力 = " + _one(_v))
    # Absolute air pressure, Pabs：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute air pressure, Pabs")
    if _v in (None, ''):
        parts.append("压力 = 101325")
    else:
        parts.append("压力 = " + _one(_v))
    # Air temperature, Tair：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, Tair")
    if _v in (None, ''):
        parts.append("温度 = 273")
    else:
        parts.append("温度 = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("重力 = 9.81")
    else:
        parts.append("重力 = " + _one(_v))
    # Nominal friction scaling factor, mu：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal friction scaling factor, mu")
    if _v in (None, ''):
        parts.append("摩擦比例因子 = 1")
    else:
        parts.append("摩擦比例因子 = " + _one(_v))
    # Longitudinal velocity tolerance, xdot_tol：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity tolerance, xdot_tol")
    if _v in (None, ''):
        parts.append("容差 = .01")
    else:
        parts.append("容差 = " + _one(_v))
    # Nominal normal force, Fznom：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal normal force, Fznom")
    if _v in (None, ''):
        parts.append("法向力 = 5000")
    else:
        parts.append("法向力 = " + _one(_v))
    # Geometric longitudinal offset from axle plane, longOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometric longitudinal offset from axle plane, longOff")
    if _v in (None, ''):
        parts.append("纵向偏移 = 0")
    else:
        parts.append("纵向偏移 = " + _one(_v))
    # Geometric lateral offset from center plane, latOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometric lateral offset from center plane, latOff")
    if _v in (None, ''):
        parts.append("侧向偏移 = 0")
    else:
        parts.append("侧向偏移 = " + _one(_v))
    # Geometric vertical offset from axle plane, vertOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometric vertical offset from axle plane, vertOff")
    if _v in (None, ''):
        parts.append("垂直偏移 = 0")
    else:
        parts.append("垂直偏移 = " + _one(_v))
    # Wrap Euler angles, wrapAng：选择量，按文档取值分支
    _v = _get(values, "Wrap Euler angles, wrapAng")
    if _v is None:
        parts.append("将欧拉角环绕到区间 = [-pi, pi] off")
    elif _same(_v, "[-pi, pi] off"):
        parts.append("将欧拉角环绕到区间 = [-pi, pi] off")
    elif _same(_v, "on"):
        parts.append("将欧拉角环绕到区间 = on")
    else:
        parts.append("将欧拉角环绕到区间 = " + _one(_v))

