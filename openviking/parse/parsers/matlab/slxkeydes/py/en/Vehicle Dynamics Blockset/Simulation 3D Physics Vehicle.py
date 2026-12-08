# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Physics_Vehicle.md
"""块描述：Simulation 3D Physics Vehicle（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Physics Vehicle"
TITLE = "Simulation 3D Physics Vehicle"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Physics_Vehicle.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement controllable 6DOF vehicle 3D environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Physics Vehicle block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SteerCmd", "input", "Normalized steer angle scalar"),
    ("AccelCmd", "input", "Normalized vehicle acceleration scalar"),
    ("DecelCmd", "input", "Normalized vehicle deceleration scalar"),
    ("GearCmd", "input", "Gear input 1 | -1 | 0"),
    ("Info", "output", "Bus signal bus"),
    ("xdot", "output", "Vehicle longitudinal velocity scalar"),
    ("ydot", "output", "Vehicle lateral velocity scalar"),
    ("psi", "output", "Yaw scalar"),
    ("r", "output", "Yaw rate scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type, PassVehMesh", "Type, PassVehMesh", "Type", "value", "Muscle car"),
    ("Color, VehColor", "Color, VehColor", "Color of vehicle", "value", "Red"),
    ("Name, ActorName", "Name, ActorName", "Name of vehicle", "value", "SimulinkVehicle1"),
    ("Initial position [X, Y, Z], InitialPos [m]", "Initial position [X, Y, Z], InitialPos [m]", "Vehicle initial position", "value", "[ 0, 0, -0.5]"),
    ("Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]", "Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]", "Vehicle initial rotation", "value", "[ 0, 0, 0 ]"),
    ("Mass, Mass [kg]", "Mass, Mass [kg]", "Vehicle mass", "value", "1500"),
    ("Center of mass offset vector, CgOffset [m]", "Center of mass offset vector, CgOffset [m]", "Offset in center of mass", "value", "[0, 0, 0]"),
    ("Inertia tensor scaling vector, IvehScale []", "Inertia tensor scaling vector, IvehScale []", "Scaling of inertia tensor", "value", "[1, 1, 1]"),
    ("Chassis height (used in drag), ChassisHeight [m]", "Chassis height (used in drag), ChassisHeight [m]", "Height of chassis", "value", "1.0"),
    ("Drag coefficient, Cd []", "Drag coefficient, Cd []", "Vehicle drag coefficient", "value", "0.3"),
    ("Drag lift coefficient, Cl []", "Drag lift coefficient, Cl []", "Longitudinal lift coefficient", "value", "0.1"),
    ("Path to custom mesh, MeshPath", "Path to custom mesh, MeshPath", "Path to custom mesh character vector", "value", None),
    ("Track width, TrackWidth [m]", "Track width, TrackWidth [m]", "Distance between wheels", "value", "1.9"),
    ("Wheel base in custom mesh [m]", "Wheel base in custom mesh [m]", "Wheel base in custom mesh", "value", "3"),
    ("Front Wheel radius, FrntWhlRadius [m]", "Front Wheel radius, FrntWhlRadius [m]", "Front wheel radius", "value", "0.23"),
    ("Front wheel width, FrntWhlWidth [m]", "Front wheel width, FrntWhlWidth [m]", "Front wheel width", "value", "0.20"),
    ("Rear Wheel radius, RearWhlRadius [m]", "Rear Wheel radius, RearWhlRadius [m]", "Rear wheel radius", "value", "0.23"),
    ("Rear wheel width, RearWhlWidth [m]", "Rear wheel width, RearWhlWidth [m]", "Rear wheel width", "value", "0.20"),
    ("Motor torque indices, TrqCrv [Nm]", "Motor torque indices, TrqCrv [Nm]", "Motor torque indices", "value", "[ 75, 75, 97, 117, 152, 175, 175, 175, 175, 165, 155, 145, 140, 135, 125, 115, 50 ]"),
    ("Motor speed breakpoints, SpdCrv [rpm]", "Motor speed breakpoints, SpdCrv [rpm]", "Motor speed breakpoints", "value", "[ 0, 750, 1054, 1357, 1660, 1964, 2267, 2571, 2875, 3178, 3482, 3785, 4089, 4393, 4696, 5000, 7000 ]"),
    ("Maximum powertrain speed, MaxRPM [rpm]", "Maximum powertrain speed, MaxRPM [rpm]", "Maximum powertrain speed", "value", "7000"),
    ("Powertrain rotational inertia, Jmot [kg*m^2]", "Powertrain rotational inertia, Jmot [kg*m^2]", "Powertrain rotational inertia", "value", "1.0"),
    ("Powertrain damping at full torque request, bEngMax [Nms/rad]", "Powertrain damping at full torque request, bEngMax [Nms/rad]", "Powertrain damping at full torque request", "value", "0.15"),
    ("Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]", "Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]", "Powertrain damping at zero torque request in gear", "value", "2"),
    ("Drivetrain type", "Drivetrain type", "Drivetrain Rear Wheel", "choice", "Drive"),
    ("Front to rear torque split ratio, FrntRearSplit []", "Front to rear torque split ratio, FrntRearSplit []", "Front to rear torque split ratio", "value", "0.5"),
    ("Transmission type", "Transmission type", "Transmission", "choice", "Automatic"),
    ("Gear number vector, G []", "Gear number vector, G []", "Gear number", "value", "[-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]"),
    ("Gear ratio vector, N []", "Gear ratio vector, N []", "Gear ratios", "value", "[ -3.5, 1, 4.75, 3.75, 3.25, 2.75, 2.25, 1.5, 1, 0.75 ]"),
    ("Upshift speed, UpShiftRPM [rpm]", "Upshift speed, UpShiftRPM [rpm]", "Upshift speed", "value", "4000"),
    ("Downshift speed, DownShiftRPM [rpm]", "Downshift speed, DownShiftRPM [rpm]", "Downshift speed", "value", "2000"),
    ("Minimum (idle) speed, MinRPM [rpm]", "Minimum (idle) speed, MinRPM [rpm]", "Minimum powertrain speed", "value", "750"),
    ("Shift time, tShift [s]", "Shift time, tShift [s]", "Time taken to complete shift", "value", "0.1"),
    ("Final drive ratio, NDiff []", "Final drive ratio, NDiff []", "Final drive ratio", "value", "3.2"),
    ("Transmission efficiency, eta []", "Transmission efficiency, eta []", "Efficiency factor", "value", "0.94"),
    ("Steering type", "Steering type", "Option to set steering type", "choice", "Ackermann"),
    ("Outside to inside steering ratio, SteerAngleRatio []", "Outside to inside steering ratio, SteerAngleRatio []", "Outside to inside steer angle ratio", "value", "1.0"),
    ("Front wheel max steer angle, FrntWhlMaxSteer [rad]", "Front wheel max steer angle, FrntWhlMaxSteer [rad]", "Front wheel max steer angle", "value", "45*pi/180"),
    ("Rear wheel max steer angle, RearWhlMaxSteer [rad]", "Rear wheel max steer angle, RearWhlMaxSteer [rad]", "Rear wheel max steer angle", "value", "0"),
    ("Maximum steering ratio breakpoints, SteerCrv []", "Maximum steering ratio breakpoints, SteerCrv []", "Maximum steering ratio", "value", "[ 1, 0.8, 0.7 ]"),
    ("Steering ratio speed breakpoints, SteerSpdCrv [m/s]", "Steering ratio speed breakpoints, SteerSpdCrv [m/s]", "Steering ratio speed breakpoints", "value", "[ 0, 60, 120 ]./3.6"),
    ("Maximum front wheel torque, FrntWhlMaxTrq [Nm]", "Maximum front wheel torque, FrntWhlMaxTrq [Nm]", "Maximum front wheel torque", "value", "1500"),
    ("Maximum rear wheel torque, RearWhlMaxTrq [Nm]", "Maximum rear wheel torque, RearWhlMaxTrq [Nm]", "Maximum rear wheel torque", "value", "1500"),
    ("Option to enable handbrake input", "Option to enable handbrake input", "Enable handbrake input", "toggle", "off"),
    ("Front wheels affected by handbrake", "Front wheels affected by handbrake", "Handbrake option for front wheels", "toggle", "off"),
    ("Rear wheels affected by handbrake", "Rear wheels affected by handbrake", "Handbrake option for rear wheels", "toggle", "off"),
    ("Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]", "Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]", "Maximum front wheel hand brake torque", "value", "3000"),
    ("Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]", "Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]", "Maximum rear wheel hand brake torque", "value", "3000"),
    ("Front suspension force offset location, FrntSuspFOffset [m]", "Front suspension force offset location, FrntSuspFOffset [m]", "Front suspension force offset", "value", "[0,0,0]"),
    ("Maximum front suspension compression (jounce), FrntSuspMaxComp [m]", "Maximum front suspension compression (jounce), FrntSuspMaxComp [m]", "Maximum front suspension compression", "value", "0.15"),
    ("Front spring preload, FrntSpringPreload [N]", "Front spring preload, FrntSpringPreload [N]", "Front suspension preload force", "value", "200"),
    ("Front spring stiffness, FrntSpringRate [N/m]", "Front spring stiffness, FrntSpringRate [N/m]", "Front suspension spring rate", "value", "30e3"),
    ("Maximum front suspension extension (rebound), FrntSuspMaxExt [m]", "Maximum front suspension extension (rebound), FrntSuspMaxExt [m]", "Maximum front suspension extension", "value", "0.1"),
    ("Front suspension damping ratio, FrntSuspDamping []", "Front suspension damping ratio, FrntSuspDamping []", "Damping ratio of front suspension", "value", "0.5"),
    ("Front roll bar stiffness scaling, FrntRollbarScaling []", "Front roll bar stiffness scaling, FrntRollbarScaling []", "Front anti-roll effect", "value", "0.15"),
    ("Rear suspension force offset location, RearSuspFOffset [m]", "Rear suspension force offset location, RearSuspFOffset [m]", "Rear suspension force offset", "value", "[0,0,0]"),
    ("Maximum rear suspension compression (jounce), RearSuspMaxComp [m]", "Maximum rear suspension compression (jounce), RearSuspMaxComp [m]", "Maximum rear suspension compression", "value", "0.15"),
    ("Rear spring preload, RearSpringPreload [N]", "Rear spring preload, RearSpringPreload [N]", "Rear suspension preload force", "value", "200"),
    ("Rear spring stiffness, RearSpringRate [N/m]", "Rear spring stiffness, RearSpringRate [N/m]", "Rear suspension spring rate", "value", "30e3"),
    ("Maximum rear suspension extension (rebound), RearSuspMaxExt [m]", "Maximum rear suspension extension (rebound), RearSuspMaxExt [m]", "Maximum rear suspension extension", "value", "0.1"),
    ("Rear suspension damping ratio, RearSuspDamping []", "Rear suspension damping ratio, RearSuspDamping []", "Damping ratio of rear suspension", "value", "0.5"),
    ("Rear roll bar stiffness scaling, RearRollbarScaling []", "Rear roll bar stiffness scaling, RearRollbarScaling []", "Rear anti-roll effect", "value", "0.15"),
    ("Enable anti-lock braking", "Enable anti-lock braking", "Option to enable anti-lock braking", "toggle", "off"),
    ("Enable traction control", "Enable traction control", "Option to enable traction control", "toggle", "off"),
    ("Front wheel corner stiffness, Cy_f [N/rad]", "Front wheel corner stiffness, Cy_f [N/rad]", "Front cornering stiffness", "value", "70e3"),
    ("Front wheel slip modifier, FrntSideSlipModifier []", "Front wheel slip modifier, FrntSideSlipModifier []", "Front slip modifier", "value", "20"),
    ("Rear wheel corner stiffness, Cy_r [N/rad]", "Rear wheel corner stiffness, Cy_r [N/rad]", "Rear cornering stiffness", "value", "70e3"),
    ("Rear wheel slip modifier, RearSideSlipModifier []", "Rear wheel slip modifier, RearSideSlipModifier []", "Rear slip modifier", "value", "20"),
    ("Friction scaling factor, lambda_mu []", "Friction scaling factor, lambda_mu []", "Friction scaling", "value", "1.0"),
    ("Enable light controls", "Enable light controls", "Option to control vehicle lights", "toggle", "off"),
    ("Headlight color [R,G,B], HeadlightColor", "Headlight color [R,G,B], HeadlightColor", "Headlight color", "value", "[1,1,1]"),
    ("High beam intensity, HighBeamIntensity", "High beam intensity, HighBeamIntensity", "High beam intensity", "value", "100000"),
    ("Low beam intensity, LowBeamIntensity", "Low beam intensity, LowBeamIntensity", "Low beam intensity", "value", "60000"),
    ("High beam cone half angle, HighBeamConeAngle", "High beam cone half angle, HighBeamConeAngle", "High beam cone half angle", "value", "1.22"),
    ("Low beam cone half angle, LowBeamConeAngle", "Low beam cone half angle, LowBeamConeAngle", "Low beam cone half angle", "value", "1.22"),
    ("Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation", "Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation", "Left headlight beam orientation", "value", "[0,0]"),
    ("Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation", "Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation", "Right headlight beam orientation", "value", "[0,0]"),
    ("Brake light intensity, BrakelightIntensity", "Brake light intensity, BrakelightIntensity", "Brake light intensity", "value", "500"),
    ("Reverse light intensity, ReverselightIntensity", "Reverse light intensity, ReverselightIntensity", "Reverse light intensity", "value", "500"),
    ("Turn signal light intensity, SignallightIntensity", "Turn signal light intensity, SignallightIntensity", "Turn signal light intensity", "value", "500"),
    ("Period, SignallightPeriod", "Period, SignallightPeriod", "Turn signal light period", "value", "1"),
    ("Pulse width, SignalPulseWidth", "Pulse width, SignalPulseWidth", "Pulse width", "value", "50"),
    ("Sample time, SampleTime", "Sample time, SampleTime", "Sample time", "value", "-1"),
    ("Output location and orientation", "Output location and orientation", "Option to return location and orientation", "toggle", "off"),
    ("Output nominal vehicle state feedback", "Output nominal vehicle state feedback", "Option to return nominal vehicle state feedback", "toggle", "off"),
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
    # Type, PassVehMesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Type, PassVehMesh")
    if _v in (None, ''):
        parts.append("Type = Muscle car")
    else:
        parts.append("Type = " + _one(_v))
    # Color, VehColor：要填值或数据，取实例值或占位符
    _v = _get(values, "Color, VehColor")
    if _v in (None, ''):
        parts.append("Color of vehicle = Red")
    else:
        parts.append("Color of vehicle = " + _one(_v))
    # Name, ActorName：要填值或数据，取实例值或占位符
    _v = _get(values, "Name, ActorName")
    if _v in (None, ''):
        parts.append("Name of vehicle = SimulinkVehicle1")
    else:
        parts.append("Name of vehicle = " + _one(_v))
    # Initial position [X, Y, Z], InitialPos [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position [X, Y, Z], InitialPos [m]")
    if _v in (None, ''):
        parts.append("Vehicle initial position = [ 0, 0, -0.5]")
    else:
        parts.append("Vehicle initial position = " + _one(_v))
    # Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]")
    if _v in (None, ''):
        parts.append("Vehicle initial rotation = [ 0, 0, 0 ]")
    else:
        parts.append("Vehicle initial rotation = " + _one(_v))
    # Mass, Mass [kg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, Mass [kg]")
    if _v in (None, ''):
        parts.append("Vehicle mass = 1500")
    else:
        parts.append("Vehicle mass = " + _one(_v))
    # Center of mass offset vector, CgOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Center of mass offset vector, CgOffset [m]")
    if _v in (None, ''):
        parts.append("Offset in center of mass = [0, 0, 0]")
    else:
        parts.append("Offset in center of mass = " + _one(_v))
    # Inertia tensor scaling vector, IvehScale []：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor scaling vector, IvehScale []")
    if _v in (None, ''):
        parts.append("Scaling of inertia tensor = [1, 1, 1]")
    else:
        parts.append("Scaling of inertia tensor = " + _one(_v))
    # Chassis height (used in drag), ChassisHeight [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Chassis height (used in drag), ChassisHeight [m]")
    if _v in (None, ''):
        parts.append("Height of chassis = 1.0")
    else:
        parts.append("Height of chassis = " + _one(_v))
    # Drag coefficient, Cd []：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag coefficient, Cd []")
    if _v in (None, ''):
        parts.append("Vehicle drag coefficient = 0.3")
    else:
        parts.append("Vehicle drag coefficient = " + _one(_v))
    # Drag lift coefficient, Cl []：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag lift coefficient, Cl []")
    if _v in (None, ''):
        parts.append("Longitudinal lift coefficient = 0.1")
    else:
        parts.append("Longitudinal lift coefficient = " + _one(_v))
    # Path to custom mesh, MeshPath：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to custom mesh, MeshPath")
    if _v not in (None, ''):
        parts.append("Path to custom mesh character vector = " + _one(_v))
    # Track width, TrackWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width, TrackWidth [m]")
    if _v in (None, ''):
        parts.append("Distance between wheels = 1.9")
    else:
        parts.append("Distance between wheels = " + _one(_v))
    # Wheel base in custom mesh [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel base in custom mesh [m]")
    if _v in (None, ''):
        parts.append("Wheel base in custom mesh = 3")
    else:
        parts.append("Wheel base in custom mesh = " + _one(_v))
    # Front Wheel radius, FrntWhlRadius [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front Wheel radius, FrntWhlRadius [m]")
    if _v in (None, ''):
        parts.append("Front wheel radius = 0.23")
    else:
        parts.append("Front wheel radius = " + _one(_v))
    # Front wheel width, FrntWhlWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel width, FrntWhlWidth [m]")
    if _v in (None, ''):
        parts.append("Front wheel width = 0.20")
    else:
        parts.append("Front wheel width = " + _one(_v))
    # Rear Wheel radius, RearWhlRadius [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear Wheel radius, RearWhlRadius [m]")
    if _v in (None, ''):
        parts.append("Rear wheel radius = 0.23")
    else:
        parts.append("Rear wheel radius = " + _one(_v))
    # Rear wheel width, RearWhlWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel width, RearWhlWidth [m]")
    if _v in (None, ''):
        parts.append("Rear wheel width = 0.20")
    else:
        parts.append("Rear wheel width = " + _one(_v))
    # Motor torque indices, TrqCrv [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor torque indices, TrqCrv [Nm]")
    if _v in (None, ''):
        parts.append("Motor torque indices = [ 75, 75, 97, 117, 152, 175, 175, 175, 175, 165, 155, 145, 140, 135, 125, 115, 50 ]")
    else:
        parts.append("Motor torque indices = " + _one(_v))
    # Motor speed breakpoints, SpdCrv [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor speed breakpoints, SpdCrv [rpm]")
    if _v in (None, ''):
        parts.append("Motor speed breakpoints = [ 0, 750, 1054, 1357, 1660, 1964, 2267, 2571, 2875, 3178, 3482, 3785, 4089, 4393, 4696, 5000, 7000 ]")
    else:
        parts.append("Motor speed breakpoints = " + _one(_v))
    # Maximum powertrain speed, MaxRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum powertrain speed, MaxRPM [rpm]")
    if _v in (None, ''):
        parts.append("Maximum powertrain speed = 7000")
    else:
        parts.append("Maximum powertrain speed = " + _one(_v))
    # Powertrain rotational inertia, Jmot [kg*m^2]：要填值或数据，取实例值或占位符
    _v = _get(values, "Powertrain rotational inertia, Jmot [kg*m^2]")
    if _v in (None, ''):
        parts.append("Powertrain rotational inertia = 1.0")
    else:
        parts.append("Powertrain rotational inertia = " + _one(_v))
    # Powertrain damping at full torque request, bEngMax [Nms/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Powertrain damping at full torque request, bEngMax [Nms/rad]")
    if _v in (None, ''):
        parts.append("Powertrain damping at full torque request = 0.15")
    else:
        parts.append("Powertrain damping at full torque request = " + _one(_v))
    # Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]")
    if _v in (None, ''):
        parts.append("Powertrain damping at zero torque request in gear = 2")
    else:
        parts.append("Powertrain damping at zero torque request in gear = " + _one(_v))
    # Drivetrain type：选择量，按文档取值分支
    _v = _get(values, "Drivetrain type")
    if _v is None:
        parts.append("Drivetrain Rear Wheel = Drive")
    elif _same(_v, "Drive"):
        parts.append("Drivetrain Rear Wheel = Drive")
    elif _same(_v, "Front Wheel Drive"):
        parts.append("Drivetrain Rear Wheel = Front Wheel Drive")
    elif _same(_v, "All Wheel Drive"):
        parts.append("Drivetrain Rear Wheel = All Wheel Drive")
    else:
        parts.append("Drivetrain Rear Wheel = " + _one(_v))
    # Front to rear torque split ratio, FrntRearSplit []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front to rear torque split ratio, FrntRearSplit []")
    if _v in (None, ''):
        parts.append("Front to rear torque split ratio = 0.5")
    else:
        parts.append("Front to rear torque split ratio = " + _one(_v))
    # Transmission type：选择量，按文档取值分支
    _v = _get(values, "Transmission type")
    if _v is None:
        parts.append("Transmission = Automatic")
    elif _same(_v, "Automatic"):
        parts.append("Transmission = Automatic")
    elif _same(_v, "Manual"):
        parts.append("Transmission = Manual")
    else:
        parts.append("Transmission = " + _one(_v))
    # Gear number vector, G []：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear number vector, G []")
    if _v in (None, ''):
        parts.append("Gear number = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]")
    else:
        parts.append("Gear number = " + _one(_v))
    # Gear ratio vector, N []：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio vector, N []")
    if _v in (None, ''):
        parts.append("Gear ratios = [ -3.5, 1, 4.75, 3.75, 3.25, 2.75, 2.25, 1.5, 1, 0.75 ]")
    else:
        parts.append("Gear ratios = " + _one(_v))
    # Upshift speed, UpShiftRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Upshift speed, UpShiftRPM [rpm]")
    if _v in (None, ''):
        parts.append("Upshift speed = 4000")
    else:
        parts.append("Upshift speed = " + _one(_v))
    # Downshift speed, DownShiftRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Downshift speed, DownShiftRPM [rpm]")
    if _v in (None, ''):
        parts.append("Downshift speed = 2000")
    else:
        parts.append("Downshift speed = " + _one(_v))
    # Minimum (idle) speed, MinRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum (idle) speed, MinRPM [rpm]")
    if _v in (None, ''):
        parts.append("Minimum powertrain speed = 750")
    else:
        parts.append("Minimum powertrain speed = " + _one(_v))
    # Shift time, tShift [s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Shift time, tShift [s]")
    if _v in (None, ''):
        parts.append("Time taken to complete shift = 0.1")
    else:
        parts.append("Time taken to complete shift = " + _one(_v))
    # Final drive ratio, NDiff []：要填值或数据，取实例值或占位符
    _v = _get(values, "Final drive ratio, NDiff []")
    if _v in (None, ''):
        parts.append("Final drive ratio = 3.2")
    else:
        parts.append("Final drive ratio = " + _one(_v))
    # Transmission efficiency, eta []：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency, eta []")
    if _v in (None, ''):
        parts.append("Efficiency factor = 0.94")
    else:
        parts.append("Efficiency factor = " + _one(_v))
    # Steering type：选择量，按文档取值分支
    _v = _get(values, "Steering type")
    if _v is None:
        parts.append("Option to set steering type = Ackermann")
    elif _same(_v, "Ackermann"):
        parts.append("Option to set steering type = Ackermann")
    elif _same(_v, "Linear"):
        parts.append("Option to set steering type = Linear")
    else:
        parts.append("Option to set steering type = " + _one(_v))
    # Outside to inside steering ratio, SteerAngleRatio []：要填值或数据，取实例值或占位符
    _v = _get(values, "Outside to inside steering ratio, SteerAngleRatio []")
    if _v in (None, ''):
        parts.append("Outside to inside steer angle ratio = 1.0")
    else:
        parts.append("Outside to inside steer angle ratio = " + _one(_v))
    # Front wheel max steer angle, FrntWhlMaxSteer [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel max steer angle, FrntWhlMaxSteer [rad]")
    if _v in (None, ''):
        parts.append("Front wheel max steer angle = 45*pi/180")
    else:
        parts.append("Front wheel max steer angle = " + _one(_v))
    # Rear wheel max steer angle, RearWhlMaxSteer [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel max steer angle, RearWhlMaxSteer [rad]")
    if _v in (None, ''):
        parts.append("Rear wheel max steer angle = 0")
    else:
        parts.append("Rear wheel max steer angle = " + _one(_v))
    # Maximum steering ratio breakpoints, SteerCrv []：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum steering ratio breakpoints, SteerCrv []")
    if _v in (None, ''):
        parts.append("Maximum steering ratio = [ 1, 0.8, 0.7 ]")
    else:
        parts.append("Maximum steering ratio = " + _one(_v))
    # Steering ratio speed breakpoints, SteerSpdCrv [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering ratio speed breakpoints, SteerSpdCrv [m/s]")
    if _v in (None, ''):
        parts.append("Steering ratio speed breakpoints = [ 0, 60, 120 ]./3.6")
    else:
        parts.append("Steering ratio speed breakpoints = " + _one(_v))
    # Maximum front wheel torque, FrntWhlMaxTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front wheel torque, FrntWhlMaxTrq [Nm]")
    if _v in (None, ''):
        parts.append("Maximum front wheel torque = 1500")
    else:
        parts.append("Maximum front wheel torque = " + _one(_v))
    # Maximum rear wheel torque, RearWhlMaxTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear wheel torque, RearWhlMaxTrq [Nm]")
    if _v in (None, ''):
        parts.append("Maximum rear wheel torque = 1500")
    else:
        parts.append("Maximum rear wheel torque = " + _one(_v))
    # Option to enable handbrake input：开关量，if/else 分支
    _v = _get(values, "Option to enable handbrake input")
    if _v is None:
        parts.append("Enable handbrake input = off")
    elif _on(_v):
        parts.append("Enable handbrake input = on")
    else:
        parts.append("Enable handbrake input = off")
    # Front wheels affected by handbrake：开关量，if/else 分支
    _v = _get(values, "Front wheels affected by handbrake")
    if _v is None:
        parts.append("Handbrake option for front wheels = off")
    elif _on(_v):
        parts.append("Handbrake option for front wheels = on")
    else:
        parts.append("Handbrake option for front wheels = off")
    # Rear wheels affected by handbrake：开关量，if/else 分支
    _v = _get(values, "Rear wheels affected by handbrake")
    if _v is None:
        parts.append("Handbrake option for rear wheels = off")
    elif _on(_v):
        parts.append("Handbrake option for rear wheels = on")
    else:
        parts.append("Handbrake option for rear wheels = off")
    # Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]")
    if _v in (None, ''):
        parts.append("Maximum front wheel hand brake torque = 3000")
    else:
        parts.append("Maximum front wheel hand brake torque = " + _one(_v))
    # Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]")
    if _v in (None, ''):
        parts.append("Maximum rear wheel hand brake torque = 3000")
    else:
        parts.append("Maximum rear wheel hand brake torque = " + _one(_v))
    # Front suspension force offset location, FrntSuspFOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front suspension force offset location, FrntSuspFOffset [m]")
    if _v in (None, ''):
        parts.append("Front suspension force offset = [0,0,0]")
    else:
        parts.append("Front suspension force offset = " + _one(_v))
    # Maximum front suspension compression (jounce), FrntSuspMaxComp [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front suspension compression (jounce), FrntSuspMaxComp [m]")
    if _v in (None, ''):
        parts.append("Maximum front suspension compression = 0.15")
    else:
        parts.append("Maximum front suspension compression = " + _one(_v))
    # Front spring preload, FrntSpringPreload [N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front spring preload, FrntSpringPreload [N]")
    if _v in (None, ''):
        parts.append("Front suspension preload force = 200")
    else:
        parts.append("Front suspension preload force = " + _one(_v))
    # Front spring stiffness, FrntSpringRate [N/m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front spring stiffness, FrntSpringRate [N/m]")
    if _v in (None, ''):
        parts.append("Front suspension spring rate = 30e3")
    else:
        parts.append("Front suspension spring rate = " + _one(_v))
    # Maximum front suspension extension (rebound), FrntSuspMaxExt [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front suspension extension (rebound), FrntSuspMaxExt [m]")
    if _v in (None, ''):
        parts.append("Maximum front suspension extension = 0.1")
    else:
        parts.append("Maximum front suspension extension = " + _one(_v))
    # Front suspension damping ratio, FrntSuspDamping []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front suspension damping ratio, FrntSuspDamping []")
    if _v in (None, ''):
        parts.append("Damping ratio of front suspension = 0.5")
    else:
        parts.append("Damping ratio of front suspension = " + _one(_v))
    # Front roll bar stiffness scaling, FrntRollbarScaling []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front roll bar stiffness scaling, FrntRollbarScaling []")
    if _v in (None, ''):
        parts.append("Front anti-roll effect = 0.15")
    else:
        parts.append("Front anti-roll effect = " + _one(_v))
    # Rear suspension force offset location, RearSuspFOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear suspension force offset location, RearSuspFOffset [m]")
    if _v in (None, ''):
        parts.append("Rear suspension force offset = [0,0,0]")
    else:
        parts.append("Rear suspension force offset = " + _one(_v))
    # Maximum rear suspension compression (jounce), RearSuspMaxComp [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear suspension compression (jounce), RearSuspMaxComp [m]")
    if _v in (None, ''):
        parts.append("Maximum rear suspension compression = 0.15")
    else:
        parts.append("Maximum rear suspension compression = " + _one(_v))
    # Rear spring preload, RearSpringPreload [N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear spring preload, RearSpringPreload [N]")
    if _v in (None, ''):
        parts.append("Rear suspension preload force = 200")
    else:
        parts.append("Rear suspension preload force = " + _one(_v))
    # Rear spring stiffness, RearSpringRate [N/m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear spring stiffness, RearSpringRate [N/m]")
    if _v in (None, ''):
        parts.append("Rear suspension spring rate = 30e3")
    else:
        parts.append("Rear suspension spring rate = " + _one(_v))
    # Maximum rear suspension extension (rebound), RearSuspMaxExt [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear suspension extension (rebound), RearSuspMaxExt [m]")
    if _v in (None, ''):
        parts.append("Maximum rear suspension extension = 0.1")
    else:
        parts.append("Maximum rear suspension extension = " + _one(_v))
    # Rear suspension damping ratio, RearSuspDamping []：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear suspension damping ratio, RearSuspDamping []")
    if _v in (None, ''):
        parts.append("Damping ratio of rear suspension = 0.5")
    else:
        parts.append("Damping ratio of rear suspension = " + _one(_v))
    # Rear roll bar stiffness scaling, RearRollbarScaling []：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear roll bar stiffness scaling, RearRollbarScaling []")
    if _v in (None, ''):
        parts.append("Rear anti-roll effect = 0.15")
    else:
        parts.append("Rear anti-roll effect = " + _one(_v))
    # Enable anti-lock braking：开关量，if/else 分支
    _v = _get(values, "Enable anti-lock braking")
    if _v is None:
        parts.append("Option to enable anti-lock braking = off")
    elif _on(_v):
        parts.append("Option to enable anti-lock braking = on")
    else:
        parts.append("Option to enable anti-lock braking = off")
    # Enable traction control：开关量，if/else 分支
    _v = _get(values, "Enable traction control")
    if _v is None:
        parts.append("Option to enable traction control = off")
    elif _on(_v):
        parts.append("Option to enable traction control = on")
    else:
        parts.append("Option to enable traction control = off")
    # Front wheel corner stiffness, Cy_f [N/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel corner stiffness, Cy_f [N/rad]")
    if _v in (None, ''):
        parts.append("Front cornering stiffness = 70e3")
    else:
        parts.append("Front cornering stiffness = " + _one(_v))
    # Front wheel slip modifier, FrntSideSlipModifier []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel slip modifier, FrntSideSlipModifier []")
    if _v in (None, ''):
        parts.append("Front slip modifier = 20")
    else:
        parts.append("Front slip modifier = " + _one(_v))
    # Rear wheel corner stiffness, Cy_r [N/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel corner stiffness, Cy_r [N/rad]")
    if _v in (None, ''):
        parts.append("Rear cornering stiffness = 70e3")
    else:
        parts.append("Rear cornering stiffness = " + _one(_v))
    # Rear wheel slip modifier, RearSideSlipModifier []：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel slip modifier, RearSideSlipModifier []")
    if _v in (None, ''):
        parts.append("Rear slip modifier = 20")
    else:
        parts.append("Rear slip modifier = " + _one(_v))
    # Friction scaling factor, lambda_mu []：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction scaling factor, lambda_mu []")
    if _v in (None, ''):
        parts.append("Friction scaling = 1.0")
    else:
        parts.append("Friction scaling = " + _one(_v))
    # Enable light controls：开关量，if/else 分支
    _v = _get(values, "Enable light controls")
    if _v is None:
        parts.append("Option to control vehicle lights = off")
    elif _on(_v):
        parts.append("Option to control vehicle lights = on")
    else:
        parts.append("Option to control vehicle lights = off")
    # Headlight color [R,G,B], HeadlightColor：要填值或数据，取实例值或占位符
    _v = _get(values, "Headlight color [R,G,B], HeadlightColor")
    if _v in (None, ''):
        parts.append("Headlight color = [1,1,1]")
    else:
        parts.append("Headlight color = " + _one(_v))
    # High beam intensity, HighBeamIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "High beam intensity, HighBeamIntensity")
    if _v in (None, ''):
        parts.append("High beam intensity = 100000")
    else:
        parts.append("High beam intensity = " + _one(_v))
    # Low beam intensity, LowBeamIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Low beam intensity, LowBeamIntensity")
    if _v in (None, ''):
        parts.append("Low beam intensity = 60000")
    else:
        parts.append("Low beam intensity = " + _one(_v))
    # High beam cone half angle, HighBeamConeAngle：要填值或数据，取实例值或占位符
    _v = _get(values, "High beam cone half angle, HighBeamConeAngle")
    if _v in (None, ''):
        parts.append("High beam cone half angle = 1.22")
    else:
        parts.append("High beam cone half angle = " + _one(_v))
    # Low beam cone half angle, LowBeamConeAngle：要填值或数据，取实例值或占位符
    _v = _get(values, "Low beam cone half angle, LowBeamConeAngle")
    if _v in (None, ''):
        parts.append("Low beam cone half angle = 1.22")
    else:
        parts.append("Low beam cone half angle = " + _one(_v))
    # Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation：要填值或数据，取实例值或占位符
    _v = _get(values, "Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation")
    if _v in (None, ''):
        parts.append("Left headlight beam orientation = [0,0]")
    else:
        parts.append("Left headlight beam orientation = " + _one(_v))
    # Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation：要填值或数据，取实例值或占位符
    _v = _get(values, "Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation")
    if _v in (None, ''):
        parts.append("Right headlight beam orientation = [0,0]")
    else:
        parts.append("Right headlight beam orientation = " + _one(_v))
    # Brake light intensity, BrakelightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake light intensity, BrakelightIntensity")
    if _v in (None, ''):
        parts.append("Brake light intensity = 500")
    else:
        parts.append("Brake light intensity = " + _one(_v))
    # Reverse light intensity, ReverselightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Reverse light intensity, ReverselightIntensity")
    if _v in (None, ''):
        parts.append("Reverse light intensity = 500")
    else:
        parts.append("Reverse light intensity = " + _one(_v))
    # Turn signal light intensity, SignallightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn signal light intensity, SignallightIntensity")
    if _v in (None, ''):
        parts.append("Turn signal light intensity = 500")
    else:
        parts.append("Turn signal light intensity = " + _one(_v))
    # Period, SignallightPeriod：要填值或数据，取实例值或占位符
    _v = _get(values, "Period, SignallightPeriod")
    if _v in (None, ''):
        parts.append("Turn signal light period = 1")
    else:
        parts.append("Turn signal light period = " + _one(_v))
    # Pulse width, SignalPulseWidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse width, SignalPulseWidth")
    if _v in (None, ''):
        parts.append("Pulse width = 50")
    else:
        parts.append("Pulse width = " + _one(_v))
    # Sample time, SampleTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time, SampleTime")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Output location and orientation：开关量，if/else 分支
    _v = _get(values, "Output location and orientation")
    if _v is None:
        parts.append("Option to return location and orientation = off")
    elif _on(_v):
        parts.append("Option to return location and orientation = on")
    else:
        parts.append("Option to return location and orientation = off")
    # Output nominal vehicle state feedback：开关量，if/else 分支
    _v = _get(values, "Output nominal vehicle state feedback")
    if _v is None:
        parts.append("Option to return nominal vehicle state feedback = off")
    elif _on(_v):
        parts.append("Option to return nominal vehicle state feedback = on")
    else:
        parts.append("Option to return nominal vehicle state feedback = off")

