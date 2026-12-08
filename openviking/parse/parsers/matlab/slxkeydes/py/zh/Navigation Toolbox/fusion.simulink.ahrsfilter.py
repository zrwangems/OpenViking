# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Navigation Toolbox/Multisensor Positioning/Navigation Filters/AHRS.md
"""块描述：fusion.simulink.ahrsfilter（Navigation Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.ahrsfilter"
TITLE = "AHRS"
TOOLBOX = "Navigation Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Navigation Toolbox/Multisensor Positioning/Navigation Filters/AHRS.md",
    "Sensor Fusion and Tracking Toolbox/Multisensor Positioning/Navigation Filters/AHRS.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据加速度计、陀螺仪和磁力计读数估计姿态"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "AHRS Simulink® 模块融合加速度计、磁力计和陀螺仪传感器数据，以估计设备方向。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Accel", "input", "传感器机体坐标系中的加速度计读数 (m/s²) N -by-3 matrix of real scalar"),
    ("Gyro", "input", "传感器机体坐标系中的陀螺仪读数 (rad/s) N -by-3 matrix of real scalar"),
    ("Mag", "input", "传感器机体坐标系中的磁力计读数 (µT) N -by-3 matrix of real scalar"),
    ("Orientation", "output", "传感器机体坐标系相对于导航坐标系的姿态 M -by-4 array of scalar | 3-by-3-by- M -element rotation matrix"),
    ("Angular Velocity", "output", "传感器机体坐标系中的角速度 (rad/s) M -by-3 array of real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Reference frame", "Reference frame", "导航参考坐标系", "choice", "NED"),
    ("Decimation factor", "Decimation factor", "抽取因子", "value", "1"),
    ("Initial process noise", "Initial process noise", "初始过程噪声", "value", "ahrsfilter.defaultProcessNoise"),
    ("Orientation format", "Orientation format", "姿态输出格式", "value", "'quaternion'"),
    ("Simulate using", "Simulate using", "要运行的仿真类型 Interpreted", "choice", "Execution"),
    ("Accelerometer noise ((m/s 2 ) 2 )", "Accelerometer noise ((m/s 2 ) 2 )", "加速度计信号噪声的方差", "value", "((m/s 2 ) 2 ) 0.0001924722"),
    ("Gyroscope noise ((rad/s) 2 )", "Gyroscope noise ((rad/s) 2 )", "陀螺仪信号噪声的方差", "value", "((rad/s) 2 ) 9.1385e-5"),
    ("Magnetometer noise (μT 2 )", "Magnetometer noise (μT 2 )", "磁力计信号噪声的方差", "value", "(μT 2 ) 0.1"),
    ("Gyroscope drift noise (rad/s)", "Gyroscope drift noise (rad/s)", "陀螺仪偏置漂移的方差", "value", "((rad/s) 2 ) 3.0462e-13"),
    ("Linear acceleration noise ((m/s 2 ) 2 )", "Linear acceleration noise ((m/s 2 ) 2 )", "线性加速度噪声的方差", "value", "(m/s 2 ) 2 0.0096236100000000012"),
    ("Magnetic disturbance noise (μT 2 )", "Magnetic disturbance noise (μT 2 )", "磁干扰噪声的方差", "value", "((μT) 2 ) 0.5"),
    ("Linear acceleration decay factor", "Linear acceleration decay factor", "线性加速度漂移的衰减因子", "value", "0.5"),
    ("Magnetic disturbance decay factor", "Magnetic disturbance decay factor", "磁干扰的衰减因子", "value", "0.5"),
    ("Magnetic field strength (μT)", "Magnetic field strength (μT)", "磁场强度", "value", "(μT) 50"),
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
        parts.append("导航参考坐标系 = NED")
    elif _same(_v, "NED"):
        parts.append("导航参考坐标系 = NED")
    elif _same(_v, "ENU"):
        parts.append("导航参考坐标系 = ENU")
    else:
        parts.append("导航参考坐标系 = " + _one(_v))
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("抽取因子 = 1")
    else:
        parts.append("抽取因子 = " + _one(_v))
    # Initial process noise：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial process noise")
    if _v in (None, ''):
        parts.append("初始过程噪声 = ahrsfilter.defaultProcessNoise")
    else:
        parts.append("初始过程噪声 = " + _one(_v))
    # Orientation format：要填值或数据，取实例值或占位符
    _v = _get(values, "Orientation format")
    if _v in (None, ''):
        parts.append("姿态输出格式 = 'quaternion'")
    else:
        parts.append("姿态输出格式 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("要运行的仿真类型 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("要运行的仿真类型 Interpreted = Code Generation")
    else:
        parts.append("要运行的仿真类型 Interpreted = " + _one(_v))
    # Accelerometer noise ((m/s 2 ) 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer noise ((m/s 2 ) 2 )")
    if _v in (None, ''):
        parts.append("加速度计信号噪声的方差 = ((m/s 2 ) 2 ) 0.0001924722")
    else:
        parts.append("加速度计信号噪声的方差 = " + _one(_v))
    # Gyroscope noise ((rad/s) 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyroscope noise ((rad/s) 2 )")
    if _v in (None, ''):
        parts.append("陀螺仪信号噪声的方差 = ((rad/s) 2 ) 9.1385e-5")
    else:
        parts.append("陀螺仪信号噪声的方差 = " + _one(_v))
    # Magnetometer noise (μT 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetometer noise (μT 2 )")
    if _v in (None, ''):
        parts.append("磁力计信号噪声的方差 = (μT 2 ) 0.1")
    else:
        parts.append("磁力计信号噪声的方差 = " + _one(_v))
    # Gyroscope drift noise (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gyroscope drift noise (rad/s)")
    if _v in (None, ''):
        parts.append("陀螺仪偏置漂移的方差 = ((rad/s) 2 ) 3.0462e-13")
    else:
        parts.append("陀螺仪偏置漂移的方差 = " + _one(_v))
    # Linear acceleration noise ((m/s 2 ) 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear acceleration noise ((m/s 2 ) 2 )")
    if _v in (None, ''):
        parts.append("线性加速度噪声的方差 = (m/s 2 ) 2 0.0096236100000000012")
    else:
        parts.append("线性加速度噪声的方差 = " + _one(_v))
    # Magnetic disturbance noise (μT 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetic disturbance noise (μT 2 )")
    if _v in (None, ''):
        parts.append("磁干扰噪声的方差 = ((μT) 2 ) 0.5")
    else:
        parts.append("磁干扰噪声的方差 = " + _one(_v))
    # Linear acceleration decay factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear acceleration decay factor")
    if _v in (None, ''):
        parts.append("线性加速度漂移的衰减因子 = 0.5")
    else:
        parts.append("线性加速度漂移的衰减因子 = " + _one(_v))
    # Magnetic disturbance decay factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetic disturbance decay factor")
    if _v in (None, ''):
        parts.append("磁干扰的衰减因子 = 0.5")
    else:
        parts.append("磁干扰的衰减因子 = " + _one(_v))
    # Magnetic field strength (μT)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetic field strength (μT)")
    if _v in (None, ''):
        parts.append("磁场强度 = (μT) 50")
    else:
        parts.append("磁场强度 = " + _one(_v))

