# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Vehicle_Terrain_Sensor.md
"""块描述：Vehicle Terrain Sensor（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle Terrain Sensor"
TITLE = "Vehicle Terrain Sensor"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Vehicle_Terrain_Sensor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Vehicle and tire distances to objects"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Vehicle Terrain Sensor block requires Simulink® 3D Animation™. The Vehicle Terrain Sensor block implements ray tracing to detect the terrain below the tires and objects in front of the vehicle."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VehCntr", "input", "Vehicle distance from center to front scalar"),
    ("TireRadii", "input", "Tire radii array"),
    ("Info", "output", "Bus signal bus"),
    ("VehHitDist", "output", "Front of vehicle distance to object scalar"),
    ("TireHitDist", "output", "Tire distance to terrain vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tag for actor in 3D scene, ActorTag", "Tag for actor in 3D scene, ActorTag", "Name", "value", "SimulinVehicle1"),
    ("Distance to vehicle center", "Distance to vehicle center", "Selection", "choice", "Constant"),
    ("Distance to tire center", "Distance to tire center", "Selection", "choice", "Constant"),
    ("Distance from vehicle center to front, VehCntrLngthVal", "Distance from vehicle center to front, VehCntrLngthVal", "Vehicle center", "value", "0"),
    ("Distance from tire center to ground, TireRadiiVal", "Distance from tire center to ground, TireRadiiVal", "Tire radii", "value", "0"),
    ("Vehicle body x-axis trace length, VehRayLngth", "Vehicle body x-axis trace length, VehRayLngth", "Trace length", "value", "5"),
    ("Left front wheel z-axis trace length, LfRayLngth", "Left front wheel z-axis trace length, LfRayLngth", "Trace length", "value", "5"),
    ("Right front wheel z-axis trace length, RfRayLngth", "Right front wheel z-axis trace length, RfRayLngth", "Trace length", "value", "5"),
    ("Left rear wheel z-axis trace length, LrRayLngth", "Left rear wheel z-axis trace length, LrRayLngth", "Trace length", "value", "5"),
    ("Right rear wheel z-axis trace length, RrRayLngth", "Right rear wheel z-axis trace length, RrRayLngth", "Trace length", "value", "5"),
    ("Vehicle body x-axis trace offset, VehRayOffset", "Vehicle body x-axis trace offset, VehRayOffset", "Offset the vehicle ray trace", "value", "0"),
    ("Left front wheel z-axis trace offset, LfRayOffset", "Left front wheel z-axis trace offset, LfRayOffset", "Offset the left front wheel ray trace", "value", "0"),
    ("Right front wheel z-axis trace offset, RfRayOffset", "Right front wheel z-axis trace offset, RfRayOffset", "Offset the right front wheel ray trace", "value", "0"),
    ("Left rear wheel z-axis trace offset, LrRayOffset", "Left rear wheel z-axis trace offset, LrRayOffset", "Offset the left rear wheel ray trace", "value", "0"),
    ("Right rear wheel z-axis trace offset, RrRayOffset", "Right rear wheel z-axis trace offset, RrRayOffset", "Offset the right rear wheel ray trace", "value", "0"),
    ("Vehicle body", "Vehicle body", "Enable vehicle body ray tracing", "toggle", "on"),
    ("Left front tire", "Left front tire", "Enable left front tire ray tracing", "toggle", "on"),
    ("Right front tire", "Right front tire", "Enable right front tire ray tracing", "toggle", "on"),
    ("Left rear tire", "Left rear tire", "Enable left rear tire ray tracing", "toggle", "on"),
    ("Right rear tire", "Right rear tire", "Enable right rear tire ray tracing", "toggle", "on"),
    ("Trace line visualization", "Trace line visualization", "Visualize ray traces", "toggle", "on"),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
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
    # Tag for actor in 3D scene, ActorTag：要填值或数据，取实例值或占位符
    _v = _get(values, "Tag for actor in 3D scene, ActorTag")
    if _v in (None, ''):
        parts.append("Name = SimulinVehicle1")
    else:
        parts.append("Name = " + _one(_v))
    # Distance to vehicle center：选择量，按文档取值分支
    _v = _get(values, "Distance to vehicle center")
    if _v is None:
        parts.append("Selection = Constant")
    elif _same(_v, "Constant"):
        parts.append("Selection = Constant")
    elif _same(_v, "External input"):
        parts.append("Selection = External input")
    else:
        parts.append("Selection = " + _one(_v))
    # Distance to tire center：选择量，按文档取值分支
    _v = _get(values, "Distance to tire center")
    if _v is None:
        parts.append("Selection = Constant")
    elif _same(_v, "Constant"):
        parts.append("Selection = Constant")
    elif _same(_v, "External input"):
        parts.append("Selection = External input")
    else:
        parts.append("Selection = " + _one(_v))
    # Distance from vehicle center to front, VehCntrLngthVal：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance from vehicle center to front, VehCntrLngthVal")
    if _v in (None, ''):
        parts.append("Vehicle center = 0")
    else:
        parts.append("Vehicle center = " + _one(_v))
    # Distance from tire center to ground, TireRadiiVal：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance from tire center to ground, TireRadiiVal")
    if _v in (None, ''):
        parts.append("Tire radii = 0")
    else:
        parts.append("Tire radii = " + _one(_v))
    # Vehicle body x-axis trace length, VehRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle body x-axis trace length, VehRayLngth")
    if _v in (None, ''):
        parts.append("Trace length = 5")
    else:
        parts.append("Trace length = " + _one(_v))
    # Left front wheel z-axis trace length, LfRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Left front wheel z-axis trace length, LfRayLngth")
    if _v in (None, ''):
        parts.append("Trace length = 5")
    else:
        parts.append("Trace length = " + _one(_v))
    # Right front wheel z-axis trace length, RfRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Right front wheel z-axis trace length, RfRayLngth")
    if _v in (None, ''):
        parts.append("Trace length = 5")
    else:
        parts.append("Trace length = " + _one(_v))
    # Left rear wheel z-axis trace length, LrRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Left rear wheel z-axis trace length, LrRayLngth")
    if _v in (None, ''):
        parts.append("Trace length = 5")
    else:
        parts.append("Trace length = " + _one(_v))
    # Right rear wheel z-axis trace length, RrRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Right rear wheel z-axis trace length, RrRayLngth")
    if _v in (None, ''):
        parts.append("Trace length = 5")
    else:
        parts.append("Trace length = " + _one(_v))
    # Vehicle body x-axis trace offset, VehRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle body x-axis trace offset, VehRayOffset")
    if _v in (None, ''):
        parts.append("Offset the vehicle ray trace = 0")
    else:
        parts.append("Offset the vehicle ray trace = " + _one(_v))
    # Left front wheel z-axis trace offset, LfRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Left front wheel z-axis trace offset, LfRayOffset")
    if _v in (None, ''):
        parts.append("Offset the left front wheel ray trace = 0")
    else:
        parts.append("Offset the left front wheel ray trace = " + _one(_v))
    # Right front wheel z-axis trace offset, RfRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Right front wheel z-axis trace offset, RfRayOffset")
    if _v in (None, ''):
        parts.append("Offset the right front wheel ray trace = 0")
    else:
        parts.append("Offset the right front wheel ray trace = " + _one(_v))
    # Left rear wheel z-axis trace offset, LrRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Left rear wheel z-axis trace offset, LrRayOffset")
    if _v in (None, ''):
        parts.append("Offset the left rear wheel ray trace = 0")
    else:
        parts.append("Offset the left rear wheel ray trace = " + _one(_v))
    # Right rear wheel z-axis trace offset, RrRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Right rear wheel z-axis trace offset, RrRayOffset")
    if _v in (None, ''):
        parts.append("Offset the right rear wheel ray trace = 0")
    else:
        parts.append("Offset the right rear wheel ray trace = " + _one(_v))
    # Vehicle body：开关量，if/else 分支
    _v = _get(values, "Vehicle body")
    if _v is None:
        parts.append("Enable vehicle body ray tracing = on")
    elif _on(_v):
        parts.append("Enable vehicle body ray tracing = on")
    else:
        parts.append("Enable vehicle body ray tracing = off")
    # Left front tire：开关量，if/else 分支
    _v = _get(values, "Left front tire")
    if _v is None:
        parts.append("Enable left front tire ray tracing = on")
    elif _on(_v):
        parts.append("Enable left front tire ray tracing = on")
    else:
        parts.append("Enable left front tire ray tracing = off")
    # Right front tire：开关量，if/else 分支
    _v = _get(values, "Right front tire")
    if _v is None:
        parts.append("Enable right front tire ray tracing = on")
    elif _on(_v):
        parts.append("Enable right front tire ray tracing = on")
    else:
        parts.append("Enable right front tire ray tracing = off")
    # Left rear tire：开关量，if/else 分支
    _v = _get(values, "Left rear tire")
    if _v is None:
        parts.append("Enable left rear tire ray tracing = on")
    elif _on(_v):
        parts.append("Enable left rear tire ray tracing = on")
    else:
        parts.append("Enable left rear tire ray tracing = off")
    # Right rear tire：开关量，if/else 分支
    _v = _get(values, "Right rear tire")
    if _v is None:
        parts.append("Enable right rear tire ray tracing = on")
    elif _on(_v):
        parts.append("Enable right rear tire ray tracing = on")
    else:
        parts.append("Enable right rear tire ray tracing = off")
    # Trace line visualization：开关量，if/else 分支
    _v = _get(values, "Trace line visualization")
    if _v is None:
        parts.append("Visualize ray traces = on")
    elif _on(_v):
        parts.append("Visualize ray traces = on")
    else:
        parts.append("Visualize ray traces = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))

