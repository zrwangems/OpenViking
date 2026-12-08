# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Navigation Toolbox/Multisensor Positioning/Sensor Models/IMU.md
"""块描述：fusion.simulink.imuSensor（Navigation Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.imuSensor"
TITLE = "IMU"
TOOLBOX = "Navigation Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Navigation Toolbox/Multisensor Positioning/Sensor Models/IMU.md",
    "Sensor Fusion and Tracking Toolbox/Multisensor Positioning/Sensor Models/IMU.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "IMU simulation model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The IMU Simulink® block models receiving data from an inertial measurement unit (IMU) composed of accelerometer, gyroscope, and magnetometer sensors."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Linear Acceleration", "input", "Acceleration of IMU in local navigation coordinate system (m/s 2 ) N -by-3 matrix of real scalar"),
    ("Angular Velocity", "input", "Angular velocity of IMU in local navigation coordinate system (rad/s) N -by-3 matrix of real scalar"),
    ("Orientation", "input", "Orientation of IMU in local navigation coordinate system N -by-4 array of real scalar | 3-by-3-by- N -element rotation matrix"),
    ("Temperature", "input", "Temperature of IMU (℃) N -by-1 vector of real scalar"),
    ("Magnetic Field", "input", "Magnetic field vector in local navigation coordinate system (μT) N -by-3 matrix of real scalar"),
    ("Accel", "output", "Accelerometer measurement of IMU in sensor body coordinate system (m/s 2 ) N -by-3 matrix of real scalar"),
    ("Gyro", "output", "Gyroscope measurement of IMU in sensor body coordinate system (rad/s) N -by-3 matrix of real scalar"),
    ("Mag", "output", "Magnetometer measurement of IMU in sensor body coordinate system (μT) N -by-3 matrix of real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Reference frame", "Reference frame", "Navigation reference frame", "choice", "NED"),
    ("Specify temperature from input port", "Specify temperature from input port", "Specify temperature from input port", "toggle", "off"),
    ("Temperature ( o C)", "Temperature ( o C)", "Operating temperature of IMU", "value", "( o C) 25"),
    ("Specify magnetic field from input port", "Specify magnetic field from input port", "Specify magnetic field from input port", "toggle", "off"),
    ("Magnetic field (NED)", "Magnetic field (NED)", "Magnetic field vector expressed in NED navigation frame", "value", "(μT) [27.5550, -2.4169, -16.0849]"),
    ("MagneticField (ENU)", "MagneticField (ENU)", "Magnetic field vector expressed in ENU navigation frame", "value", "(μT) [-2.4169, 27.5550, 16.0849]"),
    ("Seed", "Seed", "Initial seed for randomization", "value", "67"),
    ("Simulate using", "Simulate using", "Type of simulation to run Interpreted", "choice", "Execution"),
    ("Maximum readings (m/s 2 )", "Maximum readings (m/s 2 )", "Maximum sensor reading", "value", "(m/s 2 ) inf"),
    ("Resolution ((m/s 2 )/LSB)", "Resolution ((m/s 2 )/LSB)", "Resolution of sensor measurements", "value", "((m/s 2 )/LSB) 0"),
    ("Constant offset bias (m/s 2 )", "Constant offset bias (m/s 2 )", "Constant sensor offset bias", "value", "(m/s 2 ) [0 0 0]"),
    ("Axis skew (%)", "Axis skew (%)", "Sensor axes skew", "value", "(%) diag([100 100 100])"),
    ("Velocity random walk (m/s 2 /√Hz)", "Velocity random walk (m/s 2 /√Hz)", "Velocity random walk", "value", "(m/s 2 /√Hz) [0 0 0]"),
    ("Bias Instability (m/s 2 )", "Bias Instability (m/s 2 )", "Instability of the bias offset", "value", "(m/s 2 ) [0 0 0]"),
    ("Bias instability filter numerator coefficients", "Bias instability filter numerator coefficients", "Bias instability filter numerator coefficients", "value", "fractalcoef.Numerator"),
    ("Bias instability filter denominator coefficients", "Bias instability filter denominator coefficients", "Bias instability filter denominator coefficients", "value", "fractalcoef.Denominator"),
    ("Acceleration random walk ((m/s 2 )(√Hz))", "Acceleration random walk ((m/s 2 )(√Hz))", "Acceleration random walk", "value", "((m/s 2 )(√Hz)) [0 0 0]"),
    ("Noise Type", "Noise Type", "Type of random noise", "choice", "double-sided"),
    ("Bias from temperature ((m/s 2 )/℃)", "Bias from temperature ((m/s 2 )/℃)", "Sensor bias from temperature", "value", "((m/s 2 )/℃) [0 0 0]"),
    ("Temperature scale factor (%/℃)", "Temperature scale factor (%/℃)", "Scale factor error from temperature", "value", "(%/℃) [0 0 0]"),
    ("Maximum readings (rad/s)", "Maximum readings (rad/s)", "Maximum sensor reading", "value", "(rad/s) inf"),
    ("Resolution ((rad/s)/LSB)", "Resolution ((rad/s)/LSB)", "Resolution of sensor measurements", "value", "((rad/s)/LSB) 0"),
    ("Constant offset bias (rad/s)", "Constant offset bias (rad/s)", "Constant sensor offset bias", "value", "(rad/s) [0 0 0]"),
    ("Bias from acceleration ((rad/s)/(m/s 2 )", "Bias from acceleration ((rad/s)/(m/s 2 )", "Sensor bias from linear acceleration", "value", "(rad/s)/(m/s 2 ) [0 0 0]"),
    ("Angle random walk ((rad/s)/(√Hz))", "Angle random walk ((rad/s)/(√Hz))", "Angle random walk", "value", "((rad/s)/(√Hz)) [0 0 0]"),
    ("Bias Instability (rad/s)", "Bias Instability (rad/s)", "Instability of the bias offset", "value", "(rad/s) [0 0 0]"),
    ("Rate random walk ((rad/s)(√Hz))", "Rate random walk ((rad/s)(√Hz))", "Integrated white noise of sensor", "value", "((rad/s)(√Hz)) [0 0 0]"),
    ("Bias from temperature ((rad/s)/℃)", "Bias from temperature ((rad/s)/℃)", "Sensor bias from temperature", "value", "((rad/s)/℃) [0 0 0]"),
    ("Maximum readings (μT)", "Maximum readings (μT)", "Maximum sensor reading", "value", "(μT) inf"),
    ("Resolution ((μT)/LSB)", "Resolution ((μT)/LSB)", "Resolution of sensor measurements", "value", "((μT)/LSB) 0"),
    ("Constant offset bias (μT)", "Constant offset bias (μT)", "Constant sensor offset bias", "value", "(μT) [0 0 0]"),
    ("White noise PSD (μT/√Hz)", "White noise PSD (μT/√Hz)", "Power spectral density of sensor noise", "value", "(μT/√Hz) [0 0 0]"),
    ("Bias Instability (μT)", "Bias Instability (μT)", "Instability of the bias offset", "value", "(μT) [0 0 0]"),
    ("Random walk ((μT)*√Hz)", "Random walk ((μT)*√Hz)", "Integrated white noise of sensor", "value", "((μT)*√Hz) [0 0 0]"),
    ("Bias from temperature (μT/℃)", "Bias from temperature (μT/℃)", "Sensor bias from temperature", "value", "(μT/℃) [0 0 0]"),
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
    # Reference frame：选择量，按文档取值分支
    _v = _get(values, "Reference frame")
    if _v is None:
        parts.append("Navigation reference frame = NED")
    elif _same(_v, "NED"):
        parts.append("Navigation reference frame = NED")
    elif _same(_v, "ENU"):
        parts.append("Navigation reference frame = ENU")
    else:
        parts.append("Navigation reference frame = " + _one(_v))
    # Specify temperature from input port：开关量，if/else 分支
    _v = _get(values, "Specify temperature from input port")
    if _v is None:
        parts.append("Specify temperature from input port = off")
    elif _on(_v):
        parts.append("Specify temperature from input port = on")
    else:
        parts.append("Specify temperature from input port = off")
    # Temperature ( o C)：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature ( o C)")
    if _v in (None, ''):
        parts.append("Operating temperature of IMU = ( o C) 25")
    else:
        parts.append("Operating temperature of IMU = " + _one(_v))
    # Specify magnetic field from input port：开关量，if/else 分支
    _v = _get(values, "Specify magnetic field from input port")
    if _v is None:
        parts.append("Specify magnetic field from input port = off")
    elif _on(_v):
        parts.append("Specify magnetic field from input port = on")
    else:
        parts.append("Specify magnetic field from input port = off")
    # Magnetic field (NED)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetic field (NED)")
    if _v in (None, ''):
        parts.append("Magnetic field vector expressed in NED navigation frame = (μT) [27.5550, -2.4169, -16.0849]")
    else:
        parts.append("Magnetic field vector expressed in NED navigation frame = " + _one(_v))
    # MagneticField (ENU)：要填值或数据，取实例值或占位符
    _v = _get(values, "MagneticField (ENU)")
    if _v in (None, ''):
        parts.append("Magnetic field vector expressed in ENU navigation frame = (μT) [-2.4169, 27.5550, 16.0849]")
    else:
        parts.append("Magnetic field vector expressed in ENU navigation frame = " + _one(_v))
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("Initial seed for randomization = 67")
    else:
        parts.append("Initial seed for randomization = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Type of simulation to run Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Type of simulation to run Interpreted = Code Generation")
    else:
        parts.append("Type of simulation to run Interpreted = " + _one(_v))
    # Maximum readings (m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum readings (m/s 2 )")
    if _v in (None, ''):
        parts.append("Maximum sensor reading = (m/s 2 ) inf")
    else:
        parts.append("Maximum sensor reading = " + _one(_v))
    # Resolution ((m/s 2 )/LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution ((m/s 2 )/LSB)")
    if _v in (None, ''):
        parts.append("Resolution of sensor measurements = ((m/s 2 )/LSB) 0")
    else:
        parts.append("Resolution of sensor measurements = " + _one(_v))
    # Constant offset bias (m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant offset bias (m/s 2 )")
    if _v in (None, ''):
        parts.append("Constant sensor offset bias = (m/s 2 ) [0 0 0]")
    else:
        parts.append("Constant sensor offset bias = " + _one(_v))
    # Axis skew (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Axis skew (%)")
    if _v in (None, ''):
        parts.append("Sensor axes skew = (%) diag([100 100 100])")
    else:
        parts.append("Sensor axes skew = " + _one(_v))
    # Velocity random walk (m/s 2 /√Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity random walk (m/s 2 /√Hz)")
    if _v in (None, ''):
        parts.append("Velocity random walk = (m/s 2 /√Hz) [0 0 0]")
    else:
        parts.append("Velocity random walk = " + _one(_v))
    # Bias Instability (m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias Instability (m/s 2 )")
    if _v in (None, ''):
        parts.append("Instability of the bias offset = (m/s 2 ) [0 0 0]")
    else:
        parts.append("Instability of the bias offset = " + _one(_v))
    # Bias instability filter numerator coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias instability filter numerator coefficients")
    if _v in (None, ''):
        parts.append("Bias instability filter numerator coefficients = fractalcoef.Numerator")
    else:
        parts.append("Bias instability filter numerator coefficients = " + _one(_v))
    # Bias instability filter denominator coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias instability filter denominator coefficients")
    if _v in (None, ''):
        parts.append("Bias instability filter denominator coefficients = fractalcoef.Denominator")
    else:
        parts.append("Bias instability filter denominator coefficients = " + _one(_v))
    # Acceleration random walk ((m/s 2 )(√Hz))：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration random walk ((m/s 2 )(√Hz))")
    if _v in (None, ''):
        parts.append("Acceleration random walk = ((m/s 2 )(√Hz)) [0 0 0]")
    else:
        parts.append("Acceleration random walk = " + _one(_v))
    # Noise Type：选择量，按文档取值分支
    _v = _get(values, "Noise Type")
    if _v is None:
        parts.append("Type of random noise = double-sided")
    elif _same(_v, "double-sided"):
        parts.append("Type of random noise = double-sided")
    elif _same(_v, "single-sided"):
        parts.append("Type of random noise = single-sided")
    else:
        parts.append("Type of random noise = " + _one(_v))
    # Bias from temperature ((m/s 2 )/℃)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias from temperature ((m/s 2 )/℃)")
    if _v in (None, ''):
        parts.append("Sensor bias from temperature = ((m/s 2 )/℃) [0 0 0]")
    else:
        parts.append("Sensor bias from temperature = " + _one(_v))
    # Temperature scale factor (%/℃)：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature scale factor (%/℃)")
    if _v in (None, ''):
        parts.append("Scale factor error from temperature = (%/℃) [0 0 0]")
    else:
        parts.append("Scale factor error from temperature = " + _one(_v))
    # Maximum readings (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum readings (rad/s)")
    if _v in (None, ''):
        parts.append("Maximum sensor reading = (rad/s) inf")
    else:
        parts.append("Maximum sensor reading = " + _one(_v))
    # Resolution ((rad/s)/LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution ((rad/s)/LSB)")
    if _v in (None, ''):
        parts.append("Resolution of sensor measurements = ((rad/s)/LSB) 0")
    else:
        parts.append("Resolution of sensor measurements = " + _one(_v))
    # Constant offset bias (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant offset bias (rad/s)")
    if _v in (None, ''):
        parts.append("Constant sensor offset bias = (rad/s) [0 0 0]")
    else:
        parts.append("Constant sensor offset bias = " + _one(_v))
    # Bias from acceleration ((rad/s)/(m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias from acceleration ((rad/s)/(m/s 2 )")
    if _v in (None, ''):
        parts.append("Sensor bias from linear acceleration = (rad/s)/(m/s 2 ) [0 0 0]")
    else:
        parts.append("Sensor bias from linear acceleration = " + _one(_v))
    # Angle random walk ((rad/s)/(√Hz))：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle random walk ((rad/s)/(√Hz))")
    if _v in (None, ''):
        parts.append("Angle random walk = ((rad/s)/(√Hz)) [0 0 0]")
    else:
        parts.append("Angle random walk = " + _one(_v))
    # Bias Instability (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias Instability (rad/s)")
    if _v in (None, ''):
        parts.append("Instability of the bias offset = (rad/s) [0 0 0]")
    else:
        parts.append("Instability of the bias offset = " + _one(_v))
    # Rate random walk ((rad/s)(√Hz))：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate random walk ((rad/s)(√Hz))")
    if _v in (None, ''):
        parts.append("Integrated white noise of sensor = ((rad/s)(√Hz)) [0 0 0]")
    else:
        parts.append("Integrated white noise of sensor = " + _one(_v))
    # Bias from temperature ((rad/s)/℃)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias from temperature ((rad/s)/℃)")
    if _v in (None, ''):
        parts.append("Sensor bias from temperature = ((rad/s)/℃) [0 0 0]")
    else:
        parts.append("Sensor bias from temperature = " + _one(_v))
    # Maximum readings (μT)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum readings (μT)")
    if _v in (None, ''):
        parts.append("Maximum sensor reading = (μT) inf")
    else:
        parts.append("Maximum sensor reading = " + _one(_v))
    # Resolution ((μT)/LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution ((μT)/LSB)")
    if _v in (None, ''):
        parts.append("Resolution of sensor measurements = ((μT)/LSB) 0")
    else:
        parts.append("Resolution of sensor measurements = " + _one(_v))
    # Constant offset bias (μT)：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant offset bias (μT)")
    if _v in (None, ''):
        parts.append("Constant sensor offset bias = (μT) [0 0 0]")
    else:
        parts.append("Constant sensor offset bias = " + _one(_v))
    # White noise PSD (μT/√Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "White noise PSD (μT/√Hz)")
    if _v in (None, ''):
        parts.append("Power spectral density of sensor noise = (μT/√Hz) [0 0 0]")
    else:
        parts.append("Power spectral density of sensor noise = " + _one(_v))
    # Bias Instability (μT)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias Instability (μT)")
    if _v in (None, ''):
        parts.append("Instability of the bias offset = (μT) [0 0 0]")
    else:
        parts.append("Instability of the bias offset = " + _one(_v))
    # Random walk ((μT)*√Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Random walk ((μT)*√Hz)")
    if _v in (None, ''):
        parts.append("Integrated white noise of sensor = ((μT)*√Hz) [0 0 0]")
    else:
        parts.append("Integrated white noise of sensor = " + _one(_v))
    # Bias from temperature (μT/℃)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias from temperature (μT/℃)")
    if _v in (None, ''):
        parts.append("Sensor bias from temperature = (μT/℃) [0 0 0]")
    else:
        parts.append("Sensor bias from temperature = " + _one(_v))

