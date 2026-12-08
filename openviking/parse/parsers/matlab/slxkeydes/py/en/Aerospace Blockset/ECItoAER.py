# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Utilities/Axes Transformations/ECI_Position_to_AER.md
"""块描述：ECItoAER（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ECItoAER"
TITLE = "ECI Position to AER"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Utilities/Axes Transformations/ECI_Position_to_AER.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Convert Earth-centered inertial (ECI) coordinates to azimuth coordinates"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The ECI Position to AER block converts Earth-centered inertial (ECI) position coordinates to azimuth, elevation, and slant-range coordinates (AER), based on the geodetic position (latitude, longitude, and altitude)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X i", "input", "Position 3-by-1 element vector"),
    ("ΔUT1", "input", "Difference between UTC and Universal Time scalar"),
    ("ΔAT", "input", "Difference between International Atomic Time and UTC scalar"),
    ("[xp,yp]", "input", "Polar displacement of Earth 1-by-2 array"),
    ("Port_5", "input", "Adjustment based on reduction method 1-by-2 array"),
    ("Port_6", "input", "Time increment source scalar"),
    ("AER", "output", "Azimuth, elevation, and slant range 3-by-1 element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Reduction", "Reduction", "Reduction method", "choice", "IAU-76/FK5"),
    ("Year", "Year", "Year", "choice", "2014"),
    ("Month", "Month", "Month", "value", "January"),
    ("Day", "Day", "Day", "value", "1"),
    ("Hour", "Hour", "Hour", "choice", "0"),
    ("Minutes", "Minutes", "Minutes", "choice", "0"),
    ("Seconds", "Seconds", "Seconds 0", "value", None),
    ("Time increment", "Time increment", "Time increment", "choice", "None"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "None"),
    ("Higher accuracy parameters", "Higher accuracy parameters", "Enable higher accuracy parameters", "toggle", "on"),
    ("Units", "Units", "Units Metric", "choice", "(MKS)"),
    ("Earth model", "Earth model", "Earth model", "choice", "Custom"),
    ("Flattening", "Flattening", "Flattening of planet", "value", "1/298.257223563"),
    ("Equatorial radius", "Equatorial radius", "Radius of planet at equator", "value", "6378137"),
    ("Initial geodetic latitude and longitude [deg]", "Initial geodetic latitude and longitude [deg]", "Initial geodetic latitude and longitude", "value", "[0 0]"),
    ("Angular direction of the local reference system (degrees clockwise from north)", "Angular direction of the local reference system (degrees clockwise from north)", "Angular direction", "value", "0"),
    ("Reference height", "Reference height", "Reference height", "value", "0"),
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
    # Reduction：选择量，按文档取值分支
    _v = _get(values, "Reduction")
    if _v is None:
        parts.append("Reduction method = IAU-76/FK5")
    elif _same(_v, "IAU-76/FK5"):
        parts.append("Reduction method = IAU-76/FK5")
    elif _same(_v, "IAU-2000/2006"):
        parts.append("Reduction method = IAU-2000/2006")
    else:
        parts.append("Reduction method = " + _one(_v))
    # Year：选择量，按文档取值分支
    _v = _get(values, "Year")
    if _v is None:
        parts.append("Year = 2014")
    elif _same(_v, "2014"):
        parts.append("Year = 2014")
    elif _same(_v, "double, whole number, greater than 1"):
        parts.append("Year = double, whole number, greater than 1")
    else:
        parts.append("Year = " + _one(_v))
    # Month：要填值或数据，取实例值或占位符
    _v = _get(values, "Month")
    if _v in (None, ''):
        parts.append("Month = January")
    else:
        parts.append("Month = " + _one(_v))
    # Day：要填值或数据，取实例值或占位符
    _v = _get(values, "Day")
    if _v in (None, ''):
        parts.append("Day = 1")
    else:
        parts.append("Day = " + _one(_v))
    # Hour：选择量，按文档取值分支
    _v = _get(values, "Hour")
    if _v is None:
        parts.append("Hour = 0")
    elif _same(_v, "0"):
        parts.append("Hour = 0")
    elif _same(_v, "double, whole number, 0 to 24"):
        parts.append("Hour = double, whole number, 0 to 24")
    else:
        parts.append("Hour = " + _one(_v))
    # Minutes：选择量，按文档取值分支
    _v = _get(values, "Minutes")
    if _v is None:
        parts.append("Minutes = 0")
    elif _same(_v, "0"):
        parts.append("Minutes = 0")
    elif _same(_v, "double, whole number, 0 to 60"):
        parts.append("Minutes = double, whole number, 0 to 60")
    else:
        parts.append("Minutes = " + _one(_v))
    # Seconds：要填值或数据，取实例值或占位符
    _v = _get(values, "Seconds")
    if _v not in (None, ''):
        parts.append("Seconds 0 = " + _one(_v))
    # Time increment：选择量，按文档取值分支
    _v = _get(values, "Time increment")
    if _v is None:
        parts.append("Time increment = None")
    elif _same(_v, "None"):
        parts.append("Time increment = None")
    elif _same(_v, "Day"):
        parts.append("Time increment = Day")
    elif _same(_v, "Hour"):
        parts.append("Time increment = Hour")
    elif _same(_v, "Min"):
        parts.append("Time increment = Min")
    elif _same(_v, "Sec"):
        parts.append("Time increment = Sec")
    else:
        parts.append("Time increment = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "None"):
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Error"):
        parts.append("Out-of-range block behavior = Error")
    else:
        parts.append("Out-of-range block behavior = " + _one(_v))
    # Higher accuracy parameters：开关量，if/else 分支
    _v = _get(values, "Higher accuracy parameters")
    if _v is None:
        parts.append("Enable higher accuracy parameters = on")
    elif _on(_v):
        parts.append("Enable higher accuracy parameters = on")
    else:
        parts.append("Enable higher accuracy parameters = off")
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "English"):
        parts.append("Units Metric = English")
    else:
        parts.append("Units Metric = " + _one(_v))
    # Earth model：选择量，按文档取值分支
    _v = _get(values, "Earth model")
    if _v is None:
        parts.append("Earth model = Custom")
    elif _same(_v, "Custom"):
        parts.append("Earth model = Custom")
    elif _same(_v, "WGS84"):
        parts.append("Earth model = WGS84")
    else:
        parts.append("Earth model = " + _one(_v))
    # Flattening：要填值或数据，取实例值或占位符
    _v = _get(values, "Flattening")
    if _v in (None, ''):
        parts.append("Flattening of planet = 1/298.257223563")
    else:
        parts.append("Flattening of planet = " + _one(_v))
    # Equatorial radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius")
    if _v in (None, ''):
        parts.append("Radius of planet at equator = 6378137")
    else:
        parts.append("Radius of planet at equator = " + _one(_v))
    # Initial geodetic latitude and longitude [deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial geodetic latitude and longitude [deg]")
    if _v in (None, ''):
        parts.append("Initial geodetic latitude and longitude = [0 0]")
    else:
        parts.append("Initial geodetic latitude and longitude = " + _one(_v))
    # Angular direction of the local reference system (degrees clockwise from north)：要填值或数据，取实例值或占位符
    _v = _get(values, "Angular direction of the local reference system (degrees clockwise from north)")
    if _v in (None, ''):
        parts.append("Angular direction = 0")
    else:
        parts.append("Angular direction = " + _one(_v))
    # Reference height：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference height")
    if _v in (None, ''):
        parts.append("Reference height = 0")
    else:
        parts.append("Reference height = " + _one(_v))

