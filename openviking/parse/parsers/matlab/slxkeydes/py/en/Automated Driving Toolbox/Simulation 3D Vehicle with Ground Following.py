# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Vehicle_with_Ground_Following.md
"""块描述：Simulation 3D Vehicle with Ground Following（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Vehicle with Ground Following"
TITLE = "Simulation 3D Vehicle with Ground Following"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Vehicle_with_Ground_Following.md",
    "Simulink 3D Animation/Simulation 3D/Actors/Simulation_3D_Vehicle_with_Ground_Following.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Vehicle_with_Ground_Following.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement vehicle that follows ground in 3D environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Vehicle with Ground Following block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Longitudinal position of vehicle scalar"),
    ("Y", "input", "Lateral position of vehicle scalar"),
    ("Yaw", "input", "Yaw orientation angle of vehicle scalar"),
    ("Light controls", "input", "Vehicle light controls 1-by-6 vector"),
    ("Location", "output", "Location of vehicle real-valued 1-by-3 vector"),
    ("Orientation", "output", "Orientation of vehicle real-valued 1-by-3 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "Type of vehicle", "value", "Muscle car"),
    ("Path to custom mesh", "Path to custom mesh", "Path to custom mesh", "value", "/MathWorksSimulation/Vehicles/Muscle/Meshes/SK_MuscleCar.SK_MuscleCar"),
    ("Track width in custom mesh (m)", "Track width in custom mesh (m)", "Track width", "value", "1.9"),
    ("Wheel base in custom mesh (m)", "Wheel base in custom mesh (m)", "Wheel base", "value", "3"),
    ("Wheel radius in custom mesh (m)", "Wheel radius in custom mesh (m)", "Wheel radius", "value", "0.35"),
    ("Color", "Color", "Color of vehicle", "value", "Red"),
    ("Initial position [X, Y, Z] (m)", "Initial position [X, Y, Z] (m)", "Initial vehicle position", "value", "[0, 0, 0]"),
    ("Initial rotation [Roll, Pitch, Yaw] (deg)", "Initial rotation [Roll, Pitch, Yaw] (deg)", "Initial angle of vehicle rotation", "value", "[0, 0, 0]"),
    ("Name", "Name", "Name of vehicle", "choice", "SimulinkVehicle1"),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Enable light controls", "Enable light controls", "Control vehicle lights", "toggle", "off"),
    ("Headlight color [R,G,B]", "Headlight color [R,G,B]", "Headlight color", "value", "[1,1,1]"),
    ("High beam intensity (cd)", "High beam intensity (cd)", "High beam intensity", "value", "100000"),
    ("Low beam intensity (cd)", "Low beam intensity (cd)", "Low beam intensity", "value", "60000"),
    ("High beam cone half angle (deg)", "High beam cone half angle (deg)", "High beam cone half angle", "value", "70"),
    ("Low beam cone half angle (deg)", "Low beam cone half angle (deg)", "Low beam cone half angle", "value", "70"),
    ("Left headlight beam orientation [Pitch, Yaw] (deg)", "Left headlight beam orientation [Pitch, Yaw] (deg)", "Left headlight beam orientation", "value", "[Pitch, Yaw] (deg) [0,0]"),
    ("Right headlight beam orientation [Pitch, Yaw] (deg)", "Right headlight beam orientation [Pitch, Yaw] (deg)", "Right headlight beam orientation", "value", "[0,0]"),
    ("Brake light intensity (cd/m^2)", "Brake light intensity (cd/m^2)", "Intensity", "value", "500"),
    ("Reverse light intensity (cd/m^2)", "Reverse light intensity (cd/m^2)", "Intensity", "value", "500"),
    ("Turn signal light intensity (cd/m^2)", "Turn signal light intensity (cd/m^2)", "Intensity", "value", "500"),
    ("Period (s)", "Period (s)", "Turn signal light period", "value", "1"),
    ("Pulse width (% of period)", "Pulse width (% of period)", "Pulse width", "value", "50"),
    ("Output location (m) and orientation (rad)", "Output location (m) and orientation (rad)", "Output location and orientation of vehicle", "toggle", "off"),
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
    # Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Type")
    if _v in (None, ''):
        parts.append("Type of vehicle = Muscle car")
    else:
        parts.append("Type of vehicle = " + _one(_v))
    # Path to custom mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to custom mesh")
    if _v in (None, ''):
        parts.append("Path to custom mesh = /MathWorksSimulation/Vehicles/Muscle/Meshes/SK_MuscleCar.SK_MuscleCar")
    else:
        parts.append("Path to custom mesh = " + _one(_v))
    # Track width in custom mesh (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width in custom mesh (m)")
    if _v in (None, ''):
        parts.append("Track width = 1.9")
    else:
        parts.append("Track width = " + _one(_v))
    # Wheel base in custom mesh (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel base in custom mesh (m)")
    if _v in (None, ''):
        parts.append("Wheel base = 3")
    else:
        parts.append("Wheel base = " + _one(_v))
    # Wheel radius in custom mesh (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel radius in custom mesh (m)")
    if _v in (None, ''):
        parts.append("Wheel radius = 0.35")
    else:
        parts.append("Wheel radius = " + _one(_v))
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v in (None, ''):
        parts.append("Color of vehicle = Red")
    else:
        parts.append("Color of vehicle = " + _one(_v))
    # Initial position [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("Initial vehicle position = [0, 0, 0]")
    else:
        parts.append("Initial vehicle position = " + _one(_v))
    # Initial rotation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation [Roll, Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Initial angle of vehicle rotation = [0, 0, 0]")
    else:
        parts.append("Initial angle of vehicle rotation = " + _one(_v))
    # Name：选择量，按文档取值分支
    _v = _get(values, "Name")
    if _v is None:
        parts.append("Name of vehicle = SimulinkVehicle1")
    elif _same(_v, "SimulinkVehicle1"):
        parts.append("Name of vehicle = SimulinkVehicle1")
    elif _same(_v, "vehicle name"):
        parts.append("Name of vehicle = vehicle name")
    else:
        parts.append("Name of vehicle = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Enable light controls：开关量，if/else 分支
    _v = _get(values, "Enable light controls")
    if _v is None:
        parts.append("Control vehicle lights = off")
    elif _on(_v):
        parts.append("Control vehicle lights = on")
    else:
        parts.append("Control vehicle lights = off")
    # Headlight color [R,G,B]：要填值或数据，取实例值或占位符
    _v = _get(values, "Headlight color [R,G,B]")
    if _v in (None, ''):
        parts.append("Headlight color = [1,1,1]")
    else:
        parts.append("Headlight color = " + _one(_v))
    # High beam intensity (cd)：要填值或数据，取实例值或占位符
    _v = _get(values, "High beam intensity (cd)")
    if _v in (None, ''):
        parts.append("High beam intensity = 100000")
    else:
        parts.append("High beam intensity = " + _one(_v))
    # Low beam intensity (cd)：要填值或数据，取实例值或占位符
    _v = _get(values, "Low beam intensity (cd)")
    if _v in (None, ''):
        parts.append("Low beam intensity = 60000")
    else:
        parts.append("Low beam intensity = " + _one(_v))
    # High beam cone half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "High beam cone half angle (deg)")
    if _v in (None, ''):
        parts.append("High beam cone half angle = 70")
    else:
        parts.append("High beam cone half angle = " + _one(_v))
    # Low beam cone half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Low beam cone half angle (deg)")
    if _v in (None, ''):
        parts.append("Low beam cone half angle = 70")
    else:
        parts.append("Low beam cone half angle = " + _one(_v))
    # Left headlight beam orientation [Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Left headlight beam orientation [Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Left headlight beam orientation = [Pitch, Yaw] (deg) [0,0]")
    else:
        parts.append("Left headlight beam orientation = " + _one(_v))
    # Right headlight beam orientation [Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Right headlight beam orientation [Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Right headlight beam orientation = [0,0]")
    else:
        parts.append("Right headlight beam orientation = " + _one(_v))
    # Brake light intensity (cd/m^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake light intensity (cd/m^2)")
    if _v in (None, ''):
        parts.append("Intensity = 500")
    else:
        parts.append("Intensity = " + _one(_v))
    # Reverse light intensity (cd/m^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reverse light intensity (cd/m^2)")
    if _v in (None, ''):
        parts.append("Intensity = 500")
    else:
        parts.append("Intensity = " + _one(_v))
    # Turn signal light intensity (cd/m^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn signal light intensity (cd/m^2)")
    if _v in (None, ''):
        parts.append("Intensity = 500")
    else:
        parts.append("Intensity = " + _one(_v))
    # Period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period (s)")
    if _v in (None, ''):
        parts.append("Turn signal light period = 1")
    else:
        parts.append("Turn signal light period = " + _one(_v))
    # Pulse width (% of period)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse width (% of period)")
    if _v in (None, ''):
        parts.append("Pulse width = 50")
    else:
        parts.append("Pulse width = " + _one(_v))
    # Output location (m) and orientation (rad)：开关量，if/else 分支
    _v = _get(values, "Output location (m) and orientation (rad)")
    if _v is None:
        parts.append("Output location and orientation of vehicle = off")
    elif _on(_v):
        parts.append("Output location and orientation of vehicle = on")
    else:
        parts.append("Output location and orientation of vehicle = off")

