# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Body/Trailer_Body_3DOF.md
"""块描述：Trailer Body 3DOF（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Trailer Body 3DOF"
TITLE = "Trailer Body 3DOF"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Body/Trailer_Body_3DOF.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Trailer body with longitudinal, lateral, and yaw motion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Trailer Body 3DOF block implements a rigid one-axle, two-axle or three-axle trailer body model to calculate longitudinal, lateral, and yaw motion. Configure the block for a single or dual track."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WhlAngF", "input", "Front wheel steering angles scalar | array"),
    ("WhlAngM", "input", "Middle wheel steering angles scalar | array"),
    ("WhlAngR", "input", "Rear wheel steering angles scalar | array"),
    ("xdotin", "input", "Longitudinal velocity scalar"),
    ("FwF", "input", "Total force on the front wheels scalar | array"),
    ("FwM", "input", "Total force on the middle wheels scalar | array"),
    ("FwR", "input", "Total force on the rear wheels scalar | array"),
    ("FExt", "input", "External force on the vehicle CG array"),
    ("MExt", "input", "External moment about vehicle CG array"),
    ("FhF", "input", "Front hitch force on the body array"),
    ("MhF", "input", "Front hitch moment about body array"),
    ("FhR", "input", "Rear hitch force on the body array"),
    ("MhR", "input", "Rear hitch moment about body array"),
    ("WindXYZ", "input", "Wind speed array"),
    ("Mu", "input", "Tire friction coefficient array"),
    ("AirTemp", "input", "Ambient air temperature scalar"),
    ("X_o", "input", "Initial longitudinal position scalar"),
    ("Y_o", "input", "Initial lateral position scalar"),
    ("xdot_o", "input", "Initial longitudinal position scalar"),
    ("ydot_o", "input", "Initial lateral position scalar"),
    ("psi_o", "input", "Initial yaw angle scalar"),
    ("r_o", "input", "Initial yaw rate scalar"),
    ("Info", "output", "Trailer data bus"),
    ("xdot", "output", "Trailer longitudinal velocity scalar"),
    ("ydot", "output", "Trailer lateral velocity scalar"),
    ("psi", "output", "Yaw scalar"),
    ("r", "output", "Yaw rate scalar"),
    ("FzF", "output", "Normal force on the front wheels scalar | array"),
    ("FzM", "output", "Normal force on the middle wheels scalar | array"),
    ("FzR", "output", "Normal force on the rear wheels scalar | array"),
    ("Fhz", "output", "Normal component of hitch force on the body scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Vehicle track", "Vehicle track", "Type of vehicle track", "choice", "Dual 2-axle"),
    ("Axle forces", "Axle forces", "Type of axle force", "choice", "External forces"),
    ("Front wheel steering", "Front wheel steering", "WhlAngF input port", "toggle", "off"),
    ("Middle wheel steering", "Middle wheel steering", "WhlAngM input port", "toggle", "off"),
    ("Rear wheel steering", "Rear wheel steering", "WhlAngR input port", "toggle", "off"),
    ("External wind", "External wind", "WindXYZ input port", "toggle", "off"),
    ("External friction", "External friction", "Mu input port", "toggle", "off"),
    ("External forces", "External forces", "FExt input port", "toggle", "off"),
    ("External moments", "External moments", "MExt input port", "toggle", "off"),
    ("Front hitch forces", "Front hitch forces", "FhF input port", "toggle", "on"),
    ("Front hitch moments", "Front hitch moments", "MhF input port", "toggle", "on"),
    ("Rear hitch forces", "Rear hitch forces", "FhR input port", "toggle", "off"),
    ("Rear hitch moments", "Rear hitch moments", "MhR input port", "toggle", "off"),
    ("Initial longitudinal position", "Initial longitudinal position", "X_o input port", "toggle", "off"),
    ("Initial yaw angle", "Initial yaw angle", "psi_o input port", "toggle", "off"),
    ("Initial longitudinal velocity", "Initial longitudinal velocity", "xdot_o input port", "toggle", "off"),
    ("Initial yaw rate", "Initial yaw rate", "r_o input port", "toggle", "off"),
    ("Initial lateral position", "Initial lateral position", "Y_o input port", "toggle", "off"),
    ("Air temperature", "Air temperature", "AirTemp input port", "toggle", "off"),
    ("Initial lateral velocity", "Initial lateral velocity", "ydot_o input port", "toggle", "off"),
    ("Number of wheels on front axle, NF", "Number of wheels on front axle, NF", "Front wheel count", "value", "2"),
    ("Number of wheels on middle axle, NM", "Number of wheels on middle axle, NM", "Middle wheel count", "value", "2"),
    ("Number of wheels on rear axle, NR", "Number of wheels on rear axle, NR", "Rear wheel count", "value", "2"),
    ("Vehicle mass, m", "Vehicle mass, m", "Vehicle mass", "value", "26000"),
    ("Longitudinal distance from center of mass to front axle, a", "Longitudinal distance from center of mass to front axle, a", "Distance from", "value", "CM to front axle 4"),
    ("Longitudinal distance from center of mass to middle axle, b", "Longitudinal distance from center of mass to middle axle, b", "Distance from", "value", "CM to middle axle 4.5"),
    ("Longitudinal distance from center of mass to rear axle, c", "Longitudinal distance from center of mass to rear axle, c", "Distance from", "value", "CM to rear axle 5"),
    ("Vertical distance from center of mass to axle plane, h", "Vertical distance from center of mass to axle plane, h", "Distance from", "value", "CM to axle plane 2"),
    ("Longitudinal distance from center of mass to front hitch, dh_f", "Longitudinal distance from center of mass to front hitch, dh_f", "Distance to front hitch", "value", "7.5"),
    ("Vertical distance from front hitch to axle plane, hh_f", "Vertical distance from front hitch to axle plane, hh_f", "Distance from front hitch to axle plane", "value", "0.6"),
    ("Longitudinal distance from center of mass to rear hitch, dh_r", "Longitudinal distance from center of mass to rear hitch, dh_r", "Distance to front hitch", "value", "7.5"),
    ("Vertical distance from front hitch to axle plane, hh_r", "Vertical distance from front hitch to axle plane, hh_r", "Distance from rear hitch to axle plane", "value", "0.6"),
    ("Initial inertial frame longitudinal position, X_o", "Initial inertial frame longitudinal position, X_o", "Initial inertial", "value", "X location 0"),
    ("Initial longitudinal velocity, xdot_o", "Initial longitudinal velocity, xdot_o", "Initial velocity", "value", "0"),
    ("Mapped corner stiffness", "Mapped corner stiffness", "Selection", "toggle", "off"),
    ("Include relaxation length dynamics", "Include relaxation length dynamics", "Enable relaxation length dynamics", "toggle", "on"),
    ("Lateral distance from geometric centerline to center of mass, d", "Lateral distance from geometric centerline to center of mass, d", "Distance from centerline to", "value", "CM 0"),
    ("Lateral distance from geometric centerline to front hitch, hl_f", "Lateral distance from geometric centerline to front hitch, hl_f", "Distance from centerline to front hitch", "value", "0"),
    ("Lateral distance from geometric centerline to rear hitch, hl_r", "Lateral distance from geometric centerline to rear hitch, hl_r", "Distance from centerline to rear hitch", "value", "0"),
    ("Front track width, w_f", "Front track width, w_f", "Front track width", "value", "1.82"),
    ("Middle track width, w_m", "Middle track width, w_m", "Middle track width", "value", "1.82"),
    ("Rear track width, w_r", "Rear track width, w_r", "Rear track width", "value", "1.82"),
    ("Front axle tire corner stiffness, Cy_f", "Front axle tire corner stiffness, Cy_f", "Front axle tire stiffness", "value", "12.3"),
    ("Middle axle tire corner stiffness, Cy_m", "Middle axle tire corner stiffness, Cy_m", "Middle axle tire stiffness", "value", "11.3"),
    ("Rear axle tire corner stiffness, Cy_r", "Rear axle tire corner stiffness, Cy_r", "Rear axle tire stiffness", "value", "11.3"),
    ("Front tire(s) relaxation length, sigma_f", "Front tire(s) relaxation length, sigma_f", "Relaxation length", "value", ".1"),
    ("Middle tire(s) relaxation length, sigma_m", "Middle tire(s) relaxation length, sigma_m", "Relaxation length", "value", ".1"),
    ("Rear tire(s) relaxation length, sigma_r", "Rear tire(s) relaxation length, sigma_r", "Relaxation length", "value", ".1"),
    ("Front axle slip angle breakpoints, alpha_f_brk", "Front axle slip angle breakpoints, alpha_f_brk", "Breakpoints", "value", "[-.1.1]"),
    ("Front axle corner data, Cy_f_data", "Front axle corner data, Cy_f_data", "Breakpoints", "value", "[-9e3 9e3]"),
    ("Middle axle slip angle breakpoints, alpha_m_brk", "Middle axle slip angle breakpoints, alpha_m_brk", "Breakpoints", "value", "[-.1.1]"),
    ("Middle axle corner data, Cy_m_data", "Middle axle corner data, Cy_m_data", "Breakpoints", "value", "[-9e3 9e3]"),
    ("Rear axle slip angle breakpoints, alpha_r_brk", "Rear axle slip angle breakpoints, alpha_r_brk", "Breakpoints", "value", "[-.1.1]"),
    ("Rear axle corner data, Cy_r_data", "Rear axle corner data, Cy_r_data", "Data", "value", "[-9e3 9e3]"),
    ("Initial inertial frame lateral displacement, Y_o", "Initial inertial frame lateral displacement, Y_o", "Position", "value", "0"),
    ("Initial lateral velocity, ydot_o", "Initial lateral velocity, ydot_o", "Velocity", "value", "0"),
    ("Yaw polar inertia, Izz", "Yaw polar inertia, Izz", "Inertia", "value", "4000"),
    ("Initial yaw angle, psi_o", "Initial yaw angle, psi_o", "Psi rotation", "value", "0"),
    ("Initial yaw rate, r_o", "Initial yaw rate, r_o", "Yaw rate", "value", "0"),
    ("Longitudinal drag area, Af", "Longitudinal drag area, Af", "Effective vehicle cross-sectional area", "value", "2"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "Air drag coefficient", "value", ".3"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "Air lift coefficient", "value", ".1"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "Pitch drag", "value", ".1"),
    ("Relative wind angle vector, beta_w", "Relative wind angle vector, beta_w", "Wind angle", "value", "[0:0.01:0.3]"),
    ("Side force coefficient vector, Cs", "Side force coefficient vector, Cs", "Side force coefficient", "value", "[0:0.03:0.9]"),
    ("Yaw moment coefficient vector, Cym", "Yaw moment coefficient vector, Cym", "Yaw moment drag", "value", "[0:0.01:0.3]"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "Pressure", "value", "101325"),
    ("Air temperature, Tair", "Air temperature, Tair", "Temperature", "value", "273"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "Gravity", "value", "9.81"),
    ("Nominal friction scaling factor, mu", "Nominal friction scaling factor, mu", "Friction scale factor", "value", "1"),
    ("Longitudinal velocity tolerance, xdot_tol", "Longitudinal velocity tolerance, xdot_tol", "Tolerance", "value", ".01"),
    ("Nominal normal force, Fznom", "Nominal normal force, Fznom", "Normal force", "value", "5000"),
    ("Geometric longitudinal offset from axle plane, longOff", "Geometric longitudinal offset from axle plane, longOff", "Longitudinal offset", "value", "0"),
    ("Geometric lateral offset from center plane, latOff", "Geometric lateral offset from center plane, latOff", "Lateral offset", "value", "0"),
    ("Geometric vertical offset from axle plane, vertOff", "Geometric vertical offset from axle plane, vertOff", "Vertical offset", "value", "0"),
    ("Wrap Euler angles, wrapAng", "Wrap Euler angles, wrapAng", "Wrap the Euler angles to the interval", "choice", "[-pi, pi] off"),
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
        parts.append("Type of vehicle track = Dual 2-axle")
    elif _same(_v, "Dual 2-axle"):
        parts.append("Type of vehicle track = Dual 2-axle")
    elif _same(_v, "Single 1-axle"):
        parts.append("Type of vehicle track = Single 1-axle")
    elif _same(_v, "Dual 1-axle"):
        parts.append("Type of vehicle track = Dual 1-axle")
    elif _same(_v, "Single 2-axle"):
        parts.append("Type of vehicle track = Single 2-axle")
    elif _same(_v, "Dual 3-axle"):
        parts.append("Type of vehicle track = Dual 3-axle")
    else:
        parts.append("Type of vehicle track = " + _one(_v))
    # Axle forces：选择量，按文档取值分支
    _v = _get(values, "Axle forces")
    if _v is None:
        parts.append("Type of axle force = External forces")
    elif _same(_v, "External forces"):
        parts.append("Type of axle force = External forces")
    elif _same(_v, "External longitudinal velocity"):
        parts.append("Type of axle force = External longitudinal velocity")
    elif _same(_v, "External longitudinal forces"):
        parts.append("Type of axle force = External longitudinal forces")
    else:
        parts.append("Type of axle force = " + _one(_v))
    # Front wheel steering：开关量，if/else 分支
    _v = _get(values, "Front wheel steering")
    if _v is None:
        parts.append("WhlAngF input port = off")
    elif _on(_v):
        parts.append("WhlAngF input port = on")
    else:
        parts.append("WhlAngF input port = off")
    # Middle wheel steering：开关量，if/else 分支
    _v = _get(values, "Middle wheel steering")
    if _v is None:
        parts.append("WhlAngM input port = off")
    elif _on(_v):
        parts.append("WhlAngM input port = on")
    else:
        parts.append("WhlAngM input port = off")
    # Rear wheel steering：开关量，if/else 分支
    _v = _get(values, "Rear wheel steering")
    if _v is None:
        parts.append("WhlAngR input port = off")
    elif _on(_v):
        parts.append("WhlAngR input port = on")
    else:
        parts.append("WhlAngR input port = off")
    # External wind：开关量，if/else 分支
    _v = _get(values, "External wind")
    if _v is None:
        parts.append("WindXYZ input port = off")
    elif _on(_v):
        parts.append("WindXYZ input port = on")
    else:
        parts.append("WindXYZ input port = off")
    # External friction：开关量，if/else 分支
    _v = _get(values, "External friction")
    if _v is None:
        parts.append("Mu input port = off")
    elif _on(_v):
        parts.append("Mu input port = on")
    else:
        parts.append("Mu input port = off")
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
    # Front hitch forces：开关量，if/else 分支
    _v = _get(values, "Front hitch forces")
    if _v is None:
        parts.append("FhF input port = on")
    elif _on(_v):
        parts.append("FhF input port = on")
    else:
        parts.append("FhF input port = off")
    # Front hitch moments：开关量，if/else 分支
    _v = _get(values, "Front hitch moments")
    if _v is None:
        parts.append("MhF input port = on")
    elif _on(_v):
        parts.append("MhF input port = on")
    else:
        parts.append("MhF input port = off")
    # Rear hitch forces：开关量，if/else 分支
    _v = _get(values, "Rear hitch forces")
    if _v is None:
        parts.append("FhR input port = off")
    elif _on(_v):
        parts.append("FhR input port = on")
    else:
        parts.append("FhR input port = off")
    # Rear hitch moments：开关量，if/else 分支
    _v = _get(values, "Rear hitch moments")
    if _v is None:
        parts.append("MhR input port = off")
    elif _on(_v):
        parts.append("MhR input port = on")
    else:
        parts.append("MhR input port = off")
    # Initial longitudinal position：开关量，if/else 分支
    _v = _get(values, "Initial longitudinal position")
    if _v is None:
        parts.append("X_o input port = off")
    elif _on(_v):
        parts.append("X_o input port = on")
    else:
        parts.append("X_o input port = off")
    # Initial yaw angle：开关量，if/else 分支
    _v = _get(values, "Initial yaw angle")
    if _v is None:
        parts.append("psi_o input port = off")
    elif _on(_v):
        parts.append("psi_o input port = on")
    else:
        parts.append("psi_o input port = off")
    # Initial longitudinal velocity：开关量，if/else 分支
    _v = _get(values, "Initial longitudinal velocity")
    if _v is None:
        parts.append("xdot_o input port = off")
    elif _on(_v):
        parts.append("xdot_o input port = on")
    else:
        parts.append("xdot_o input port = off")
    # Initial yaw rate：开关量，if/else 分支
    _v = _get(values, "Initial yaw rate")
    if _v is None:
        parts.append("r_o input port = off")
    elif _on(_v):
        parts.append("r_o input port = on")
    else:
        parts.append("r_o input port = off")
    # Initial lateral position：开关量，if/else 分支
    _v = _get(values, "Initial lateral position")
    if _v is None:
        parts.append("Y_o input port = off")
    elif _on(_v):
        parts.append("Y_o input port = on")
    else:
        parts.append("Y_o input port = off")
    # Air temperature：开关量，if/else 分支
    _v = _get(values, "Air temperature")
    if _v is None:
        parts.append("AirTemp input port = off")
    elif _on(_v):
        parts.append("AirTemp input port = on")
    else:
        parts.append("AirTemp input port = off")
    # Initial lateral velocity：开关量，if/else 分支
    _v = _get(values, "Initial lateral velocity")
    if _v is None:
        parts.append("ydot_o input port = off")
    elif _on(_v):
        parts.append("ydot_o input port = on")
    else:
        parts.append("ydot_o input port = off")
    # Number of wheels on front axle, NF：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on front axle, NF")
    if _v in (None, ''):
        parts.append("Front wheel count = 2")
    else:
        parts.append("Front wheel count = " + _one(_v))
    # Number of wheels on middle axle, NM：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on middle axle, NM")
    if _v in (None, ''):
        parts.append("Middle wheel count = 2")
    else:
        parts.append("Middle wheel count = " + _one(_v))
    # Number of wheels on rear axle, NR：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on rear axle, NR")
    if _v in (None, ''):
        parts.append("Rear wheel count = 2")
    else:
        parts.append("Rear wheel count = " + _one(_v))
    # Vehicle mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass, m")
    if _v in (None, ''):
        parts.append("Vehicle mass = 26000")
    else:
        parts.append("Vehicle mass = " + _one(_v))
    # Longitudinal distance from center of mass to front axle, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to front axle, a")
    if _v in (None, ''):
        parts.append("Distance from = CM to front axle 4")
    else:
        parts.append("Distance from = " + _one(_v))
    # Longitudinal distance from center of mass to middle axle, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to middle axle, b")
    if _v in (None, ''):
        parts.append("Distance from = CM to middle axle 4.5")
    else:
        parts.append("Distance from = " + _one(_v))
    # Longitudinal distance from center of mass to rear axle, c：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to rear axle, c")
    if _v in (None, ''):
        parts.append("Distance from = CM to rear axle 5")
    else:
        parts.append("Distance from = " + _one(_v))
    # Vertical distance from center of mass to axle plane, h：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from center of mass to axle plane, h")
    if _v in (None, ''):
        parts.append("Distance from = CM to axle plane 2")
    else:
        parts.append("Distance from = " + _one(_v))
    # Longitudinal distance from center of mass to front hitch, dh_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to front hitch, dh_f")
    if _v in (None, ''):
        parts.append("Distance to front hitch = 7.5")
    else:
        parts.append("Distance to front hitch = " + _one(_v))
    # Vertical distance from front hitch to axle plane, hh_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from front hitch to axle plane, hh_f")
    if _v in (None, ''):
        parts.append("Distance from front hitch to axle plane = 0.6")
    else:
        parts.append("Distance from front hitch to axle plane = " + _one(_v))
    # Longitudinal distance from center of mass to rear hitch, dh_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to rear hitch, dh_r")
    if _v in (None, ''):
        parts.append("Distance to front hitch = 7.5")
    else:
        parts.append("Distance to front hitch = " + _one(_v))
    # Vertical distance from front hitch to axle plane, hh_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from front hitch to axle plane, hh_r")
    if _v in (None, ''):
        parts.append("Distance from rear hitch to axle plane = 0.6")
    else:
        parts.append("Distance from rear hitch to axle plane = " + _one(_v))
    # Initial inertial frame longitudinal position, X_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial inertial frame longitudinal position, X_o")
    if _v in (None, ''):
        parts.append("Initial inertial = X location 0")
    else:
        parts.append("Initial inertial = " + _one(_v))
    # Initial longitudinal velocity, xdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial longitudinal velocity, xdot_o")
    if _v in (None, ''):
        parts.append("Initial velocity = 0")
    else:
        parts.append("Initial velocity = " + _one(_v))
    # Mapped corner stiffness：开关量，if/else 分支
    _v = _get(values, "Mapped corner stiffness")
    if _v is None:
        parts.append("Selection = off")
    elif _on(_v):
        parts.append("Selection = on")
    else:
        parts.append("Selection = off")
    # Include relaxation length dynamics：开关量，if/else 分支
    _v = _get(values, "Include relaxation length dynamics")
    if _v is None:
        parts.append("Enable relaxation length dynamics = on")
    elif _on(_v):
        parts.append("Enable relaxation length dynamics = on")
    else:
        parts.append("Enable relaxation length dynamics = off")
    # Lateral distance from geometric centerline to center of mass, d：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to center of mass, d")
    if _v in (None, ''):
        parts.append("Distance from centerline to = CM 0")
    else:
        parts.append("Distance from centerline to = " + _one(_v))
    # Lateral distance from geometric centerline to front hitch, hl_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to front hitch, hl_f")
    if _v in (None, ''):
        parts.append("Distance from centerline to front hitch = 0")
    else:
        parts.append("Distance from centerline to front hitch = " + _one(_v))
    # Lateral distance from geometric centerline to rear hitch, hl_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to rear hitch, hl_r")
    if _v in (None, ''):
        parts.append("Distance from centerline to rear hitch = 0")
    else:
        parts.append("Distance from centerline to rear hitch = " + _one(_v))
    # Front track width, w_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front track width, w_f")
    if _v in (None, ''):
        parts.append("Front track width = 1.82")
    else:
        parts.append("Front track width = " + _one(_v))
    # Middle track width, w_m：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle track width, w_m")
    if _v in (None, ''):
        parts.append("Middle track width = 1.82")
    else:
        parts.append("Middle track width = " + _one(_v))
    # Rear track width, w_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear track width, w_r")
    if _v in (None, ''):
        parts.append("Rear track width = 1.82")
    else:
        parts.append("Rear track width = " + _one(_v))
    # Front axle tire corner stiffness, Cy_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle tire corner stiffness, Cy_f")
    if _v in (None, ''):
        parts.append("Front axle tire stiffness = 12.3")
    else:
        parts.append("Front axle tire stiffness = " + _one(_v))
    # Middle axle tire corner stiffness, Cy_m：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle axle tire corner stiffness, Cy_m")
    if _v in (None, ''):
        parts.append("Middle axle tire stiffness = 11.3")
    else:
        parts.append("Middle axle tire stiffness = " + _one(_v))
    # Rear axle tire corner stiffness, Cy_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle tire corner stiffness, Cy_r")
    if _v in (None, ''):
        parts.append("Rear axle tire stiffness = 11.3")
    else:
        parts.append("Rear axle tire stiffness = " + _one(_v))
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
        parts.append("Breakpoints = [-.1.1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Front axle corner data, Cy_f_data：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle corner data, Cy_f_data")
    if _v in (None, ''):
        parts.append("Breakpoints = [-9e3 9e3]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Middle axle slip angle breakpoints, alpha_m_brk：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle axle slip angle breakpoints, alpha_m_brk")
    if _v in (None, ''):
        parts.append("Breakpoints = [-.1.1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Middle axle corner data, Cy_m_data：要填值或数据，取实例值或占位符
    _v = _get(values, "Middle axle corner data, Cy_m_data")
    if _v in (None, ''):
        parts.append("Breakpoints = [-9e3 9e3]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Rear axle slip angle breakpoints, alpha_r_brk：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle slip angle breakpoints, alpha_r_brk")
    if _v in (None, ''):
        parts.append("Breakpoints = [-.1.1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Rear axle corner data, Cy_r_data：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear axle corner data, Cy_r_data")
    if _v in (None, ''):
        parts.append("Data = [-9e3 9e3]")
    else:
        parts.append("Data = " + _one(_v))
    # Initial inertial frame lateral displacement, Y_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial inertial frame lateral displacement, Y_o")
    if _v in (None, ''):
        parts.append("Position = 0")
    else:
        parts.append("Position = " + _one(_v))
    # Initial lateral velocity, ydot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial lateral velocity, ydot_o")
    if _v in (None, ''):
        parts.append("Velocity = 0")
    else:
        parts.append("Velocity = " + _one(_v))
    # Yaw polar inertia, Izz：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw polar inertia, Izz")
    if _v in (None, ''):
        parts.append("Inertia = 4000")
    else:
        parts.append("Inertia = " + _one(_v))
    # Initial yaw angle, psi_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial yaw angle, psi_o")
    if _v in (None, ''):
        parts.append("Psi rotation = 0")
    else:
        parts.append("Psi rotation = " + _one(_v))
    # Initial yaw rate, r_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial yaw rate, r_o")
    if _v in (None, ''):
        parts.append("Yaw rate = 0")
    else:
        parts.append("Yaw rate = " + _one(_v))
    # Longitudinal drag area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag area, Af")
    if _v in (None, ''):
        parts.append("Effective vehicle cross-sectional area = 2")
    else:
        parts.append("Effective vehicle cross-sectional area = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("Air drag coefficient = .3")
    else:
        parts.append("Air drag coefficient = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("Air lift coefficient = .1")
    else:
        parts.append("Air lift coefficient = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("Pitch drag = .1")
    else:
        parts.append("Pitch drag = " + _one(_v))
    # Relative wind angle vector, beta_w：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative wind angle vector, beta_w")
    if _v in (None, ''):
        parts.append("Wind angle = [0:0.01:0.3]")
    else:
        parts.append("Wind angle = " + _one(_v))
    # Side force coefficient vector, Cs：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force coefficient vector, Cs")
    if _v in (None, ''):
        parts.append("Side force coefficient = [0:0.03:0.9]")
    else:
        parts.append("Side force coefficient = " + _one(_v))
    # Yaw moment coefficient vector, Cym：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw moment coefficient vector, Cym")
    if _v in (None, ''):
        parts.append("Yaw moment drag = [0:0.01:0.3]")
    else:
        parts.append("Yaw moment drag = " + _one(_v))
    # Absolute air pressure, Pabs：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute air pressure, Pabs")
    if _v in (None, ''):
        parts.append("Pressure = 101325")
    else:
        parts.append("Pressure = " + _one(_v))
    # Air temperature, Tair：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, Tair")
    if _v in (None, ''):
        parts.append("Temperature = 273")
    else:
        parts.append("Temperature = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("Gravity = 9.81")
    else:
        parts.append("Gravity = " + _one(_v))
    # Nominal friction scaling factor, mu：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal friction scaling factor, mu")
    if _v in (None, ''):
        parts.append("Friction scale factor = 1")
    else:
        parts.append("Friction scale factor = " + _one(_v))
    # Longitudinal velocity tolerance, xdot_tol：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity tolerance, xdot_tol")
    if _v in (None, ''):
        parts.append("Tolerance = .01")
    else:
        parts.append("Tolerance = " + _one(_v))
    # Nominal normal force, Fznom：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal normal force, Fznom")
    if _v in (None, ''):
        parts.append("Normal force = 5000")
    else:
        parts.append("Normal force = " + _one(_v))
    # Geometric longitudinal offset from axle plane, longOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometric longitudinal offset from axle plane, longOff")
    if _v in (None, ''):
        parts.append("Longitudinal offset = 0")
    else:
        parts.append("Longitudinal offset = " + _one(_v))
    # Geometric lateral offset from center plane, latOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometric lateral offset from center plane, latOff")
    if _v in (None, ''):
        parts.append("Lateral offset = 0")
    else:
        parts.append("Lateral offset = " + _one(_v))
    # Geometric vertical offset from axle plane, vertOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometric vertical offset from axle plane, vertOff")
    if _v in (None, ''):
        parts.append("Vertical offset = 0")
    else:
        parts.append("Vertical offset = " + _one(_v))
    # Wrap Euler angles, wrapAng：选择量，按文档取值分支
    _v = _get(values, "Wrap Euler angles, wrapAng")
    if _v is None:
        parts.append("Wrap the Euler angles to the interval = [-pi, pi] off")
    elif _same(_v, "[-pi, pi] off"):
        parts.append("Wrap the Euler angles to the interval = [-pi, pi] off")
    elif _same(_v, "on"):
        parts.append("Wrap the Euler angles to the interval = on")
    else:
        parts.append("Wrap the Euler angles to the interval = " + _one(_v))

