# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Predictive_Driver.md
"""块描述：Predictive Driver（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Predictive Driver"
TITLE = "Predictive Driver"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Predictive_Driver.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Predictive driver controller to track longitudinal speed and lateral path"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Predictive Driver block implements a controller that generates normalized steering, acceleration, and braking commands to track longitudinal velocity and a lateral reference displacement."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VelRef", "input", "Reference vehicle velocity scalar"),
    ("LongRef", "input", "Longitudinal displacement reference scalar"),
    ("LatRef", "input", "Lateral displacement reference scalar"),
    ("YawRef", "input", "Yaw angle reference scalar"),
    ("EnblSteerOvr", "input", "Enable steering command override scalar"),
    ("SteerOvrCmd", "input", "Steering override command scalar"),
    ("SteerHld", "input", "Steering hold scalar"),
    ("SteerZero", "input", "Disable steering command scalar"),
    ("EnblAccelOvr", "input", "Enable acceleration command override scalar"),
    ("AccelOvrCmd", "input", "Acceleration override command scalar"),
    ("AccelHld", "input", "Acceleration hold scalar"),
    ("AccelZero", "input", "Disable acceleration command scalar"),
    ("EnblDecelOvr", "input", "Enable deceleration command override scalar"),
    ("DecelOvrCmd", "input", "Deceleration override command scalar"),
    ("DecelHld", "input", "Deceleration hold scalar"),
    ("DecelZero", "input", "Disable deceleration command scalar"),
    ("ExtGear", "input", "Gear scalar"),
    ("Grade", "input", "Road grade angle scalar"),
    ("Curvature", "input", "Path curvature scalar"),
    ("RefPose", "input", "Reference pose [ X ref, Y ref, φ ref ] vector"),
    ("VelFdbk", "input", "Longitudinal vehicle velocity scalar"),
    ("CurrPose", "input", "Current pose [ X curr, Y curr, φ curr ] vector"),
    ("LatFdbk", "input", "Lateral displacement scalar"),
    ("LatVelFdbk", "input", "Lateral vehicle velocity scalar"),
    ("YawFdbk", "input", "Vehicle yaw angle scalar"),
    ("YawVelFdbk", "input", "Yaw rate scalar"),
    ("Info", "output", "Bus signal bus"),
    ("SteerCmd", "output", "Steer angle command scalar"),
    ("AccelCmd", "output", "Commanded vehicle acceleration scalar"),
    ("DecelCmd", "output", "Commanded vehicle deceleration scalar"),
    ("GearCmd", "output", "Commanded vehicle gear scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Accelerator override", "Accelerator override", "Override acceleration command", "toggle", "off"),
    ("Accelerator hold", "Accelerator hold", "Hold acceleration command", "toggle", "off"),
    ("Accelerator disable", "Accelerator disable", "Disable acceleration command", "toggle", "off"),
    ("Decelerator override", "Decelerator override", "Override deceleration command", "toggle", "off"),
    ("Decelerator hold", "Decelerator hold", "Hold deceleration command", "toggle", "off"),
    ("Decelerator disable", "Decelerator disable", "Disable deceleration command", "toggle", "off"),
    ("Steering override", "Steering override", "Override steering command", "toggle", "off"),
    ("Steering hold", "Steering hold", "Hold steering command", "toggle", "off"),
    ("Steering disable", "Steering disable", "Disable steering command", "toggle", "off"),
    ("Longitudinal control type, cntrlType", "Longitudinal control type, cntrlType", "Longitudinal control", "choice", "PI"),
    ("Lateral control type, controlTypeLat", "Lateral control type, controlTypeLat", "Controller", "choice", "Predictive"),
    ("Shift type, shftType", "Shift type, shftType", "Shift type", "choice", "None"),
    ("Longitudinal velocity units, velUnits", "Longitudinal velocity units, velUnits", "Velocity units m/s", "value", None),
    ("Angular units, angUnits", "Angular units, angUnits", "Yaw, steering, and pose angle units", "choice", "rad"),
    ("Output gear signal", "Output gear signal", "Create GearCmd output port", "toggle", "off"),
    ("Output handwheel angle", "Output handwheel angle", "Steering port units in rad", "toggle", "off"),
    ("Proportional gain, Kp", "Proportional gain, Kp", "Gain", "value", "10"),
    ("Integral gain, Ki", "Integral gain, Ki", "Gain", "value", "5"),
    ("Velocity feed-forward, Kff", "Velocity feed-forward, Kff", "Gain", "value", ".1"),
    ("Grade angle feed-forward, Kg", "Grade angle feed-forward, Kg", "Gain", "value", "0"),
    ("Velocity gain breakpoints, VehVelVec", "Velocity gain breakpoints, VehVelVec", "Breakpoints", "value", "[0 100]"),
    ("Velocity feed-forward gain values, KffVec", "Velocity feed-forward gain values, KffVec", "Gain", "value", "[.1.1]"),
    ("Proportional gain values, KpVec", "Proportional gain values, KpVec", "Gain", "value", "[10 10]"),
    ("Integral gain values, KiVec", "Integral gain values, KiVec", "Gain", "value", "[5 5]"),
    ("Grade angle feed-forward values, KgVec", "Grade angle feed-forward values, KgVec", "Grade gain", "value", "[0 0]"),
    ("Nominal speed, vnom", "Nominal speed, vnom", "Nominal vehicle speed", "value", "5"),
    ("Anti-windup, Kaw", "Anti-windup, Kaw", "Gain", "value", "1"),
    ("Error filter time constant, tauerr", "Error filter time constant, tauerr", "Filter", "value", ".01"),
    ("Driver response time, tau", "Driver response time, tau", "Response time", "value", "0.1"),
    ("Preview distance, L", "Preview distance, L", "Distance", "value", "3"),
    ("Effective vehicle total tractive force, Kpt", "Effective vehicle total tractive force, Kpt", "Tractive force", "value", "3000"),
    ("Rolling resistance coefficient, aR", "Rolling resistance coefficient, aR", "Resistance", "value", "200"),
    ("Rolling and driveline resistance coefficient, bR", "Rolling and driveline resistance coefficient, bR", "Resistance", "value", "2.5"),
    ("Aerodynamic drag coefficient, cR", "Aerodynamic drag coefficient, cR", "Drag", "value", ".5"),
    ("Gravitational constant, g", "Gravitational constant, g", "Gravitational constant", "value", "9.81"),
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
    ("Initial gear, GearInit", "Initial gear, GearInit", "Initial gear", "value", "0"),
    ("Time required to shift, tShift", "Time required to shift, tShift", "Time", "value", ".1"),
    ("Up and down shift accelerator pedal positions, pdlVec", "Up and down shift accelerator pedal positions, pdlVec", "Pedal position breakpoints", "value", "[0.1 0.4 0.5 0.9]"),
    ("Upshift velocity data table, upShftTbl", "Upshift velocity data table, upShftTbl", "Table [m-by-n] array", "value", None),
    ("Downshift velocity data table, dwnShftTbl", "Downshift velocity data table, dwnShftTbl", "Table [m-by-n] array", "value", None),
    ("Time required to shift, tClutch", "Time required to shift, tClutch", "Time", "value", ".5"),
    ("Time required to engage reverse from neutral, tRev", "Time required to engage reverse from neutral, tRev", "Time", "value", ".5"),
    ("Time required to engage park from neutral, tPark", "Time required to engage park from neutral, tPark", "Time", "value", "120"),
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
    # Accelerator override：开关量，if/else 分支
    _v = _get(values, "Accelerator override")
    if _v is None:
        parts.append("Override acceleration command = off")
    elif _on(_v):
        parts.append("Override acceleration command = on")
    else:
        parts.append("Override acceleration command = off")
    # Accelerator hold：开关量，if/else 分支
    _v = _get(values, "Accelerator hold")
    if _v is None:
        parts.append("Hold acceleration command = off")
    elif _on(_v):
        parts.append("Hold acceleration command = on")
    else:
        parts.append("Hold acceleration command = off")
    # Accelerator disable：开关量，if/else 分支
    _v = _get(values, "Accelerator disable")
    if _v is None:
        parts.append("Disable acceleration command = off")
    elif _on(_v):
        parts.append("Disable acceleration command = on")
    else:
        parts.append("Disable acceleration command = off")
    # Decelerator override：开关量，if/else 分支
    _v = _get(values, "Decelerator override")
    if _v is None:
        parts.append("Override deceleration command = off")
    elif _on(_v):
        parts.append("Override deceleration command = on")
    else:
        parts.append("Override deceleration command = off")
    # Decelerator hold：开关量，if/else 分支
    _v = _get(values, "Decelerator hold")
    if _v is None:
        parts.append("Hold deceleration command = off")
    elif _on(_v):
        parts.append("Hold deceleration command = on")
    else:
        parts.append("Hold deceleration command = off")
    # Decelerator disable：开关量，if/else 分支
    _v = _get(values, "Decelerator disable")
    if _v is None:
        parts.append("Disable deceleration command = off")
    elif _on(_v):
        parts.append("Disable deceleration command = on")
    else:
        parts.append("Disable deceleration command = off")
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
    # Longitudinal control type, cntrlType：选择量，按文档取值分支
    _v = _get(values, "Longitudinal control type, cntrlType")
    if _v is None:
        parts.append("Longitudinal control = PI")
    elif _same(_v, "PI"):
        parts.append("Longitudinal control = PI")
    elif _same(_v, "Scheduled PI"):
        parts.append("Longitudinal control = Scheduled PI")
    elif _same(_v, "Predictive"):
        parts.append("Longitudinal control = Predictive")
    else:
        parts.append("Longitudinal control = " + _one(_v))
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
    # Shift type, shftType：选择量，按文档取值分支
    _v = _get(values, "Shift type, shftType")
    if _v is None:
        parts.append("Shift type = None")
    elif _same(_v, "None"):
        parts.append("Shift type = None")
    elif _same(_v, "Reverse, Neutral, Drive"):
        parts.append("Shift type = Reverse, Neutral, Drive")
    elif _same(_v, "Scheduled"):
        parts.append("Shift type = Scheduled")
    elif _same(_v, "External"):
        parts.append("Shift type = External")
    else:
        parts.append("Shift type = " + _one(_v))
    # Longitudinal velocity units, velUnits：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity units, velUnits")
    if _v not in (None, ''):
        parts.append("Velocity units m/s = " + _one(_v))
    # Angular units, angUnits：选择量，按文档取值分支
    _v = _get(values, "Angular units, angUnits")
    if _v is None:
        parts.append("Yaw, steering, and pose angle units = rad")
    elif _same(_v, "rad"):
        parts.append("Yaw, steering, and pose angle units = rad")
    elif _same(_v, "deg"):
        parts.append("Yaw, steering, and pose angle units = deg")
    else:
        parts.append("Yaw, steering, and pose angle units = " + _one(_v))
    # Output gear signal：开关量，if/else 分支
    _v = _get(values, "Output gear signal")
    if _v is None:
        parts.append("Create GearCmd output port = off")
    elif _on(_v):
        parts.append("Create GearCmd output port = on")
    else:
        parts.append("Create GearCmd output port = off")
    # Output handwheel angle：开关量，if/else 分支
    _v = _get(values, "Output handwheel angle")
    if _v is None:
        parts.append("Steering port units in rad = off")
    elif _on(_v):
        parts.append("Steering port units in rad = on")
    else:
        parts.append("Steering port units in rad = off")
    # Proportional gain, Kp：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, Kp")
    if _v in (None, ''):
        parts.append("Gain = 10")
    else:
        parts.append("Gain = " + _one(_v))
    # Integral gain, Ki：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, Ki")
    if _v in (None, ''):
        parts.append("Gain = 5")
    else:
        parts.append("Gain = " + _one(_v))
    # Velocity feed-forward, Kff：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity feed-forward, Kff")
    if _v in (None, ''):
        parts.append("Gain = .1")
    else:
        parts.append("Gain = " + _one(_v))
    # Grade angle feed-forward, Kg：要填值或数据，取实例值或占位符
    _v = _get(values, "Grade angle feed-forward, Kg")
    if _v in (None, ''):
        parts.append("Gain = 0")
    else:
        parts.append("Gain = " + _one(_v))
    # Velocity gain breakpoints, VehVelVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity gain breakpoints, VehVelVec")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Velocity feed-forward gain values, KffVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity feed-forward gain values, KffVec")
    if _v in (None, ''):
        parts.append("Gain = [.1.1]")
    else:
        parts.append("Gain = " + _one(_v))
    # Proportional gain values, KpVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain values, KpVec")
    if _v in (None, ''):
        parts.append("Gain = [10 10]")
    else:
        parts.append("Gain = " + _one(_v))
    # Integral gain values, KiVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain values, KiVec")
    if _v in (None, ''):
        parts.append("Gain = [5 5]")
    else:
        parts.append("Gain = " + _one(_v))
    # Grade angle feed-forward values, KgVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Grade angle feed-forward values, KgVec")
    if _v in (None, ''):
        parts.append("Grade gain = [0 0]")
    else:
        parts.append("Grade gain = " + _one(_v))
    # Nominal speed, vnom：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal speed, vnom")
    if _v in (None, ''):
        parts.append("Nominal vehicle speed = 5")
    else:
        parts.append("Nominal vehicle speed = " + _one(_v))
    # Anti-windup, Kaw：要填值或数据，取实例值或占位符
    _v = _get(values, "Anti-windup, Kaw")
    if _v in (None, ''):
        parts.append("Gain = 1")
    else:
        parts.append("Gain = " + _one(_v))
    # Error filter time constant, tauerr：要填值或数据，取实例值或占位符
    _v = _get(values, "Error filter time constant, tauerr")
    if _v in (None, ''):
        parts.append("Filter = .01")
    else:
        parts.append("Filter = " + _one(_v))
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
    # Effective vehicle total tractive force, Kpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective vehicle total tractive force, Kpt")
    if _v in (None, ''):
        parts.append("Tractive force = 3000")
    else:
        parts.append("Tractive force = " + _one(_v))
    # Rolling resistance coefficient, aR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling resistance coefficient, aR")
    if _v in (None, ''):
        parts.append("Resistance = 200")
    else:
        parts.append("Resistance = " + _one(_v))
    # Rolling and driveline resistance coefficient, bR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling and driveline resistance coefficient, bR")
    if _v in (None, ''):
        parts.append("Resistance = 2.5")
    else:
        parts.append("Resistance = " + _one(_v))
    # Aerodynamic drag coefficient, cR：要填值或数据，取实例值或占位符
    _v = _get(values, "Aerodynamic drag coefficient, cR")
    if _v in (None, ''):
        parts.append("Drag = .5")
    else:
        parts.append("Drag = " + _one(_v))
    # Gravitational constant, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational constant, g")
    if _v in (None, ''):
        parts.append("Gravitational constant = 9.81")
    else:
        parts.append("Gravitational constant = " + _one(_v))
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
    # Initial gear, GearInit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial gear, GearInit")
    if _v in (None, ''):
        parts.append("Initial gear = 0")
    else:
        parts.append("Initial gear = " + _one(_v))
    # Time required to shift, tShift：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to shift, tShift")
    if _v in (None, ''):
        parts.append("Time = .1")
    else:
        parts.append("Time = " + _one(_v))
    # Up and down shift accelerator pedal positions, pdlVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Up and down shift accelerator pedal positions, pdlVec")
    if _v in (None, ''):
        parts.append("Pedal position breakpoints = [0.1 0.4 0.5 0.9]")
    else:
        parts.append("Pedal position breakpoints = " + _one(_v))
    # Upshift velocity data table, upShftTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Upshift velocity data table, upShftTbl")
    if _v not in (None, ''):
        parts.append("Table [m-by-n] array = " + _one(_v))
    # Downshift velocity data table, dwnShftTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Downshift velocity data table, dwnShftTbl")
    if _v not in (None, ''):
        parts.append("Table [m-by-n] array = " + _one(_v))
    # Time required to shift, tClutch：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to shift, tClutch")
    if _v in (None, ''):
        parts.append("Time = .5")
    else:
        parts.append("Time = " + _one(_v))
    # Time required to engage reverse from neutral, tRev：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to engage reverse from neutral, tRev")
    if _v in (None, ''):
        parts.append("Time = .5")
    else:
        parts.append("Time = " + _one(_v))
    # Time required to engage park from neutral, tPark：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to engage park from neutral, tPark")
    if _v in (None, ''):
        parts.append("Time = 120")
    else:
        parts.append("Time = " + _one(_v))

