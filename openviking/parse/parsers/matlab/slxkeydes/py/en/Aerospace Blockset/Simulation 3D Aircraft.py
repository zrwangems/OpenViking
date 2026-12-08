# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Aircraft.md
"""块描述：Simulation 3D Aircraft（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Aircraft"
TITLE = "Simulation 3D Aircraft"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Aircraft.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement aircraft in 3D environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Aircraft block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "input", "Aircraft translation 11 -by- 3 array | 12 -by- 3 array | 15 -by- 3 array | 30 -by- 3 array | 57 -by- 3 array"),
    ("Rotation", "input", "Aircraft and wheel rotation 11 -by- 3 array | 12 -by- 3 array | 15 -by- 3 array | 30 -by- 3 array | 57 -by- 3 array"),
    ("LightStates", "input", "Aircraft light control 1-by-7 vector of double values"),
    ("Scale", "input", "Mesh scale [1 1 1] | 1-by-3 array"),
    ("Altitude", "output", "Aircraft attitude 1-by-4 vector"),
    ("WoW", "output", "Weight on wheels 1 | 0"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Type", "Type", "Aircraft type Sky", "choice", "Hogg"),
    ("Path to general aviation mesh", "Path to general aviation mesh", "Path to general aviation mesh", "value", "/MathWorksAerospaceContent/Vehicles/Aircraft/GeneralAviation/Mesh/SK_GeneralAviation.SK_GeneralAviation'"),
    ("Path to air transport mesh", "Path to air transport mesh", "Path to air transport mesh", "value", "/MathWorksAerospaceContent/Vehicles/Aircraft/AirTransport/Mesh/SK_AirTransport.SK_AirTransport"),
    ("Path to custom mesh", "Path to custom mesh", "Path to custom mesh", "value", "/MathWorksAerospaceContent/Vehicles/Aircraft/Custom/Mesh/SK_HL20.SK_HL20"),
    ("Color", "Color", "Aircraft color", "value", "Red"),
    ("Name", "Name", "Aircraft name", "value", "SimulinkVehicle1"),
    ("Initial translation (m)", "Initial translation (m)", "Initial translation of aircraft", "value", "zeros(11,3)"),
    ("Initial rotation (rad)", "Initial rotation (rad)", "Aircraft rotation", "value", "zeros(11,3)"),
    ("Scale source", "Scale source", "Scale source", "choice", "Dialog"),
    ("Initial scale", "Initial scale", "Initial mesh scale", "value", "[1 1 1]"),
    ("Scale", "Scale", "Mesh scale", "value", "[1 1 1]"),
    ("Enable altitude and WoW sensors", "Enable altitude and WoW sensors", "Altitude and WoW sensors", "toggle", "on"),
    ("Show sensor rays in viewer", "Show sensor rays in viewer", "Option to show sensor rays", "toggle", "off"),
    ("Interpret vector outputs as 1-D", "Interpret vector outputs as 1-D", "Control reshaping on sensor output ports", "toggle", "off"),
    ("Length of rays (m)", "Length of rays (m)", "Length of rays", "value", "1524"),
    ("Body Z offset (m)", "Body Z offset (m)", "Aircraft body", "value", "Z offset 0.90"),
    ("Front tire radius (m)", "Front tire radius (m)", "Front gear tire radius", "value", "0.21"),
    ("Left tire radius (m)", "Left tire radius (m)", "Left gear tire radius", "value", "0.21"),
    ("Right tire radius (m)", "Right tire radius (m)", "Right gear tire radius", "value", "0.21"),
    ("WoW sensor tolerance (m)", "WoW sensor tolerance (m)", "Wow sensor tolerance", "value", "0.05"),
    ("Light configuration", "Light configuration", "Light configurations options", "choice", "Automatic lights"),
    ("Landing lights intensity (cd)", "Landing lights intensity (cd)", "Landing lights intensity", "value", "30000"),
    ("Landing lights cone half angle (deg)", "Landing lights cone half angle (deg)", "Landing lights cone half angle", "value", "15"),
    ("Left landing light location", "Left landing light location", "Left landing light location", "value", "[0 0 0]"),
    ("Left landing light orientation (deg)", "Left landing light orientation (deg)", "Left landing light orientation", "value", "[0 0 0]"),
    ("Right landing light location", "Right landing light location", "Right landing light location", "value", "[0 0 0]"),
    ("Right landing light orientation (deg)", "Right landing light orientation (deg)", "Right landing light orientation", "value", "[0 0 0]"),
    ("Taxi lights intensity (cd)", "Taxi lights intensity (cd)", "Taxi lights intensity", "value", "150000"),
    ("Taxi lights cone half angle (deg)", "Taxi lights cone half angle (deg)", "Taxi lights cone half angle", "value", "36"),
    ("Taxi lights location", "Taxi lights location", "Taxi lights location", "value", "[0 0 0]"),
    ("Taxi lights orientation (deg)", "Taxi lights orientation (deg)", "Taxi lights orientation", "value", "[0 0 0]"),
    ("Navigation lights intensity", "Navigation lights intensity", "Navigation lights intensity", "value", "500"),
    ("Position light intensity", "Position light intensity", "Position light intensity", "value", "500"),
    ("Strobe lights intensity", "Strobe lights intensity", "Strobe lights intensity", "value", "5000"),
    ("Wingtip strobe period (s)", "Wingtip strobe period (s)", "Wingtip strobe period", "value", "1.5"),
    ("Wingtip strobe pulse width (% of period)", "Wingtip strobe pulse width (% of period)", "Wingtip strobe pulse width", "value", "6"),
    ("Tail strobe period (s)", "Tail strobe period (s)", "Tail strobe period", "value", "1.5"),
    ("Tail strobe pulse width (% of period)", "Tail strobe pulse width (% of period)", "Tail strobe pulse width", "value", "6"),
    ("Beacon lights intensity", "Beacon lights intensity", "Beacon lights intensity", "value", "4000"),
    ("Beacon period (s)", "Beacon period (s)", "Beacon period", "value", "1.5"),
    ("Beacon pulse width (% of period)", "Beacon pulse width (% of period)", "Beacon pulse width", "value", "10"),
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
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Aircraft type Sky = Hogg")
    elif _same(_v, "Hogg"):
        parts.append("Aircraft type Sky = Hogg")
    elif _same(_v, "Airliner"):
        parts.append("Aircraft type Sky = Airliner")
    elif _same(_v, "General Aviation"):
        parts.append("Aircraft type Sky = General Aviation")
    elif _same(_v, "Air Transport"):
        parts.append("Aircraft type Sky = Air Transport")
    elif _same(_v, "Custom"):
        parts.append("Aircraft type Sky = Custom")
    else:
        parts.append("Aircraft type Sky = " + _one(_v))
    # Path to general aviation mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to general aviation mesh")
    if _v in (None, ''):
        parts.append("Path to general aviation mesh = /MathWorksAerospaceContent/Vehicles/Aircraft/GeneralAviation/Mesh/SK_GeneralAviation.SK_GeneralAviation'")
    else:
        parts.append("Path to general aviation mesh = " + _one(_v))
    # Path to air transport mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to air transport mesh")
    if _v in (None, ''):
        parts.append("Path to air transport mesh = /MathWorksAerospaceContent/Vehicles/Aircraft/AirTransport/Mesh/SK_AirTransport.SK_AirTransport")
    else:
        parts.append("Path to air transport mesh = " + _one(_v))
    # Path to custom mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to custom mesh")
    if _v in (None, ''):
        parts.append("Path to custom mesh = /MathWorksAerospaceContent/Vehicles/Aircraft/Custom/Mesh/SK_HL20.SK_HL20")
    else:
        parts.append("Path to custom mesh = " + _one(_v))
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v in (None, ''):
        parts.append("Aircraft color = Red")
    else:
        parts.append("Aircraft color = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Aircraft name = SimulinkVehicle1")
    else:
        parts.append("Aircraft name = " + _one(_v))
    # Initial translation (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial translation (m)")
    if _v in (None, ''):
        parts.append("Initial translation of aircraft = zeros(11,3)")
    else:
        parts.append("Initial translation of aircraft = " + _one(_v))
    # Initial rotation (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation (rad)")
    if _v in (None, ''):
        parts.append("Aircraft rotation = zeros(11,3)")
    else:
        parts.append("Aircraft rotation = " + _one(_v))
    # Scale source：选择量，按文档取值分支
    _v = _get(values, "Scale source")
    if _v is None:
        parts.append("Scale source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Scale source = Dialog")
    elif _same(_v, "Port"):
        parts.append("Scale source = Port")
    else:
        parts.append("Scale source = " + _one(_v))
    # Initial scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial scale")
    if _v in (None, ''):
        parts.append("Initial mesh scale = [1 1 1]")
    else:
        parts.append("Initial mesh scale = " + _one(_v))
    # Scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale")
    if _v in (None, ''):
        parts.append("Mesh scale = [1 1 1]")
    else:
        parts.append("Mesh scale = " + _one(_v))
    # Enable altitude and WoW sensors：开关量，if/else 分支
    _v = _get(values, "Enable altitude and WoW sensors")
    if _v is None:
        parts.append("Altitude and WoW sensors = on")
    elif _on(_v):
        parts.append("Altitude and WoW sensors = on")
    else:
        parts.append("Altitude and WoW sensors = off")
    # Show sensor rays in viewer：开关量，if/else 分支
    _v = _get(values, "Show sensor rays in viewer")
    if _v is None:
        parts.append("Option to show sensor rays = off")
    elif _on(_v):
        parts.append("Option to show sensor rays = on")
    else:
        parts.append("Option to show sensor rays = off")
    # Interpret vector outputs as 1-D：开关量，if/else 分支
    _v = _get(values, "Interpret vector outputs as 1-D")
    if _v is None:
        parts.append("Control reshaping on sensor output ports = off")
    elif _on(_v):
        parts.append("Control reshaping on sensor output ports = on")
    else:
        parts.append("Control reshaping on sensor output ports = off")
    # Length of rays (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length of rays (m)")
    if _v in (None, ''):
        parts.append("Length of rays = 1524")
    else:
        parts.append("Length of rays = " + _one(_v))
    # Body Z offset (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Body Z offset (m)")
    if _v in (None, ''):
        parts.append("Aircraft body = Z offset 0.90")
    else:
        parts.append("Aircraft body = " + _one(_v))
    # Front tire radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire radius (m)")
    if _v in (None, ''):
        parts.append("Front gear tire radius = 0.21")
    else:
        parts.append("Front gear tire radius = " + _one(_v))
    # Left tire radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Left tire radius (m)")
    if _v in (None, ''):
        parts.append("Left gear tire radius = 0.21")
    else:
        parts.append("Left gear tire radius = " + _one(_v))
    # Right tire radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Right tire radius (m)")
    if _v in (None, ''):
        parts.append("Right gear tire radius = 0.21")
    else:
        parts.append("Right gear tire radius = " + _one(_v))
    # WoW sensor tolerance (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "WoW sensor tolerance (m)")
    if _v in (None, ''):
        parts.append("Wow sensor tolerance = 0.05")
    else:
        parts.append("Wow sensor tolerance = " + _one(_v))
    # Light configuration：选择量，按文档取值分支
    _v = _get(values, "Light configuration")
    if _v is None:
        parts.append("Light configurations options = Automatic lights")
    elif _same(_v, "Automatic lights"):
        parts.append("Light configurations options = Automatic lights")
    elif _same(_v, "Configurable lights"):
        parts.append("Light configurations options = Configurable lights")
    elif _same(_v, "Lights off"):
        parts.append("Light configurations options = Lights off")
    else:
        parts.append("Light configurations options = " + _one(_v))
    # Landing lights intensity (cd)：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing lights intensity (cd)")
    if _v in (None, ''):
        parts.append("Landing lights intensity = 30000")
    else:
        parts.append("Landing lights intensity = " + _one(_v))
    # Landing lights cone half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing lights cone half angle (deg)")
    if _v in (None, ''):
        parts.append("Landing lights cone half angle = 15")
    else:
        parts.append("Landing lights cone half angle = " + _one(_v))
    # Left landing light location：要填值或数据，取实例值或占位符
    _v = _get(values, "Left landing light location")
    if _v in (None, ''):
        parts.append("Left landing light location = [0 0 0]")
    else:
        parts.append("Left landing light location = " + _one(_v))
    # Left landing light orientation (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Left landing light orientation (deg)")
    if _v in (None, ''):
        parts.append("Left landing light orientation = [0 0 0]")
    else:
        parts.append("Left landing light orientation = " + _one(_v))
    # Right landing light location：要填值或数据，取实例值或占位符
    _v = _get(values, "Right landing light location")
    if _v in (None, ''):
        parts.append("Right landing light location = [0 0 0]")
    else:
        parts.append("Right landing light location = " + _one(_v))
    # Right landing light orientation (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Right landing light orientation (deg)")
    if _v in (None, ''):
        parts.append("Right landing light orientation = [0 0 0]")
    else:
        parts.append("Right landing light orientation = " + _one(_v))
    # Taxi lights intensity (cd)：要填值或数据，取实例值或占位符
    _v = _get(values, "Taxi lights intensity (cd)")
    if _v in (None, ''):
        parts.append("Taxi lights intensity = 150000")
    else:
        parts.append("Taxi lights intensity = " + _one(_v))
    # Taxi lights cone half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Taxi lights cone half angle (deg)")
    if _v in (None, ''):
        parts.append("Taxi lights cone half angle = 36")
    else:
        parts.append("Taxi lights cone half angle = " + _one(_v))
    # Taxi lights location：要填值或数据，取实例值或占位符
    _v = _get(values, "Taxi lights location")
    if _v in (None, ''):
        parts.append("Taxi lights location = [0 0 0]")
    else:
        parts.append("Taxi lights location = " + _one(_v))
    # Taxi lights orientation (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Taxi lights orientation (deg)")
    if _v in (None, ''):
        parts.append("Taxi lights orientation = [0 0 0]")
    else:
        parts.append("Taxi lights orientation = " + _one(_v))
    # Navigation lights intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Navigation lights intensity")
    if _v in (None, ''):
        parts.append("Navigation lights intensity = 500")
    else:
        parts.append("Navigation lights intensity = " + _one(_v))
    # Position light intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Position light intensity")
    if _v in (None, ''):
        parts.append("Position light intensity = 500")
    else:
        parts.append("Position light intensity = " + _one(_v))
    # Strobe lights intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Strobe lights intensity")
    if _v in (None, ''):
        parts.append("Strobe lights intensity = 5000")
    else:
        parts.append("Strobe lights intensity = " + _one(_v))
    # Wingtip strobe period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wingtip strobe period (s)")
    if _v in (None, ''):
        parts.append("Wingtip strobe period = 1.5")
    else:
        parts.append("Wingtip strobe period = " + _one(_v))
    # Wingtip strobe pulse width (% of period)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wingtip strobe pulse width (% of period)")
    if _v in (None, ''):
        parts.append("Wingtip strobe pulse width = 6")
    else:
        parts.append("Wingtip strobe pulse width = " + _one(_v))
    # Tail strobe period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tail strobe period (s)")
    if _v in (None, ''):
        parts.append("Tail strobe period = 1.5")
    else:
        parts.append("Tail strobe period = " + _one(_v))
    # Tail strobe pulse width (% of period)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tail strobe pulse width (% of period)")
    if _v in (None, ''):
        parts.append("Tail strobe pulse width = 6")
    else:
        parts.append("Tail strobe pulse width = " + _one(_v))
    # Beacon lights intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Beacon lights intensity")
    if _v in (None, ''):
        parts.append("Beacon lights intensity = 4000")
    else:
        parts.append("Beacon lights intensity = " + _one(_v))
    # Beacon period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Beacon period (s)")
    if _v in (None, ''):
        parts.append("Beacon period = 1.5")
    else:
        parts.append("Beacon period = " + _one(_v))
    # Beacon pulse width (% of period)：要填值或数据，取实例值或占位符
    _v = _get(values, "Beacon pulse width (% of period)")
    if _v in (None, ''):
        parts.append("Beacon pulse width = 10")
    else:
        parts.append("Beacon pulse width = " + _one(_v))

