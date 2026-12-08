# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Custom_Pointing.md
"""块描述：CubeSat Vehicle（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CubeSat Vehicle"
TITLE = "CubeSat Vehicle (Custom Pointing)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Custom_Pointing.md",
    "Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Nadir_Pointing.md",
    "Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Sun_Tracking.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model CubeSat vehicle whose primary alignment vector points towards center of Earth"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CubeSat Vehicle blocks model CubeSat vehicles to provide a high level mission planning/rapid prototyping option to quickly model and propagate satellite orbits, one satellite at a time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A ECEF (m/s 2 )", "input", "Vehicle accelerations vector of size 3"),
    ("1st Alignment Body", "input", "Primary alignment vector three-element vector"),
    ("1st Constraint ECI", "input", "Primary constraint vector three-element vector"),
    ("1st Alignment Body", "input", "Primary alignment vector three-element vector"),
    ("1st Constraint ECI", "input", "Primary constraint vector three-element vector"),
    ("2nd Alignment Body", "input", "Secondary alignment vector three-element vector"),
    ("2nd Constraint ECI", "input", "Secondary constraint vector three-element vector"),
    ("X ECEF", "output", "CubeSat position three-element vector"),
    ("V ECEF", "output", "Velocity components 3-by-1 array"),
    ("q ECI2Body", "output", "Quaternion rotation 4-by-1 array"),
    ("q ECEF2Body", "output", "Quaternion array 4-by-1 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Start date [Julian date]", "Start date [Julian date]", "Initial start date of simulation", "choice", "2458488"),
    ("Input method", "Input method", "Initial vehicle Keplerian Orbital", "choice", "Elements"),
    ("Epoch of ECI frame [Julian date]", "Epoch of ECI frame [Julian date]", "Epoch of", "choice", "ECI frame 2451545"),
    ("Semi-major axis [m]", "Semi-major axis [m]", "CubeSat semi-major axis", "choice", "6878137"),
    ("Eccentricity", "Eccentricity", "Orbital eccentricity", "choice", "0"),
    ("Inclination [deg]", "Inclination [deg]", "Tilt angle of", "choice", "CubeSat orbital plane 0"),
    ("Right ascension of the ascending node [deg]", "Right ascension of the ascending node [deg]", "Angular distance in equatorial plane", "choice", "0"),
    ("Argument of periapsis [deg]", "Argument of periapsis [deg]", "Angle from", "choice", "CubeSat body ascending node to periapsis 0"),
    ("True anomaly [deg]", "True anomaly [deg]", "Angle between periapsis and current position of", "choice", "CubeSat 0"),
    ("True longitude [deg] (circular equatorial)", "True longitude [deg] (circular equatorial)", "Angle between x -axis of periapsis and position of", "value", None),
    ("Argument of latitude [deg] (circular inclined)", "Argument of latitude [deg] (circular inclined)", "Angle between ascending node and satellite position vector", "choice", "0"),
    ("Longitude of periapsis [deg] (elliptical equatorial)", "Longitude of periapsis [deg] (elliptical equatorial)", "Angle between x -axis of periapsis and eccentricity vector", "choice", "0"),
    ("ECI position vector [m]", "ECI position vector [m]", "Cartesian position vector", "value", "[0 0 0]"),
    ("ECI velocity vector [m/s]", "ECI velocity vector [m/s]", "Cartesian velocity vector", "value", "[0 0 0]"),
    ("ECEF position vector [m]", "ECEF position vector [m]", "Cartesian position vector", "value", "[0 0 0]"),
    ("ECEF velocity vector [m/s]", "ECEF velocity vector [m/s]", "Cartesian velocity vector", "value", "[0 0 0]"),
    ("Geodetic latitude, longitude, altitude [deg, deg, m]", "Geodetic latitude, longitude, altitude [deg, deg, m]", "Geodetic latitude and longitude, and altitude", "value", "[0 0 0]"),
    ("NED velocity vector [m/s]", "NED velocity vector [m/s]", "Body velocity", "value", "[0 0 0]"),
    ("Initial Euler angles (roll, pitch, yaw) [deg]", "Initial Euler angles (roll, pitch, yaw) [deg]", "Initial Euler rotation angles", "value", "[0 0 0]"),
    ("Initial body angular rates [deg/s]", "Initial body angular rates [deg/s]", "Initial angular rates", "value", "[0 0 -0.05168]"),
    ("Pointing mode", "Pointing mode", "CubeSat vehicle pointing mode Earth", "choice", "(Nadir) Pointing"),
    ("Primary alignment vector (Body wrt B CM )", "Primary alignment vector (Body wrt B CM )", "Primary alignment vector", "choice", "Dialog"),
    ("Secondary alignment vector (Body wrt B CM )", "Secondary alignment vector (Body wrt B CM )", "Secondary alignment vector", "choice", "Dialog"),
    ("Constraint coordinate system", "Constraint coordinate system", "Constraint coordinate system ECI", "choice", "Axes"),
    ("Primary constraint vector (wrt B CM )", "Primary constraint vector (wrt B CM )", "Primary constraint vector", "choice", "Dialog"),
    ("Secondary constraint vector (wrt B CM )", "Secondary constraint vector (wrt B CM )", "Secondary constraint vector", "choice", "Dialog"),
    ("Analysis run time source", "Analysis run time source", "Source of run time for mission analysis live script", "choice", "Dialog"),
    ("Run time [sec]", "Run time [sec]", "Run time for mission analysis live script", "value", "6*60*60"),
    ("Ground station geodetic latitude, longitude [deg, deg]", "Ground station geodetic latitude, longitude [deg, deg]", "Ground station location", "value", "[42, -71]"),
    ("Run TOI analysis", "Run TOI analysis", "Enable time of interest mission analysis", "toggle", "on"),
    ("Time of interest [Julian date]", "Time of interest [Julian date]", "Time of interest for mission analysis live script", "value", "[]"),
    ("Camera field-of-view (FOV) half angle (deg)", "Camera field-of-view (FOV) half angle (deg)", "Half angle of field of view", "value", "55"),
    ("Live script file name", "Live script file name", "File name for mission analysis live script report blank", "choice", "entry"),
    ("Create Live Script Report", "Create Live Script Report", "Analyze mission and create live script report button", "action", None),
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
    # Start date [Julian date]：选择量，按文档取值分支
    _v = _get(values, "Start date [Julian date]")
    if _v is None:
        parts.append("Initial start date of simulation = 2458488")
    elif _same(_v, "2458488"):
        parts.append("Initial start date of simulation = 2458488")
    elif _same(_v, "Julian date"):
        parts.append("Initial start date of simulation = Julian date")
    else:
        parts.append("Initial start date of simulation = " + _one(_v))
    # Input method：选择量，按文档取值分支
    _v = _get(values, "Input method")
    if _v is None:
        parts.append("Initial vehicle Keplerian Orbital = Elements")
    elif _same(_v, "Elements"):
        parts.append("Initial vehicle Keplerian Orbital = Elements")
    elif _same(_v, "ECI Position and Velocity"):
        parts.append("Initial vehicle Keplerian Orbital = ECI Position and Velocity")
    elif _same(_v, "ECEF Position and Velocity"):
        parts.append("Initial vehicle Keplerian Orbital = ECEF Position and Velocity")
    elif _same(_v, "Geodetic LatLonAlt and Velocity in NED"):
        parts.append("Initial vehicle Keplerian Orbital = Geodetic LatLonAlt and Velocity in NED")
    else:
        parts.append("Initial vehicle Keplerian Orbital = " + _one(_v))
    # Epoch of ECI frame [Julian date]：选择量，按文档取值分支
    _v = _get(values, "Epoch of ECI frame [Julian date]")
    if _v is None:
        parts.append("Epoch of = ECI frame 2451545")
    elif _same(_v, "ECI frame 2451545"):
        parts.append("Epoch of = ECI frame 2451545")
    elif _same(_v, "Julian date"):
        parts.append("Epoch of = Julian date")
    else:
        parts.append("Epoch of = " + _one(_v))
    # Semi-major axis [m]：选择量，按文档取值分支
    _v = _get(values, "Semi-major axis [m]")
    if _v is None:
        parts.append("CubeSat semi-major axis = 6878137")
    elif _same(_v, "6878137"):
        parts.append("CubeSat semi-major axis = 6878137")
    elif _same(_v, "axis in meters"):
        parts.append("CubeSat semi-major axis = axis in meters")
    else:
        parts.append("CubeSat semi-major axis = " + _one(_v))
    # Eccentricity：选择量，按文档取值分支
    _v = _get(values, "Eccentricity")
    if _v is None:
        parts.append("Orbital eccentricity = 0")
    elif _same(_v, "0"):
        parts.append("Orbital eccentricity = 0")
    elif _same(_v, "eccentricity greater than or equal to 0"):
        parts.append("Orbital eccentricity = eccentricity greater than or equal to 0")
    else:
        parts.append("Orbital eccentricity = " + _one(_v))
    # Inclination [deg]：选择量，按文档取值分支
    _v = _get(values, "Inclination [deg]")
    if _v is None:
        parts.append("Tilt angle of = CubeSat orbital plane 0")
    elif _same(_v, "CubeSat orbital plane 0"):
        parts.append("Tilt angle of = CubeSat orbital plane 0")
    elif _same(_v, "degrees between 0 and 180"):
        parts.append("Tilt angle of = degrees between 0 and 180")
    else:
        parts.append("Tilt angle of = " + _one(_v))
    # Right ascension of the ascending node [deg]：选择量，按文档取值分支
    _v = _get(values, "Right ascension of the ascending node [deg]")
    if _v is None:
        parts.append("Angular distance in equatorial plane = 0")
    elif _same(_v, "0"):
        parts.append("Angular distance in equatorial plane = 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("Angular distance in equatorial plane = degrees between 0 and 360")
    else:
        parts.append("Angular distance in equatorial plane = " + _one(_v))
    # Argument of periapsis [deg]：选择量，按文档取值分支
    _v = _get(values, "Argument of periapsis [deg]")
    if _v is None:
        parts.append("Angle from = CubeSat body ascending node to periapsis 0")
    elif _same(_v, "CubeSat body ascending node to periapsis 0"):
        parts.append("Angle from = CubeSat body ascending node to periapsis 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("Angle from = degrees between 0 and 360")
    else:
        parts.append("Angle from = " + _one(_v))
    # True anomaly [deg]：选择量，按文档取值分支
    _v = _get(values, "True anomaly [deg]")
    if _v is None:
        parts.append("Angle between periapsis and current position of = CubeSat 0")
    elif _same(_v, "CubeSat 0"):
        parts.append("Angle between periapsis and current position of = CubeSat 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("Angle between periapsis and current position of = degrees between 0 and 360")
    else:
        parts.append("Angle between periapsis and current position of = " + _one(_v))
    # True longitude [deg] (circular equatorial)：要填值或数据，取实例值或占位符
    _v = _get(values, "True longitude [deg] (circular equatorial)")
    if _v not in (None, ''):
        parts.append("Angle between x -axis of periapsis and position of = " + _one(_v))
    # Argument of latitude [deg] (circular inclined)：选择量，按文档取值分支
    _v = _get(values, "Argument of latitude [deg] (circular inclined)")
    if _v is None:
        parts.append("Angle between ascending node and satellite position vector = 0")
    elif _same(_v, "0"):
        parts.append("Angle between ascending node and satellite position vector = 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("Angle between ascending node and satellite position vector = degrees between 0 and 360")
    else:
        parts.append("Angle between ascending node and satellite position vector = " + _one(_v))
    # Longitude of periapsis [deg] (elliptical equatorial)：选择量，按文档取值分支
    _v = _get(values, "Longitude of periapsis [deg] (elliptical equatorial)")
    if _v is None:
        parts.append("Angle between x -axis of periapsis and eccentricity vector = 0")
    elif _same(_v, "0"):
        parts.append("Angle between x -axis of periapsis and eccentricity vector = 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("Angle between x -axis of periapsis and eccentricity vector = degrees between 0 and 360")
    else:
        parts.append("Angle between x -axis of periapsis and eccentricity vector = " + _one(_v))
    # ECI position vector [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECI position vector [m]")
    if _v in (None, ''):
        parts.append("Cartesian position vector = [0 0 0]")
    else:
        parts.append("Cartesian position vector = " + _one(_v))
    # ECI velocity vector [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECI velocity vector [m/s]")
    if _v in (None, ''):
        parts.append("Cartesian velocity vector = [0 0 0]")
    else:
        parts.append("Cartesian velocity vector = " + _one(_v))
    # ECEF position vector [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECEF position vector [m]")
    if _v in (None, ''):
        parts.append("Cartesian position vector = [0 0 0]")
    else:
        parts.append("Cartesian position vector = " + _one(_v))
    # ECEF velocity vector [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECEF velocity vector [m/s]")
    if _v in (None, ''):
        parts.append("Cartesian velocity vector = [0 0 0]")
    else:
        parts.append("Cartesian velocity vector = " + _one(_v))
    # Geodetic latitude, longitude, altitude [deg, deg, m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Geodetic latitude, longitude, altitude [deg, deg, m]")
    if _v in (None, ''):
        parts.append("Geodetic latitude and longitude, and altitude = [0 0 0]")
    else:
        parts.append("Geodetic latitude and longitude, and altitude = " + _one(_v))
    # NED velocity vector [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "NED velocity vector [m/s]")
    if _v in (None, ''):
        parts.append("Body velocity = [0 0 0]")
    else:
        parts.append("Body velocity = " + _one(_v))
    # Initial Euler angles (roll, pitch, yaw) [deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Euler angles (roll, pitch, yaw) [deg]")
    if _v in (None, ''):
        parts.append("Initial Euler rotation angles = [0 0 0]")
    else:
        parts.append("Initial Euler rotation angles = " + _one(_v))
    # Initial body angular rates [deg/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body angular rates [deg/s]")
    if _v in (None, ''):
        parts.append("Initial angular rates = [0 0 -0.05168]")
    else:
        parts.append("Initial angular rates = " + _one(_v))
    # Pointing mode：选择量，按文档取值分支
    _v = _get(values, "Pointing mode")
    if _v is None:
        parts.append("CubeSat vehicle pointing mode Earth = (Nadir) Pointing")
    elif _same(_v, "(Nadir) Pointing"):
        parts.append("CubeSat vehicle pointing mode Earth = (Nadir) Pointing")
    elif _same(_v, "Sun Tracking"):
        parts.append("CubeSat vehicle pointing mode Earth = Sun Tracking")
    elif _same(_v, "Custom Pointing"):
        parts.append("CubeSat vehicle pointing mode Earth = Custom Pointing")
    elif _same(_v, "Standby (Off)"):
        parts.append("CubeSat vehicle pointing mode Earth = Standby (Off)")
    else:
        parts.append("CubeSat vehicle pointing mode Earth = " + _one(_v))
    # Primary alignment vector (Body wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Primary alignment vector (Body wrt B CM )")
    if _v is None:
        parts.append("Primary alignment vector = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Primary alignment vector = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Primary alignment vector = Input port")
    else:
        parts.append("Primary alignment vector = " + _one(_v))
    # Secondary alignment vector (Body wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Secondary alignment vector (Body wrt B CM )")
    if _v is None:
        parts.append("Secondary alignment vector = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Secondary alignment vector = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Secondary alignment vector = Input port")
    else:
        parts.append("Secondary alignment vector = " + _one(_v))
    # Constraint coordinate system：选择量，按文档取值分支
    _v = _get(values, "Constraint coordinate system")
    if _v is None:
        parts.append("Constraint coordinate system ECI = Axes")
    elif _same(_v, "Axes"):
        parts.append("Constraint coordinate system ECI = Axes")
    elif _same(_v, "ECEF Axes"):
        parts.append("Constraint coordinate system ECI = ECEF Axes")
    elif _same(_v, "NED Axes"):
        parts.append("Constraint coordinate system ECI = NED Axes")
    elif _same(_v, "Body-Fixed Axes"):
        parts.append("Constraint coordinate system ECI = Body-Fixed Axes")
    else:
        parts.append("Constraint coordinate system ECI = " + _one(_v))
    # Primary constraint vector (wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Primary constraint vector (wrt B CM )")
    if _v is None:
        parts.append("Primary constraint vector = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Primary constraint vector = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Primary constraint vector = Input port")
    else:
        parts.append("Primary constraint vector = " + _one(_v))
    # Secondary constraint vector (wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Secondary constraint vector (wrt B CM )")
    if _v is None:
        parts.append("Secondary constraint vector = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Secondary constraint vector = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Secondary constraint vector = Input port")
    else:
        parts.append("Secondary constraint vector = " + _one(_v))
    # Analysis run time source：选择量，按文档取值分支
    _v = _get(values, "Analysis run time source")
    if _v is None:
        parts.append("Source of run time for mission analysis live script = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of run time for mission analysis live script = Dialog")
    elif _same(_v, "Model Stop Time"):
        parts.append("Source of run time for mission analysis live script = Model Stop Time")
    else:
        parts.append("Source of run time for mission analysis live script = " + _one(_v))
    # Run time [sec]：要填值或数据，取实例值或占位符
    _v = _get(values, "Run time [sec]")
    if _v in (None, ''):
        parts.append("Run time for mission analysis live script = 6*60*60")
    else:
        parts.append("Run time for mission analysis live script = " + _one(_v))
    # Ground station geodetic latitude, longitude [deg, deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground station geodetic latitude, longitude [deg, deg]")
    if _v in (None, ''):
        parts.append("Ground station location = [42, -71]")
    else:
        parts.append("Ground station location = " + _one(_v))
    # Run TOI analysis：开关量，if/else 分支
    _v = _get(values, "Run TOI analysis")
    if _v is None:
        parts.append("Enable time of interest mission analysis = on")
    elif _on(_v):
        parts.append("Enable time of interest mission analysis = on")
    else:
        parts.append("Enable time of interest mission analysis = off")
    # Time of interest [Julian date]：要填值或数据，取实例值或占位符
    _v = _get(values, "Time of interest [Julian date]")
    if _v in (None, ''):
        parts.append("Time of interest for mission analysis live script = []")
    else:
        parts.append("Time of interest for mission analysis live script = " + _one(_v))
    # Camera field-of-view (FOV) half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Camera field-of-view (FOV) half angle (deg)")
    if _v in (None, ''):
        parts.append("Half angle of field of view = 55")
    else:
        parts.append("Half angle of field of view = " + _one(_v))
    # Live script file name：选择量，按文档取值分支
    _v = _get(values, "Live script file name")
    if _v is None:
        parts.append("File name for mission analysis live script report blank = entry")
    elif _same(_v, "entry"):
        parts.append("File name for mission analysis live script report blank = entry")
    elif _same(_v, "live script file name"):
        parts.append("File name for mission analysis live script report blank = live script file name")
    else:
        parts.append("File name for mission analysis live script report blank = " + _one(_v))
    # Create Live Script Report：按钮型，只有帮助说明
    parts.append("Analyze mission and create live script report")

