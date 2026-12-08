# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Motorcycle.md
"""块描述：Simulation 3D Motorcycle（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Motorcycle"
TITLE = "Simulation 3D Motorcycle"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Motorcycle.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 3D 环境中实现摩托车"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "注意 使用 Simulation 3D Motorcycle 模块仿真模型需要 Simulink® 3D Animation™。 Simulation 3D Motorcycle 模块在 3D 仿真环境中实现一辆带两个车轮的摩托车。 要使用该模块，请确保模型中包含 Simulation 3D Scene Configuration 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "input", "摩托车平移 4 -by- 3 array"),
    ("Rotation", "input", "摩托车旋转 4 -by- 3 array"),
    ("Light controls", "input", "车辆灯光开启或关闭 1-by-5 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "Type", "choice", "Sports bike"),
    ("Color", "Color", "车辆颜色", "value", "Red"),
    ("Name", "Name", "摩托车的名称", "value", "SimulinkVehicle1"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
    ("Enable light controls, VehLightsControl", "Enable light controls, VehLightsControl", "控制车辆灯光", "toggle", "off"),
    ("Headlight color [R,G,B], HeadlightColor", "Headlight color [R,G,B], HeadlightColor", "前照灯颜色", "value", "[1,1,1]"),
    ("High beam intensity, HighBeamIntensity", "High beam intensity, HighBeamIntensity", "远光强度", "value", "100000"),
    ("Low beam intensity, LowBeamIntensity", "Low beam intensity, LowBeamIntensity", "近光强度", "value", "60000"),
    ("High beam cone half angle, HighBeamConeAngle", "High beam cone half angle, HighBeamConeAngle", "远光锥半角", "value", "1.22"),
    ("Low beam cone half angle, LowBeamConeAngle", "Low beam cone half angle, LowBeamConeAngle", "近光锥半角", "value", "1.22"),
    ("Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation", "Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation", "左前照灯光束方向", "value", "[0,0]"),
    ("Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation", "Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation", "右前照灯光束方向", "value", "[0,0]"),
    ("Brake light intensity, BrakelightIntensity", "Brake light intensity, BrakelightIntensity", "强度", "value", "500"),
    ("Turn signal light intensity, SignallightIntensity", "Turn signal light intensity, SignallightIntensity", "强度", "value", "500"),
    ("Period, SignallightPeriod", "Period, SignallightPeriod", "转向信号灯周期", "value", "1"),
    ("Pulse width, SignalPulseWidth", "Pulse width, SignalPulseWidth", "脉冲宽度", "value", "50"),
    ("Initial array values to translate vehicle per part, Translation", "Initial array values to translate vehicle per part, Translation", "摩托车初始平移 zeros( 4, 3", "value", ")"),
    ("Initial array values to rotate vehicle per part, Rotation", "Initial array values to rotate vehicle per part, Rotation", "摩托车初始旋转 zeros( 4, 3", "value", ")"),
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
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Type = Sports bike")
    elif _same(_v, "Sports bike"):
        parts.append("Type = Sports bike")
    elif _same(_v, "Motor bike"):
        parts.append("Type = Motor bike")
    elif _same(_v, "Scooter"):
        parts.append("Type = Scooter")
    else:
        parts.append("Type = " + _one(_v))
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v in (None, ''):
        parts.append("车辆颜色 = Red")
    else:
        parts.append("车辆颜色 = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("摩托车的名称 = SimulinkVehicle1")
    else:
        parts.append("摩托车的名称 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Enable light controls, VehLightsControl：开关量，if/else 分支
    _v = _get(values, "Enable light controls, VehLightsControl")
    if _v is None:
        parts.append("控制车辆灯光 = 关")
    elif _on(_v):
        parts.append("控制车辆灯光 = 开")
    else:
        parts.append("控制车辆灯光 = 关")
    # Headlight color [R,G,B], HeadlightColor：要填值或数据，取实例值或占位符
    _v = _get(values, "Headlight color [R,G,B], HeadlightColor")
    if _v in (None, ''):
        parts.append("前照灯颜色 = [1,1,1]")
    else:
        parts.append("前照灯颜色 = " + _one(_v))
    # High beam intensity, HighBeamIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "High beam intensity, HighBeamIntensity")
    if _v in (None, ''):
        parts.append("远光强度 = 100000")
    else:
        parts.append("远光强度 = " + _one(_v))
    # Low beam intensity, LowBeamIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Low beam intensity, LowBeamIntensity")
    if _v in (None, ''):
        parts.append("近光强度 = 60000")
    else:
        parts.append("近光强度 = " + _one(_v))
    # High beam cone half angle, HighBeamConeAngle：要填值或数据，取实例值或占位符
    _v = _get(values, "High beam cone half angle, HighBeamConeAngle")
    if _v in (None, ''):
        parts.append("远光锥半角 = 1.22")
    else:
        parts.append("远光锥半角 = " + _one(_v))
    # Low beam cone half angle, LowBeamConeAngle：要填值或数据，取实例值或占位符
    _v = _get(values, "Low beam cone half angle, LowBeamConeAngle")
    if _v in (None, ''):
        parts.append("近光锥半角 = 1.22")
    else:
        parts.append("近光锥半角 = " + _one(_v))
    # Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation：要填值或数据，取实例值或占位符
    _v = _get(values, "Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation")
    if _v in (None, ''):
        parts.append("左前照灯光束方向 = [0,0]")
    else:
        parts.append("左前照灯光束方向 = " + _one(_v))
    # Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation：要填值或数据，取实例值或占位符
    _v = _get(values, "Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation")
    if _v in (None, ''):
        parts.append("右前照灯光束方向 = [0,0]")
    else:
        parts.append("右前照灯光束方向 = " + _one(_v))
    # Brake light intensity, BrakelightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake light intensity, BrakelightIntensity")
    if _v in (None, ''):
        parts.append("强度 = 500")
    else:
        parts.append("强度 = " + _one(_v))
    # Turn signal light intensity, SignallightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn signal light intensity, SignallightIntensity")
    if _v in (None, ''):
        parts.append("强度 = 500")
    else:
        parts.append("强度 = " + _one(_v))
    # Period, SignallightPeriod：要填值或数据，取实例值或占位符
    _v = _get(values, "Period, SignallightPeriod")
    if _v in (None, ''):
        parts.append("转向信号灯周期 = 1")
    else:
        parts.append("转向信号灯周期 = " + _one(_v))
    # Pulse width, SignalPulseWidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse width, SignalPulseWidth")
    if _v in (None, ''):
        parts.append("脉冲宽度 = 50")
    else:
        parts.append("脉冲宽度 = " + _one(_v))
    # Initial array values to translate vehicle per part, Translation：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial array values to translate vehicle per part, Translation")
    if _v in (None, ''):
        parts.append("摩托车初始平移 zeros( 4, 3 = )")
    else:
        parts.append("摩托车初始平移 zeros( 4, 3 = " + _one(_v))
    # Initial array values to rotate vehicle per part, Rotation：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial array values to rotate vehicle per part, Rotation")
    if _v in (None, ''):
        parts.append("摩托车初始旋转 zeros( 4, 3 = )")
    else:
        parts.append("摩托车初始旋转 zeros( 4, 3 = " + _one(_v))

