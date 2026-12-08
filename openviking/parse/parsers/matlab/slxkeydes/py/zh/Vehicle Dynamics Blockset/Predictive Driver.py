# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Predictive_Driver.md
"""块描述：Predictive Driver（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Predictive Driver"
TITLE = "Predictive Driver"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Predictive_Driver.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "预测型驾驶员控制器，用于跟踪纵向速度和横向路径"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Predictive Driver 模块实现一个控制器，该控制器生成归一化的转向、加速和制动指令，以跟踪纵向速度和横向参考位移。归一化指令可在 -1 到 1 之间变化。该控制器使用单轨（自行车）模型进行最优单点预瞄控制。 外部动作 使用 External Actions 参数为信号创建输入端口，您可以使用这些信号模拟标准测试机动。模块对输入指令使用以下优先级顺序：禁用（最高）、保持、覆盖。 下表汇总了外部动作参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VelRef", "input", "参考车辆速度 scalar"),
    ("LongRef", "input", "纵向位移参考 scalar"),
    ("LatRef", "input", "横向位移参考 scalar"),
    ("YawRef", "input", "横摆角参考 scalar"),
    ("EnblSteerOvr", "input", "启用转向命令覆盖 scalar"),
    ("SteerOvrCmd", "input", "转向覆盖命令 scalar"),
    ("SteerHld", "input", "转向保持 scalar"),
    ("SteerZero", "input", "禁用转向命令 scalar"),
    ("EnblAccelOvr", "input", "启用加速指令覆盖 scalar"),
    ("AccelOvrCmd", "input", "加速覆盖指令 scalar"),
    ("AccelHld", "input", "加速保持 scalar"),
    ("AccelZero", "input", "禁用加速指令 scalar"),
    ("EnblDecelOvr", "input", "启用减速指令覆盖 scalar"),
    ("DecelOvrCmd", "input", "减速覆盖指令 scalar"),
    ("DecelHld", "input", "减速保持 scalar"),
    ("DecelZero", "input", "禁用减速度指令 scalar"),
    ("ExtGear", "input", "Gear scalar"),
    ("Grade", "input", "道路坡度角 scalar"),
    ("Curvature", "input", "路径曲率 scalar"),
    ("RefPose", "input", "参考位姿 [ X ref, Y ref, φ ref ] vector"),
    ("VelFdbk", "input", "车辆纵向速度 scalar"),
    ("CurrPose", "input", "当前位姿 [ X curr, Y curr, φ curr ] vector"),
    ("LatFdbk", "input", "横向位移 scalar"),
    ("LatVelFdbk", "input", "车辆横向速度 scalar"),
    ("YawFdbk", "input", "车辆横摆角 scalar"),
    ("YawVelFdbk", "input", "偏航角速率 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("SteerCmd", "output", "转向角指令 scalar"),
    ("AccelCmd", "output", "车辆加速度指令 scalar"),
    ("DecelCmd", "output", "车辆减速度指令 scalar"),
    ("GearCmd", "output", "车辆挡位指令 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Accelerator override", "Accelerator override", "覆盖加速度指令", "toggle", "off"),
    ("Accelerator hold", "Accelerator hold", "保持加速度指令", "toggle", "off"),
    ("Accelerator disable", "Accelerator disable", "禁用加速指令", "toggle", "off"),
    ("Decelerator override", "Decelerator override", "覆盖减速度指令", "toggle", "off"),
    ("Decelerator hold", "Decelerator hold", "保持减速度指令", "toggle", "off"),
    ("Decelerator disable", "Decelerator disable", "禁用减速度指令", "toggle", "off"),
    ("Steering override", "Steering override", "覆盖转向指令", "toggle", "off"),
    ("Steering hold", "Steering hold", "保持转向指令", "toggle", "off"),
    ("Steering disable", "Steering disable", "禁用转向命令", "toggle", "off"),
    ("Longitudinal control type, cntrlType", "Longitudinal control type, cntrlType", "纵向控制", "choice", "PI"),
    ("Lateral control type, controlTypeLat", "Lateral control type, controlTypeLat", "控制器", "choice", "Predictive"),
    ("Shift type, shftType", "Shift type, shftType", "换挡类型", "choice", "None"),
    ("Longitudinal velocity units, velUnits", "Longitudinal velocity units, velUnits", "速度单位 m/s", "value", None),
    ("Angular units, angUnits", "Angular units, angUnits", "横摆、转向和位姿角单位", "choice", "rad"),
    ("Output gear signal", "Output gear signal", "创建 GearCmd 输出端口", "toggle", "off"),
    ("Output handwheel angle", "Output handwheel angle", "转向端口单位采用 rad", "toggle", "off"),
    ("Proportional gain, Kp", "Proportional gain, Kp", "Gain", "value", "10"),
    ("Integral gain, Ki", "Integral gain, Ki", "Gain", "value", "5"),
    ("Velocity feed-forward, Kff", "Velocity feed-forward, Kff", "Gain", "value", ".1"),
    ("Grade angle feed-forward, Kg", "Grade angle feed-forward, Kg", "Gain", "value", "0"),
    ("Velocity gain breakpoints, VehVelVec", "Velocity gain breakpoints, VehVelVec", "断点", "value", "[0 100]"),
    ("Velocity feed-forward gain values, KffVec", "Velocity feed-forward gain values, KffVec", "Gain", "value", "[.1.1]"),
    ("Proportional gain values, KpVec", "Proportional gain values, KpVec", "Gain", "value", "[10 10]"),
    ("Integral gain values, KiVec", "Integral gain values, KiVec", "Gain", "value", "[5 5]"),
    ("Grade angle feed-forward values, KgVec", "Grade angle feed-forward values, KgVec", "坡度增益", "value", "[0 0]"),
    ("Nominal speed, vnom", "Nominal speed, vnom", "标称车速", "value", "5"),
    ("Anti-windup, Kaw", "Anti-windup, Kaw", "Gain", "value", "1"),
    ("Error filter time constant, tauerr", "Error filter time constant, tauerr", "滤波器", "value", ".01"),
    ("Driver response time, tau", "Driver response time, tau", "响应时间", "value", "0.1"),
    ("Preview distance, L", "Preview distance, L", "距离", "value", "3"),
    ("Effective vehicle total tractive force, Kpt", "Effective vehicle total tractive force, Kpt", "牵引力", "value", "3000"),
    ("Rolling resistance coefficient, aR", "Rolling resistance coefficient, aR", "电阻", "value", "200"),
    ("Rolling and driveline resistance coefficient, bR", "Rolling and driveline resistance coefficient, bR", "电阻", "value", "2.5"),
    ("Aerodynamic drag coefficient, cR", "Aerodynamic drag coefficient, cR", "阻力", "value", ".5"),
    ("Gravitational constant, g", "Gravitational constant, g", "重力常数", "value", "9.81"),
    ("Vector input for poses", "Vector input for poses", "选择以创建 RefPose 和 CurrPose 输入端口", "toggle", "off"),
    ("Include dynamics", "Include dynamics", "选择以包含动力学", "toggle", "off"),
    ("Position gain of forward motion, PositionGainF", "Position gain of forward motion, PositionGainF", "车辆前向运动时的位置增益", "value", "2.5"),
    ("Position gain of reverse motion, PositionGainR", "Position gain of reverse motion, PositionGainR", "车辆倒车运动时的位置增益", "value", "2.5"),
    ("Yaw rate feedback gain, YawRateGain", "Yaw rate feedback gain, YawRateGain", "横摆角速度反馈增益", "value", ".2"),
    ("Steering angle feedback gain, DelayGain", "Steering angle feedback gain, DelayGain", "转向角反馈增益", "value", ".2"),
    ("Forward location of tire, a", "Forward location of tire, a", "沿车辆纵轴", "value", "1.41"),
    ("Rearward location of tire, b", "Rearward location of tire, b", "沿车辆纵轴", "value", "1.41"),
    ("Vehicle mass, m", "Vehicle mass, m", "质量", "value", "2016"),
    ("Front tire cornering coefficient, Cy_f", "Front tire cornering coefficient, Cy_f", "系数", "value", "25266"),
    ("Rear tire cornering coefficient, Cy_r", "Rear tire cornering coefficient, Cy_r", "系数", "value", "70933"),
    ("Vehicle rotational inertia, I", "Vehicle rotational inertia, I", "绕横摆轴的转动惯量", "value", "4013"),
    ("Nominal steering ratio, Ksteer", "Nominal steering ratio, Ksteer", "转向比", "value", "18"),
    ("Tire wheel angle limit, theta", "Tire wheel angle limit, theta", "角度限制", "value", "45*pi/180"),
    ("Initial gear, GearInit", "Initial gear, GearInit", "初始挡位", "value", "0"),
    ("Time required to shift, tShift", "Time required to shift, tShift", "时间", "value", ".1"),
    ("Up and down shift accelerator pedal positions, pdlVec", "Up and down shift accelerator pedal positions, pdlVec", "踏板位置断点", "value", "[0.1 0.4 0.5 0.9]"),
    ("Upshift velocity data table, upShftTbl", "Upshift velocity data table, upShftTbl", "表 [m-by-n] array", "value", None),
    ("Downshift velocity data table, dwnShftTbl", "Downshift velocity data table, dwnShftTbl", "表 [m-by-n] array", "value", None),
    ("Time required to shift, tClutch", "Time required to shift, tClutch", "时间", "value", ".5"),
    ("Time required to engage reverse from neutral, tRev", "Time required to engage reverse from neutral, tRev", "时间", "value", ".5"),
    ("Time required to engage park from neutral, tPark", "Time required to engage park from neutral, tPark", "时间", "value", "120"),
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
        parts.append("覆盖加速度指令 = 关")
    elif _on(_v):
        parts.append("覆盖加速度指令 = 开")
    else:
        parts.append("覆盖加速度指令 = 关")
    # Accelerator hold：开关量，if/else 分支
    _v = _get(values, "Accelerator hold")
    if _v is None:
        parts.append("保持加速度指令 = 关")
    elif _on(_v):
        parts.append("保持加速度指令 = 开")
    else:
        parts.append("保持加速度指令 = 关")
    # Accelerator disable：开关量，if/else 分支
    _v = _get(values, "Accelerator disable")
    if _v is None:
        parts.append("禁用加速指令 = 关")
    elif _on(_v):
        parts.append("禁用加速指令 = 开")
    else:
        parts.append("禁用加速指令 = 关")
    # Decelerator override：开关量，if/else 分支
    _v = _get(values, "Decelerator override")
    if _v is None:
        parts.append("覆盖减速度指令 = 关")
    elif _on(_v):
        parts.append("覆盖减速度指令 = 开")
    else:
        parts.append("覆盖减速度指令 = 关")
    # Decelerator hold：开关量，if/else 分支
    _v = _get(values, "Decelerator hold")
    if _v is None:
        parts.append("保持减速度指令 = 关")
    elif _on(_v):
        parts.append("保持减速度指令 = 开")
    else:
        parts.append("保持减速度指令 = 关")
    # Decelerator disable：开关量，if/else 分支
    _v = _get(values, "Decelerator disable")
    if _v is None:
        parts.append("禁用减速度指令 = 关")
    elif _on(_v):
        parts.append("禁用减速度指令 = 开")
    else:
        parts.append("禁用减速度指令 = 关")
    # Steering override：开关量，if/else 分支
    _v = _get(values, "Steering override")
    if _v is None:
        parts.append("覆盖转向指令 = 关")
    elif _on(_v):
        parts.append("覆盖转向指令 = 开")
    else:
        parts.append("覆盖转向指令 = 关")
    # Steering hold：开关量，if/else 分支
    _v = _get(values, "Steering hold")
    if _v is None:
        parts.append("保持转向指令 = 关")
    elif _on(_v):
        parts.append("保持转向指令 = 开")
    else:
        parts.append("保持转向指令 = 关")
    # Steering disable：开关量，if/else 分支
    _v = _get(values, "Steering disable")
    if _v is None:
        parts.append("禁用转向命令 = 关")
    elif _on(_v):
        parts.append("禁用转向命令 = 开")
    else:
        parts.append("禁用转向命令 = 关")
    # Longitudinal control type, cntrlType：选择量，按文档取值分支
    _v = _get(values, "Longitudinal control type, cntrlType")
    if _v is None:
        parts.append("纵向控制 = PI")
    elif _same(_v, "PI"):
        parts.append("纵向控制 = PI")
    elif _same(_v, "Scheduled PI"):
        parts.append("纵向控制 = Scheduled PI")
    elif _same(_v, "Predictive"):
        parts.append("纵向控制 = Predictive")
    else:
        parts.append("纵向控制 = " + _one(_v))
    # Lateral control type, controlTypeLat：选择量，按文档取值分支
    _v = _get(values, "Lateral control type, controlTypeLat")
    if _v is None:
        parts.append("控制器 = Predictive")
    elif _same(_v, "Predictive"):
        parts.append("控制器 = Predictive")
    elif _same(_v, "Stanley"):
        parts.append("控制器 = Stanley")
    else:
        parts.append("控制器 = " + _one(_v))
    # Shift type, shftType：选择量，按文档取值分支
    _v = _get(values, "Shift type, shftType")
    if _v is None:
        parts.append("换挡类型 = None")
    elif _same(_v, "None"):
        parts.append("换挡类型 = None")
    elif _same(_v, "Reverse, Neutral, Drive"):
        parts.append("换挡类型 = Reverse, Neutral, Drive")
    elif _same(_v, "Scheduled"):
        parts.append("换挡类型 = Scheduled")
    elif _same(_v, "External"):
        parts.append("换挡类型 = External")
    else:
        parts.append("换挡类型 = " + _one(_v))
    # Longitudinal velocity units, velUnits：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity units, velUnits")
    if _v not in (None, ''):
        parts.append("速度单位 m/s = " + _one(_v))
    # Angular units, angUnits：选择量，按文档取值分支
    _v = _get(values, "Angular units, angUnits")
    if _v is None:
        parts.append("横摆、转向和位姿角单位 = rad")
    elif _same(_v, "rad"):
        parts.append("横摆、转向和位姿角单位 = rad")
    elif _same(_v, "deg"):
        parts.append("横摆、转向和位姿角单位 = deg")
    else:
        parts.append("横摆、转向和位姿角单位 = " + _one(_v))
    # Output gear signal：开关量，if/else 分支
    _v = _get(values, "Output gear signal")
    if _v is None:
        parts.append("创建 GearCmd 输出端口 = 关")
    elif _on(_v):
        parts.append("创建 GearCmd 输出端口 = 开")
    else:
        parts.append("创建 GearCmd 输出端口 = 关")
    # Output handwheel angle：开关量，if/else 分支
    _v = _get(values, "Output handwheel angle")
    if _v is None:
        parts.append("转向端口单位采用 rad = 关")
    elif _on(_v):
        parts.append("转向端口单位采用 rad = 开")
    else:
        parts.append("转向端口单位采用 rad = 关")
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
        parts.append("断点 = [0 100]")
    else:
        parts.append("断点 = " + _one(_v))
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
        parts.append("坡度增益 = [0 0]")
    else:
        parts.append("坡度增益 = " + _one(_v))
    # Nominal speed, vnom：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal speed, vnom")
    if _v in (None, ''):
        parts.append("标称车速 = 5")
    else:
        parts.append("标称车速 = " + _one(_v))
    # Anti-windup, Kaw：要填值或数据，取实例值或占位符
    _v = _get(values, "Anti-windup, Kaw")
    if _v in (None, ''):
        parts.append("Gain = 1")
    else:
        parts.append("Gain = " + _one(_v))
    # Error filter time constant, tauerr：要填值或数据，取实例值或占位符
    _v = _get(values, "Error filter time constant, tauerr")
    if _v in (None, ''):
        parts.append("滤波器 = .01")
    else:
        parts.append("滤波器 = " + _one(_v))
    # Driver response time, tau：要填值或数据，取实例值或占位符
    _v = _get(values, "Driver response time, tau")
    if _v in (None, ''):
        parts.append("响应时间 = 0.1")
    else:
        parts.append("响应时间 = " + _one(_v))
    # Preview distance, L：要填值或数据，取实例值或占位符
    _v = _get(values, "Preview distance, L")
    if _v in (None, ''):
        parts.append("距离 = 3")
    else:
        parts.append("距离 = " + _one(_v))
    # Effective vehicle total tractive force, Kpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective vehicle total tractive force, Kpt")
    if _v in (None, ''):
        parts.append("牵引力 = 3000")
    else:
        parts.append("牵引力 = " + _one(_v))
    # Rolling resistance coefficient, aR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling resistance coefficient, aR")
    if _v in (None, ''):
        parts.append("电阻 = 200")
    else:
        parts.append("电阻 = " + _one(_v))
    # Rolling and driveline resistance coefficient, bR：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling and driveline resistance coefficient, bR")
    if _v in (None, ''):
        parts.append("电阻 = 2.5")
    else:
        parts.append("电阻 = " + _one(_v))
    # Aerodynamic drag coefficient, cR：要填值或数据，取实例值或占位符
    _v = _get(values, "Aerodynamic drag coefficient, cR")
    if _v in (None, ''):
        parts.append("阻力 = .5")
    else:
        parts.append("阻力 = " + _one(_v))
    # Gravitational constant, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational constant, g")
    if _v in (None, ''):
        parts.append("重力常数 = 9.81")
    else:
        parts.append("重力常数 = " + _one(_v))
    # Vector input for poses：开关量，if/else 分支
    _v = _get(values, "Vector input for poses")
    if _v is None:
        parts.append("选择以创建 RefPose 和 CurrPose 输入端口 = 关")
    elif _on(_v):
        parts.append("选择以创建 RefPose 和 CurrPose 输入端口 = 开")
    else:
        parts.append("选择以创建 RefPose 和 CurrPose 输入端口 = 关")
    # Include dynamics：开关量，if/else 分支
    _v = _get(values, "Include dynamics")
    if _v is None:
        parts.append("选择以包含动力学 = 关")
    elif _on(_v):
        parts.append("选择以包含动力学 = 开")
    else:
        parts.append("选择以包含动力学 = 关")
    # Position gain of forward motion, PositionGainF：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of forward motion, PositionGainF")
    if _v in (None, ''):
        parts.append("车辆前向运动时的位置增益 = 2.5")
    else:
        parts.append("车辆前向运动时的位置增益 = " + _one(_v))
    # Position gain of reverse motion, PositionGainR：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of reverse motion, PositionGainR")
    if _v in (None, ''):
        parts.append("车辆倒车运动时的位置增益 = 2.5")
    else:
        parts.append("车辆倒车运动时的位置增益 = " + _one(_v))
    # Yaw rate feedback gain, YawRateGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw rate feedback gain, YawRateGain")
    if _v in (None, ''):
        parts.append("横摆角速度反馈增益 = .2")
    else:
        parts.append("横摆角速度反馈增益 = " + _one(_v))
    # Steering angle feedback gain, DelayGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle feedback gain, DelayGain")
    if _v in (None, ''):
        parts.append("转向角反馈增益 = .2")
    else:
        parts.append("转向角反馈增益 = " + _one(_v))
    # Forward location of tire, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward location of tire, a")
    if _v in (None, ''):
        parts.append("沿车辆纵轴 = 1.41")
    else:
        parts.append("沿车辆纵轴 = " + _one(_v))
    # Rearward location of tire, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Rearward location of tire, b")
    if _v in (None, ''):
        parts.append("沿车辆纵轴 = 1.41")
    else:
        parts.append("沿车辆纵轴 = " + _one(_v))
    # Vehicle mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass, m")
    if _v in (None, ''):
        parts.append("质量 = 2016")
    else:
        parts.append("质量 = " + _one(_v))
    # Front tire cornering coefficient, Cy_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire cornering coefficient, Cy_f")
    if _v in (None, ''):
        parts.append("系数 = 25266")
    else:
        parts.append("系数 = " + _one(_v))
    # Rear tire cornering coefficient, Cy_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear tire cornering coefficient, Cy_r")
    if _v in (None, ''):
        parts.append("系数 = 70933")
    else:
        parts.append("系数 = " + _one(_v))
    # Vehicle rotational inertia, I：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle rotational inertia, I")
    if _v in (None, ''):
        parts.append("绕横摆轴的转动惯量 = 4013")
    else:
        parts.append("绕横摆轴的转动惯量 = " + _one(_v))
    # Nominal steering ratio, Ksteer：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal steering ratio, Ksteer")
    if _v in (None, ''):
        parts.append("转向比 = 18")
    else:
        parts.append("转向比 = " + _one(_v))
    # Tire wheel angle limit, theta：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire wheel angle limit, theta")
    if _v in (None, ''):
        parts.append("角度限制 = 45*pi/180")
    else:
        parts.append("角度限制 = " + _one(_v))
    # Initial gear, GearInit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial gear, GearInit")
    if _v in (None, ''):
        parts.append("初始挡位 = 0")
    else:
        parts.append("初始挡位 = " + _one(_v))
    # Time required to shift, tShift：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to shift, tShift")
    if _v in (None, ''):
        parts.append("时间 = .1")
    else:
        parts.append("时间 = " + _one(_v))
    # Up and down shift accelerator pedal positions, pdlVec：要填值或数据，取实例值或占位符
    _v = _get(values, "Up and down shift accelerator pedal positions, pdlVec")
    if _v in (None, ''):
        parts.append("踏板位置断点 = [0.1 0.4 0.5 0.9]")
    else:
        parts.append("踏板位置断点 = " + _one(_v))
    # Upshift velocity data table, upShftTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Upshift velocity data table, upShftTbl")
    if _v not in (None, ''):
        parts.append("表 [m-by-n] array = " + _one(_v))
    # Downshift velocity data table, dwnShftTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Downshift velocity data table, dwnShftTbl")
    if _v not in (None, ''):
        parts.append("表 [m-by-n] array = " + _one(_v))
    # Time required to shift, tClutch：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to shift, tClutch")
    if _v in (None, ''):
        parts.append("时间 = .5")
    else:
        parts.append("时间 = " + _one(_v))
    # Time required to engage reverse from neutral, tRev：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to engage reverse from neutral, tRev")
    if _v in (None, ''):
        parts.append("时间 = .5")
    else:
        parts.append("时间 = " + _one(_v))
    # Time required to engage park from neutral, tPark：要填值或数据，取实例值或占位符
    _v = _get(values, "Time required to engage park from neutral, tPark")
    if _v in (None, ''):
        parts.append("时间 = 120")
    else:
        parts.append("时间 = " + _one(_v))

