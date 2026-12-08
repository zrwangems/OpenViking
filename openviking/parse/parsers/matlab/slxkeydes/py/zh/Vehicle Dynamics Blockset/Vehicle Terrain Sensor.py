# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Vehicle_Terrain_Sensor.md
"""块描述：Vehicle Terrain Sensor（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle Terrain Sensor"
TITLE = "Vehicle Terrain Sensor"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Vehicle_Terrain_Sensor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "车辆和轮胎到对象的距离"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "注意 使用 Vehicle Terrain Sensor 模块对模型进行仿真需要 Simulink® 3D Animation™。 Vehicle Terrain Sensor 模块实现射线追踪，以检测轮胎下方的地形和车辆前方的对象。具体而言，对于这些角色组件，该模块返回命中位置（在世界坐标系中）以及到对象的距离。 车辆车身、左前轮、右前轮、左后轮、右后轮。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VehCntr", "input", "车辆从中心到前方的距离 scalar"),
    ("TireRadii", "input", "轮胎半径 array"),
    ("Info", "output", "总线信号 bus"),
    ("VehHitDist", "output", "车辆前方到对象的距离 scalar"),
    ("TireHitDist", "output", "轮胎到地形的距离 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tag for actor in 3D scene, ActorTag", "Tag for actor in 3D scene, ActorTag", "名称", "value", "SimulinVehicle1"),
    ("Distance to vehicle center", "Distance to vehicle center", "选择", "choice", "Constant"),
    ("Distance to tire center", "Distance to tire center", "选择", "choice", "Constant"),
    ("Distance from vehicle center to front, VehCntrLngthVal", "Distance from vehicle center to front, VehCntrLngthVal", "车辆中心", "value", "0"),
    ("Distance from tire center to ground, TireRadiiVal", "Distance from tire center to ground, TireRadiiVal", "轮胎半径", "value", "0"),
    ("Vehicle body x-axis trace length, VehRayLngth", "Vehicle body x-axis trace length, VehRayLngth", "追踪长度", "value", "5"),
    ("Left front wheel z-axis trace length, LfRayLngth", "Left front wheel z-axis trace length, LfRayLngth", "追踪长度", "value", "5"),
    ("Right front wheel z-axis trace length, RfRayLngth", "Right front wheel z-axis trace length, RfRayLngth", "追踪长度", "value", "5"),
    ("Left rear wheel z-axis trace length, LrRayLngth", "Left rear wheel z-axis trace length, LrRayLngth", "追踪长度", "value", "5"),
    ("Right rear wheel z-axis trace length, RrRayLngth", "Right rear wheel z-axis trace length, RrRayLngth", "追踪长度", "value", "5"),
    ("Vehicle body x-axis trace offset, VehRayOffset", "Vehicle body x-axis trace offset, VehRayOffset", "设置车辆射线追踪偏移", "value", "0"),
    ("Left front wheel z-axis trace offset, LfRayOffset", "Left front wheel z-axis trace offset, LfRayOffset", "设置左前轮射线追踪偏移", "value", "0"),
    ("Right front wheel z-axis trace offset, RfRayOffset", "Right front wheel z-axis trace offset, RfRayOffset", "设置右前轮射线追踪偏移", "value", "0"),
    ("Left rear wheel z-axis trace offset, LrRayOffset", "Left rear wheel z-axis trace offset, LrRayOffset", "设置左后轮射线追踪偏移", "value", "0"),
    ("Right rear wheel z-axis trace offset, RrRayOffset", "Right rear wheel z-axis trace offset, RrRayOffset", "设置右后轮射线追踪偏移", "value", "0"),
    ("Vehicle body", "Vehicle body", "启用车辆车身射线追踪", "toggle", "on"),
    ("Left front tire", "Left front tire", "启用左前轮胎射线追踪", "toggle", "on"),
    ("Right front tire", "Right front tire", "启用右前轮胎射线追踪", "toggle", "on"),
    ("Left rear tire", "Left rear tire", "启用左后轮胎射线追踪", "toggle", "on"),
    ("Right rear tire", "Right rear tire", "启用右后轮胎射线追踪", "toggle", "on"),
    ("Trace line visualization", "Trace line visualization", "可视化射线追踪", "toggle", "on"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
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
        parts.append("名称 = SimulinVehicle1")
    else:
        parts.append("名称 = " + _one(_v))
    # Distance to vehicle center：选择量，按文档取值分支
    _v = _get(values, "Distance to vehicle center")
    if _v is None:
        parts.append("选择 = Constant")
    elif _same(_v, "Constant"):
        parts.append("选择 = Constant")
    elif _same(_v, "External input"):
        parts.append("选择 = External input")
    else:
        parts.append("选择 = " + _one(_v))
    # Distance to tire center：选择量，按文档取值分支
    _v = _get(values, "Distance to tire center")
    if _v is None:
        parts.append("选择 = Constant")
    elif _same(_v, "Constant"):
        parts.append("选择 = Constant")
    elif _same(_v, "External input"):
        parts.append("选择 = External input")
    else:
        parts.append("选择 = " + _one(_v))
    # Distance from vehicle center to front, VehCntrLngthVal：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance from vehicle center to front, VehCntrLngthVal")
    if _v in (None, ''):
        parts.append("车辆中心 = 0")
    else:
        parts.append("车辆中心 = " + _one(_v))
    # Distance from tire center to ground, TireRadiiVal：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance from tire center to ground, TireRadiiVal")
    if _v in (None, ''):
        parts.append("轮胎半径 = 0")
    else:
        parts.append("轮胎半径 = " + _one(_v))
    # Vehicle body x-axis trace length, VehRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle body x-axis trace length, VehRayLngth")
    if _v in (None, ''):
        parts.append("追踪长度 = 5")
    else:
        parts.append("追踪长度 = " + _one(_v))
    # Left front wheel z-axis trace length, LfRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Left front wheel z-axis trace length, LfRayLngth")
    if _v in (None, ''):
        parts.append("追踪长度 = 5")
    else:
        parts.append("追踪长度 = " + _one(_v))
    # Right front wheel z-axis trace length, RfRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Right front wheel z-axis trace length, RfRayLngth")
    if _v in (None, ''):
        parts.append("追踪长度 = 5")
    else:
        parts.append("追踪长度 = " + _one(_v))
    # Left rear wheel z-axis trace length, LrRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Left rear wheel z-axis trace length, LrRayLngth")
    if _v in (None, ''):
        parts.append("追踪长度 = 5")
    else:
        parts.append("追踪长度 = " + _one(_v))
    # Right rear wheel z-axis trace length, RrRayLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Right rear wheel z-axis trace length, RrRayLngth")
    if _v in (None, ''):
        parts.append("追踪长度 = 5")
    else:
        parts.append("追踪长度 = " + _one(_v))
    # Vehicle body x-axis trace offset, VehRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle body x-axis trace offset, VehRayOffset")
    if _v in (None, ''):
        parts.append("设置车辆射线追踪偏移 = 0")
    else:
        parts.append("设置车辆射线追踪偏移 = " + _one(_v))
    # Left front wheel z-axis trace offset, LfRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Left front wheel z-axis trace offset, LfRayOffset")
    if _v in (None, ''):
        parts.append("设置左前轮射线追踪偏移 = 0")
    else:
        parts.append("设置左前轮射线追踪偏移 = " + _one(_v))
    # Right front wheel z-axis trace offset, RfRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Right front wheel z-axis trace offset, RfRayOffset")
    if _v in (None, ''):
        parts.append("设置右前轮射线追踪偏移 = 0")
    else:
        parts.append("设置右前轮射线追踪偏移 = " + _one(_v))
    # Left rear wheel z-axis trace offset, LrRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Left rear wheel z-axis trace offset, LrRayOffset")
    if _v in (None, ''):
        parts.append("设置左后轮射线追踪偏移 = 0")
    else:
        parts.append("设置左后轮射线追踪偏移 = " + _one(_v))
    # Right rear wheel z-axis trace offset, RrRayOffset：要填值或数据，取实例值或占位符
    _v = _get(values, "Right rear wheel z-axis trace offset, RrRayOffset")
    if _v in (None, ''):
        parts.append("设置右后轮射线追踪偏移 = 0")
    else:
        parts.append("设置右后轮射线追踪偏移 = " + _one(_v))
    # Vehicle body：开关量，if/else 分支
    _v = _get(values, "Vehicle body")
    if _v is None:
        parts.append("启用车辆车身射线追踪 = 开")
    elif _on(_v):
        parts.append("启用车辆车身射线追踪 = 开")
    else:
        parts.append("启用车辆车身射线追踪 = 关")
    # Left front tire：开关量，if/else 分支
    _v = _get(values, "Left front tire")
    if _v is None:
        parts.append("启用左前轮胎射线追踪 = 开")
    elif _on(_v):
        parts.append("启用左前轮胎射线追踪 = 开")
    else:
        parts.append("启用左前轮胎射线追踪 = 关")
    # Right front tire：开关量，if/else 分支
    _v = _get(values, "Right front tire")
    if _v is None:
        parts.append("启用右前轮胎射线追踪 = 开")
    elif _on(_v):
        parts.append("启用右前轮胎射线追踪 = 开")
    else:
        parts.append("启用右前轮胎射线追踪 = 关")
    # Left rear tire：开关量，if/else 分支
    _v = _get(values, "Left rear tire")
    if _v is None:
        parts.append("启用左后轮胎射线追踪 = 开")
    elif _on(_v):
        parts.append("启用左后轮胎射线追踪 = 开")
    else:
        parts.append("启用左后轮胎射线追踪 = 关")
    # Right rear tire：开关量，if/else 分支
    _v = _get(values, "Right rear tire")
    if _v is None:
        parts.append("启用右后轮胎射线追踪 = 开")
    elif _on(_v):
        parts.append("启用右后轮胎射线追踪 = 开")
    else:
        parts.append("启用右后轮胎射线追踪 = 关")
    # Trace line visualization：开关量，if/else 分支
    _v = _get(values, "Trace line visualization")
    if _v is None:
        parts.append("可视化射线追踪 = 开")
    elif _on(_v):
        parts.append("可视化射线追踪 = 开")
    else:
        parts.append("可视化射线追踪 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))

