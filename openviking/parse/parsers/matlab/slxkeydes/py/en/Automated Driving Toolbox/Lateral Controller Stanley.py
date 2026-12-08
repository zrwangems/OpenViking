# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Vehicle Control/Lateral_Controller_Stanley.md
"""块描述：Lateral Controller Stanley（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Lateral Controller Stanley"
TITLE = "Lateral Controller Stanley"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Vehicle Control/Lateral_Controller_Stanley.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Control steering angle of vehicle for path following by using Stanley method"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Lateral Controller Stanley block computes the steering angle command, in degrees, that adjusts the current pose of a vehicle to match a reference pose, given the vehicle's current velocity and direction."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("RefPose", "input", "Reference pose [ x, y, Θ ] vector"),
    ("CurrPose", "input", "Current pose [ x, y, Θ ] vector"),
    ("CurrVelocity", "input", "Current longitudinal velocity real scalar"),
    ("Direction", "input", "Driving direction of vehicle 1 (forward motion) | -1 (reverse motion)"),
    ("Curvature", "input", "Curvature of path real scalar"),
    ("CurrYawRate", "input", "Current yaw rate real scalar"),
    ("CurrSteer", "input", "Current steering angle real scalar"),
    ("SteerCmd", "output", "Steering angle command real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Vehicle model", "Vehicle model", "Vehicle model", "choice", "Kinematic bicycle model"),
    ("Position gain of forward motion", "Position gain of forward motion", "Position gain of vehicle in forward motion", "value", "2.5"),
    ("Position gain of reverse motion", "Position gain of reverse motion", "Position gain of vehicle in reverse motion", "value", "2.5"),
    ("Yaw rate feedback gain", "Yaw rate feedback gain", "Yaw rate feedback gain", "value", "2.5"),
    ("Steering angle feedback gain", "Steering angle feedback gain", "Steering angle feedback gain", "value", "2.5"),
    ("Wheelbase of vehicle (m)", "Wheelbase of vehicle (m)", "Distance between front and rear axle", "value", "2.8"),
    ("Vehicle mass (kg)", "Vehicle mass (kg)", "Vehicle mass", "value", "1575"),
    ("Longitudinal distance from center of mass to front axle (m)", "Longitudinal distance from center of mass to front axle (m)", "Distance to front axle", "value", "1.2"),
    ("Longitudinal distance from center of mass to rear axle (m)", "Longitudinal distance from center of mass to rear axle (m)", "Distance to rear axle", "value", "1.6"),
    ("Front tire corner stiffness (N/rad)", "Front tire corner stiffness (N/rad)", "Cornering stiffness of front tires", "value", "19000"),
    ("Maximum steering angle (deg)", "Maximum steering angle (deg)", "Maximum allowed steering angle", "value", "35"),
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
    # Vehicle model：选择量，按文档取值分支
    _v = _get(values, "Vehicle model")
    if _v is None:
        parts.append("Vehicle model = Kinematic bicycle model")
    elif _same(_v, "Kinematic bicycle model"):
        parts.append("Vehicle model = Kinematic bicycle model")
    elif _same(_v, "Dynamic bicycle model"):
        parts.append("Vehicle model = Dynamic bicycle model")
    else:
        parts.append("Vehicle model = " + _one(_v))
    # Position gain of forward motion：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of forward motion")
    if _v in (None, ''):
        parts.append("Position gain of vehicle in forward motion = 2.5")
    else:
        parts.append("Position gain of vehicle in forward motion = " + _one(_v))
    # Position gain of reverse motion：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of reverse motion")
    if _v in (None, ''):
        parts.append("Position gain of vehicle in reverse motion = 2.5")
    else:
        parts.append("Position gain of vehicle in reverse motion = " + _one(_v))
    # Yaw rate feedback gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw rate feedback gain")
    if _v in (None, ''):
        parts.append("Yaw rate feedback gain = 2.5")
    else:
        parts.append("Yaw rate feedback gain = " + _one(_v))
    # Steering angle feedback gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle feedback gain")
    if _v in (None, ''):
        parts.append("Steering angle feedback gain = 2.5")
    else:
        parts.append("Steering angle feedback gain = " + _one(_v))
    # Wheelbase of vehicle (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheelbase of vehicle (m)")
    if _v in (None, ''):
        parts.append("Distance between front and rear axle = 2.8")
    else:
        parts.append("Distance between front and rear axle = " + _one(_v))
    # Vehicle mass (kg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass (kg)")
    if _v in (None, ''):
        parts.append("Vehicle mass = 1575")
    else:
        parts.append("Vehicle mass = " + _one(_v))
    # Longitudinal distance from center of mass to front axle (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to front axle (m)")
    if _v in (None, ''):
        parts.append("Distance to front axle = 1.2")
    else:
        parts.append("Distance to front axle = " + _one(_v))
    # Longitudinal distance from center of mass to rear axle (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of mass to rear axle (m)")
    if _v in (None, ''):
        parts.append("Distance to rear axle = 1.6")
    else:
        parts.append("Distance to rear axle = " + _one(_v))
    # Front tire corner stiffness (N/rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire corner stiffness (N/rad)")
    if _v in (None, ''):
        parts.append("Cornering stiffness of front tires = 19000")
    else:
        parts.append("Cornering stiffness of front tires = " + _one(_v))
    # Maximum steering angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum steering angle (deg)")
    if _v in (None, ''):
        parts.append("Maximum allowed steering angle = 35")
    else:
        parts.append("Maximum allowed steering angle = " + _one(_v))

