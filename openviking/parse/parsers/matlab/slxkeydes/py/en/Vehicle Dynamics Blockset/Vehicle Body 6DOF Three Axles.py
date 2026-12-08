# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Body/Vehicle_Body_6DOF_Three_Axles.md
"""块描述：Vehicle Body 6DOF Three Axles（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle Body 6DOF Three Axles"
TITLE = "Vehicle Body 6DOF Three Axles"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Body/Vehicle_Body_6DOF_Three_Axles.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Three-axle vehicle tractor body with translational and rotational motion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Vehicle Body 6DOF Three Axles block implements a six degrees-of-freedom (DOF) rigid three-axle vehicle body model that calculates longitudinal, lateral, vertical, pitch, roll, and yaw motion."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FSusp", "input", "Suspension forces on vehicle 3-by-6 array"),
    ("MSusp", "input", "Suspension moment on vehicle 3-by-6 array"),
    ("FExt", "input", "External forces acting on vehicle vector"),
    ("MExt", "input", "External moments acting on vehicle vector"),
    ("Fh", "input", "Hitch force on the body array"),
    ("Mh", "input", "Hitch moment about body array"),
    ("WindXYZ", "input", "Wind speed array"),
    ("AirTemp", "input", "Ambient air temperature scalar"),
    ("Info", "output", "Vehicle body information bus"),
    ("Vb", "output", "Vehicle velocity along vehicle-fixed frame vector"),
    ("pqr", "output", "Vehicle angular velocity about vehicle-fixed frame vector"),
    ("DCM", "output", "Direction cosine matrix array"),
    ("Euler", "output", "Euler angles array"),
    ("Xe", "output", "Vehicle position in inertial reference frame vector"),
    ("Ve", "output", "Vehicle velocity in inertial reference frame vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Hitch forces", "Hitch forces", "Create hitch force input port", "toggle", "off"),
    ("Hitch moments", "Hitch moments", "Create hitch moment input port", "toggle", "off"),
    ("Vehicle mass, m", "Vehicle mass, m", "Mass", "value", "2000"),
    ("Longitudinal distance from center of mass to front axle, a", "Longitudinal distance from center of mass to front axle, a", "Distance from center of mass to front axle", "value", "1.4"),
    ("Longitudinal distance from center of mass to middle axle, b", "Longitudinal distance from center of mass to middle axle, b", "Distance from center of mass to middle axle", "value", "1.6"),
    ("Longitudinal distance from center of mass to rear axle, c", "Longitudinal distance from center of mass to rear axle, c", "Distance from center of mass to rear axle", "value", "1.8"),
    ("Lateral distance from geometric centerline to center of mass, d", "Lateral distance from geometric centerline to center of mass, d", "Distance from geometric centerline to center of mass", "value", "0"),
    ("Vertical distance from center of mass to axle plane, h", "Vertical distance from center of mass to axle plane, h", "Distance", "value", ".35"),
    ("Longitudinal distance from center of mass to hitch, dh", "Longitudinal distance from center of mass to hitch, dh", "Longitudinal distance from", "value", "CM to hitch 1"),
    ("Longitudinal distance from center of mass to hitch, hl", "Longitudinal distance from center of mass to hitch, hl", "Lateral distance from", "value", "CM to hitch 0"),
    ("Vertical distance from hitch to axle plane, hh", "Vertical distance from hitch to axle plane, hh", "Distance from hitch to axle plane", "value", "0.1"),
    ("Initial position in the inertial frame [Xeo,Yeo,Zeo], Xe_o", "Initial position in the inertial frame [Xeo,Yeo,Zeo], Xe_o", "Initial position", "value", "[0,0,0]"),
    ("Initial velocity in body axes [xdot_o,ydot_o,zdot_o], xbdot_o", "Initial velocity in body axes [xdot_o,ydot_o,zdot_o], xbdot_o", "Initial velocity", "value", "[0,0,0]"),
    ("Initial Euler orientation [roll, pitch, yaw], eul_o", "Initial Euler orientation [roll, pitch, yaw], eul_o", "Initial Euler rotation", "value", "[0,0,0]"),
    ("Initial body rotation rates [p,q,r], p_o", "Initial body rotation rates [p,q,r], p_o", "Initial rotation rate", "value", "[0,0,0]"),
    ("Chassis inertia tensor, Iveh", "Chassis inertia tensor, Iveh", "Inertia", "value", "[430 0 0; 0 1900 0; 0 0 2100]"),
    ("Track widths [front,rear], w", "Track widths [front,rear], w", "Widths", "value", "[1.9,1.9,1.9]"),
    ("Mass, z1m", "Mass, z1m", "Tractor front mass", "value", "0"),
    ("Distance vector from front axle, z1R", "Distance vector from front axle, z1R", "Tractor front distance from front axle", "value", "[-.25,.125,.15]"),
    ("Inertia tensor, z1I", "Inertia tensor, z1I", "Tractor front inertia", "value", "[1.4,-.2,.1;-.2,1.4,.1;.1,.1,2.25].*0"),
    ("Mass, z2m", "Mass, z2m", "Cab overhead mass", "value", "0"),
    ("Distance vector from front axle, z2R", "Distance vector from front axle, z2R", "Cab overhead distance from front axle", "value", "[1.4,0,.8]"),
    ("Inertia tensor, z2I", "Inertia tensor, z2I", "Cab overhead inertia", "value", "[1.4,-.2,.1;-.2,1.4,.1;.1,.1,2.25].*0"),
    ("Mass, z3m", "Mass, z3m", "Tractor frame left mass", "value", "0"),
    ("Distance vector from front axle, z3R", "Distance vector from front axle, z3R", "Tractor frame left distance from front axle", "value", "[.75,-.5,.4]"),
    ("Inertia tensor, z3I", "Inertia tensor, z3I", "Tractor frame left inertia", "value", "[5,-.1,-2;-2,9,.1;-.1,.1,6].*0"),
    ("Mass, z4m", "Mass, z4m", "Tractor frame right mass", "value", "0"),
    ("Distance vector from front axle, z4R", "Distance vector from front axle, z4R", "Tractor frame right distance from front axle", "value", "[.75,.5,.4]"),
    ("Inertia tensor, z4I", "Inertia tensor, z4I", "Tractor frame right inertia", "value", "[5,-.1,-2;-2,9,.1;-.1,.1,6].*0"),
    ("Mass, z5m", "Mass, z5m", "Cab left mass", "value", "0"),
    ("Distance vector from front axle, z5R", "Distance vector from front axle, z5R", "Cab left distance from front axle", "value", "[1.25,-.5,.4]"),
    ("Inertia tensor, z5I", "Inertia tensor, z5I", "Cab left inertia", "value", "[5,-.1,-2;-2,9,.1;-.1,.1,6].*0"),
    ("Mass, z6m", "Mass, z6m", "Cab right mass", "value", "0"),
    ("Distance vector from front axle, z6R", "Distance vector from front axle, z6R", "Cab right distance from front axle", "value", "[1.25,-.5,.4]"),
    ("Inertia tensor, z6I", "Inertia tensor, z6I", "Cab right inertia", "value", "[5,-.1,-2;-2,9,.1;-.1,.1,6].*0"),
    ("Mass, z7m", "Mass, z7m", "Tractor rear mass", "value", "0"),
    ("Distance vector from front axle, z7R", "Distance vector from front axle, z7R", "Tractor rear mass distance from front axle", "value", "[2,0,.25]"),
    ("Inertia tensor, z7I", "Inertia tensor, z7I", "Tractor rear inertia", "value", "[1.4,-.2,.1;-.2,1.4,.1;.1,.1,2.25].*0"),
    ("Longitudinal drag area, Af", "Longitudinal drag area, Af", "Vehicle cross-sectional area", "value", "2"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "Air drag coefficient", "value", ".3"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "Air lift coefficient", "value", ".1"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "Pitch drag", "value", ".1"),
    ("Relative wind angle vector, beta_w", "Relative wind angle vector, beta_w", "Wind angle", "value", "[0:0.001:0.01]"),
    ("Side force coefficient vector, Cs", "Side force coefficient vector, Cs", "Side force drag", "value", "[0:0.01:0.1]"),
    ("Yaw moment coefficient vector, Cym", "Yaw moment coefficient vector, Cym", "Yaw moment drag", "value", "[0:0.001:0.01]"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "Pressure", "value", "101325"),
    ("Air temperature, Tair", "Air temperature, Tair", "Ambient air temperature", "value", "273"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "Gravity", "value", "9.81"),
    ("Longitudinal velocity tolerance, xdot_tol", "Longitudinal velocity tolerance, xdot_tol", "Tolerance", "value", ".1"),
    ("Geometric longitudinal offset from axle plane, longOff", "Geometric longitudinal offset from axle plane, longOff", "Longitudinal offset", "value", "0"),
    ("Geometric lateral offset from center plane, latOff", "Geometric lateral offset from center plane, latOff", "Lateral offset", "value", "0"),
    ("Geometric vertical offset from axle plane, vertOff", "Geometric vertical offset from axle plane, vertOff", "Vertical offset", "value", "0"),
    ("Wrap Euler angles, wrapAng", "Wrap Euler angles, wrapAng", "Selection", "toggle", "on"),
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
    # Hitch forces：开关量，if/else 分支
    _v = _get(values, "Hitch forces")
    if _v is None:
        parts.append("Create hitch force input port = off")
    elif _on(_v):
        parts.append("Create hitch force input port = on")
    else:
        parts.append("Create hitch force input port = off")
    # Hitch moments：开关量，if/else 分支
    _v = _get(values, "Hitch moments")
    if _v is None:
        parts.append("Create hitch moment input port = off")
    elif _on(_v):
        parts.append("Create hitch moment input port = on")
    else:
        parts.append("Create hitch moment input port = off")
    # Vehicle mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass, m")
    if _v in (None, ''):
        parts.append("Mass = 2000")
    else:
        parts.append("Mass = " + _one(_v))
    # Longitudinal distance from center of mass to front axle, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to front axle, a")
    if _v in (None, ''):
        parts.append("Distance from center of mass to front axle = 1.4")
    else:
        parts.append("Distance from center of mass to front axle = " + _one(_v))
    # Longitudinal distance from center of mass to middle axle, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to middle axle, b")
    if _v in (None, ''):
        parts.append("Distance from center of mass to middle axle = 1.6")
    else:
        parts.append("Distance from center of mass to middle axle = " + _one(_v))
    # Longitudinal distance from center of mass to rear axle, c：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to rear axle, c")
    if _v in (None, ''):
        parts.append("Distance from center of mass to rear axle = 1.8")
    else:
        parts.append("Distance from center of mass to rear axle = " + _one(_v))
    # Lateral distance from geometric centerline to center of mass, d：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral distance from geometric centerline to center of mass, d")
    if _v in (None, ''):
        parts.append("Distance from geometric centerline to center of mass = 0")
    else:
        parts.append("Distance from geometric centerline to center of mass = " + _one(_v))
    # Vertical distance from center of mass to axle plane, h：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from center of mass to axle plane, h")
    if _v in (None, ''):
        parts.append("Distance = .35")
    else:
        parts.append("Distance = " + _one(_v))
    # Longitudinal distance from center of mass to hitch, dh：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to hitch, dh")
    if _v in (None, ''):
        parts.append("Longitudinal distance from = CM to hitch 1")
    else:
        parts.append("Longitudinal distance from = " + _one(_v))
    # Longitudinal distance from center of mass to hitch, hl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to hitch, hl")
    if _v in (None, ''):
        parts.append("Lateral distance from = CM to hitch 0")
    else:
        parts.append("Lateral distance from = " + _one(_v))
    # Vertical distance from hitch to axle plane, hh：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical distance from hitch to axle plane, hh")
    if _v in (None, ''):
        parts.append("Distance from hitch to axle plane = 0.1")
    else:
        parts.append("Distance from hitch to axle plane = " + _one(_v))
    # Initial position in the inertial frame [Xeo,Yeo,Zeo], Xe_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position in the inertial frame [Xeo,Yeo,Zeo], Xe_o")
    if _v in (None, ''):
        parts.append("Initial position = [0,0,0]")
    else:
        parts.append("Initial position = " + _one(_v))
    # Initial velocity in body axes [xdot_o,ydot_o,zdot_o], xbdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity in body axes [xdot_o,ydot_o,zdot_o], xbdot_o")
    if _v in (None, ''):
        parts.append("Initial velocity = [0,0,0]")
    else:
        parts.append("Initial velocity = " + _one(_v))
    # Initial Euler orientation [roll, pitch, yaw], eul_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Euler orientation [roll, pitch, yaw], eul_o")
    if _v in (None, ''):
        parts.append("Initial Euler rotation = [0,0,0]")
    else:
        parts.append("Initial Euler rotation = " + _one(_v))
    # Initial body rotation rates [p,q,r], p_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body rotation rates [p,q,r], p_o")
    if _v in (None, ''):
        parts.append("Initial rotation rate = [0,0,0]")
    else:
        parts.append("Initial rotation rate = " + _one(_v))
    # Chassis inertia tensor, Iveh：要填值或数据，取实例值或占位符
    _v = _get(values, "Chassis inertia tensor, Iveh")
    if _v in (None, ''):
        parts.append("Inertia = [430 0 0; 0 1900 0; 0 0 2100]")
    else:
        parts.append("Inertia = " + _one(_v))
    # Track widths [front,rear], w：要填值或数据，取实例值或占位符
    _v = _get(values, "Track widths [front,rear], w")
    if _v in (None, ''):
        parts.append("Widths = [1.9,1.9,1.9]")
    else:
        parts.append("Widths = " + _one(_v))
    # Mass, z1m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z1m")
    if _v in (None, ''):
        parts.append("Tractor front mass = 0")
    else:
        parts.append("Tractor front mass = " + _one(_v))
    # Distance vector from front axle, z1R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z1R")
    if _v in (None, ''):
        parts.append("Tractor front distance from front axle = [-.25,.125,.15]")
    else:
        parts.append("Tractor front distance from front axle = " + _one(_v))
    # Inertia tensor, z1I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z1I")
    if _v in (None, ''):
        parts.append("Tractor front inertia = [1.4,-.2,.1;-.2,1.4,.1;.1,.1,2.25].*0")
    else:
        parts.append("Tractor front inertia = " + _one(_v))
    # Mass, z2m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z2m")
    if _v in (None, ''):
        parts.append("Cab overhead mass = 0")
    else:
        parts.append("Cab overhead mass = " + _one(_v))
    # Distance vector from front axle, z2R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z2R")
    if _v in (None, ''):
        parts.append("Cab overhead distance from front axle = [1.4,0,.8]")
    else:
        parts.append("Cab overhead distance from front axle = " + _one(_v))
    # Inertia tensor, z2I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z2I")
    if _v in (None, ''):
        parts.append("Cab overhead inertia = [1.4,-.2,.1;-.2,1.4,.1;.1,.1,2.25].*0")
    else:
        parts.append("Cab overhead inertia = " + _one(_v))
    # Mass, z3m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z3m")
    if _v in (None, ''):
        parts.append("Tractor frame left mass = 0")
    else:
        parts.append("Tractor frame left mass = " + _one(_v))
    # Distance vector from front axle, z3R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z3R")
    if _v in (None, ''):
        parts.append("Tractor frame left distance from front axle = [.75,-.5,.4]")
    else:
        parts.append("Tractor frame left distance from front axle = " + _one(_v))
    # Inertia tensor, z3I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z3I")
    if _v in (None, ''):
        parts.append("Tractor frame left inertia = [5,-.1,-2;-2,9,.1;-.1,.1,6].*0")
    else:
        parts.append("Tractor frame left inertia = " + _one(_v))
    # Mass, z4m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z4m")
    if _v in (None, ''):
        parts.append("Tractor frame right mass = 0")
    else:
        parts.append("Tractor frame right mass = " + _one(_v))
    # Distance vector from front axle, z4R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z4R")
    if _v in (None, ''):
        parts.append("Tractor frame right distance from front axle = [.75,.5,.4]")
    else:
        parts.append("Tractor frame right distance from front axle = " + _one(_v))
    # Inertia tensor, z4I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z4I")
    if _v in (None, ''):
        parts.append("Tractor frame right inertia = [5,-.1,-2;-2,9,.1;-.1,.1,6].*0")
    else:
        parts.append("Tractor frame right inertia = " + _one(_v))
    # Mass, z5m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z5m")
    if _v in (None, ''):
        parts.append("Cab left mass = 0")
    else:
        parts.append("Cab left mass = " + _one(_v))
    # Distance vector from front axle, z5R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z5R")
    if _v in (None, ''):
        parts.append("Cab left distance from front axle = [1.25,-.5,.4]")
    else:
        parts.append("Cab left distance from front axle = " + _one(_v))
    # Inertia tensor, z5I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z5I")
    if _v in (None, ''):
        parts.append("Cab left inertia = [5,-.1,-2;-2,9,.1;-.1,.1,6].*0")
    else:
        parts.append("Cab left inertia = " + _one(_v))
    # Mass, z6m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z6m")
    if _v in (None, ''):
        parts.append("Cab right mass = 0")
    else:
        parts.append("Cab right mass = " + _one(_v))
    # Distance vector from front axle, z6R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z6R")
    if _v in (None, ''):
        parts.append("Cab right distance from front axle = [1.25,-.5,.4]")
    else:
        parts.append("Cab right distance from front axle = " + _one(_v))
    # Inertia tensor, z6I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z6I")
    if _v in (None, ''):
        parts.append("Cab right inertia = [5,-.1,-2;-2,9,.1;-.1,.1,6].*0")
    else:
        parts.append("Cab right inertia = " + _one(_v))
    # Mass, z7m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, z7m")
    if _v in (None, ''):
        parts.append("Tractor rear mass = 0")
    else:
        parts.append("Tractor rear mass = " + _one(_v))
    # Distance vector from front axle, z7R：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance vector from front axle, z7R")
    if _v in (None, ''):
        parts.append("Tractor rear mass distance from front axle = [2,0,.25]")
    else:
        parts.append("Tractor rear mass distance from front axle = " + _one(_v))
    # Inertia tensor, z7I：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor, z7I")
    if _v in (None, ''):
        parts.append("Tractor rear inertia = [1.4,-.2,.1;-.2,1.4,.1;.1,.1,2.25].*0")
    else:
        parts.append("Tractor rear inertia = " + _one(_v))
    # Longitudinal drag area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag area, Af")
    if _v in (None, ''):
        parts.append("Vehicle cross-sectional area = 2")
    else:
        parts.append("Vehicle cross-sectional area = " + _one(_v))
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
        parts.append("Wind angle = [0:0.001:0.01]")
    else:
        parts.append("Wind angle = " + _one(_v))
    # Side force coefficient vector, Cs：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force coefficient vector, Cs")
    if _v in (None, ''):
        parts.append("Side force drag = [0:0.01:0.1]")
    else:
        parts.append("Side force drag = " + _one(_v))
    # Yaw moment coefficient vector, Cym：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw moment coefficient vector, Cym")
    if _v in (None, ''):
        parts.append("Yaw moment drag = [0:0.001:0.01]")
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
        parts.append("Ambient air temperature = 273")
    else:
        parts.append("Ambient air temperature = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("Gravity = 9.81")
    else:
        parts.append("Gravity = " + _one(_v))
    # Longitudinal velocity tolerance, xdot_tol：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity tolerance, xdot_tol")
    if _v in (None, ''):
        parts.append("Tolerance = .1")
    else:
        parts.append("Tolerance = " + _one(_v))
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
    # Wrap Euler angles, wrapAng：开关量，if/else 分支
    _v = _get(values, "Wrap Euler angles, wrapAng")
    if _v is None:
        parts.append("Selection = on")
    elif _on(_v):
        parts.append("Selection = on")
    else:
        parts.append("Selection = off")

