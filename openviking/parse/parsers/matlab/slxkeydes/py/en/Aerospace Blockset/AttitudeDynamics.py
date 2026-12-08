# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Dynamics.md
"""块描述：AttitudeDynamics（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "AttitudeDynamics"
TITLE = "Attitude Dynamics"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Dynamics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model attitude dynamics of one or more spacecraft"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Attitude Dynamics block models rotational dynamics of spacecraft using numerical integration. The block computes the attitude and angular velocity of one or more spacecraft over time using provided position and velocity states."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Position of spacecraft 3-element vector | numSat -by-3 array"),
    ("V", "input", "Velocity 3-element vector | numSat -by-3 array"),
    ("M b", "input", "External moments 3-element vector | numSat -by-3 array"),
    ("dm/dt", "input", "Rate of change of mass scalar | 1D array of size numSat"),
    ("m", "input", "Spacecraft mass scalar | 1D array of size numSat"),
    ("I", "input", "Spacecraft inertia tensor 3-by-3 array | 3-by-3-by- numSat array"),
    ("dI/dt", "input", "Rate of change of inertia tensor matrix 3-by-3 array | 3-by-3-by- numSat array"),
    ("V re", "input", "Relative velocity 3-element vector | numSat -by-3 array"),
    ("φθψ", "input", "Moon libration angles 3-element vector"),
    ("αδW", "input", "Right ascension, declination, and rotation angle 3-element vector"),
    ("q body2icrf", "output", "Spacecraft attitude quaternion 4-element quaternion | numSat -by-4 array"),
    ("DCM", "output", "Spacecraft attitude direction cosine matrix 3-by-3 array | numSat -by-3-by-3 array"),
    ("R1,R2,R3", "output", "Spacecraft attitude Euler angles 3-element vector | numSat -by-3 array"),
    ("ω", "output", "Angular rate of spacecraft 3-element vector | numSat -by-3 array"),
    ("q icrf2ff", "output", "Coordinate system transformation 4-element array"),
    ("t utc", "output", "Time at current time step scalar | 6-element array"),
    ("Fuel Status", "output", "Fuel status scalar | numSat -element array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input body moments", "Input body moments", "Option to enable external moments", "toggle", "on"),
    ("State vector coordinate frame", "State vector coordinate frame", "Position and velocity state port coordinate frame", "choice", "ICRF"),
    ("Start date/time (UTC Julian date)", "Start date/time (UTC Julian date)", "Initial start time for simulation juliandate", "value", "(2020, 1, 1, 12, 0, 0)"),
    ("Output current date/time (UTC Julian date)", "Output current date/time (UTC Julian date)", "Option to add output port t utc", "toggle", "on"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "Warning"),
    ("Mass type", "Mass type", "Spacecraft mass type", "choice", "Fixed"),
    ("Mass", "Mass", "Initial mass of rigid body spacecraft", "value", "4.0"),
    ("Empty mass", "Empty mass", "Spacecraft empty mass", "value", "3.5"),
    ("Full mass", "Full mass", "Spacecraft full mass", "value", "4.0"),
    ("Inertia tensor", "Inertia tensor", "Inertia tensor matrix", "value", "[0.2273, 0, 0; 0 0.2273 0; 0 0.0040]"),
    ("Empty inertia tensor", "Empty inertia tensor", "Empty inertia tensor matrix", "value", "[0.1989, 0, 0; 0 0.1989 0; 0 0.0035]"),
    ("Full inertia tensor", "Full inertia tensor", "Full inertia tensor matrix", "value", "[0.2273, 0, 0; 0, 0.2273, 0; 0, 0,.0040]"),
    ("Include mass flow relative velocity", "Include mass flow relative velocity", "Option to enable mass flow velocity", "toggle", "off"),
    ("Limit mass flow when mass is empty or full", "Limit mass flow when mass is empty or full", "Option to limit mass flow", "toggle", "on"),
    ("Output fuel tank status", "Output fuel tank status", "Option to enable fuel tank status", "toggle", "on"),
    ("Attitude reference coordinate frame", "Attitude reference coordinate frame", "Attitude and angular rate coordinate frame", "choice", "ICRF"),
    ("Attitude representation", "Attitude representation", "Orientation format", "choice", "Quaternion"),
    ("Initial body attitude", "Initial body attitude", "Spacecraft initial attitude", "value", "[1, 0, 0, 0]"),
    ("Angle rotation order", "Angle rotation order", "Angle rotation order", "value", "ZYX"),
    ("Initial body angular rates PQR", "Initial body angular rates PQR", "Initial body-fixed angular rates", "value", "[0, 0, 0]"),
    ("Include gravity gradient torque", "Include gravity gradient torque", "Option to enable gravity gradient torque", "toggle", "on"),
    ("Central body", "Central body", "Celestial body around which spacecraft orbits", "value", "Earth"),
    ("Rotational rate", "Rotational rate", "Rotational rate", "value", "4.06124975e-3"),
    ("Use Earth orientation parameters (EOPs)", "Use Earth orientation parameters (EOPs)", "Option to use Earth orientation parameters", "toggle", "on"),
    ("IERS EOP data file", "IERS EOP data file", "Earth orientation data", "choice", "aeroiersdata.mat"),
    ("Input Moon libration angles", "Input Moon libration angles", "Moon libration Euler angle rate", "toggle", "off"),
    ("Output quaternion (ICRF to Fixed-frame)", "Output quaternion (ICRF to Fixed-frame)", "Option to add output transformation quaternion port", "toggle", "off"),
    ("Central body spin axis source", "Central body spin axis source", "Central body spin source", "choice", "Port"),
    ("Spin axis right ascension (RA) at J2000", "Spin axis right ascension (RA) at J2000", "Right ascension of central body spin axis at", "value", "J2000 317.68143"),
    ("Spin axis RA rate (deg/century)", "Spin axis RA rate (deg/century)", "Right ascension rate of central body spin axis", "value", "-0.1061"),
    ("Spin axis declination (Dec) at J2000", "Spin axis declination (Dec) at J2000", "Declination of central body spin axis at", "value", "J2000 52.88650"),
    ("Spin axis Dec rate (deg/century)", "Spin axis Dec rate (deg/century)", "Declination rate of central body spin axis", "value", "-0.0609"),
    ("Initial rotation angle at J2000", "Initial rotation angle at J2000", "Rotation angle of central body x -axis", "value", "176.630"),
    ("Rotation rate (deg/day)", "Rotation rate (deg/day)", "Rotation rate of central body x -axis", "value", "350.89198226"),
    ("Equatorial radius", "Equatorial radius", "Equatorial radius", "value", "3396200"),
    ("Flattening", "Flattening", "Flattening of planet", "value", "0.00589"),
    ("Gravitational parameter", "Gravitational parameter", "Gravitational parameter", "value", "4.305e13"),
    ("Units", "Units", "Parameter and port units Metric", "choice", "(m/s)"),
    ("Angle units", "Angle units", "Angle units", "choice", "Degrees"),
    ("Time format", "Time format", "Time format for start date and time output", "choice", "Julian date"),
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
    # Input body moments：开关量，if/else 分支
    _v = _get(values, "Input body moments")
    if _v is None:
        parts.append("Option to enable external moments = on")
    elif _on(_v):
        parts.append("Option to enable external moments = on")
    else:
        parts.append("Option to enable external moments = off")
    # State vector coordinate frame：选择量，按文档取值分支
    _v = _get(values, "State vector coordinate frame")
    if _v is None:
        parts.append("Position and velocity state port coordinate frame = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Position and velocity state port coordinate frame = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Position and velocity state port coordinate frame = Fixed-frame")
    else:
        parts.append("Position and velocity state port coordinate frame = " + _one(_v))
    # Start date/time (UTC Julian date)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start date/time (UTC Julian date)")
    if _v in (None, ''):
        parts.append("Initial start time for simulation juliandate = (2020, 1, 1, 12, 0, 0)")
    else:
        parts.append("Initial start time for simulation juliandate = " + _one(_v))
    # Output current date/time (UTC Julian date)：开关量，if/else 分支
    _v = _get(values, "Output current date/time (UTC Julian date)")
    if _v is None:
        parts.append("Option to add output port t utc = on")
    elif _on(_v):
        parts.append("Option to add output port t utc = on")
    else:
        parts.append("Option to add output port t utc = off")
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Error"):
        parts.append("Out-of-range block behavior = Error")
    elif _same(_v, "None"):
        parts.append("Out-of-range block behavior = None")
    else:
        parts.append("Out-of-range block behavior = " + _one(_v))
    # Mass type：选择量，按文档取值分支
    _v = _get(values, "Mass type")
    if _v is None:
        parts.append("Spacecraft mass type = Fixed")
    elif _same(_v, "Fixed"):
        parts.append("Spacecraft mass type = Fixed")
    elif _same(_v, "Simple Variable"):
        parts.append("Spacecraft mass type = Simple Variable")
    elif _same(_v, "Custom Variable"):
        parts.append("Spacecraft mass type = Custom Variable")
    else:
        parts.append("Spacecraft mass type = " + _one(_v))
    # Mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass")
    if _v in (None, ''):
        parts.append("Initial mass of rigid body spacecraft = 4.0")
    else:
        parts.append("Initial mass of rigid body spacecraft = " + _one(_v))
    # Empty mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty mass")
    if _v in (None, ''):
        parts.append("Spacecraft empty mass = 3.5")
    else:
        parts.append("Spacecraft empty mass = " + _one(_v))
    # Full mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Full mass")
    if _v in (None, ''):
        parts.append("Spacecraft full mass = 4.0")
    else:
        parts.append("Spacecraft full mass = " + _one(_v))
    # Inertia tensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor")
    if _v in (None, ''):
        parts.append("Inertia tensor matrix = [0.2273, 0, 0; 0 0.2273 0; 0 0.0040]")
    else:
        parts.append("Inertia tensor matrix = " + _one(_v))
    # Empty inertia tensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty inertia tensor")
    if _v in (None, ''):
        parts.append("Empty inertia tensor matrix = [0.1989, 0, 0; 0 0.1989 0; 0 0.0035]")
    else:
        parts.append("Empty inertia tensor matrix = " + _one(_v))
    # Full inertia tensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Full inertia tensor")
    if _v in (None, ''):
        parts.append("Full inertia tensor matrix = [0.2273, 0, 0; 0, 0.2273, 0; 0, 0,.0040]")
    else:
        parts.append("Full inertia tensor matrix = " + _one(_v))
    # Include mass flow relative velocity：开关量，if/else 分支
    _v = _get(values, "Include mass flow relative velocity")
    if _v is None:
        parts.append("Option to enable mass flow velocity = off")
    elif _on(_v):
        parts.append("Option to enable mass flow velocity = on")
    else:
        parts.append("Option to enable mass flow velocity = off")
    # Limit mass flow when mass is empty or full：开关量，if/else 分支
    _v = _get(values, "Limit mass flow when mass is empty or full")
    if _v is None:
        parts.append("Option to limit mass flow = on")
    elif _on(_v):
        parts.append("Option to limit mass flow = on")
    else:
        parts.append("Option to limit mass flow = off")
    # Output fuel tank status：开关量，if/else 分支
    _v = _get(values, "Output fuel tank status")
    if _v is None:
        parts.append("Option to enable fuel tank status = on")
    elif _on(_v):
        parts.append("Option to enable fuel tank status = on")
    else:
        parts.append("Option to enable fuel tank status = off")
    # Attitude reference coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Attitude reference coordinate frame")
    if _v is None:
        parts.append("Attitude and angular rate coordinate frame = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Attitude and angular rate coordinate frame = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Attitude and angular rate coordinate frame = Fixed-frame")
    elif _same(_v, "NED"):
        parts.append("Attitude and angular rate coordinate frame = NED")
    elif _same(_v, "LVLH"):
        parts.append("Attitude and angular rate coordinate frame = LVLH")
    else:
        parts.append("Attitude and angular rate coordinate frame = " + _one(_v))
    # Attitude representation：选择量，按文档取值分支
    _v = _get(values, "Attitude representation")
    if _v is None:
        parts.append("Orientation format = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("Orientation format = Quaternion")
    elif _same(_v, "DCM"):
        parts.append("Orientation format = DCM")
    elif _same(_v, "Euler angles"):
        parts.append("Orientation format = Euler angles")
    else:
        parts.append("Orientation format = " + _one(_v))
    # Initial body attitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body attitude")
    if _v in (None, ''):
        parts.append("Spacecraft initial attitude = [1, 0, 0, 0]")
    else:
        parts.append("Spacecraft initial attitude = " + _one(_v))
    # Angle rotation order：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle rotation order")
    if _v in (None, ''):
        parts.append("Angle rotation order = ZYX")
    else:
        parts.append("Angle rotation order = " + _one(_v))
    # Initial body angular rates PQR：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body angular rates PQR")
    if _v in (None, ''):
        parts.append("Initial body-fixed angular rates = [0, 0, 0]")
    else:
        parts.append("Initial body-fixed angular rates = " + _one(_v))
    # Include gravity gradient torque：开关量，if/else 分支
    _v = _get(values, "Include gravity gradient torque")
    if _v is None:
        parts.append("Option to enable gravity gradient torque = on")
    elif _on(_v):
        parts.append("Option to enable gravity gradient torque = on")
    else:
        parts.append("Option to enable gravity gradient torque = off")
    # Central body：要填值或数据，取实例值或占位符
    _v = _get(values, "Central body")
    if _v in (None, ''):
        parts.append("Celestial body around which spacecraft orbits = Earth")
    else:
        parts.append("Celestial body around which spacecraft orbits = " + _one(_v))
    # Rotational rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational rate")
    if _v in (None, ''):
        parts.append("Rotational rate = 4.06124975e-3")
    else:
        parts.append("Rotational rate = " + _one(_v))
    # Use Earth orientation parameters (EOPs)：开关量，if/else 分支
    _v = _get(values, "Use Earth orientation parameters (EOPs)")
    if _v is None:
        parts.append("Option to use Earth orientation parameters = on")
    elif _on(_v):
        parts.append("Option to use Earth orientation parameters = on")
    else:
        parts.append("Option to use Earth orientation parameters = off")
    # IERS EOP data file：选择量，按文档取值分支
    _v = _get(values, "IERS EOP data file")
    if _v is None:
        parts.append("Earth orientation data = aeroiersdata.mat")
    elif _same(_v, "aeroiersdata.mat"):
        parts.append("Earth orientation data = aeroiersdata.mat")
    elif _same(_v, "MAT-file"):
        parts.append("Earth orientation data = MAT-file")
    else:
        parts.append("Earth orientation data = " + _one(_v))
    # Input Moon libration angles：开关量，if/else 分支
    _v = _get(values, "Input Moon libration angles")
    if _v is None:
        parts.append("Moon libration Euler angle rate = off")
    elif _on(_v):
        parts.append("Moon libration Euler angle rate = on")
    else:
        parts.append("Moon libration Euler angle rate = off")
    # Output quaternion (ICRF to Fixed-frame)：开关量，if/else 分支
    _v = _get(values, "Output quaternion (ICRF to Fixed-frame)")
    if _v is None:
        parts.append("Option to add output transformation quaternion port = off")
    elif _on(_v):
        parts.append("Option to add output transformation quaternion port = on")
    else:
        parts.append("Option to add output transformation quaternion port = off")
    # Central body spin axis source：选择量，按文档取值分支
    _v = _get(values, "Central body spin axis source")
    if _v is None:
        parts.append("Central body spin source = Port")
    elif _same(_v, "Port"):
        parts.append("Central body spin source = Port")
    elif _same(_v, "Dialog"):
        parts.append("Central body spin source = Dialog")
    else:
        parts.append("Central body spin source = " + _one(_v))
    # Spin axis right ascension (RA) at J2000：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis right ascension (RA) at J2000")
    if _v in (None, ''):
        parts.append("Right ascension of central body spin axis at = J2000 317.68143")
    else:
        parts.append("Right ascension of central body spin axis at = " + _one(_v))
    # Spin axis RA rate (deg/century)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis RA rate (deg/century)")
    if _v in (None, ''):
        parts.append("Right ascension rate of central body spin axis = -0.1061")
    else:
        parts.append("Right ascension rate of central body spin axis = " + _one(_v))
    # Spin axis declination (Dec) at J2000：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis declination (Dec) at J2000")
    if _v in (None, ''):
        parts.append("Declination of central body spin axis at = J2000 52.88650")
    else:
        parts.append("Declination of central body spin axis at = " + _one(_v))
    # Spin axis Dec rate (deg/century)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis Dec rate (deg/century)")
    if _v in (None, ''):
        parts.append("Declination rate of central body spin axis = -0.0609")
    else:
        parts.append("Declination rate of central body spin axis = " + _one(_v))
    # Initial rotation angle at J2000：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation angle at J2000")
    if _v in (None, ''):
        parts.append("Rotation angle of central body x -axis = 176.630")
    else:
        parts.append("Rotation angle of central body x -axis = " + _one(_v))
    # Rotation rate (deg/day)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation rate (deg/day)")
    if _v in (None, ''):
        parts.append("Rotation rate of central body x -axis = 350.89198226")
    else:
        parts.append("Rotation rate of central body x -axis = " + _one(_v))
    # Equatorial radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius")
    if _v in (None, ''):
        parts.append("Equatorial radius = 3396200")
    else:
        parts.append("Equatorial radius = " + _one(_v))
    # Flattening：要填值或数据，取实例值或占位符
    _v = _get(values, "Flattening")
    if _v in (None, ''):
        parts.append("Flattening of planet = 0.00589")
    else:
        parts.append("Flattening of planet = " + _one(_v))
    # Gravitational parameter：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational parameter")
    if _v in (None, ''):
        parts.append("Gravitational parameter = 4.305e13")
    else:
        parts.append("Gravitational parameter = " + _one(_v))
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Parameter and port units Metric = (m/s)")
    elif _same(_v, "(m/s)"):
        parts.append("Parameter and port units Metric = (m/s)")
    elif _same(_v, "Metric (km/s)"):
        parts.append("Parameter and port units Metric = Metric (km/s)")
    elif _same(_v, "Metric (km/h)"):
        parts.append("Parameter and port units Metric = Metric (km/h)")
    elif _same(_v, "English (ft/s)"):
        parts.append("Parameter and port units Metric = English (ft/s)")
    elif _same(_v, "English (kts)"):
        parts.append("Parameter and port units Metric = English (kts)")
    else:
        parts.append("Parameter and port units Metric = " + _one(_v))
    # Angle units：选择量，按文档取值分支
    _v = _get(values, "Angle units")
    if _v is None:
        parts.append("Angle units = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("Angle units = Degrees")
    elif _same(_v, "Radians"):
        parts.append("Angle units = Radians")
    else:
        parts.append("Angle units = " + _one(_v))
    # Time format：选择量，按文档取值分支
    _v = _get(values, "Time format")
    if _v is None:
        parts.append("Time format for start date and time output = Julian date")
    elif _same(_v, "Julian date"):
        parts.append("Time format for start date and time output = Julian date")
    elif _same(_v, "Gregorian"):
        parts.append("Time format for start date and time output = Gregorian")
    else:
        parts.append("Time format for start date and time output = " + _one(_v))

