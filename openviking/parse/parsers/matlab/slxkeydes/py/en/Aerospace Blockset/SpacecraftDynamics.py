# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Spacecraft_Dynamics.md
"""块描述：SpacecraftDynamics（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SpacecraftDynamics"
TITLE = "Spacecraft Dynamics"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Spacecraft_Dynamics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model dynamics of one or more spacecraft"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Spacecraft Dynamics block models translational and rotational dynamics of spacecraft using numerical integration. It computes the position, velocity, attitude, and angular velocity of one or more spacecraft over time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F b", "input", "Applied forces 3-element vector | numSat -by-3 array"),
    ("M b", "input", "Applied moments 3-element vector | numSat -by-3 array"),
    ("A", "input", "External acceleration 3-element vector | m -by-3 array"),
    ("φθψ", "input", "Moon libration angles 3-element vector"),
    ("αδW", "input", "Right ascension, declination, and rotation angle 3-element vector"),
    ("m", "input", "Spacecraft mass scalar | 1D array of size numSat"),
    ("dm/dt", "input", "Rate of change of mass scalar | 1D array of size numSat"),
    ("I", "input", "Spacecraft inertia tensor 3-by-3 array | 3-by-3-by- numSat array"),
    ("dI/dt", "input", "Rate of change of inertia tensor matrix 3-by-3 array | 3-by-3-by- numSat array"),
    ("V re", "input", "Relative velocity 3-element vector | numSat -by-3 array"),
    ("ρ", "input", "Atmospheric density scalar"),
    ("F107a", "input", "81-day average Ottawa F10.7 cm solar flux scalar"),
    ("F107", "input", "Daily Ottawa F10.7 cm solar flux scalar"),
    ("aph", "input", "Daily magnetic index information N -by-7 array"),
    ("Flags", "input", "Variation flags array of 23"),
    ("C d", "input", "Atmospheric drag coefficient scalar | vector of size numSat"),
    ("A d", "input", "Atmospheric drag area scalar | vector of size numSat"),
    ("R cb, 3", "input", "Position of one or more custom bodies 3-element vector | numCustom3rdBodies x3-element vector"),
    ("Fraction", "input", "Fraction of solar disk between 0 (full eclipse) and 1 (full sunlight) | scalar | numSat"),
    ("R C", "input", "Reflectivity coefficient scalar or numSat of values in the range 1 ≤ R C ≤ 2"),
    ("A srp", "input", "Cross section area of the spacecraft scalar | numSat"),
    ("X", "output", "Position of spacecraft 3-element vector | numSat -by-3 array"),
    ("V", "output", "Velocity 3-element vector | numSat -by-3 array"),
    ("A", "output", "Total inertial acceleration 3-element vector | numSat -by-3 array"),
    ("q body2icrf", "output", "Spacecraft attitude quaternion 4-element quaternion | numSat -by-4 array"),
    ("DCM", "output", "Spacecraft attitude direction cosine matrix 3-by-3 array | numSat -by-3-by-3 array"),
    ("R1,R2,R3", "output", "Spacecraft attitude Euler angles 3-element vector | numSat -by-3 array"),
    ("ω", "output", "Angular rate of spacecraft 3-element vector | numSat -by-3 array"),
    ("dω/dt", "output", "Body angular acceleration 3-element array | numSat -by-3 array"),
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
    ("Input body forces", "Input body forces", "Option to enable external forces", "toggle", "on"),
    ("Input body moments", "Input body moments", "Option to enable external moments", "toggle", "on"),
    ("Input external accelerations", "Input external accelerations", "Option to input additional force accelerations", "toggle", "off"),
    ("External acceleration coordinate frame", "External acceleration coordinate frame", "Frame for acceleration input port", "choice", "ICRF"),
    ("State vector output coordinate frame", "State vector output coordinate frame", "Position and velocity state output port coordinate frame", "choice", "ICRF"),
    ("Output total inertial acceleration", "Output total inertial acceleration", "Option to enable total acceleration port", "toggle", "off"),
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
    ("Initial state format", "Initial state format", "Input method for initial states of orbit", "value", "Orbital elements"),
    ("Orbit type", "Orbit type", "Orbit classification", "choice", "Keplerian"),
    ("Semi-major axis", "Semi-major axis", "Half of major axis of ellipse", "value", "6786000"),
    ("Eccentricity", "Eccentricity", "Deviation of orbit", "value", "0.01"),
    ("Inclination", "Inclination", "Tilt angle of orbital plane", "value", "50"),
    ("RAAN", "RAAN", "Angular distance in equatorial plane", "value", "95"),
    ("Argument of periapsis", "Argument of periapsis", "Angle from spacecraft ascending node to periapsis", "value", "93"),
    ("True anomaly", "True anomaly", "Angle between periapsis and initial position of spacecraft", "value", "203"),
    ("Argument of latitude", "Argument of latitude", "Angle between ascending node and initial position of spacecraft", "value", "200"),
    ("Longitude of periapsis", "Longitude of periapsis", "Angle between", "value", None),
    ("True longitude", "True longitude", "Angle between", "value", "ICRF x -axis and initial position of spacecraft 150"),
    ("ICRF position", "ICRF position", "Cartesian position vector of spacecraft", "value", "[3649700.0 3308200.0 -4676600.0]"),
    ("ICRF velocity", "ICRF velocity", "Cartesian velocity vector of spacecraft", "value", "[-2750.8 6666.4 2573.4]"),
    ("Fixed-frame position", "Fixed-frame position", "Position vector of spacecraft", "value", "[-4142689.0 -2676864.7 -4669861.6]"),
    ("Fixed-frame velocity", "Fixed-frame velocity", "Velocity vector of spacecraft", "value", "[1452.7 -6720.7 2568.1]"),
    ("Attitude reference coordinate frame", "Attitude reference coordinate frame", "Attitude and angular rate coordinate frame", "choice", "ICRF"),
    ("Attitude representation", "Attitude representation", "Orientation format", "choice", "Quaternion"),
    ("Initial body attitude", "Initial body attitude", "Spacecraft initial attitude", "value", "[1, 0, 0, 0]"),
    ("Angle rotation order", "Angle rotation order", "Angle rotation order", "value", "ZYX"),
    ("Initial body angular rates PQR", "Initial body angular rates PQR", "Initial body-fixed angular rates", "value", "[0, 0, 0]"),
    ("Output total inertial angular acceleration", "Output total inertial angular acceleration", "Option to enable total vehicle acceleration", "toggle", "off"),
    ("Include gravity gradient torque", "Include gravity gradient torque", "Option to enable gravity gradient torque", "toggle", "on"),
    ("Central body", "Central body", "Celestial body around which spacecraft orbits", "value", "Earth"),
    ("Gravitational potential model", "Gravitational potential model", "Gravity model for central body Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or", "choice", "Neptune"),
    ("Spherical harmonic model", "Spherical harmonic model", "Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to", "choice", "Mars,"),
    ("Rotational rate", "Rotational rate", "Rotational rate", "value", "4.06124975e-3"),
    ("Spherical harmonic coefficient file", "Spherical harmonic coefficient file", "Harmonic coefficient", "choice", "MAT file aerogmm2b.mat"),
    ("Degree", "Degree", "Degree of harmonic model", "value", "120"),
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
    ("Equatorial radius", "Equatorial radius", "Equatorial radius", "value", "3.3962e6"),
    ("Flattening", "Flattening", "Flattening of planet", "value", "0.00589"),
    ("Gravitational parameter", "Gravitational parameter", "Gravitational parameter", "value", "4.305e13"),
    ("Second degree zonal harmonic (J2)", "Second degree zonal harmonic (J2)", "Most significant or largest spherical harmonic term", "value", "1.0826269e-03"),
    ("Include atmospheric drag", "Include atmospheric drag", "Option to include atmospheric drag", "toggle", "off"),
    ("Atmospheric density source", "Atmospheric density source", "Source of atmospheric density value", "choice", "Dialog"),
    ("Atmospheric model", "Atmospheric model", "Atmospheric model NRLMSISE-00", "value", None),
    ("Flux source", "Flux source", "Source of space weather data", "choice", "Dialog"),
    ("Space weather data file", "Space weather data file", "MAT file of space weather data", "choice", "aeroSpaceWeatherData.mat"),
    ("F10.7 extrapolation method", "F10.7 extrapolation method", "Extrapolation method for f107Average and f107Daily", "choice", "None - clip"),
    ("Magnetic index extrapolation method", "Magnetic index extrapolation method", "Extrapolation method for magnetic index information", "choice", "None - clip"),
    ("Flags source", "Flags source", "Variation flag source", "choice", "Dialog"),
    ("Flags", "Flags", "Variation flags ones(1,23)", "value", None),
    ("Include anomalous oxygen in density calculation", "Include anomalous oxygen in density calculation", "Option to include anomalous oxygen in density calculation", "toggle", "off"),
    ("Drag coefficient source", "Drag coefficient source", "Source of drag coefficient", "choice", "Dialog"),
    ("Drag coefficient", "Drag coefficient", "Spacecraft coefficient of drag", "value", "2.179"),
    ("Drag area source", "Drag area source", "Source of drag area", "choice", "Dialog"),
    ("Drag area", "Drag area", "Area to compute acceleration due to atmospheric drag", "value", "1.0"),
    ("Ephemeris model", "Ephemeris model", "Ephemeris model", "choice", "DE405"),
    ("Limit ephemerides date range", "Limit ephemerides date range", "Option to enable start and end of range of ephemeris data", "toggle", "off"),
    ("Start date (JD)", "Start date (JD)", "Start date of ephemerides date range juliandate(2020, 1", "choice", "1)"),
    ("End date (JD)", "End date (JD)", "End date of ephemerides date range juliandate(2050, 1", "choice", "1)"),
    ("Include third body gravity", "Include third body gravity", "Acceleration due to third body gravity", "toggle", "off"),
    ("Sun", "Sun", "Include gravitational acceleration due to Sun", "toggle", "on"),
    ("Sun gravity model", "Sun gravity model", "Third body gravity model for Sun", "choice", "Point-mass"),
    ("Mercury", "Mercury", "Include gravitational acceleration due to Mercury", "toggle", "off"),
    ("Mercury gravity model", "Mercury gravity model", "Mercury gravity model", "choice", "Point-mass"),
    ("Venus", "Venus", "Include gravitational acceleration due to Venus", "toggle", "off"),
    ("Venus gravity model", "Venus gravity model", "Venus gravity model", "choice", "Point-mass"),
    ("Earth", "Earth", "Include gravitational acceleration due to Earth", "toggle", "on"),
    ("Earth gravity model", "Earth gravity model", "Earth gravity model", "choice", "Point-mass"),
    ("Moon", "Moon", "Include gravitational acceleration due to Moon", "toggle", "on"),
    ("Moon gravity model", "Moon gravity model", "Moon gravity model", "choice", "Point-mass"),
    ("Mars", "Mars", "Include gravitational acceleration due to Mars", "toggle", "off"),
    ("Mars gravity model", "Mars gravity model", "Mars gravity model", "choice", "Point-mass"),
    ("Jupiter", "Jupiter", "Include gravitational acceleration due to Jupiter", "toggle", "off"),
    ("Jupiter gravity model", "Jupiter gravity model", "Jupiter gravity model", "choice", "Point-mass"),
    ("Saturn", "Saturn", "Include gravitational acceleration due to Saturn", "toggle", "off"),
    ("Saturn gravity model", "Saturn gravity model", "Saturn gravity model", "choice", "Point-mass"),
    ("Uranus", "Uranus", "Include gravitational acceleration due to Uranus", "toggle", "off"),
    ("Uranus gravity model", "Uranus gravity model", "Uranus gravity model", "choice", "Point-mass"),
    ("Neptune", "Neptune", "Include gravitational acceleration due to Neptune", "toggle", "off"),
    ("Neptune gravity model", "Neptune gravity model", "Neptune gravity model", "choice", "Point-mass"),
    ("Pluto", "Pluto", "Include gravitational acceleration due to Pluto", "toggle", "off"),
    ("Pluto gravity model", "Pluto gravity model", "Pluto gravity model", "choice", "Point-mass"),
    ("Custom", "Custom", "Include gravitational acceleration due to custom planet", "toggle", "off"),
    ("Custom gravity model", "Custom gravity model", "Custom gravity model", "choice", "Point-mass"),
    ("Gravitational parameter (m^3/s^2)", "Gravitational parameter (m^3/s^2)", "Custom gravitational acceleration", "value", "42.828314258067e12"),
    ("Include solar radiation pressure (SRP)", "Include solar radiation pressure (SRP)", "Acceleration due to solar radiation pressure", "toggle", "off"),
    ("Eclipse fraction source", "Eclipse fraction source", "Source of eclipse fraction", "choice", "Dialog"),
    ("Shadow model", "Shadow model", "Shadow model", "choice", "Dual cone"),
    ("Include Earth", "Include Earth", "Option to include Earth", "toggle", "on"),
    ("Include Moon", "Include Moon", "Option to include Moon", "toggle", "on"),
    ("Reflectivity coefficient source", "Reflectivity coefficient source", "Source for spacecraft coefficient of reflectivity", "choice", "'Dialog'"),
    ("Reflectivity coefficient", "Reflectivity coefficient", "Spacecraft coefficient of reflectivity", "value", "1.8"),
    ("SRP area source", "SRP area source", "Source for spacecraft solar radiation pressure area", "choice", "Dialog"),
    ("SRP area", "SRP area", "Cross section area of the spacecraft seen by the", "value", "Sun 1.0"),
    ("Solar flux pressure (W*s/m^3)", "Solar flux pressure (W*s/m^3)", "Spacecraft solar flux pressure", "value", "4.5344321e-6"),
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
    # Input body forces：开关量，if/else 分支
    _v = _get(values, "Input body forces")
    if _v is None:
        parts.append("Option to enable external forces = on")
    elif _on(_v):
        parts.append("Option to enable external forces = on")
    else:
        parts.append("Option to enable external forces = off")
    # Input body moments：开关量，if/else 分支
    _v = _get(values, "Input body moments")
    if _v is None:
        parts.append("Option to enable external moments = on")
    elif _on(_v):
        parts.append("Option to enable external moments = on")
    else:
        parts.append("Option to enable external moments = off")
    # Input external accelerations：开关量，if/else 分支
    _v = _get(values, "Input external accelerations")
    if _v is None:
        parts.append("Option to input additional force accelerations = off")
    elif _on(_v):
        parts.append("Option to input additional force accelerations = on")
    else:
        parts.append("Option to input additional force accelerations = off")
    # External acceleration coordinate frame：选择量，按文档取值分支
    _v = _get(values, "External acceleration coordinate frame")
    if _v is None:
        parts.append("Frame for acceleration input port = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Frame for acceleration input port = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Frame for acceleration input port = Fixed-frame")
    else:
        parts.append("Frame for acceleration input port = " + _one(_v))
    # State vector output coordinate frame：选择量，按文档取值分支
    _v = _get(values, "State vector output coordinate frame")
    if _v is None:
        parts.append("Position and velocity state output port coordinate frame = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Position and velocity state output port coordinate frame = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Position and velocity state output port coordinate frame = Fixed-frame")
    else:
        parts.append("Position and velocity state output port coordinate frame = " + _one(_v))
    # Output total inertial acceleration：开关量，if/else 分支
    _v = _get(values, "Output total inertial acceleration")
    if _v is None:
        parts.append("Option to enable total acceleration port = off")
    elif _on(_v):
        parts.append("Option to enable total acceleration port = on")
    else:
        parts.append("Option to enable total acceleration port = off")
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
    # Initial state format：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state format")
    if _v in (None, ''):
        parts.append("Input method for initial states of orbit = Orbital elements")
    else:
        parts.append("Input method for initial states of orbit = " + _one(_v))
    # Orbit type：选择量，按文档取值分支
    _v = _get(values, "Orbit type")
    if _v is None:
        parts.append("Orbit classification = Keplerian")
    elif _same(_v, "Keplerian"):
        parts.append("Orbit classification = Keplerian")
    elif _same(_v, "Elliptical equatorial"):
        parts.append("Orbit classification = Elliptical equatorial")
    elif _same(_v, "Circular"):
        parts.append("Orbit classification = Circular")
    elif _same(_v, "Circular equatorial"):
        parts.append("Orbit classification = Circular equatorial")
    else:
        parts.append("Orbit classification = " + _one(_v))
    # Semi-major axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Semi-major axis")
    if _v in (None, ''):
        parts.append("Half of major axis of ellipse = 6786000")
    else:
        parts.append("Half of major axis of ellipse = " + _one(_v))
    # Eccentricity：要填值或数据，取实例值或占位符
    _v = _get(values, "Eccentricity")
    if _v in (None, ''):
        parts.append("Deviation of orbit = 0.01")
    else:
        parts.append("Deviation of orbit = " + _one(_v))
    # Inclination：要填值或数据，取实例值或占位符
    _v = _get(values, "Inclination")
    if _v in (None, ''):
        parts.append("Tilt angle of orbital plane = 50")
    else:
        parts.append("Tilt angle of orbital plane = " + _one(_v))
    # RAAN：要填值或数据，取实例值或占位符
    _v = _get(values, "RAAN")
    if _v in (None, ''):
        parts.append("Angular distance in equatorial plane = 95")
    else:
        parts.append("Angular distance in equatorial plane = " + _one(_v))
    # Argument of periapsis：要填值或数据，取实例值或占位符
    _v = _get(values, "Argument of periapsis")
    if _v in (None, ''):
        parts.append("Angle from spacecraft ascending node to periapsis = 93")
    else:
        parts.append("Angle from spacecraft ascending node to periapsis = " + _one(_v))
    # True anomaly：要填值或数据，取实例值或占位符
    _v = _get(values, "True anomaly")
    if _v in (None, ''):
        parts.append("Angle between periapsis and initial position of spacecraft = 203")
    else:
        parts.append("Angle between periapsis and initial position of spacecraft = " + _one(_v))
    # Argument of latitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Argument of latitude")
    if _v in (None, ''):
        parts.append("Angle between ascending node and initial position of spacecraft = 200")
    else:
        parts.append("Angle between ascending node and initial position of spacecraft = " + _one(_v))
    # Longitude of periapsis：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitude of periapsis")
    if _v not in (None, ''):
        parts.append("Angle between = " + _one(_v))
    # True longitude：要填值或数据，取实例值或占位符
    _v = _get(values, "True longitude")
    if _v in (None, ''):
        parts.append("Angle between = ICRF x -axis and initial position of spacecraft 150")
    else:
        parts.append("Angle between = " + _one(_v))
    # ICRF position：要填值或数据，取实例值或占位符
    _v = _get(values, "ICRF position")
    if _v in (None, ''):
        parts.append("Cartesian position vector of spacecraft = [3649700.0 3308200.0 -4676600.0]")
    else:
        parts.append("Cartesian position vector of spacecraft = " + _one(_v))
    # ICRF velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "ICRF velocity")
    if _v in (None, ''):
        parts.append("Cartesian velocity vector of spacecraft = [-2750.8 6666.4 2573.4]")
    else:
        parts.append("Cartesian velocity vector of spacecraft = " + _one(_v))
    # Fixed-frame position：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed-frame position")
    if _v in (None, ''):
        parts.append("Position vector of spacecraft = [-4142689.0 -2676864.7 -4669861.6]")
    else:
        parts.append("Position vector of spacecraft = " + _one(_v))
    # Fixed-frame velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed-frame velocity")
    if _v in (None, ''):
        parts.append("Velocity vector of spacecraft = [1452.7 -6720.7 2568.1]")
    else:
        parts.append("Velocity vector of spacecraft = " + _one(_v))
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
    # Output total inertial angular acceleration：开关量，if/else 分支
    _v = _get(values, "Output total inertial angular acceleration")
    if _v is None:
        parts.append("Option to enable total vehicle acceleration = off")
    elif _on(_v):
        parts.append("Option to enable total vehicle acceleration = on")
    else:
        parts.append("Option to enable total vehicle acceleration = off")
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
    # Gravitational potential model：选择量，按文档取值分支
    _v = _get(values, "Gravitational potential model")
    if _v is None:
        parts.append("Gravity model for central body Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Neptune")
    elif _same(_v, "Neptune"):
        parts.append("Gravity model for central body Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Neptune")
    elif _same(_v, "Point-mass"):
        parts.append("Gravity model for central body Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Gravity model for central body Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Oblate ellipsoid (J2)")
    else:
        parts.append("Gravity model for central body Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = " + _one(_v))
    # Spherical harmonic model：选择量，按文档取值分支
    _v = _get(values, "Spherical harmonic model")
    if _v is None:
        parts.append("Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = Mars,")
    elif _same(_v, "Mars,"):
        parts.append("Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = Mars,")
    elif _same(_v, "EGM96"):
        parts.append("Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = EGM96")
    elif _same(_v, "EIGEN-GL04C"):
        parts.append("Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = EIGEN-GL04C")
    elif _same(_v, "LP-165P"):
        parts.append("Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = LP-165P")
    else:
        parts.append("Spherical harmonic model EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = " + _one(_v))
    # Rotational rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational rate")
    if _v in (None, ''):
        parts.append("Rotational rate = 4.06124975e-3")
    else:
        parts.append("Rotational rate = " + _one(_v))
    # Spherical harmonic coefficient file：选择量，按文档取值分支
    _v = _get(values, "Spherical harmonic coefficient file")
    if _v is None:
        parts.append("Harmonic coefficient = MAT file aerogmm2b.mat")
    elif _same(_v, "MAT file aerogmm2b.mat"):
        parts.append("Harmonic coefficient = MAT file aerogmm2b.mat")
    elif _same(_v, "harmonic coefficient MAT file"):
        parts.append("Harmonic coefficient = harmonic coefficient MAT file")
    else:
        parts.append("Harmonic coefficient = " + _one(_v))
    # Degree：要填值或数据，取实例值或占位符
    _v = _get(values, "Degree")
    if _v in (None, ''):
        parts.append("Degree of harmonic model = 120")
    else:
        parts.append("Degree of harmonic model = " + _one(_v))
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
    elif _same(_v, "MAT file"):
        parts.append("Earth orientation data = MAT file")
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
        parts.append("Equatorial radius = 3.3962e6")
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
    # Second degree zonal harmonic (J2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Second degree zonal harmonic (J2)")
    if _v in (None, ''):
        parts.append("Most significant or largest spherical harmonic term = 1.0826269e-03")
    else:
        parts.append("Most significant or largest spherical harmonic term = " + _one(_v))
    # Include atmospheric drag：开关量，if/else 分支
    _v = _get(values, "Include atmospheric drag")
    if _v is None:
        parts.append("Option to include atmospheric drag = off")
    elif _on(_v):
        parts.append("Option to include atmospheric drag = on")
    else:
        parts.append("Option to include atmospheric drag = off")
    # Atmospheric density source：选择量，按文档取值分支
    _v = _get(values, "Atmospheric density source")
    if _v is None:
        parts.append("Source of atmospheric density value = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of atmospheric density value = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source of atmospheric density value = Port")
    else:
        parts.append("Source of atmospheric density value = " + _one(_v))
    # Atmospheric model：要填值或数据，取实例值或占位符
    _v = _get(values, "Atmospheric model")
    if _v not in (None, ''):
        parts.append("Atmospheric model NRLMSISE-00 = " + _one(_v))
    # Flux source：选择量，按文档取值分支
    _v = _get(values, "Flux source")
    if _v is None:
        parts.append("Source of space weather data = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of space weather data = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source of space weather data = Port")
    else:
        parts.append("Source of space weather data = " + _one(_v))
    # Space weather data file：选择量，按文档取值分支
    _v = _get(values, "Space weather data file")
    if _v is None:
        parts.append("MAT file of space weather data = aeroSpaceWeatherData.mat")
    elif _same(_v, "aeroSpaceWeatherData.mat"):
        parts.append("MAT file of space weather data = aeroSpaceWeatherData.mat")
    elif _same(_v, "MAT file name"):
        parts.append("MAT file of space weather data = MAT file name")
    else:
        parts.append("MAT file of space weather data = " + _one(_v))
    # F10.7 extrapolation method：选择量，按文档取值分支
    _v = _get(values, "F10.7 extrapolation method")
    if _v is None:
        parts.append("Extrapolation method for f107Average and f107Daily = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("Extrapolation method for f107Average and f107Daily = None - clip")
    elif _same(_v, "Constant"):
        parts.append("Extrapolation method for f107Average and f107Daily = Constant")
    elif _same(_v, "Least squares fit"):
        parts.append("Extrapolation method for f107Average and f107Daily = Least squares fit")
    else:
        parts.append("Extrapolation method for f107Average and f107Daily = " + _one(_v))
    # Magnetic index extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Magnetic index extrapolation method")
    if _v is None:
        parts.append("Extrapolation method for magnetic index information = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("Extrapolation method for magnetic index information = None - clip")
    elif _same(_v, "Constant"):
        parts.append("Extrapolation method for magnetic index information = Constant")
    elif _same(_v, "IGRF"):
        parts.append("Extrapolation method for magnetic index information = IGRF")
    else:
        parts.append("Extrapolation method for magnetic index information = " + _one(_v))
    # Flags source：选择量，按文档取值分支
    _v = _get(values, "Flags source")
    if _v is None:
        parts.append("Variation flag source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Variation flag source = Dialog")
    elif _same(_v, "Port"):
        parts.append("Variation flag source = Port")
    else:
        parts.append("Variation flag source = " + _one(_v))
    # Flags：要填值或数据，取实例值或占位符
    _v = _get(values, "Flags")
    if _v not in (None, ''):
        parts.append("Variation flags ones(1,23) = " + _one(_v))
    # Include anomalous oxygen in density calculation：开关量，if/else 分支
    _v = _get(values, "Include anomalous oxygen in density calculation")
    if _v is None:
        parts.append("Option to include anomalous oxygen in density calculation = off")
    elif _on(_v):
        parts.append("Option to include anomalous oxygen in density calculation = on")
    else:
        parts.append("Option to include anomalous oxygen in density calculation = off")
    # Drag coefficient source：选择量，按文档取值分支
    _v = _get(values, "Drag coefficient source")
    if _v is None:
        parts.append("Source of drag coefficient = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of drag coefficient = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source of drag coefficient = Port")
    else:
        parts.append("Source of drag coefficient = " + _one(_v))
    # Drag coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag coefficient")
    if _v in (None, ''):
        parts.append("Spacecraft coefficient of drag = 2.179")
    else:
        parts.append("Spacecraft coefficient of drag = " + _one(_v))
    # Drag area source：选择量，按文档取值分支
    _v = _get(values, "Drag area source")
    if _v is None:
        parts.append("Source of drag area = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of drag area = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source of drag area = Port")
    else:
        parts.append("Source of drag area = " + _one(_v))
    # Drag area：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag area")
    if _v in (None, ''):
        parts.append("Area to compute acceleration due to atmospheric drag = 1.0")
    else:
        parts.append("Area to compute acceleration due to atmospheric drag = " + _one(_v))
    # Ephemeris model：选择量，按文档取值分支
    _v = _get(values, "Ephemeris model")
    if _v is None:
        parts.append("Ephemeris model = DE405")
    elif _same(_v, "DE405"):
        parts.append("Ephemeris model = DE405")
    elif _same(_v, "DE421"):
        parts.append("Ephemeris model = DE421")
    elif _same(_v, "DE423"):
        parts.append("Ephemeris model = DE423")
    elif _same(_v, "DE430"):
        parts.append("Ephemeris model = DE430")
    elif _same(_v, "DE432t"):
        parts.append("Ephemeris model = DE432t")
    else:
        parts.append("Ephemeris model = " + _one(_v))
    # Limit ephemerides date range：开关量，if/else 分支
    _v = _get(values, "Limit ephemerides date range")
    if _v is None:
        parts.append("Option to enable start and end of range of ephemeris data = off")
    elif _on(_v):
        parts.append("Option to enable start and end of range of ephemeris data = on")
    else:
        parts.append("Option to enable start and end of range of ephemeris data = off")
    # Start date (JD)：选择量，按文档取值分支
    _v = _get(values, "Start date (JD)")
    if _v is None:
        parts.append("Start date of ephemerides date range juliandate(2020, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("Start date of ephemerides date range juliandate(2020, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("Start date of ephemerides date range juliandate(2020, 1 = Julian date")
    else:
        parts.append("Start date of ephemerides date range juliandate(2020, 1 = " + _one(_v))
    # End date (JD)：选择量，按文档取值分支
    _v = _get(values, "End date (JD)")
    if _v is None:
        parts.append("End date of ephemerides date range juliandate(2050, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("End date of ephemerides date range juliandate(2050, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("End date of ephemerides date range juliandate(2050, 1 = Julian date")
    else:
        parts.append("End date of ephemerides date range juliandate(2050, 1 = " + _one(_v))
    # Include third body gravity：开关量，if/else 分支
    _v = _get(values, "Include third body gravity")
    if _v is None:
        parts.append("Acceleration due to third body gravity = off")
    elif _on(_v):
        parts.append("Acceleration due to third body gravity = on")
    else:
        parts.append("Acceleration due to third body gravity = off")
    # Sun：开关量，if/else 分支
    _v = _get(values, "Sun")
    if _v is None:
        parts.append("Include gravitational acceleration due to Sun = on")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Sun = on")
    else:
        parts.append("Include gravitational acceleration due to Sun = off")
    # Sun gravity model：选择量，按文档取值分支
    _v = _get(values, "Sun gravity model")
    if _v is None:
        parts.append("Third body gravity model for Sun = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Third body gravity model for Sun = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Third body gravity model for Sun = Oblate ellipsoid (J2)")
    else:
        parts.append("Third body gravity model for Sun = " + _one(_v))
    # Mercury：开关量，if/else 分支
    _v = _get(values, "Mercury")
    if _v is None:
        parts.append("Include gravitational acceleration due to Mercury = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Mercury = on")
    else:
        parts.append("Include gravitational acceleration due to Mercury = off")
    # Mercury gravity model：选择量，按文档取值分支
    _v = _get(values, "Mercury gravity model")
    if _v is None:
        parts.append("Mercury gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Mercury gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Mercury gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Mercury gravity model = " + _one(_v))
    # Venus：开关量，if/else 分支
    _v = _get(values, "Venus")
    if _v is None:
        parts.append("Include gravitational acceleration due to Venus = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Venus = on")
    else:
        parts.append("Include gravitational acceleration due to Venus = off")
    # Venus gravity model：选择量，按文档取值分支
    _v = _get(values, "Venus gravity model")
    if _v is None:
        parts.append("Venus gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Venus gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Venus gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Venus gravity model = " + _one(_v))
    # Earth：开关量，if/else 分支
    _v = _get(values, "Earth")
    if _v is None:
        parts.append("Include gravitational acceleration due to Earth = on")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Earth = on")
    else:
        parts.append("Include gravitational acceleration due to Earth = off")
    # Earth gravity model：选择量，按文档取值分支
    _v = _get(values, "Earth gravity model")
    if _v is None:
        parts.append("Earth gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Earth gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Earth gravity model = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("Earth gravity model = Spherical harmonics")
    else:
        parts.append("Earth gravity model = " + _one(_v))
    # Moon：开关量，if/else 分支
    _v = _get(values, "Moon")
    if _v is None:
        parts.append("Include gravitational acceleration due to Moon = on")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Moon = on")
    else:
        parts.append("Include gravitational acceleration due to Moon = off")
    # Moon gravity model：选择量，按文档取值分支
    _v = _get(values, "Moon gravity model")
    if _v is None:
        parts.append("Moon gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Moon gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Moon gravity model = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("Moon gravity model = Spherical harmonics")
    else:
        parts.append("Moon gravity model = " + _one(_v))
    # Mars：开关量，if/else 分支
    _v = _get(values, "Mars")
    if _v is None:
        parts.append("Include gravitational acceleration due to Mars = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Mars = on")
    else:
        parts.append("Include gravitational acceleration due to Mars = off")
    # Mars gravity model：选择量，按文档取值分支
    _v = _get(values, "Mars gravity model")
    if _v is None:
        parts.append("Mars gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Mars gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Mars gravity model = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("Mars gravity model = Spherical harmonics")
    else:
        parts.append("Mars gravity model = " + _one(_v))
    # Jupiter：开关量，if/else 分支
    _v = _get(values, "Jupiter")
    if _v is None:
        parts.append("Include gravitational acceleration due to Jupiter = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Jupiter = on")
    else:
        parts.append("Include gravitational acceleration due to Jupiter = off")
    # Jupiter gravity model：选择量，按文档取值分支
    _v = _get(values, "Jupiter gravity model")
    if _v is None:
        parts.append("Jupiter gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Jupiter gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Jupiter gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Jupiter gravity model = " + _one(_v))
    # Saturn：开关量，if/else 分支
    _v = _get(values, "Saturn")
    if _v is None:
        parts.append("Include gravitational acceleration due to Saturn = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Saturn = on")
    else:
        parts.append("Include gravitational acceleration due to Saturn = off")
    # Saturn gravity model：选择量，按文档取值分支
    _v = _get(values, "Saturn gravity model")
    if _v is None:
        parts.append("Saturn gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Saturn gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Saturn gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Saturn gravity model = " + _one(_v))
    # Uranus：开关量，if/else 分支
    _v = _get(values, "Uranus")
    if _v is None:
        parts.append("Include gravitational acceleration due to Uranus = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Uranus = on")
    else:
        parts.append("Include gravitational acceleration due to Uranus = off")
    # Uranus gravity model：选择量，按文档取值分支
    _v = _get(values, "Uranus gravity model")
    if _v is None:
        parts.append("Uranus gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Uranus gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Uranus gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Uranus gravity model = " + _one(_v))
    # Neptune：开关量，if/else 分支
    _v = _get(values, "Neptune")
    if _v is None:
        parts.append("Include gravitational acceleration due to Neptune = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Neptune = on")
    else:
        parts.append("Include gravitational acceleration due to Neptune = off")
    # Neptune gravity model：选择量，按文档取值分支
    _v = _get(values, "Neptune gravity model")
    if _v is None:
        parts.append("Neptune gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Neptune gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Neptune gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Neptune gravity model = " + _one(_v))
    # Pluto：开关量，if/else 分支
    _v = _get(values, "Pluto")
    if _v is None:
        parts.append("Include gravitational acceleration due to Pluto = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Pluto = on")
    else:
        parts.append("Include gravitational acceleration due to Pluto = off")
    # Pluto gravity model：选择量，按文档取值分支
    _v = _get(values, "Pluto gravity model")
    if _v is None:
        parts.append("Pluto gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Pluto gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Pluto gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Pluto gravity model = " + _one(_v))
    # Custom：开关量，if/else 分支
    _v = _get(values, "Custom")
    if _v is None:
        parts.append("Include gravitational acceleration due to custom planet = off")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to custom planet = on")
    else:
        parts.append("Include gravitational acceleration due to custom planet = off")
    # Custom gravity model：选择量，按文档取值分支
    _v = _get(values, "Custom gravity model")
    if _v is None:
        parts.append("Custom gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Custom gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Custom gravity model = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("Custom gravity model = Spherical harmonics")
    else:
        parts.append("Custom gravity model = " + _one(_v))
    # Gravitational parameter (m^3/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational parameter (m^3/s^2)")
    if _v in (None, ''):
        parts.append("Custom gravitational acceleration = 42.828314258067e12")
    else:
        parts.append("Custom gravitational acceleration = " + _one(_v))
    # Include solar radiation pressure (SRP)：开关量，if/else 分支
    _v = _get(values, "Include solar radiation pressure (SRP)")
    if _v is None:
        parts.append("Acceleration due to solar radiation pressure = off")
    elif _on(_v):
        parts.append("Acceleration due to solar radiation pressure = on")
    else:
        parts.append("Acceleration due to solar radiation pressure = off")
    # Eclipse fraction source：选择量，按文档取值分支
    _v = _get(values, "Eclipse fraction source")
    if _v is None:
        parts.append("Source of eclipse fraction = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of eclipse fraction = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source of eclipse fraction = Port")
    else:
        parts.append("Source of eclipse fraction = " + _one(_v))
    # Shadow model：选择量，按文档取值分支
    _v = _get(values, "Shadow model")
    if _v is None:
        parts.append("Shadow model = Dual cone")
    elif _same(_v, "Dual cone"):
        parts.append("Shadow model = Dual cone")
    elif _same(_v, "Cylindrical"):
        parts.append("Shadow model = Cylindrical")
    else:
        parts.append("Shadow model = " + _one(_v))
    # Include Earth：开关量，if/else 分支
    _v = _get(values, "Include Earth")
    if _v is None:
        parts.append("Option to include Earth = on")
    elif _on(_v):
        parts.append("Option to include Earth = on")
    else:
        parts.append("Option to include Earth = off")
    # Include Moon：开关量，if/else 分支
    _v = _get(values, "Include Moon")
    if _v is None:
        parts.append("Option to include Moon = on")
    elif _on(_v):
        parts.append("Option to include Moon = on")
    else:
        parts.append("Option to include Moon = off")
    # Reflectivity coefficient source：选择量，按文档取值分支
    _v = _get(values, "Reflectivity coefficient source")
    if _v is None:
        parts.append("Source for spacecraft coefficient of reflectivity = 'Dialog'")
    elif _same(_v, "'Dialog'"):
        parts.append("Source for spacecraft coefficient of reflectivity = 'Dialog'")
    elif _same(_v, "'Port'"):
        parts.append("Source for spacecraft coefficient of reflectivity = 'Port'")
    else:
        parts.append("Source for spacecraft coefficient of reflectivity = " + _one(_v))
    # Reflectivity coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Reflectivity coefficient")
    if _v in (None, ''):
        parts.append("Spacecraft coefficient of reflectivity = 1.8")
    else:
        parts.append("Spacecraft coefficient of reflectivity = " + _one(_v))
    # SRP area source：选择量，按文档取值分支
    _v = _get(values, "SRP area source")
    if _v is None:
        parts.append("Source for spacecraft solar radiation pressure area = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source for spacecraft solar radiation pressure area = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source for spacecraft solar radiation pressure area = Port")
    else:
        parts.append("Source for spacecraft solar radiation pressure area = " + _one(_v))
    # SRP area：要填值或数据，取实例值或占位符
    _v = _get(values, "SRP area")
    if _v in (None, ''):
        parts.append("Cross section area of the spacecraft seen by the = Sun 1.0")
    else:
        parts.append("Cross section area of the spacecraft seen by the = " + _one(_v))
    # Solar flux pressure (W*s/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Solar flux pressure (W*s/m^3)")
    if _v in (None, ''):
        parts.append("Spacecraft solar flux pressure = 4.5344321e-6")
    else:
        parts.append("Spacecraft solar flux pressure = " + _one(_v))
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

