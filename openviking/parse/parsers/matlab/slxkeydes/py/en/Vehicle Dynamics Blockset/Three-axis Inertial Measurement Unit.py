# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Sensors/Three_axis_Inertial_Measurement_Unit.md
"""块描述：Three-axis Inertial Measurement Unit（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Three-axis Inertial Measurement Unit"
TITLE = "Three-axis Inertial Measurement Unit"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Sensors/Three_axis_Inertial_Measurement_Unit.md",
    "Aerospace Blockset/GNC/Navigation/Three_axis_Inertial_Measurement_Unit.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement three-axis inertial measurement unit (IMU)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Three-Axis Inertial Measurement Unit block implements an inertial measurement unit (IMU) containing a three-axis accelerometer and a three-axis gyroscope."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A_b", "input", "Actual accelerations three-element vector"),
    ("w", "input", "Angular rates three-element vector"),
    ("w_dot", "input", "Angular accelerations three-element vector"),
    ("CG", "input", "Location of center of gravity three-element vector"),
    ("g", "input", "Gravity three-element vector"),
    ("A_meas", "output", "Measured accelerations three-element vector"),
    ("w_meas", "output", "Measured angular rates three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Units Metric", "choice", "(MKS)"),
    ("IMU location", "IMU location", "IMU location", "value", "[0 0 0]"),
    ("Update rate", "Update rate", "Update rate", "value", "0"),
    ("Second order dynamics for accelerometer", "Second order dynamics for accelerometer", "Second-order dynamics", "toggle", "on"),
    ("Accelerometer natural frequency (rad/sec)", "Accelerometer natural frequency (rad/sec)", "Accelerometer natural frequency", "value", "190"),
    ("Accelerometer damping ratio", "Accelerometer damping ratio", "Accelerometer damping ratio", "value", "0.707"),
    ("Accelerometer scale factor and cross-coupling", "Accelerometer scale factor and cross-coupling", "Scale factor and cross coupling", "value", "[1 0 0; 0 1 0; 0 0 1]"),
    ("Accelerometer measurement bias", "Accelerometer measurement bias", "Accelerometer measurement bias", "value", "[0 0 0]"),
    ("Accelerometer upper and lower limits", "Accelerometer upper and lower limits", "Minimum and maximum values of acceleration", "value", "[-inf -inf -inf inf inf inf]"),
    ("Second-order dynamics for gyro", "Second-order dynamics for gyro", "Gyroscope second-order dynamics", "toggle", "on"),
    ("Gyro natural frequency (rad/sec)", "Gyro natural frequency (rad/sec)", "Gyroscope natural frequency", "value", "190"),
    ("Gyro damping ratio", "Gyro damping ratio", "Gyroscope damping ratio", "value", "0.707"),
    ("Gyro scale factors and cross-coupling", "Gyro scale factors and cross-coupling", "Gyroscope scale factors and cross-coupling", "value", "[1 0 0; 0 1 0; 0 0 1]"),
    ("Gyro measurement bias", "Gyro measurement bias", "Gyroscope measurement bias", "value", "[0 0 0]"),
    ("G-sensitive bias", "G-sensitive bias", "Maximum change in rates", "value", "[0 0 0]"),
    ("Gyro upper and lower limits", "Gyro upper and lower limits", "Minimum and maximum values of angular rates", "value", "[-inf -inf -inf inf inf inf]"),
    ("Noise on", "Noise on", "White noise", "toggle", "on"),
    ("Noise seeds", "Noise seeds", "Noise seeds", "value", "[23093 23094 23095 23096 23097 23098]"),
    ("Noise power", "Noise power", "Noise power", "value", "[0.001 0.001 0.001 0.0001 0.0001 0.0001]"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "English"):
        parts.append("Units Metric = English")
    else:
        parts.append("Units Metric = " + _one(_v))
    # IMU location：要填值或数据，取实例值或占位符
    _v = _get(values, "IMU location")
    if _v in (None, ''):
        parts.append("IMU location = [0 0 0]")
    else:
        parts.append("IMU location = " + _one(_v))
    # Update rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Update rate")
    if _v in (None, ''):
        parts.append("Update rate = 0")
    else:
        parts.append("Update rate = " + _one(_v))
    # Second order dynamics for accelerometer：开关量，if/else 分支
    _v = _get(values, "Second order dynamics for accelerometer")
    if _v is None:
        parts.append("Second-order dynamics = on")
    elif _on(_v):
        parts.append("Second-order dynamics = on")
    else:
        parts.append("Second-order dynamics = off")
    # Accelerometer natural frequency (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer natural frequency (rad/sec)")
    if _v in (None, ''):
        parts.append("Accelerometer natural frequency = 190")
    else:
        parts.append("Accelerometer natural frequency = " + _one(_v))
    # Accelerometer damping ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer damping ratio")
    if _v in (None, ''):
        parts.append("Accelerometer damping ratio = 0.707")
    else:
        parts.append("Accelerometer damping ratio = " + _one(_v))
    # Accelerometer scale factor and cross-coupling：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer scale factor and cross-coupling")
    if _v in (None, ''):
        parts.append("Scale factor and cross coupling = [1 0 0; 0 1 0; 0 0 1]")
    else:
        parts.append("Scale factor and cross coupling = " + _one(_v))
    # Accelerometer measurement bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer measurement bias")
    if _v in (None, ''):
        parts.append("Accelerometer measurement bias = [0 0 0]")
    else:
        parts.append("Accelerometer measurement bias = " + _one(_v))
    # Accelerometer upper and lower limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer upper and lower limits")
    if _v in (None, ''):
        parts.append("Minimum and maximum values of acceleration = [-inf -inf -inf inf inf inf]")
    else:
        parts.append("Minimum and maximum values of acceleration = " + _one(_v))
    # Second-order dynamics for gyro：开关量，if/else 分支
    _v = _get(values, "Second-order dynamics for gyro")
    if _v is None:
        parts.append("Gyroscope second-order dynamics = on")
    elif _on(_v):
        parts.append("Gyroscope second-order dynamics = on")
    else:
        parts.append("Gyroscope second-order dynamics = off")
    # Gyro natural frequency (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyro natural frequency (rad/sec)")
    if _v in (None, ''):
        parts.append("Gyroscope natural frequency = 190")
    else:
        parts.append("Gyroscope natural frequency = " + _one(_v))
    # Gyro damping ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyro damping ratio")
    if _v in (None, ''):
        parts.append("Gyroscope damping ratio = 0.707")
    else:
        parts.append("Gyroscope damping ratio = " + _one(_v))
    # Gyro scale factors and cross-coupling：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyro scale factors and cross-coupling")
    if _v in (None, ''):
        parts.append("Gyroscope scale factors and cross-coupling = [1 0 0; 0 1 0; 0 0 1]")
    else:
        parts.append("Gyroscope scale factors and cross-coupling = " + _one(_v))
    # Gyro measurement bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyro measurement bias")
    if _v in (None, ''):
        parts.append("Gyroscope measurement bias = [0 0 0]")
    else:
        parts.append("Gyroscope measurement bias = " + _one(_v))
    # G-sensitive bias：要填值或数据，取实例值或占位符
    _v = _get(values, "G-sensitive bias")
    if _v in (None, ''):
        parts.append("Maximum change in rates = [0 0 0]")
    else:
        parts.append("Maximum change in rates = " + _one(_v))
    # Gyro upper and lower limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyro upper and lower limits")
    if _v in (None, ''):
        parts.append("Minimum and maximum values of angular rates = [-inf -inf -inf inf inf inf]")
    else:
        parts.append("Minimum and maximum values of angular rates = " + _one(_v))
    # Noise on：开关量，if/else 分支
    _v = _get(values, "Noise on")
    if _v is None:
        parts.append("White noise = on")
    elif _on(_v):
        parts.append("White noise = on")
    else:
        parts.append("White noise = off")
    # Noise seeds：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise seeds")
    if _v in (None, ''):
        parts.append("Noise seeds = [23093 23094 23095 23096 23097 23098]")
    else:
        parts.append("Noise seeds = " + _one(_v))
    # Noise power：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise power")
    if _v in (None, ''):
        parts.append("Noise power = [0.001 0.001 0.001 0.0001 0.0001 0.0001]")
    else:
        parts.append("Noise power = " + _one(_v))

