# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Physics_Vehicle.md
"""块描述：Simulation 3D Physics Vehicle（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Physics Vehicle"
TITLE = "Simulation 3D Physics Vehicle"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Vehicle/Components/Simulation_3D_Physics_Vehicle.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现可控的 6DOF 车辆 3D 环境"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "注意 使用 Simulation 3D Physics Vehicle 模块仿真模型需要 Simulink® 3D Animation™。 Simulation 3D Physics Vehicle 模块在 3D 仿真环境中实现一个可控的 10DOF 车辆，其中每个车轮具有一个垂直自由度，底盘具有 6DOF。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SteerCmd", "input", "归一化转向角 scalar"),
    ("AccelCmd", "input", "归一化车辆加速度 scalar"),
    ("DecelCmd", "input", "归一化车辆减速度 scalar"),
    ("GearCmd", "input", "挡位输入 1 | -1 | 0"),
    ("Info", "output", "总线信号 bus"),
    ("xdot", "output", "车辆纵向速度 scalar"),
    ("ydot", "output", "车辆横向速度 scalar"),
    ("psi", "output", "偏航 scalar"),
    ("r", "output", "偏航角速率 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type, PassVehMesh", "Type, PassVehMesh", "Type", "value", "Muscle car"),
    ("Color, VehColor", "Color, VehColor", "车辆颜色", "value", "Red"),
    ("Name, ActorName", "Name, ActorName", "车辆名称", "value", "SimulinkVehicle1"),
    ("Initial position [X, Y, Z], InitialPos [m]", "Initial position [X, Y, Z], InitialPos [m]", "车辆初始位置", "value", "[ 0, 0, -0.5]"),
    ("Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]", "Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]", "车辆初始旋转", "value", "[ 0, 0, 0 ]"),
    ("Mass, Mass [kg]", "Mass, Mass [kg]", "车辆质量", "value", "1500"),
    ("Center of mass offset vector, CgOffset [m]", "Center of mass offset vector, CgOffset [m]", "质心偏移", "value", "[0, 0, 0]"),
    ("Inertia tensor scaling vector, IvehScale []", "Inertia tensor scaling vector, IvehScale []", "惯性张量的缩放", "value", "[1, 1, 1]"),
    ("Chassis height (used in drag), ChassisHeight [m]", "Chassis height (used in drag), ChassisHeight [m]", "底盘高度", "value", "1.0"),
    ("Drag coefficient, Cd []", "Drag coefficient, Cd []", "车辆阻力系数", "value", "0.3"),
    ("Drag lift coefficient, Cl []", "Drag lift coefficient, Cl []", "纵向升力系数", "value", "0.1"),
    ("Path to custom mesh, MeshPath", "Path to custom mesh, MeshPath", "Path to custom mesh character vector", "value", None),
    ("Track width, TrackWidth [m]", "Track width, TrackWidth [m]", "车轮间距", "value", "1.9"),
    ("Wheel base in custom mesh [m]", "Wheel base in custom mesh [m]", "自定义网格中的轴距", "value", "3"),
    ("Front Wheel radius, FrntWhlRadius [m]", "Front Wheel radius, FrntWhlRadius [m]", "前轮半径", "value", "0.23"),
    ("Front wheel width, FrntWhlWidth [m]", "Front wheel width, FrntWhlWidth [m]", "前轮宽度", "value", "0.20"),
    ("Rear Wheel radius, RearWhlRadius [m]", "Rear Wheel radius, RearWhlRadius [m]", "后轮半径", "value", "0.23"),
    ("Rear wheel width, RearWhlWidth [m]", "Rear wheel width, RearWhlWidth [m]", "后轮宽度", "value", "0.20"),
    ("Motor torque indices, TrqCrv [Nm]", "Motor torque indices, TrqCrv [Nm]", "电机扭矩索引", "value", "[ 75, 75, 97, 117, 152, 175, 175, 175, 175, 165, 155, 145, 140, 135, 125, 115, 50 ]"),
    ("Motor speed breakpoints, SpdCrv [rpm]", "Motor speed breakpoints, SpdCrv [rpm]", "电机转速断点", "value", "[ 0, 750, 1054, 1357, 1660, 1964, 2267, 2571, 2875, 3178, 3482, 3785, 4089, 4393, 4696, 5000, 7000 ]"),
    ("Maximum powertrain speed, MaxRPM [rpm]", "Maximum powertrain speed, MaxRPM [rpm]", "最大动力总成转速", "value", "7000"),
    ("Powertrain rotational inertia, Jmot [kg*m^2]", "Powertrain rotational inertia, Jmot [kg*m^2]", "动力总成转动惯量", "value", "1.0"),
    ("Powertrain damping at full torque request, bEngMax [Nms/rad]", "Powertrain damping at full torque request, bEngMax [Nms/rad]", "全扭矩请求时的动力总成阻尼", "value", "0.15"),
    ("Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]", "Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]", "挂挡时零扭矩请求下的动力总成阻尼", "value", "2"),
    ("Drivetrain type", "Drivetrain type", "传动系统 Rear Wheel", "choice", "Drive"),
    ("Front to rear torque split ratio, FrntRearSplit []", "Front to rear torque split ratio, FrntRearSplit []", "前后扭矩分配比", "value", "0.5"),
    ("Transmission type", "Transmission type", "变速器", "choice", "Automatic"),
    ("Gear number vector, G []", "Gear number vector, G []", "挡位编号", "value", "[-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]"),
    ("Gear ratio vector, N []", "Gear ratio vector, N []", "传动比", "value", "[ -3.5, 1, 4.75, 3.75, 3.25, 2.75, 2.25, 1.5, 1, 0.75 ]"),
    ("Upshift speed, UpShiftRPM [rpm]", "Upshift speed, UpShiftRPM [rpm]", "升挡转速", "value", "4000"),
    ("Downshift speed, DownShiftRPM [rpm]", "Downshift speed, DownShiftRPM [rpm]", "降挡转速", "value", "2000"),
    ("Minimum (idle) speed, MinRPM [rpm]", "Minimum (idle) speed, MinRPM [rpm]", "最小动力总成转速", "value", "750"),
    ("Shift time, tShift [s]", "Shift time, tShift [s]", "完成换挡所需时间", "value", "0.1"),
    ("Final drive ratio, NDiff []", "Final drive ratio, NDiff []", "主减速比", "value", "3.2"),
    ("Transmission efficiency, eta []", "Transmission efficiency, eta []", "效率因子", "value", "0.94"),
    ("Steering type", "Steering type", "用于设置转向类型的选项", "choice", "Ackermann"),
    ("Outside to inside steering ratio, SteerAngleRatio []", "Outside to inside steering ratio, SteerAngleRatio []", "外侧与内侧转向角比", "value", "1.0"),
    ("Front wheel max steer angle, FrntWhlMaxSteer [rad]", "Front wheel max steer angle, FrntWhlMaxSteer [rad]", "前轮最大转向角", "value", "45*pi/180"),
    ("Rear wheel max steer angle, RearWhlMaxSteer [rad]", "Rear wheel max steer angle, RearWhlMaxSteer [rad]", "后轮最大转向角", "value", "0"),
    ("Maximum steering ratio breakpoints, SteerCrv []", "Maximum steering ratio breakpoints, SteerCrv []", "最大转向比", "value", "[ 1, 0.8, 0.7 ]"),
    ("Steering ratio speed breakpoints, SteerSpdCrv [m/s]", "Steering ratio speed breakpoints, SteerSpdCrv [m/s]", "转向比车速断点", "value", "[ 0, 60, 120 ]./3.6"),
    ("Maximum front wheel torque, FrntWhlMaxTrq [Nm]", "Maximum front wheel torque, FrntWhlMaxTrq [Nm]", "前轮最大扭矩", "value", "1500"),
    ("Maximum rear wheel torque, RearWhlMaxTrq [Nm]", "Maximum rear wheel torque, RearWhlMaxTrq [Nm]", "后轮最大扭矩", "value", "1500"),
    ("Option to enable handbrake input", "Option to enable handbrake input", "启用手刹输入", "toggle", "off"),
    ("Front wheels affected by handbrake", "Front wheels affected by handbrake", "前轮手刹选项", "toggle", "off"),
    ("Rear wheels affected by handbrake", "Rear wheels affected by handbrake", "后轮手刹选项", "toggle", "off"),
    ("Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]", "Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]", "前轮最大手刹扭矩", "value", "3000"),
    ("Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]", "Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]", "后轮最大手刹扭矩", "value", "3000"),
    ("Front suspension force offset location, FrntSuspFOffset [m]", "Front suspension force offset location, FrntSuspFOffset [m]", "前悬架力偏移", "value", "[0,0,0]"),
    ("Maximum front suspension compression (jounce), FrntSuspMaxComp [m]", "Maximum front suspension compression (jounce), FrntSuspMaxComp [m]", "前悬架最大压缩量", "value", "0.15"),
    ("Front spring preload, FrntSpringPreload [N]", "Front spring preload, FrntSpringPreload [N]", "前悬架预紧力", "value", "200"),
    ("Front spring stiffness, FrntSpringRate [N/m]", "Front spring stiffness, FrntSpringRate [N/m]", "前悬架弹簧刚度", "value", "30e3"),
    ("Maximum front suspension extension (rebound), FrntSuspMaxExt [m]", "Maximum front suspension extension (rebound), FrntSuspMaxExt [m]", "前悬架最大伸张量", "value", "0.1"),
    ("Front suspension damping ratio, FrntSuspDamping []", "Front suspension damping ratio, FrntSuspDamping []", "前悬架阻尼比", "value", "0.5"),
    ("Front roll bar stiffness scaling, FrntRollbarScaling []", "Front roll bar stiffness scaling, FrntRollbarScaling []", "前抗侧倾效果", "value", "0.15"),
    ("Rear suspension force offset location, RearSuspFOffset [m]", "Rear suspension force offset location, RearSuspFOffset [m]", "后悬架力偏移", "value", "[0,0,0]"),
    ("Maximum rear suspension compression (jounce), RearSuspMaxComp [m]", "Maximum rear suspension compression (jounce), RearSuspMaxComp [m]", "后悬架最大压缩量", "value", "0.15"),
    ("Rear spring preload, RearSpringPreload [N]", "Rear spring preload, RearSpringPreload [N]", "后悬架预紧力", "value", "200"),
    ("Rear spring stiffness, RearSpringRate [N/m]", "Rear spring stiffness, RearSpringRate [N/m]", "后悬架弹簧刚度", "value", "30e3"),
    ("Maximum rear suspension extension (rebound), RearSuspMaxExt [m]", "Maximum rear suspension extension (rebound), RearSuspMaxExt [m]", "后悬架最大伸张量", "value", "0.1"),
    ("Rear suspension damping ratio, RearSuspDamping []", "Rear suspension damping ratio, RearSuspDamping []", "后悬架阻尼比", "value", "0.5"),
    ("Rear roll bar stiffness scaling, RearRollbarScaling []", "Rear roll bar stiffness scaling, RearRollbarScaling []", "后抗侧倾效果", "value", "0.15"),
    ("Enable anti-lock braking", "Enable anti-lock braking", "启用防抱死制动的选项", "toggle", "off"),
    ("Enable traction control", "Enable traction control", "启用牵引力控制的选项", "toggle", "off"),
    ("Front wheel corner stiffness, Cy_f [N/rad]", "Front wheel corner stiffness, Cy_f [N/rad]", "前轮侧偏刚度", "value", "70e3"),
    ("Front wheel slip modifier, FrntSideSlipModifier []", "Front wheel slip modifier, FrntSideSlipModifier []", "前轮滑移修正系数", "value", "20"),
    ("Rear wheel corner stiffness, Cy_r [N/rad]", "Rear wheel corner stiffness, Cy_r [N/rad]", "后轮侧偏刚度", "value", "70e3"),
    ("Rear wheel slip modifier, RearSideSlipModifier []", "Rear wheel slip modifier, RearSideSlipModifier []", "后轮滑移修正系数", "value", "20"),
    ("Friction scaling factor, lambda_mu []", "Friction scaling factor, lambda_mu []", "摩擦缩放", "value", "1.0"),
    ("Enable light controls", "Enable light controls", "控制车辆车灯的选项", "toggle", "off"),
    ("Headlight color [R,G,B], HeadlightColor", "Headlight color [R,G,B], HeadlightColor", "前照灯颜色", "value", "[1,1,1]"),
    ("High beam intensity, HighBeamIntensity", "High beam intensity, HighBeamIntensity", "远光强度", "value", "100000"),
    ("Low beam intensity, LowBeamIntensity", "Low beam intensity, LowBeamIntensity", "近光强度", "value", "60000"),
    ("High beam cone half angle, HighBeamConeAngle", "High beam cone half angle, HighBeamConeAngle", "远光锥半角", "value", "1.22"),
    ("Low beam cone half angle, LowBeamConeAngle", "Low beam cone half angle, LowBeamConeAngle", "近光锥半角", "value", "1.22"),
    ("Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation", "Left headlight beam orientation [Pitch, Yaw], LeftHeadlightOrientation", "左前照灯光束方向", "value", "[0,0]"),
    ("Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation", "Right headlight beam orientation [Pitch, Yaw], RightHeadlightOrientation", "右前照灯光束方向", "value", "[0,0]"),
    ("Brake light intensity, BrakelightIntensity", "Brake light intensity, BrakelightIntensity", "制动灯强度", "value", "500"),
    ("Reverse light intensity, ReverselightIntensity", "Reverse light intensity, ReverselightIntensity", "倒车灯强度", "value", "500"),
    ("Turn signal light intensity, SignallightIntensity", "Turn signal light intensity, SignallightIntensity", "转向信号灯强度", "value", "500"),
    ("Period, SignallightPeriod", "Period, SignallightPeriod", "转向信号灯周期", "value", "1"),
    ("Pulse width, SignalPulseWidth", "Pulse width, SignalPulseWidth", "脉冲宽度", "value", "50"),
    ("Sample time, SampleTime", "Sample time, SampleTime", "采样时间", "value", "-1"),
    ("Output location and orientation", "Output location and orientation", "返回位置和方向的选项", "toggle", "off"),
    ("Output nominal vehicle state feedback", "Output nominal vehicle state feedback", "返回标称车辆状态反馈的选项", "toggle", "off"),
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
        parts.append("车辆颜色 = Red")
    else:
        parts.append("车辆颜色 = " + _one(_v))
    # Name, ActorName：要填值或数据，取实例值或占位符
    _v = _get(values, "Name, ActorName")
    if _v in (None, ''):
        parts.append("车辆名称 = SimulinkVehicle1")
    else:
        parts.append("车辆名称 = " + _one(_v))
    # Initial position [X, Y, Z], InitialPos [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position [X, Y, Z], InitialPos [m]")
    if _v in (None, ''):
        parts.append("车辆初始位置 = [ 0, 0, -0.5]")
    else:
        parts.append("车辆初始位置 = " + _one(_v))
    # Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation [Roll, Pitch, Yaw], InitialRot [rad]")
    if _v in (None, ''):
        parts.append("车辆初始旋转 = [ 0, 0, 0 ]")
    else:
        parts.append("车辆初始旋转 = " + _one(_v))
    # Mass, Mass [kg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, Mass [kg]")
    if _v in (None, ''):
        parts.append("车辆质量 = 1500")
    else:
        parts.append("车辆质量 = " + _one(_v))
    # Center of mass offset vector, CgOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Center of mass offset vector, CgOffset [m]")
    if _v in (None, ''):
        parts.append("质心偏移 = [0, 0, 0]")
    else:
        parts.append("质心偏移 = " + _one(_v))
    # Inertia tensor scaling vector, IvehScale []：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor scaling vector, IvehScale []")
    if _v in (None, ''):
        parts.append("惯性张量的缩放 = [1, 1, 1]")
    else:
        parts.append("惯性张量的缩放 = " + _one(_v))
    # Chassis height (used in drag), ChassisHeight [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Chassis height (used in drag), ChassisHeight [m]")
    if _v in (None, ''):
        parts.append("底盘高度 = 1.0")
    else:
        parts.append("底盘高度 = " + _one(_v))
    # Drag coefficient, Cd []：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag coefficient, Cd []")
    if _v in (None, ''):
        parts.append("车辆阻力系数 = 0.3")
    else:
        parts.append("车辆阻力系数 = " + _one(_v))
    # Drag lift coefficient, Cl []：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag lift coefficient, Cl []")
    if _v in (None, ''):
        parts.append("纵向升力系数 = 0.1")
    else:
        parts.append("纵向升力系数 = " + _one(_v))
    # Path to custom mesh, MeshPath：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to custom mesh, MeshPath")
    if _v not in (None, ''):
        parts.append("Path to custom mesh character vector = " + _one(_v))
    # Track width, TrackWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width, TrackWidth [m]")
    if _v in (None, ''):
        parts.append("车轮间距 = 1.9")
    else:
        parts.append("车轮间距 = " + _one(_v))
    # Wheel base in custom mesh [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel base in custom mesh [m]")
    if _v in (None, ''):
        parts.append("自定义网格中的轴距 = 3")
    else:
        parts.append("自定义网格中的轴距 = " + _one(_v))
    # Front Wheel radius, FrntWhlRadius [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front Wheel radius, FrntWhlRadius [m]")
    if _v in (None, ''):
        parts.append("前轮半径 = 0.23")
    else:
        parts.append("前轮半径 = " + _one(_v))
    # Front wheel width, FrntWhlWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel width, FrntWhlWidth [m]")
    if _v in (None, ''):
        parts.append("前轮宽度 = 0.20")
    else:
        parts.append("前轮宽度 = " + _one(_v))
    # Rear Wheel radius, RearWhlRadius [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear Wheel radius, RearWhlRadius [m]")
    if _v in (None, ''):
        parts.append("后轮半径 = 0.23")
    else:
        parts.append("后轮半径 = " + _one(_v))
    # Rear wheel width, RearWhlWidth [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel width, RearWhlWidth [m]")
    if _v in (None, ''):
        parts.append("后轮宽度 = 0.20")
    else:
        parts.append("后轮宽度 = " + _one(_v))
    # Motor torque indices, TrqCrv [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor torque indices, TrqCrv [Nm]")
    if _v in (None, ''):
        parts.append("电机扭矩索引 = [ 75, 75, 97, 117, 152, 175, 175, 175, 175, 165, 155, 145, 140, 135, 125, 115, 50 ]")
    else:
        parts.append("电机扭矩索引 = " + _one(_v))
    # Motor speed breakpoints, SpdCrv [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor speed breakpoints, SpdCrv [rpm]")
    if _v in (None, ''):
        parts.append("电机转速断点 = [ 0, 750, 1054, 1357, 1660, 1964, 2267, 2571, 2875, 3178, 3482, 3785, 4089, 4393, 4696, 5000, 7000 ]")
    else:
        parts.append("电机转速断点 = " + _one(_v))
    # Maximum powertrain speed, MaxRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum powertrain speed, MaxRPM [rpm]")
    if _v in (None, ''):
        parts.append("最大动力总成转速 = 7000")
    else:
        parts.append("最大动力总成转速 = " + _one(_v))
    # Powertrain rotational inertia, Jmot [kg*m^2]：要填值或数据，取实例值或占位符
    _v = _get(values, "Powertrain rotational inertia, Jmot [kg*m^2]")
    if _v in (None, ''):
        parts.append("动力总成转动惯量 = 1.0")
    else:
        parts.append("动力总成转动惯量 = " + _one(_v))
    # Powertrain damping at full torque request, bEngMax [Nms/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Powertrain damping at full torque request, bEngMax [Nms/rad]")
    if _v in (None, ''):
        parts.append("全扭矩请求时的动力总成阻尼 = 0.15")
    else:
        parts.append("全扭矩请求时的动力总成阻尼 = " + _one(_v))
    # Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Powertrain damping at zero torque request in gear, bEngMin [Nms/rad]")
    if _v in (None, ''):
        parts.append("挂挡时零扭矩请求下的动力总成阻尼 = 2")
    else:
        parts.append("挂挡时零扭矩请求下的动力总成阻尼 = " + _one(_v))
    # Drivetrain type：选择量，按文档取值分支
    _v = _get(values, "Drivetrain type")
    if _v is None:
        parts.append("传动系统 Rear Wheel = Drive")
    elif _same(_v, "Drive"):
        parts.append("传动系统 Rear Wheel = Drive")
    elif _same(_v, "Front Wheel Drive"):
        parts.append("传动系统 Rear Wheel = Front Wheel Drive")
    elif _same(_v, "All Wheel Drive"):
        parts.append("传动系统 Rear Wheel = All Wheel Drive")
    else:
        parts.append("传动系统 Rear Wheel = " + _one(_v))
    # Front to rear torque split ratio, FrntRearSplit []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front to rear torque split ratio, FrntRearSplit []")
    if _v in (None, ''):
        parts.append("前后扭矩分配比 = 0.5")
    else:
        parts.append("前后扭矩分配比 = " + _one(_v))
    # Transmission type：选择量，按文档取值分支
    _v = _get(values, "Transmission type")
    if _v is None:
        parts.append("变速器 = Automatic")
    elif _same(_v, "Automatic"):
        parts.append("变速器 = Automatic")
    elif _same(_v, "Manual"):
        parts.append("变速器 = Manual")
    else:
        parts.append("变速器 = " + _one(_v))
    # Gear number vector, G []：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear number vector, G []")
    if _v in (None, ''):
        parts.append("挡位编号 = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]")
    else:
        parts.append("挡位编号 = " + _one(_v))
    # Gear ratio vector, N []：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio vector, N []")
    if _v in (None, ''):
        parts.append("传动比 = [ -3.5, 1, 4.75, 3.75, 3.25, 2.75, 2.25, 1.5, 1, 0.75 ]")
    else:
        parts.append("传动比 = " + _one(_v))
    # Upshift speed, UpShiftRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Upshift speed, UpShiftRPM [rpm]")
    if _v in (None, ''):
        parts.append("升挡转速 = 4000")
    else:
        parts.append("升挡转速 = " + _one(_v))
    # Downshift speed, DownShiftRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Downshift speed, DownShiftRPM [rpm]")
    if _v in (None, ''):
        parts.append("降挡转速 = 2000")
    else:
        parts.append("降挡转速 = " + _one(_v))
    # Minimum (idle) speed, MinRPM [rpm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum (idle) speed, MinRPM [rpm]")
    if _v in (None, ''):
        parts.append("最小动力总成转速 = 750")
    else:
        parts.append("最小动力总成转速 = " + _one(_v))
    # Shift time, tShift [s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Shift time, tShift [s]")
    if _v in (None, ''):
        parts.append("完成换挡所需时间 = 0.1")
    else:
        parts.append("完成换挡所需时间 = " + _one(_v))
    # Final drive ratio, NDiff []：要填值或数据，取实例值或占位符
    _v = _get(values, "Final drive ratio, NDiff []")
    if _v in (None, ''):
        parts.append("主减速比 = 3.2")
    else:
        parts.append("主减速比 = " + _one(_v))
    # Transmission efficiency, eta []：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency, eta []")
    if _v in (None, ''):
        parts.append("效率因子 = 0.94")
    else:
        parts.append("效率因子 = " + _one(_v))
    # Steering type：选择量，按文档取值分支
    _v = _get(values, "Steering type")
    if _v is None:
        parts.append("用于设置转向类型的选项 = Ackermann")
    elif _same(_v, "Ackermann"):
        parts.append("用于设置转向类型的选项 = Ackermann")
    elif _same(_v, "Linear"):
        parts.append("用于设置转向类型的选项 = Linear")
    else:
        parts.append("用于设置转向类型的选项 = " + _one(_v))
    # Outside to inside steering ratio, SteerAngleRatio []：要填值或数据，取实例值或占位符
    _v = _get(values, "Outside to inside steering ratio, SteerAngleRatio []")
    if _v in (None, ''):
        parts.append("外侧与内侧转向角比 = 1.0")
    else:
        parts.append("外侧与内侧转向角比 = " + _one(_v))
    # Front wheel max steer angle, FrntWhlMaxSteer [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel max steer angle, FrntWhlMaxSteer [rad]")
    if _v in (None, ''):
        parts.append("前轮最大转向角 = 45*pi/180")
    else:
        parts.append("前轮最大转向角 = " + _one(_v))
    # Rear wheel max steer angle, RearWhlMaxSteer [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel max steer angle, RearWhlMaxSteer [rad]")
    if _v in (None, ''):
        parts.append("后轮最大转向角 = 0")
    else:
        parts.append("后轮最大转向角 = " + _one(_v))
    # Maximum steering ratio breakpoints, SteerCrv []：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum steering ratio breakpoints, SteerCrv []")
    if _v in (None, ''):
        parts.append("最大转向比 = [ 1, 0.8, 0.7 ]")
    else:
        parts.append("最大转向比 = " + _one(_v))
    # Steering ratio speed breakpoints, SteerSpdCrv [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering ratio speed breakpoints, SteerSpdCrv [m/s]")
    if _v in (None, ''):
        parts.append("转向比车速断点 = [ 0, 60, 120 ]./3.6")
    else:
        parts.append("转向比车速断点 = " + _one(_v))
    # Maximum front wheel torque, FrntWhlMaxTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front wheel torque, FrntWhlMaxTrq [Nm]")
    if _v in (None, ''):
        parts.append("前轮最大扭矩 = 1500")
    else:
        parts.append("前轮最大扭矩 = " + _one(_v))
    # Maximum rear wheel torque, RearWhlMaxTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear wheel torque, RearWhlMaxTrq [Nm]")
    if _v in (None, ''):
        parts.append("后轮最大扭矩 = 1500")
    else:
        parts.append("后轮最大扭矩 = " + _one(_v))
    # Option to enable handbrake input：开关量，if/else 分支
    _v = _get(values, "Option to enable handbrake input")
    if _v is None:
        parts.append("启用手刹输入 = 关")
    elif _on(_v):
        parts.append("启用手刹输入 = 开")
    else:
        parts.append("启用手刹输入 = 关")
    # Front wheels affected by handbrake：开关量，if/else 分支
    _v = _get(values, "Front wheels affected by handbrake")
    if _v is None:
        parts.append("前轮手刹选项 = 关")
    elif _on(_v):
        parts.append("前轮手刹选项 = 开")
    else:
        parts.append("前轮手刹选项 = 关")
    # Rear wheels affected by handbrake：开关量，if/else 分支
    _v = _get(values, "Rear wheels affected by handbrake")
    if _v is None:
        parts.append("后轮手刹选项 = 关")
    elif _on(_v):
        parts.append("后轮手刹选项 = 开")
    else:
        parts.append("后轮手刹选项 = 关")
    # Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front wheel hand brake torque, FrntWhlMaxHndBrkTrq [Nm]")
    if _v in (None, ''):
        parts.append("前轮最大手刹扭矩 = 3000")
    else:
        parts.append("前轮最大手刹扭矩 = " + _one(_v))
    # Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear wheel hand brake torque, RearWhlMaxHndBrkTrq [Nm]")
    if _v in (None, ''):
        parts.append("后轮最大手刹扭矩 = 3000")
    else:
        parts.append("后轮最大手刹扭矩 = " + _one(_v))
    # Front suspension force offset location, FrntSuspFOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front suspension force offset location, FrntSuspFOffset [m]")
    if _v in (None, ''):
        parts.append("前悬架力偏移 = [0,0,0]")
    else:
        parts.append("前悬架力偏移 = " + _one(_v))
    # Maximum front suspension compression (jounce), FrntSuspMaxComp [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front suspension compression (jounce), FrntSuspMaxComp [m]")
    if _v in (None, ''):
        parts.append("前悬架最大压缩量 = 0.15")
    else:
        parts.append("前悬架最大压缩量 = " + _one(_v))
    # Front spring preload, FrntSpringPreload [N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front spring preload, FrntSpringPreload [N]")
    if _v in (None, ''):
        parts.append("前悬架预紧力 = 200")
    else:
        parts.append("前悬架预紧力 = " + _one(_v))
    # Front spring stiffness, FrntSpringRate [N/m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front spring stiffness, FrntSpringRate [N/m]")
    if _v in (None, ''):
        parts.append("前悬架弹簧刚度 = 30e3")
    else:
        parts.append("前悬架弹簧刚度 = " + _one(_v))
    # Maximum front suspension extension (rebound), FrntSuspMaxExt [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum front suspension extension (rebound), FrntSuspMaxExt [m]")
    if _v in (None, ''):
        parts.append("前悬架最大伸张量 = 0.1")
    else:
        parts.append("前悬架最大伸张量 = " + _one(_v))
    # Front suspension damping ratio, FrntSuspDamping []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front suspension damping ratio, FrntSuspDamping []")
    if _v in (None, ''):
        parts.append("前悬架阻尼比 = 0.5")
    else:
        parts.append("前悬架阻尼比 = " + _one(_v))
    # Front roll bar stiffness scaling, FrntRollbarScaling []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front roll bar stiffness scaling, FrntRollbarScaling []")
    if _v in (None, ''):
        parts.append("前抗侧倾效果 = 0.15")
    else:
        parts.append("前抗侧倾效果 = " + _one(_v))
    # Rear suspension force offset location, RearSuspFOffset [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear suspension force offset location, RearSuspFOffset [m]")
    if _v in (None, ''):
        parts.append("后悬架力偏移 = [0,0,0]")
    else:
        parts.append("后悬架力偏移 = " + _one(_v))
    # Maximum rear suspension compression (jounce), RearSuspMaxComp [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear suspension compression (jounce), RearSuspMaxComp [m]")
    if _v in (None, ''):
        parts.append("后悬架最大压缩量 = 0.15")
    else:
        parts.append("后悬架最大压缩量 = " + _one(_v))
    # Rear spring preload, RearSpringPreload [N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear spring preload, RearSpringPreload [N]")
    if _v in (None, ''):
        parts.append("后悬架预紧力 = 200")
    else:
        parts.append("后悬架预紧力 = " + _one(_v))
    # Rear spring stiffness, RearSpringRate [N/m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear spring stiffness, RearSpringRate [N/m]")
    if _v in (None, ''):
        parts.append("后悬架弹簧刚度 = 30e3")
    else:
        parts.append("后悬架弹簧刚度 = " + _one(_v))
    # Maximum rear suspension extension (rebound), RearSuspMaxExt [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rear suspension extension (rebound), RearSuspMaxExt [m]")
    if _v in (None, ''):
        parts.append("后悬架最大伸张量 = 0.1")
    else:
        parts.append("后悬架最大伸张量 = " + _one(_v))
    # Rear suspension damping ratio, RearSuspDamping []：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear suspension damping ratio, RearSuspDamping []")
    if _v in (None, ''):
        parts.append("后悬架阻尼比 = 0.5")
    else:
        parts.append("后悬架阻尼比 = " + _one(_v))
    # Rear roll bar stiffness scaling, RearRollbarScaling []：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear roll bar stiffness scaling, RearRollbarScaling []")
    if _v in (None, ''):
        parts.append("后抗侧倾效果 = 0.15")
    else:
        parts.append("后抗侧倾效果 = " + _one(_v))
    # Enable anti-lock braking：开关量，if/else 分支
    _v = _get(values, "Enable anti-lock braking")
    if _v is None:
        parts.append("启用防抱死制动的选项 = 关")
    elif _on(_v):
        parts.append("启用防抱死制动的选项 = 开")
    else:
        parts.append("启用防抱死制动的选项 = 关")
    # Enable traction control：开关量，if/else 分支
    _v = _get(values, "Enable traction control")
    if _v is None:
        parts.append("启用牵引力控制的选项 = 关")
    elif _on(_v):
        parts.append("启用牵引力控制的选项 = 开")
    else:
        parts.append("启用牵引力控制的选项 = 关")
    # Front wheel corner stiffness, Cy_f [N/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel corner stiffness, Cy_f [N/rad]")
    if _v in (None, ''):
        parts.append("前轮侧偏刚度 = 70e3")
    else:
        parts.append("前轮侧偏刚度 = " + _one(_v))
    # Front wheel slip modifier, FrntSideSlipModifier []：要填值或数据，取实例值或占位符
    _v = _get(values, "Front wheel slip modifier, FrntSideSlipModifier []")
    if _v in (None, ''):
        parts.append("前轮滑移修正系数 = 20")
    else:
        parts.append("前轮滑移修正系数 = " + _one(_v))
    # Rear wheel corner stiffness, Cy_r [N/rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel corner stiffness, Cy_r [N/rad]")
    if _v in (None, ''):
        parts.append("后轮侧偏刚度 = 70e3")
    else:
        parts.append("后轮侧偏刚度 = " + _one(_v))
    # Rear wheel slip modifier, RearSideSlipModifier []：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel slip modifier, RearSideSlipModifier []")
    if _v in (None, ''):
        parts.append("后轮滑移修正系数 = 20")
    else:
        parts.append("后轮滑移修正系数 = " + _one(_v))
    # Friction scaling factor, lambda_mu []：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction scaling factor, lambda_mu []")
    if _v in (None, ''):
        parts.append("摩擦缩放 = 1.0")
    else:
        parts.append("摩擦缩放 = " + _one(_v))
    # Enable light controls：开关量，if/else 分支
    _v = _get(values, "Enable light controls")
    if _v is None:
        parts.append("控制车辆车灯的选项 = 关")
    elif _on(_v):
        parts.append("控制车辆车灯的选项 = 开")
    else:
        parts.append("控制车辆车灯的选项 = 关")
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
        parts.append("制动灯强度 = 500")
    else:
        parts.append("制动灯强度 = " + _one(_v))
    # Reverse light intensity, ReverselightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Reverse light intensity, ReverselightIntensity")
    if _v in (None, ''):
        parts.append("倒车灯强度 = 500")
    else:
        parts.append("倒车灯强度 = " + _one(_v))
    # Turn signal light intensity, SignallightIntensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn signal light intensity, SignallightIntensity")
    if _v in (None, ''):
        parts.append("转向信号灯强度 = 500")
    else:
        parts.append("转向信号灯强度 = " + _one(_v))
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
    # Sample time, SampleTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time, SampleTime")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Output location and orientation：开关量，if/else 分支
    _v = _get(values, "Output location and orientation")
    if _v is None:
        parts.append("返回位置和方向的选项 = 关")
    elif _on(_v):
        parts.append("返回位置和方向的选项 = 开")
    else:
        parts.append("返回位置和方向的选项 = 关")
    # Output nominal vehicle state feedback：开关量，if/else 分支
    _v = _get(values, "Output nominal vehicle state feedback")
    if _v is None:
        parts.append("返回标称车辆状态反馈的选项 = 关")
    elif _on(_v):
        parts.append("返回标称车辆状态反馈的选项 = 开")
    else:
        parts.append("返回标称车辆状态反馈的选项 = 关")

