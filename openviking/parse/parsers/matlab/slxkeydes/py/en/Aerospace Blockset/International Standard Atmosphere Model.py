# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Atmosphere/ISA_Atmosphere_Model.md
"""块描述：International Standard Atmosphere Model（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "International Standard Atmosphere Model"
TITLE = "ISA Atmosphere Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Atmosphere/ISA_Atmosphere_Model.md",
    "Aerospace Blockset/Environment/Atmosphere/Lapse_Rate_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement International Standard Atmosphere (ISA)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The ISA Atmosphere Model block implements the mathematical representation of the International Standard Atmosphere (ISA) values for ambient temperature, pressure, density, and speed of sound for the input geopotential altitude."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("h (m)", "input", "Geopotential height scalar | m -by- n array"),
    ("T (K)", "output", "Temperature scalar | m -by- n array"),
    ("a (m/s)", "output", "Speed of sound scalar | m -by- n array"),
    ("P (Pa)", "output", "Air pressure scalar | m -by- n array"),
    ("ρ (kg/m 3 )", "output", "Densities scalar | m -by- n array"),
    ("ν (m 2 /s)", "output", "Kinematic viscosity scalar | m -by- n array"),
    ("μ (N s/m 2 )", "output", "Dynamic viscosity scalar | m -by- n array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use extended ISA model", "Use extended ISA model", "Range of implementation", "toggle", "off"),
    ("S", "S", "Sutherland temperature 110.4", "value", "K"),
    ("T ref", "T ref", "Reference temperature 273.15", "value", "K"),
    ("μ ref", "μ ref", "Reference dynamic viscosity 1.716e-5", "value", "kg/ms"),
    ("Output kinematic and dynamic viscosity", "Output kinematic and dynamic viscosity", "Option to output kinematic and dynamic viscosity", "toggle", "off"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "Warning"),
    ("Change atmospheric parameters", "Change atmospheric parameters", "Customize parameters", "toggle", "off"),
    ("Acceleration due to gravity (m/s^2)", "Acceleration due to gravity (m/s^2)", "Acceleration", "value", "9.80665"),
    ("Ratio of specific heats", "Ratio of specific heats", "Ratio of heats", "value", "1.4"),
    ("Characteristic gas constant (J/Kg/K)", "Characteristic gas constant (J/Kg/K)", "Gas constant", "value", "287.0531"),
    ("Lapse rate (K/m)", "Lapse rate (K/m)", "Lapse rate", "value", "0.0065"),
    ("Height of troposphere (m)", "Height of troposphere (m)", "Troposphere height", "value", "11000"),
    ("Height of tropopause (m)", "Height of tropopause (m)", "Tropopause height", "value", "20000"),
    ("Air density at mean sea level (Kg/m^3)", "Air density at mean sea level (Kg/m^3)", "Air density", "value", "1.225"),
    ("Ambient pressure at mean sea level (N/m^2)", "Ambient pressure at mean sea level (N/m^2)", "Ambient pressure", "value", "101325"),
    ("Ambient temperature at mean sea level (K)", "Ambient temperature at mean sea level (K)", "Ambient temperature", "value", "288.15"),
    ("Lowest altitude (m)", "Lowest altitude (m)", "Lowest altitude", "value", "0"),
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
    # Use extended ISA model：开关量，if/else 分支
    _v = _get(values, "Use extended ISA model")
    if _v is None:
        parts.append("Range of implementation = off")
    elif _on(_v):
        parts.append("Range of implementation = on")
    else:
        parts.append("Range of implementation = off")
    # S：要填值或数据，取实例值或占位符
    _v = _get(values, "S")
    if _v in (None, ''):
        parts.append("Sutherland temperature 110.4 = K")
    else:
        parts.append("Sutherland temperature 110.4 = " + _one(_v))
    # T ref：要填值或数据，取实例值或占位符
    _v = _get(values, "T ref")
    if _v in (None, ''):
        parts.append("Reference temperature 273.15 = K")
    else:
        parts.append("Reference temperature 273.15 = " + _one(_v))
    # μ ref：要填值或数据，取实例值或占位符
    _v = _get(values, "μ ref")
    if _v in (None, ''):
        parts.append("Reference dynamic viscosity 1.716e-5 = kg/ms")
    else:
        parts.append("Reference dynamic viscosity 1.716e-5 = " + _one(_v))
    # Output kinematic and dynamic viscosity：开关量，if/else 分支
    _v = _get(values, "Output kinematic and dynamic viscosity")
    if _v is None:
        parts.append("Option to output kinematic and dynamic viscosity = off")
    elif _on(_v):
        parts.append("Option to output kinematic and dynamic viscosity = on")
    else:
        parts.append("Option to output kinematic and dynamic viscosity = off")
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
    # Change atmospheric parameters：开关量，if/else 分支
    _v = _get(values, "Change atmospheric parameters")
    if _v is None:
        parts.append("Customize parameters = off")
    elif _on(_v):
        parts.append("Customize parameters = on")
    else:
        parts.append("Customize parameters = off")
    # Acceleration due to gravity (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration due to gravity (m/s^2)")
    if _v in (None, ''):
        parts.append("Acceleration = 9.80665")
    else:
        parts.append("Acceleration = " + _one(_v))
    # Ratio of specific heats：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio of specific heats")
    if _v in (None, ''):
        parts.append("Ratio of heats = 1.4")
    else:
        parts.append("Ratio of heats = " + _one(_v))
    # Characteristic gas constant (J/Kg/K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Characteristic gas constant (J/Kg/K)")
    if _v in (None, ''):
        parts.append("Gas constant = 287.0531")
    else:
        parts.append("Gas constant = " + _one(_v))
    # Lapse rate (K/m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lapse rate (K/m)")
    if _v in (None, ''):
        parts.append("Lapse rate = 0.0065")
    else:
        parts.append("Lapse rate = " + _one(_v))
    # Height of troposphere (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of troposphere (m)")
    if _v in (None, ''):
        parts.append("Troposphere height = 11000")
    else:
        parts.append("Troposphere height = " + _one(_v))
    # Height of tropopause (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of tropopause (m)")
    if _v in (None, ''):
        parts.append("Tropopause height = 20000")
    else:
        parts.append("Tropopause height = " + _one(_v))
    # Air density at mean sea level (Kg/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Air density at mean sea level (Kg/m^3)")
    if _v in (None, ''):
        parts.append("Air density = 1.225")
    else:
        parts.append("Air density = " + _one(_v))
    # Ambient pressure at mean sea level (N/m^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ambient pressure at mean sea level (N/m^2)")
    if _v in (None, ''):
        parts.append("Ambient pressure = 101325")
    else:
        parts.append("Ambient pressure = " + _one(_v))
    # Ambient temperature at mean sea level (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ambient temperature at mean sea level (K)")
    if _v in (None, ''):
        parts.append("Ambient temperature = 288.15")
    else:
        parts.append("Ambient temperature = " + _one(_v))
    # Lowest altitude (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lowest altitude (m)")
    if _v in (None, ''):
        parts.append("Lowest altitude = 0")
    else:
        parts.append("Lowest altitude = " + _one(_v))

