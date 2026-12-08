# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Lateral_Driver.md
"""块描述：Lateral Driver（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Lateral Driver"
TITLE = "Lateral Driver"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Lateral_Driver.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Lateral path-tracking controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Lateral Driver block implements a control model to generate normalized steering commands that track a lateral reference displacement. The normalized steering commands can vary between -1 to 1."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("LongRef", "input", "Longitudinal displacement reference scalar"),
    ("LatRef", "input", "Lateral displacement reference scalar"),
    ("EnblSteerOvr", "input", "Enable steering command override scalar"),
    ("SteerOvrCmd", "input", "Steering override command scalar"),
    ("SteerHld", "input", "Steering hold scalar"),
    ("SteerZero", "input", "Disable steering command scalar"),
    ("YawRef", "input", "Yaw angle reference scalar"),
    ("RefPose", "input", "Reference pose [ x, y, Θ ] vector"),
    ("VelFdbk", "input", "Longitudinal vehicle velocity scalar"),
    ("CurrPose", "input", "Current pose [ x, y, Θ ] vector"),
    ("LatFdbk", "input", "Lateral displacement scalar"),
    ("LatVelFdbk", "input", "Lateral vehicle velocity scalar"),
    ("YawFdbk", "input", "Vehicle yaw angle scalar"),
    ("YawVelFdbk", "input", "Yaw rate scalar"),
    ("Info", "output", "Bus signal bus"),
    ("SteerCmd", "output", "Steer angle command scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Steering override", "Steering override", "Override steering command", "toggle", "off"),
    ("Steering hold", "Steering hold", "Hold steering command", "toggle", "off"),
    ("Steering disable", "Steering disable", "Disable steering command", "toggle", "off"),
    ("Output handwheel angle", "Output handwheel angle", "Steering port units in rad", "toggle", "off"),
    ("Lateral control type, controlTypeLat", "Lateral control type, controlTypeLat", "Controller", "choice", "Predictive"),
    ("Angular units, angUnits", "Angular units, angUnits", "Input and output port angular units", "choice", "rad"),
    ("Driver response time, tau", "Driver response time, tau", "Response time", "value", "0.1"),
    ("Preview distance, L", "Preview distance, L", "Distance", "value", "3"),
    ("Vector input for poses", "Vector input for poses", "Select to create RefPose and CurrPose input ports", "toggle", "off"),
    ("Include dynamics", "Include dynamics", "Select to include dynamics", "toggle", "off"),
    ("Position gain of forward motion, PositionGainF", "Position gain of forward motion, PositionGainF", "Position gain of vehicle in forward motion", "value", "2.5"),
    ("Position gain of reverse motion, PositionGainR", "Position gain of reverse motion, PositionGainR", "Position gain of vehicle in reverse motion", "value", "2.5"),
    ("Yaw rate feedback gain, YawRateGain", "Yaw rate feedback gain, YawRateGain", "Yaw rate feedback gain", "value", ".2"),
    ("Steering angle feedback gain, DelayGain", "Steering angle feedback gain, DelayGain", "Steering angle feedback gain", "value", ".2"),
    ("Forward location of tire, a", "Forward location of tire, a", "Along vehicle longitudinal axis", "value", "1.41"),
    ("Rearward location of tire, b", "Rearward location of tire, b", "Along vehicle longitudinal axis", "value", "1.41"),
    ("Vehicle mass, m", "Vehicle mass, m", "Mass", "value", "2016"),
    ("Front tire cornering coefficient, Cy_f", "Front tire cornering coefficient, Cy_f", "Coefficient", "value", "25266"),
    ("Rear tire cornering coefficient, Cy_r", "Rear tire cornering coefficient, Cy_r", "Coefficient", "value", "70933"),
    ("Vehicle rotational inertia, I", "Vehicle rotational inertia, I", "Inertia about yaw axis", "value", "4013"),
    ("Nominal steering ratio, Ksteer", "Nominal steering ratio, Ksteer", "Steering ratio", "value", "18"),
    ("Tire wheel angle limit, theta", "Tire wheel angle limit, theta", "Angle limit", "value", "45*pi/180"),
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
    # Steering override：开关量，if/else 分支
    _v = _get(values, "Steering override")
    if _v is None:
        parts.append("Override steering command = off")
    elif _on(_v):
        parts.append("Override steering command = on")
    else:
        parts.append("Override steering command = off")
    # Steering hold：开关量，if/else 分支
    _v = _get(values, "Steering hold")
    if _v is None:
        parts.append("Hold steering command = off")
    elif _on(_v):
        parts.append("Hold steering command = on")
    else:
        parts.append("Hold steering command = off")
    # Steering disable：开关量，if/else 分支
    _v = _get(values, "Steering disable")
    if _v is None:
        parts.append("Disable steering command = off")
    elif _on(_v):
        parts.append("Disable steering command = on")
    else:
        parts.append("Disable steering command = off")
    # Output handwheel angle：开关量，if/else 分支
    _v = _get(values, "Output handwheel angle")
    if _v is None:
        parts.append("Steering port units in rad = off")
    elif _on(_v):
        parts.append("Steering port units in rad = on")
    else:
        parts.append("Steering port units in rad = off")
    # Lateral control type, controlTypeLat：选择量，按文档取值分支
    _v = _get(values, "Lateral control type, controlTypeLat")
    if _v is None:
        parts.append("Controller = Predictive")
    elif _same(_v, "Predictive"):
        parts.append("Controller = Predictive")
    elif _same(_v, "Stanley"):
        parts.append("Controller = Stanley")
    else:
        parts.append("Controller = " + _one(_v))
    # Angular units, angUnits：选择量，按文档取值分支
    _v = _get(values, "Angular units, angUnits")
    if _v is None:
        parts.append("Input and output port angular units = rad")
    elif _same(_v, "rad"):
        parts.append("Input and output port angular units = rad")
    elif _same(_v, "deg"):
        parts.append("Input and output port angular units = deg")
    else:
        parts.append("Input and output port angular units = " + _one(_v))
    # Driver response time, tau：要填值或数据，取实例值或占位符
    _v = _get(values, "Driver response time, tau")
    if _v in (None, ''):
        parts.append("Response time = 0.1")
    else:
        parts.append("Response time = " + _one(_v))
    # Preview distance, L：要填值或数据，取实例值或占位符
    _v = _get(values, "Preview distance, L")
    if _v in (None, ''):
        parts.append("Distance = 3")
    else:
        parts.append("Distance = " + _one(_v))
    # Vector input for poses：开关量，if/else 分支
    _v = _get(values, "Vector input for poses")
    if _v is None:
        parts.append("Select to create RefPose and CurrPose input ports = off")
    elif _on(_v):
        parts.append("Select to create RefPose and CurrPose input ports = on")
    else:
        parts.append("Select to create RefPose and CurrPose input ports = off")
    # Include dynamics：开关量，if/else 分支
    _v = _get(values, "Include dynamics")
    if _v is None:
        parts.append("Select to include dynamics = off")
    elif _on(_v):
        parts.append("Select to include dynamics = on")
    else:
        parts.append("Select to include dynamics = off")
    # Position gain of forward motion, PositionGainF：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of forward motion, PositionGainF")
    if _v in (None, ''):
        parts.append("Position gain of vehicle in forward motion = 2.5")
    else:
        parts.append("Position gain of vehicle in forward motion = " + _one(_v))
    # Position gain of reverse motion, PositionGainR：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of reverse motion, PositionGainR")
    if _v in (None, ''):
        parts.append("Position gain of vehicle in reverse motion = 2.5")
    else:
        parts.append("Position gain of vehicle in reverse motion = " + _one(_v))
    # Yaw rate feedback gain, YawRateGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw rate feedback gain, YawRateGain")
    if _v in (None, ''):
        parts.append("Yaw rate feedback gain = .2")
    else:
        parts.append("Yaw rate feedback gain = " + _one(_v))
    # Steering angle feedback gain, DelayGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle feedback gain, DelayGain")
    if _v in (None, ''):
        parts.append("Steering angle feedback gain = .2")
    else:
        parts.append("Steering angle feedback gain = " + _one(_v))
    # Forward location of tire, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward location of tire, a")
    if _v in (None, ''):
        parts.append("Along vehicle longitudinal axis = 1.41")
    else:
        parts.append("Along vehicle longitudinal axis = " + _one(_v))
    # Rearward location of tire, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Rearward location of tire, b")
    if _v in (None, ''):
        parts.append("Along vehicle longitudinal axis = 1.41")
    else:
        parts.append("Along vehicle longitudinal axis = " + _one(_v))
    # Vehicle mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass, m")
    if _v in (None, ''):
        parts.append("Mass = 2016")
    else:
        parts.append("Mass = " + _one(_v))
    # Front tire cornering coefficient, Cy_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire cornering coefficient, Cy_f")
    if _v in (None, ''):
        parts.append("Coefficient = 25266")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Rear tire cornering coefficient, Cy_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear tire cornering coefficient, Cy_r")
    if _v in (None, ''):
        parts.append("Coefficient = 70933")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Vehicle rotational inertia, I：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle rotational inertia, I")
    if _v in (None, ''):
        parts.append("Inertia about yaw axis = 4013")
    else:
        parts.append("Inertia about yaw axis = " + _one(_v))
    # Nominal steering ratio, Ksteer：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal steering ratio, Ksteer")
    if _v in (None, ''):
        parts.append("Steering ratio = 18")
    else:
        parts.append("Steering ratio = " + _one(_v))
    # Tire wheel angle limit, theta：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire wheel angle limit, theta")
    if _v in (None, ''):
        parts.append("Angle limit = 45*pi/180")
    else:
        parts.append("Angle limit = " + _one(_v))

