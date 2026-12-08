# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Combustion Engine Components/Fundamental Flow/Flow_Restriction.md
"""块描述：Flow Restriction（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Flow Restriction"
TITLE = "Flow Restriction"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Fundamental Flow/Flow_Restriction.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Isentropic ideal gas flow through an orifice"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Flow Restriction block models isentropic ideal gas flow through an orifice. The block uses the conservation of mass and energy to determine the mass flow rate. The flow velocity is limited by choked flow."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A", "input", "Inlet orifice pressure, temperature, enthalpy, mass fractions two-way connector port"),
    ("B", "input", "Outlet orifice pressure, temperature, enthalpy, mass fractions two-way connector port"),
    ("Area", "input", "Orifice area scalar"),
    ("ThrPct", "input", "Throttle body percent open scalar"),
    ("A", "output", "Inlet mass flow rate, heat flow rate, temperature two-way connector port"),
    ("B", "output", "Outlet mass flow rate, heat flow rate, temperature two-way connector port"),
    ("Info", "output", "Bus signal bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Orifice area model", "Orifice area model", "Select model", "choice", "Constant"),
    ("Image type", "Image type", "Icon color", "choice", "Cold"),
    ("Ratio of specific heats, gamma", "Ratio of specific heats, gamma", "Ratio", "value", "1.3998"),
    ("Ideal gas constant, R", "Ideal gas constant, R", "Constant", "value", "287.05"),
    ("Pressure ratio linearize limit, Plim", "Pressure ratio linearize limit, Plim", "Limit", "value", "0.95"),
    ("Constant area value, Aorf_cnst", "Constant area value, Aorf_cnst", "Area", "value", ".1"),
    ("Discharge coefficient, Cd_cnst", "Discharge coefficient, Cd_cnst", "Coefficient", "value", "1"),
    ("Discharge coefficient, Cd_ext", "Discharge coefficient, Cd_ext", "Coefficient", "value", "1"),
    ("Throttle diameter, Dthr", "Throttle diameter, Dthr", "Diameter", "value", "50"),
    ("Discharge coefficient table, ThrCd", "Discharge coefficient table, ThrCd", "Coefficient", "value", "[0.001; 0.735]"),
    ("Angle breakpoints, ThrAngBpts", "Angle breakpoints, ThrAngBpts", "Angle", "value", "[0; 90]"),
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
    # Orifice area model：选择量，按文档取值分支
    _v = _get(values, "Orifice area model")
    if _v is None:
        parts.append("Select model = Constant")
    elif _same(_v, "Constant"):
        parts.append("Select model = Constant")
    elif _same(_v, "External input"):
        parts.append("Select model = External input")
    elif _same(_v, "Throttle body geometry"):
        parts.append("Select model = Throttle body geometry")
    else:
        parts.append("Select model = " + _one(_v))
    # Image type：选择量，按文档取值分支
    _v = _get(values, "Image type")
    if _v is None:
        parts.append("Icon color = Cold")
    elif _same(_v, "Cold"):
        parts.append("Icon color = Cold")
    elif _same(_v, "Hot"):
        parts.append("Icon color = Hot")
    else:
        parts.append("Icon color = " + _one(_v))
    # Ratio of specific heats, gamma：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio of specific heats, gamma")
    if _v in (None, ''):
        parts.append("Ratio = 1.3998")
    else:
        parts.append("Ratio = " + _one(_v))
    # Ideal gas constant, R：要填值或数据，取实例值或占位符
    _v = _get(values, "Ideal gas constant, R")
    if _v in (None, ''):
        parts.append("Constant = 287.05")
    else:
        parts.append("Constant = " + _one(_v))
    # Pressure ratio linearize limit, Plim：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure ratio linearize limit, Plim")
    if _v in (None, ''):
        parts.append("Limit = 0.95")
    else:
        parts.append("Limit = " + _one(_v))
    # Constant area value, Aorf_cnst：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant area value, Aorf_cnst")
    if _v in (None, ''):
        parts.append("Area = .1")
    else:
        parts.append("Area = " + _one(_v))
    # Discharge coefficient, Cd_cnst：要填值或数据，取实例值或占位符
    _v = _get(values, "Discharge coefficient, Cd_cnst")
    if _v in (None, ''):
        parts.append("Coefficient = 1")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Discharge coefficient, Cd_ext：要填值或数据，取实例值或占位符
    _v = _get(values, "Discharge coefficient, Cd_ext")
    if _v in (None, ''):
        parts.append("Coefficient = 1")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Throttle diameter, Dthr：要填值或数据，取实例值或占位符
    _v = _get(values, "Throttle diameter, Dthr")
    if _v in (None, ''):
        parts.append("Diameter = 50")
    else:
        parts.append("Diameter = " + _one(_v))
    # Discharge coefficient table, ThrCd：要填值或数据，取实例值或占位符
    _v = _get(values, "Discharge coefficient table, ThrCd")
    if _v in (None, ''):
        parts.append("Coefficient = [0.001; 0.735]")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Angle breakpoints, ThrAngBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle breakpoints, ThrAngBpts")
    if _v in (None, ''):
        parts.append("Angle = [0; 90]")
    else:
        parts.append("Angle = " + _one(_v))

