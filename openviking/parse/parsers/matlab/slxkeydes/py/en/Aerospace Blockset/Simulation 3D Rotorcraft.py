# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Rotorcraft.md
"""块描述：Simulation 3D Rotorcraft（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Rotorcraft"
TITLE = "Simulation 3D Rotorcraft"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Rotorcraft.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement 3D Rotorcraft"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Rotorcraft block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "input", "Rotorcraft translation 6 -by- 3 array | 19 -by- 3 array | 11 -by- 3 array"),
    ("Rotation", "input", "Rotorcraft and wheel rotation 6 -by- 3 array | 19 -by- 3 array | 11 -by- 3 array"),
    ("LightStates", "input", "Rotorcraft light control 1-by-7 vector of double values"),
    ("Scale", "input", "Mesh scale [1 1 1] | 1-by-3 array"),
    ("Altitude", "output", "Rotorcraft attitude 1-by-5 vector"),
    ("WoW", "output", "Weight on wheels true | false"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Type", "Type", "Rotorcraft type", "choice", "Light helicopter"),
    ("Path to light helicopter mesh", "Path to light helicopter mesh", "Path to light helicopter mesh", "value", "'/MathWorksAerospaceContent/Vehicles/Rotorcraft/LightHelicopter/Mesh/SK_LightHelicopter.SK_LightHelicopter'"),
    ("Path to helicopter mesh", "Path to helicopter mesh", "Path to helicopter mesh", "value", "'/MathWorksAerospaceContent/Vehicles/Rotorcraft/Helicopter/Mesh/SK_Helicopter.SK_Helicopter'"),
    ("Path to multirotor mesh", "Path to multirotor mesh", "Path to multirotor mesh", "value", "'/MathWorksAerospaceContent/Vehicles/Rotorcraft/Multirotor/Mesh/SK_Quadcopter.SK_Quadcopter'"),
    ("Color", "Color", "Rotorcraft color", "value", "Red"),
    ("Name", "Name", "Rotorcraft name", "value", "SimulinkVehicle1"),
    ("Initial translation (m)", "Initial translation (m)", "Initial translation of rotorcraft", "value", "zeros(6,3)"),
    ("Initial rotation (rad)", "Initial rotation (rad)", "Rotorcraft rotation", "value", "zeros(6,3)"),
    ("Scale source", "Scale source", "Scale source", "choice", "Dialog"),
    ("Initial scale", "Initial scale", "Initial mesh scale", "value", "[1 1 1]"),
    ("Scale", "Scale", "Mesh scale", "value", "[1 1 1]"),
    ("Enable altitude and WoW sensors", "Enable altitude and WoW sensors", "Altitude and WoW sensors", "toggle", "on"),
    ("Show sensor rays in viewer", "Show sensor rays in viewer", "Option to show sensor rays", "toggle", "off"),
    ("Interpret vector outputs as 1-D", "Interpret vector outputs as 1-D", "Control reshaping on sensor output ports", "toggle", "off"),
    ("Length of rays (m)", "Length of rays (m)", "Length of rays", "value", "1524"),
    ("Rotorcraft body Z offset (m)", "Rotorcraft body Z offset (m)", "Rotorcraft body", "value", "Z offset 1.169"),
    ("Ground-contact location 1 (m)", "Ground-contact location 1 (m)", "First ground contact location", "value", "[1.47 -1.04 1.169]"),
    ("Ground-contact location 2 (m)", "Ground-contact location 2 (m)", "Second ground contact location", "value", "[-1.24 -1.04 1.169]"),
    ("Ground-contact location 3 (m)", "Ground-contact location 3 (m)", "Third ground contact location", "value", "[-1.24 1.04 1.169]"),
    ("Ground-contact location 4 (m)", "Ground-contact location 4 (m)", "Fourth ground contact location", "value", "[1.47 1.04 1.169]"),
    ("Front tire radius (m)", "Front tire radius (m)", "Front gear tire radius", "value", "0.196"),
    ("Left tire radius (m)", "Left tire radius (m)", "Left gear tire radius", "value", "0.203"),
    ("Right tire radius (m)", "Right tire radius (m)", "Right gear tire radius", "value", "0.203"),
    ("WoW sensor tolerance (m)", "WoW sensor tolerance (m)", "Wow sensor tolerance", "value", "0.05"),
    ("Light configuration", "Light configuration", "Light configurations options", "choice", "Automatic lights"),
    ("Landing light intensity (cd)", "Landing light intensity (cd)", "Landing lights intensity", "value", "300000"),
    ("Landing light cone half angle (deg)", "Landing light cone half angle (deg)", "Landing lights cone half angle", "value", "15"),
    ("Landing light color [r g b]", "Landing light color [r g b]", "Landing light color", "value", "[1 1 1]"),
    ("Landing light location", "Landing light location", "Landing light location", "value", "[0 0 0]"),
    ("Landing light orientation (deg)", "Landing light orientation (deg)", "Landing light orientation", "value", "[0 0 0]"),
    ("Nose light intensity (cd)", "Nose light intensity (cd)", "Nose lights intensity", "value", "150000"),
    ("Nose light cone half angle (deg)", "Nose light cone half angle (deg)", "Nose light cone half angle", "value", "36"),
    ("Nose light location", "Nose light location", "Nose light location", "value", "[0 0 0]"),
    ("Nose light orientation (deg)", "Nose light orientation (deg)", "Nose light orientation", "value", "[0 0 0]"),
    ("Navigation lights intensity", "Navigation lights intensity", "Navigation lights intensity", "value", "500"),
    ("Position light intensity", "Position light intensity", "Position light intensity", "value", "500"),
    ("Strobe light intensity", "Strobe light intensity", "Strobe light intensity", "value", "5000"),
    ("Strobe color [r g b]", "Strobe color [r g b]", "Strobe color", "value", "[1 1 1]"),
    ("Strobe period (s)", "Strobe period (s)", "Strobe period", "value", "1.5"),
    ("Strobe pulse width (% of period)", "Strobe pulse width (% of period)", "Strobe pulse width", "value", "6"),
    ("Beacon light intensity", "Beacon light intensity", "Beacon light intensity", "value", "4000"),
    ("Beacon color [r g b]", "Beacon color [r g b]", "Beacon color", "value", "[1 0 0]"),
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
        parts.append("Rotorcraft type = Light helicopter")
    elif _same(_v, "Light helicopter"):
        parts.append("Rotorcraft type = Light helicopter")
    elif _same(_v, "Helicopter"):
        parts.append("Rotorcraft type = Helicopter")
    elif _same(_v, "Multirotor"):
        parts.append("Rotorcraft type = Multirotor")
    else:
        parts.append("Rotorcraft type = " + _one(_v))
    # Path to light helicopter mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to light helicopter mesh")
    if _v in (None, ''):
        parts.append("Path to light helicopter mesh = '/MathWorksAerospaceContent/Vehicles/Rotorcraft/LightHelicopter/Mesh/SK_LightHelicopter.SK_LightHelicopter'")
    else:
        parts.append("Path to light helicopter mesh = " + _one(_v))
    # Path to helicopter mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to helicopter mesh")
    if _v in (None, ''):
        parts.append("Path to helicopter mesh = '/MathWorksAerospaceContent/Vehicles/Rotorcraft/Helicopter/Mesh/SK_Helicopter.SK_Helicopter'")
    else:
        parts.append("Path to helicopter mesh = " + _one(_v))
    # Path to multirotor mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to multirotor mesh")
    if _v in (None, ''):
        parts.append("Path to multirotor mesh = '/MathWorksAerospaceContent/Vehicles/Rotorcraft/Multirotor/Mesh/SK_Quadcopter.SK_Quadcopter'")
    else:
        parts.append("Path to multirotor mesh = " + _one(_v))
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v in (None, ''):
        parts.append("Rotorcraft color = Red")
    else:
        parts.append("Rotorcraft color = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Rotorcraft name = SimulinkVehicle1")
    else:
        parts.append("Rotorcraft name = " + _one(_v))
    # Initial translation (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial translation (m)")
    if _v in (None, ''):
        parts.append("Initial translation of rotorcraft = zeros(6,3)")
    else:
        parts.append("Initial translation of rotorcraft = " + _one(_v))
    # Initial rotation (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation (rad)")
    if _v in (None, ''):
        parts.append("Rotorcraft rotation = zeros(6,3)")
    else:
        parts.append("Rotorcraft rotation = " + _one(_v))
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
    # Rotorcraft body Z offset (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotorcraft body Z offset (m)")
    if _v in (None, ''):
        parts.append("Rotorcraft body = Z offset 1.169")
    else:
        parts.append("Rotorcraft body = " + _one(_v))
    # Ground-contact location 1 (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground-contact location 1 (m)")
    if _v in (None, ''):
        parts.append("First ground contact location = [1.47 -1.04 1.169]")
    else:
        parts.append("First ground contact location = " + _one(_v))
    # Ground-contact location 2 (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground-contact location 2 (m)")
    if _v in (None, ''):
        parts.append("Second ground contact location = [-1.24 -1.04 1.169]")
    else:
        parts.append("Second ground contact location = " + _one(_v))
    # Ground-contact location 3 (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground-contact location 3 (m)")
    if _v in (None, ''):
        parts.append("Third ground contact location = [-1.24 1.04 1.169]")
    else:
        parts.append("Third ground contact location = " + _one(_v))
    # Ground-contact location 4 (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground-contact location 4 (m)")
    if _v in (None, ''):
        parts.append("Fourth ground contact location = [1.47 1.04 1.169]")
    else:
        parts.append("Fourth ground contact location = " + _one(_v))
    # Front tire radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire radius (m)")
    if _v in (None, ''):
        parts.append("Front gear tire radius = 0.196")
    else:
        parts.append("Front gear tire radius = " + _one(_v))
    # Left tire radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Left tire radius (m)")
    if _v in (None, ''):
        parts.append("Left gear tire radius = 0.203")
    else:
        parts.append("Left gear tire radius = " + _one(_v))
    # Right tire radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Right tire radius (m)")
    if _v in (None, ''):
        parts.append("Right gear tire radius = 0.203")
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
    # Landing light intensity (cd)：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing light intensity (cd)")
    if _v in (None, ''):
        parts.append("Landing lights intensity = 300000")
    else:
        parts.append("Landing lights intensity = " + _one(_v))
    # Landing light cone half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing light cone half angle (deg)")
    if _v in (None, ''):
        parts.append("Landing lights cone half angle = 15")
    else:
        parts.append("Landing lights cone half angle = " + _one(_v))
    # Landing light color [r g b]：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing light color [r g b]")
    if _v in (None, ''):
        parts.append("Landing light color = [1 1 1]")
    else:
        parts.append("Landing light color = " + _one(_v))
    # Landing light location：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing light location")
    if _v in (None, ''):
        parts.append("Landing light location = [0 0 0]")
    else:
        parts.append("Landing light location = " + _one(_v))
    # Landing light orientation (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Landing light orientation (deg)")
    if _v in (None, ''):
        parts.append("Landing light orientation = [0 0 0]")
    else:
        parts.append("Landing light orientation = " + _one(_v))
    # Nose light intensity (cd)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nose light intensity (cd)")
    if _v in (None, ''):
        parts.append("Nose lights intensity = 150000")
    else:
        parts.append("Nose lights intensity = " + _one(_v))
    # Nose light cone half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nose light cone half angle (deg)")
    if _v in (None, ''):
        parts.append("Nose light cone half angle = 36")
    else:
        parts.append("Nose light cone half angle = " + _one(_v))
    # Nose light location：要填值或数据，取实例值或占位符
    _v = _get(values, "Nose light location")
    if _v in (None, ''):
        parts.append("Nose light location = [0 0 0]")
    else:
        parts.append("Nose light location = " + _one(_v))
    # Nose light orientation (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nose light orientation (deg)")
    if _v in (None, ''):
        parts.append("Nose light orientation = [0 0 0]")
    else:
        parts.append("Nose light orientation = " + _one(_v))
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
    # Strobe light intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Strobe light intensity")
    if _v in (None, ''):
        parts.append("Strobe light intensity = 5000")
    else:
        parts.append("Strobe light intensity = " + _one(_v))
    # Strobe color [r g b]：要填值或数据，取实例值或占位符
    _v = _get(values, "Strobe color [r g b]")
    if _v in (None, ''):
        parts.append("Strobe color = [1 1 1]")
    else:
        parts.append("Strobe color = " + _one(_v))
    # Strobe period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Strobe period (s)")
    if _v in (None, ''):
        parts.append("Strobe period = 1.5")
    else:
        parts.append("Strobe period = " + _one(_v))
    # Strobe pulse width (% of period)：要填值或数据，取实例值或占位符
    _v = _get(values, "Strobe pulse width (% of period)")
    if _v in (None, ''):
        parts.append("Strobe pulse width = 6")
    else:
        parts.append("Strobe pulse width = " + _one(_v))
    # Beacon light intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Beacon light intensity")
    if _v in (None, ''):
        parts.append("Beacon light intensity = 4000")
    else:
        parts.append("Beacon light intensity = " + _one(_v))
    # Beacon color [r g b]：要填值或数据，取实例值或占位符
    _v = _get(values, "Beacon color [r g b]")
    if _v in (None, ''):
        parts.append("Beacon color = [1 0 0]")
    else:
        parts.append("Beacon color = " + _one(_v))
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

