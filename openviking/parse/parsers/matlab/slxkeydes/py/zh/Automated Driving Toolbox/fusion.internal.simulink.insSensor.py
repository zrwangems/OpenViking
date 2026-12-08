# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/INS.md
"""块描述：fusion.internal.simulink.insSensor（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.internal.simulink.insSensor"
TITLE = "INS"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/INS.md",
    "UAV Toolbox/UAV Scenario and Sensor Modeling/INS.md",
    "Navigation Toolbox/Multisensor Positioning/Sensor Models/INS.md",
    "Sensor Fusion and Tracking Toolbox/Multisensor Positioning/Sensor Models/INS.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "仿真 INS 传感器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "该模块仿真 INS 传感器，它基于相应输入输出受噪声污染的位置、速度和 姿态。该模块还可基于相应输入选择性地输出 加速度和角速度。要更改输出中的噪声水平， 可以改变横滚、俯仰、偏航、位置、速度、 加速度和角速度精度。精度定义为噪声的标准差。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Position", "input", "INS 传感器的位置 N -by-3 real-valued matrix"),
    ("Velocity", "input", "INS 传感器的速度 N -by-3 real-valued matrix of scalar"),
    ("Orientation", "input", "INS 传感器的姿态 3-by-3-by- N real-valued array | N -by-4 real-valued matrix | N -by-3 matrix of Euler angles"),
    ("Acceleration", "input", "INS 传感器的加速度 N -by-3 real-valued matrix"),
    ("AngularVelocity", "input", "INS 传感器的角速度 N -by-3 real-valued matrix"),
    ("HasGNSSFix", "input", "启用 GNSS 定位 N -by-1 logical vector"),
    ("Position", "output", "INS 传感器的位置 N -by-3 real-valued matrix"),
    ("Velocity", "output", "INS 传感器的速度 N -by-3 real-valued matrix"),
    ("Orientation", "output", "INS 传感器的姿态 3-by-3-by- N real-valued array | N -by-4 real-valued matrix"),
    ("Acceleration", "output", "INS 传感器的加速度 N -by-3 real-valued matrix"),
    ("AngularVelocity", "output", "INS 传感器的角速度 N -by-3 real-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mounting location (m)", "Mounting location (m)", "传感器在平台上的位置", "value", "(m) [0 0 0]"),
    ("Roll (X-axis) accuracy (deg)", "Roll (X-axis) accuracy (deg)", "横滚测量精度", "value", "(deg) 0.2"),
    ("Pitch (Y-axis) accuracy (deg)", "Pitch (Y-axis) accuracy (deg)", "俯仰测量精度", "value", "(deg) 0.2"),
    ("Yaw (Z-axis) accuracy (deg)", "Yaw (Z-axis) accuracy (deg)", "偏航测量精度", "value", "(deg) 1"),
    ("Position accuracy (m)", "Position accuracy (m)", "位置测量精度", "value", "(m) 1"),
    ("Velocity accuracy (m/s)", "Velocity accuracy (m/s)", "速度测量精度", "value", "(m/s) 0.05"),
    ("Use acceleration and angular velocity", "Use acceleration and angular velocity", "使用加速度和角速度", "toggle", "off"),
    ("Acceleration accuracy (m/s 2 )", "Acceleration accuracy (m/s 2 )", "加速度测量精度", "value", "(m/s 2 ) 0"),
    ("Angular velocity accuracy (deg/s)", "Angular velocity accuracy (deg/s)", "角速度测量精度", "value", "(deg/s) 0"),
    ("Enable HasGNSSFix port", "Enable HasGNSSFix port", "启用 HasGNSSFix 输入端口", "toggle", "off"),
    ("Position error factor", "Position error factor", "位置误差因子", "value", "(m) [0 0 0]"),
    ("Seed", "Seed", "用于随机化的初始种子", "value", "67"),
    ("Simulate using", "Simulate using", "要运行的仿真类型 Code", "choice", "Generation"),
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
    # Mounting location (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location (m)")
    if _v in (None, ''):
        parts.append("传感器在平台上的位置 = (m) [0 0 0]")
    else:
        parts.append("传感器在平台上的位置 = " + _one(_v))
    # Roll (X-axis) accuracy (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll (X-axis) accuracy (deg)")
    if _v in (None, ''):
        parts.append("横滚测量精度 = (deg) 0.2")
    else:
        parts.append("横滚测量精度 = " + _one(_v))
    # Pitch (Y-axis) accuracy (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch (Y-axis) accuracy (deg)")
    if _v in (None, ''):
        parts.append("俯仰测量精度 = (deg) 0.2")
    else:
        parts.append("俯仰测量精度 = " + _one(_v))
    # Yaw (Z-axis) accuracy (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw (Z-axis) accuracy (deg)")
    if _v in (None, ''):
        parts.append("偏航测量精度 = (deg) 1")
    else:
        parts.append("偏航测量精度 = " + _one(_v))
    # Position accuracy (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position accuracy (m)")
    if _v in (None, ''):
        parts.append("位置测量精度 = (m) 1")
    else:
        parts.append("位置测量精度 = " + _one(_v))
    # Velocity accuracy (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity accuracy (m/s)")
    if _v in (None, ''):
        parts.append("速度测量精度 = (m/s) 0.05")
    else:
        parts.append("速度测量精度 = " + _one(_v))
    # Use acceleration and angular velocity：开关量，if/else 分支
    _v = _get(values, "Use acceleration and angular velocity")
    if _v is None:
        parts.append("使用加速度和角速度 = 关")
    elif _on(_v):
        parts.append("使用加速度和角速度 = 开")
    else:
        parts.append("使用加速度和角速度 = 关")
    # Acceleration accuracy (m/s 2 )：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration accuracy (m/s 2 )")
    if _v in (None, ''):
        parts.append("加速度测量精度 = (m/s²) 0")
    else:
        parts.append("加速度测量精度 = " + _one(_v))
    # Angular velocity accuracy (deg/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Angular velocity accuracy (deg/s)")
    if _v in (None, ''):
        parts.append("角速度测量精度 = (deg/s) 0")
    else:
        parts.append("角速度测量精度 = " + _one(_v))
    # Enable HasGNSSFix port：开关量，if/else 分支
    _v = _get(values, "Enable HasGNSSFix port")
    if _v is None:
        parts.append("启用 HasGNSSFix 输入端口 = 关")
    elif _on(_v):
        parts.append("启用 HasGNSSFix 输入端口 = 开")
    else:
        parts.append("启用 HasGNSSFix 输入端口 = 关")
    # Position error factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Position error factor")
    if _v in (None, ''):
        parts.append("位置误差因子 = (m) [0 0 0]")
    else:
        parts.append("位置误差因子 = " + _one(_v))
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("用于随机化的初始种子 = 67")
    else:
        parts.append("用于随机化的初始种子 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 Code = Generation")
    elif _same(_v, "Generation"):
        parts.append("要运行的仿真类型 Code = Generation")
    elif _same(_v, "Interpreted Execution"):
        parts.append("要运行的仿真类型 Code = Interpreted Execution")
    else:
        parts.append("要运行的仿真类型 Code = " + _one(_v))

