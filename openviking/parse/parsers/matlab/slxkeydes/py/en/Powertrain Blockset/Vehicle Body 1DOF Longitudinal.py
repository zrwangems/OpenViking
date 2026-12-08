# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Vehicle Dynamics/Vehicle_Body_1DOF_Longitudinal.md
"""块描述：Vehicle Body 1DOF Longitudinal（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle Body 1DOF Longitudinal"
TITLE = "Vehicle Body 1DOF Longitudinal"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Dynamics/Vehicle_Body_1DOF_Longitudinal.md",
    "Vehicle Dynamics Blockset/Vehicle Body/Vehicle_Body_1DOF_Longitudinal.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Two-axle vehicle in forward and reverse motion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Vehicle Body 1DOF Longitudinal block implements a one degree-of-freedom (1DOF) rigid vehicle body with constant mass undergoing longitudinal (that is, forward and reverse) motion."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FExt", "input", "External force on vehicle CG array"),
    ("MExt", "input", "External moment about vehicle CG array"),
    ("FwF", "input", "Total longitudinal force on front axle scalar"),
    ("FwR", "input", "Total longitudinal force on rear axle scalar"),
    ("Grade", "input", "Road grade angle scalar"),
    ("WindX", "input", "Longitudinal wind speed scalar"),
    ("WindXYZ", "input", "Wind speed array"),
    ("AirTemp", "input", "Ambient air temperature scalar"),
    ("Info", "output", "Bus signal bus"),
    ("xdot", "output", "Vehicle body longitudinal velocity scalar"),
    ("FzF", "output", "Normal force on front wheels scalar"),
    ("FzR", "output", "Normal force on rear wheels scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("External forces", "External forces", "FExt input port", "toggle", "off"),
    ("External moments", "External moments", "MExt input port", "toggle", "off"),
    ("Air temperature", "Air temperature", "AirTemp input port", "toggle", "off"),
    ("Wind X,Y,Z components", "Wind X,Y,Z components", "WindXYZ input port", "toggle", "off"),
    ("Number of wheels on front axle, NF", "Number of wheels on front axle, NF", "Front wheel count", "value", "2"),
    ("Number of wheels on rear axle, NR", "Number of wheels on rear axle, NR", "Rear wheel count", "value", "2"),
    ("Mass, m", "Mass, m", "Vehicle mass", "value", "1500"),
    ("Horizontal distance from CG to front axle, a", "Horizontal distance from CG to front axle, a", "Front axle distance", "value", "1.4"),
    ("Horizontal distance from CG to rear axle, b", "Horizontal distance from CG to rear axle, b", "Rear axle distance", "value", "1.8"),
    ("CG height above axles, h", "CG height above axles, h", "Height", "value", ".35"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "Drag", "value", ".3"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "Lift", "value", "0"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "Pitch drag", "value", "0"),
    ("Frontal area, Af", "Frontal area, Af", "Area", "value", "4"),
    ("Initial position, x_o", "Initial position, x_o", "Position", "value", "0"),
    ("Initial velocity, xdot_o", "Initial velocity, xdot_o", "Velocity", "value", "0"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "Pressure", "value", "101325"),
    ("Air temperature, T", "Air temperature, T", "Ambient air temperature", "value", "273"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "Gravity", "value", "9.81"),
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
    # Air temperature：开关量，if/else 分支
    _v = _get(values, "Air temperature")
    if _v is None:
        parts.append("AirTemp input port = off")
    elif _on(_v):
        parts.append("AirTemp input port = on")
    else:
        parts.append("AirTemp input port = off")
    # Wind X,Y,Z components：开关量，if/else 分支
    _v = _get(values, "Wind X,Y,Z components")
    if _v is None:
        parts.append("WindXYZ input port = off")
    elif _on(_v):
        parts.append("WindXYZ input port = on")
    else:
        parts.append("WindXYZ input port = off")
    # Number of wheels on front axle, NF：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on front axle, NF")
    if _v in (None, ''):
        parts.append("Front wheel count = 2")
    else:
        parts.append("Front wheel count = " + _one(_v))
    # Number of wheels on rear axle, NR：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on rear axle, NR")
    if _v in (None, ''):
        parts.append("Rear wheel count = 2")
    else:
        parts.append("Rear wheel count = " + _one(_v))
    # Mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, m")
    if _v in (None, ''):
        parts.append("Vehicle mass = 1500")
    else:
        parts.append("Vehicle mass = " + _one(_v))
    # Horizontal distance from CG to front axle, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal distance from CG to front axle, a")
    if _v in (None, ''):
        parts.append("Front axle distance = 1.4")
    else:
        parts.append("Front axle distance = " + _one(_v))
    # Horizontal distance from CG to rear axle, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal distance from CG to rear axle, b")
    if _v in (None, ''):
        parts.append("Rear axle distance = 1.8")
    else:
        parts.append("Rear axle distance = " + _one(_v))
    # CG height above axles, h：要填值或数据，取实例值或占位符
    _v = _get(values, "CG height above axles, h")
    if _v in (None, ''):
        parts.append("Height = .35")
    else:
        parts.append("Height = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("Drag = .3")
    else:
        parts.append("Drag = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("Lift = 0")
    else:
        parts.append("Lift = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("Pitch drag = 0")
    else:
        parts.append("Pitch drag = " + _one(_v))
    # Frontal area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Frontal area, Af")
    if _v in (None, ''):
        parts.append("Area = 4")
    else:
        parts.append("Area = " + _one(_v))
    # Initial position, x_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position, x_o")
    if _v in (None, ''):
        parts.append("Position = 0")
    else:
        parts.append("Position = " + _one(_v))
    # Initial velocity, xdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity, xdot_o")
    if _v in (None, ''):
        parts.append("Velocity = 0")
    else:
        parts.append("Velocity = " + _one(_v))
    # Absolute air pressure, Pabs：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute air pressure, Pabs")
    if _v in (None, ''):
        parts.append("Pressure = 101325")
    else:
        parts.append("Pressure = " + _one(_v))
    # Air temperature, T：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, T")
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

