# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Line_of_Sight_Access.md
"""块描述：LineOfSightAccess（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LineOfSightAccess"
TITLE = "Line of Sight Access"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Line_of_Sight_Access.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Determine line of sight (LOS) access between one or more source positions and one or more target positions"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Line of Sight Access block determines whether line of sight (LOS) access exists from one or more source positions to one or more target positions at the current time step."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("T JD", "input", "Julian date scalar"),
    ("T0 JD", "input", "Julian date epoch scalar"),
    ("ΔT JD", "input", "Elapsed Julian time with respect to T0 JD scalar"),
    ("Src position", "input", "Source position 3-element vector | 4-element vector | M -by-3 array | M -by-4 array"),
    ("Src attitude", "input", "Source attitude 3-element vector | M -by-3 array"),
    ("Src FOV orientation", "input", "Source field of view orientation 4-element vector | 3-element vector"),
    ("Tgt position", "input", "Target position 3-element vector | M -by-3 array"),
    ("Tgt attitude", "input", "Target attitude 3-element vector | M -by-3 array"),
    ("Tgt FOV orientation", "input", "Target field of view orientation 4-element vector | 3-element vector"),
    ("R ss bary, cb", "input", "Custom central body position 3-by-1 array"),
    ("φθψ", "input", "Moon libration angles 3-element vector"),
    ("Access", "output", "Total combined line of sight access status 0 (false) | 1 (true)"),
    ("Access source CB", "output", "Line of sight access status for source central body 0 (false) | 1 (true)"),
    ("Access Earth/Moon", "output", "Line of sight access status for Earth or Moon 0 (false) | 1 (true)"),
    ("Access target CB", "output", "Line of sight access status for target central body 0 (false) | 1 (true)"),
    ("Access Src FOV", "output", "Status of line of sight access from source to target for source field of view 0 (false) | 1 (true)"),
    ("Access Tgt FOV", "output", "Status of line of sight access from source to target for the target field of view 0 (false) | 1 (true)"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Parameter and port units Metric", "choice", "(m)"),
    ("Time source", "Time source", "Time source method", "choice", "Dialog"),
    ("Start date/time (JD)", "Start date/time (JD)", "Initial start date and time for simulation juliandate(2020, 1", "value", "1)"),
    ("Access calculation type", "Access calculation type", "Method to control access type", "choice", "Cumulative"),
    ("Output access status for each occulting body", "Output access status for each occulting body", "Output access status for each occulting body", "toggle", "off"),
    ("Ephemeris model", "Ephemeris model", "Ephemeris model", "choice", "DE405"),
    ("Limit ephemerides date range", "Limit ephemerides date range", "Option to enable start and end of range of ephemeris data", "toggle", "on"),
    ("Start date (JD)", "Start date (JD)", "Start date of ephemerides date range juliandate(2020, 1", "choice", "1)"),
    ("End date (JD)", "End date (JD)", "End date of ephemerides date range juliandate(2035, 1", "choice", "1)"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "Warning"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Enable zero-crossing detection", "toggle", "off"),
    ("Central body", "Central body", "Celestial central body for source position", "value", "Earth"),
    ("Include Moon", "Include Moon", "Option to include Moon", "toggle", "off"),
    ("Include Earth", "Include Earth", "Option to include Earth", "toggle", "off"),
    ("Position coordinate frame", "Position coordinate frame", "Position coordinate frame", "choice", "ICRF"),
    ("Minimum elevation angle (deg)", "Minimum elevation angle (deg)", "Minimum elevation angle", "value", "0"),
    ("Input Moon libration angles", "Input Moon libration angles", "Moon libration", "toggle", "off"),
    ("Use Earth orientation parameters (EOPs)", "Use Earth orientation parameters (EOPs)", "Option to use Earth orientation parameters", "toggle", "on"),
    ("IERS EOP data file", "IERS EOP data file", "Earth orientation data", "choice", "aeroiersdata.mat"),
    ("Equatorial radius", "Equatorial radius", "Custom equatorial radius", "value", "3.3962e6"),
    ("Use field of view (FOV)", "Use field of view (FOV)", "Option to specify field of view", "toggle", "off"),
    ("FOV half angle (deg)", "FOV half angle (deg)", "Field of view half angle", "value", "22.5"),
    ("Attitude representation", "Attitude representation", "Attitude representation", "choice", "Quaternion"),
    ("FOV orientation source", "FOV orientation source", "Field of view orientation source method", "choice", "Dialog"),
    ("FOV orientation", "FOV orientation", "Field of view orientation 4-element", "value", None),
    ("Attitude reference coordinate frame", "Attitude reference coordinate frame", "Attitude reference coordinate frame", "choice", "ICRF"),
    ("Angle rotation order", "Angle rotation order", "Angle rotation order", "value", "ZYX"),
    ("Use same central body as Source", "Use same central body as Source", "Option to use same central body as specified for source body", "toggle", "on"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Parameter and port units Metric = (m)")
    elif _same(_v, "(m)"):
        parts.append("Parameter and port units Metric = (m)")
    elif _same(_v, "Metric (km)"):
        parts.append("Parameter and port units Metric = Metric (km)")
    elif _same(_v, "English (ft)"):
        parts.append("Parameter and port units Metric = English (ft)")
    elif _same(_v, "English (M)"):
        parts.append("Parameter and port units Metric = English (M)")
    else:
        parts.append("Parameter and port units Metric = " + _one(_v))
    # Time source：选择量，按文档取值分支
    _v = _get(values, "Time source")
    if _v is None:
        parts.append("Time source method = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Time source method = Dialog")
    elif _same(_v, "Port (Julian date)"):
        parts.append("Time source method = Port (Julian date)")
    elif _same(_v, "Port (T0 and elapsed Julian time)"):
        parts.append("Time source method = Port (T0 and elapsed Julian time)")
    else:
        parts.append("Time source method = " + _one(_v))
    # Start date/time (JD)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start date/time (JD)")
    if _v in (None, ''):
        parts.append("Initial start date and time for simulation juliandate(2020, 1 = 1)")
    else:
        parts.append("Initial start date and time for simulation juliandate(2020, 1 = " + _one(_v))
    # Access calculation type：选择量，按文档取值分支
    _v = _get(values, "Access calculation type")
    if _v is None:
        parts.append("Method to control access type = Cumulative")
    elif _same(_v, "Cumulative"):
        parts.append("Method to control access type = Cumulative")
    elif _same(_v, "Element-wise"):
        parts.append("Method to control access type = Element-wise")
    else:
        parts.append("Method to control access type = " + _one(_v))
    # Output access status for each occulting body：开关量，if/else 分支
    _v = _get(values, "Output access status for each occulting body")
    if _v is None:
        parts.append("Output access status for each occulting body = off")
    elif _on(_v):
        parts.append("Output access status for each occulting body = on")
    else:
        parts.append("Output access status for each occulting body = off")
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
        parts.append("Option to enable start and end of range of ephemeris data = on")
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
        parts.append("End date of ephemerides date range juliandate(2035, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("End date of ephemerides date range juliandate(2035, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("End date of ephemerides date range juliandate(2035, 1 = Julian date")
    else:
        parts.append("End date of ephemerides date range juliandate(2035, 1 = " + _one(_v))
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
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Enable zero-crossing detection = off")
    elif _on(_v):
        parts.append("Enable zero-crossing detection = on")
    else:
        parts.append("Enable zero-crossing detection = off")
    # Central body：要填值或数据，取实例值或占位符
    _v = _get(values, "Central body")
    if _v in (None, ''):
        parts.append("Celestial central body for source position = Earth")
    else:
        parts.append("Celestial central body for source position = " + _one(_v))
    # Include Moon：开关量，if/else 分支
    _v = _get(values, "Include Moon")
    if _v is None:
        parts.append("Option to include Moon = off")
    elif _on(_v):
        parts.append("Option to include Moon = on")
    else:
        parts.append("Option to include Moon = off")
    # Include Earth：开关量，if/else 分支
    _v = _get(values, "Include Earth")
    if _v is None:
        parts.append("Option to include Earth = off")
    elif _on(_v):
        parts.append("Option to include Earth = on")
    else:
        parts.append("Option to include Earth = off")
    # Position coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Position coordinate frame")
    if _v is None:
        parts.append("Position coordinate frame = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Position coordinate frame = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Position coordinate frame = Fixed-frame")
    elif _same(_v, "Latitude, Longitude, Altitude"):
        parts.append("Position coordinate frame = Latitude, Longitude, Altitude")
    else:
        parts.append("Position coordinate frame = " + _one(_v))
    # Minimum elevation angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum elevation angle (deg)")
    if _v in (None, ''):
        parts.append("Minimum elevation angle = 0")
    else:
        parts.append("Minimum elevation angle = " + _one(_v))
    # Input Moon libration angles：开关量，if/else 分支
    _v = _get(values, "Input Moon libration angles")
    if _v is None:
        parts.append("Moon libration = off")
    elif _on(_v):
        parts.append("Moon libration = on")
    else:
        parts.append("Moon libration = off")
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
    # Equatorial radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius")
    if _v in (None, ''):
        parts.append("Custom equatorial radius = 3.3962e6")
    else:
        parts.append("Custom equatorial radius = " + _one(_v))
    # Use field of view (FOV)：开关量，if/else 分支
    _v = _get(values, "Use field of view (FOV)")
    if _v is None:
        parts.append("Option to specify field of view = off")
    elif _on(_v):
        parts.append("Option to specify field of view = on")
    else:
        parts.append("Option to specify field of view = off")
    # FOV half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "FOV half angle (deg)")
    if _v in (None, ''):
        parts.append("Field of view half angle = 22.5")
    else:
        parts.append("Field of view half angle = " + _one(_v))
    # Attitude representation：选择量，按文档取值分支
    _v = _get(values, "Attitude representation")
    if _v is None:
        parts.append("Attitude representation = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("Attitude representation = Quaternion")
    elif _same(_v, "Euler angles"):
        parts.append("Attitude representation = Euler angles")
    else:
        parts.append("Attitude representation = " + _one(_v))
    # FOV orientation source：选择量，按文档取值分支
    _v = _get(values, "FOV orientation source")
    if _v is None:
        parts.append("Field of view orientation source method = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Field of view orientation source method = Dialog")
    elif _same(_v, "Port"):
        parts.append("Field of view orientation source method = Port")
    else:
        parts.append("Field of view orientation source method = " + _one(_v))
    # FOV orientation：要填值或数据，取实例值或占位符
    _v = _get(values, "FOV orientation")
    if _v not in (None, ''):
        parts.append("Field of view orientation 4-element = " + _one(_v))
    # Attitude reference coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Attitude reference coordinate frame")
    if _v is None:
        parts.append("Attitude reference coordinate frame = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Attitude reference coordinate frame = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Attitude reference coordinate frame = Fixed-frame")
    elif _same(_v, "NED"):
        parts.append("Attitude reference coordinate frame = NED")
    else:
        parts.append("Attitude reference coordinate frame = " + _one(_v))
    # Angle rotation order：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle rotation order")
    if _v in (None, ''):
        parts.append("Angle rotation order = ZYX")
    else:
        parts.append("Angle rotation order = " + _one(_v))
    # Use same central body as Source：开关量，if/else 分支
    _v = _get(values, "Use same central body as Source")
    if _v is None:
        parts.append("Option to use same central body as specified for source body = on")
    elif _on(_v):
        parts.append("Option to use same central body as specified for source body = on")
    else:
        parts.append("Option to use same central body as specified for source body = off")

