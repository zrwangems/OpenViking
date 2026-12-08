# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Robotics System Toolbox/Utilities/Trapezoidal_Velocity_Profile_Trajectory.md
"""块描述：robotics.slcore.internal.block.TrapVelTrajSys（Robotics System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "robotics.slcore.internal.block.TrapVelTrajSys"
TITLE = "Trapezoidal Velocity Profile Trajectory"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Robotics System Toolbox/Utilities/Trapezoidal_Velocity_Profile_Trajectory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate trajectories through multiple waypoints using trapezoidal velocity profiles"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Trapezoidal Velocity Profile Trajectory block generates a trajectory through a given set of waypoints that follow a trapezoidal velocity profile."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Time", "input", "Time point along trajectory scalar | vector"),
    ("Waypoints", "input", "Waypoint positions along trajectory n -by- p matrix"),
    ("PeakVel", "input", "Peak velocity of the velocity profile [1;2] | scalar | n -element vector | n -by-( p – 1) matrix"),
    ("Accel", "input", "Acceleration of the velocity profile [2;2] | scalar | n -element vector | n -by-( p – 1) matrix"),
    ("EndTime", "input", "Duration of trajectory segment [1;2] | scalar | n -element vector | n -by-( p – 1) matrix"),
    ("AccelTime", "input", "Duration of acceleration phase of velocity profile [1;1] | scalar | n -element vector | n -by-( p – 1) matrix"),
    ("q", "output", "Position of trajectory scalar | vector | matrix"),
    ("qd", "output", "Velocity of trajectory scalar | vector | matrix"),
    ("qdd", "output", "Acceleration of trajectory scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Waypoint source", "Waypoint source", "Source for waypoints", "choice", "Internal"),
    ("Waypoints", "Waypoints", "Waypoint positions along trajectory n -by- p matrix", "value", None),
    ("Number of parameters", "Number of parameters", "Number of velocity profile parameters", "choice", "0"),
    ("Parameter 1", "Parameter 1", "Velocity profile parameter Peak", "choice", "Velocity"),
    ("Parameter 2", "Parameter 2", "Velocity profile parameter Peak", "choice", "Velocity"),
    ("Parameter source", "Parameter source", "Source for waypoints", "choice", "Internal"),
    ("Peak velocity", "Peak velocity", "Peak velocity of the velocity profile", "value", "[1;2]"),
    ("Acceleration", "Acceleration", "Acceleration of the velocity profile", "value", "[2;2]"),
    ("End time", "End time", "Duration of trajectory segment", "value", "[1;2]"),
    ("Acceleration time", "Acceleration time", "Duration of acceleration phase of velocity profile", "value", "[1;1]"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Waypoint source：选择量，按文档取值分支
    _v = _get(values, "Waypoint source")
    if _v is None:
        parts.append("Source for waypoints = Internal")
    elif _same(_v, "Internal"):
        parts.append("Source for waypoints = Internal")
    elif _same(_v, "External"):
        parts.append("Source for waypoints = External")
    else:
        parts.append("Source for waypoints = " + _one(_v))
    # Waypoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Waypoints")
    if _v not in (None, ''):
        parts.append("Waypoint positions along trajectory n -by- p matrix = " + _one(_v))
    # Number of parameters：选择量，按文档取值分支
    _v = _get(values, "Number of parameters")
    if _v is None:
        parts.append("Number of velocity profile parameters = 0")
    elif _same(_v, "0"):
        parts.append("Number of velocity profile parameters = 0")
    elif _same(_v, "1"):
        parts.append("Number of velocity profile parameters = 1")
    elif _same(_v, "2"):
        parts.append("Number of velocity profile parameters = 2")
    else:
        parts.append("Number of velocity profile parameters = " + _one(_v))
    # Parameter 1：选择量，按文档取值分支
    _v = _get(values, "Parameter 1")
    if _v is None:
        parts.append("Velocity profile parameter Peak = Velocity")
    elif _same(_v, "Velocity"):
        parts.append("Velocity profile parameter Peak = Velocity")
    elif _same(_v, "Acceleration"):
        parts.append("Velocity profile parameter Peak = Acceleration")
    elif _same(_v, "End Time"):
        parts.append("Velocity profile parameter Peak = End Time")
    elif _same(_v, "Acceleration Time"):
        parts.append("Velocity profile parameter Peak = Acceleration Time")
    else:
        parts.append("Velocity profile parameter Peak = " + _one(_v))
    # Parameter 2：选择量，按文档取值分支
    _v = _get(values, "Parameter 2")
    if _v is None:
        parts.append("Velocity profile parameter Peak = Velocity")
    elif _same(_v, "Velocity"):
        parts.append("Velocity profile parameter Peak = Velocity")
    elif _same(_v, "Acceleration"):
        parts.append("Velocity profile parameter Peak = Acceleration")
    elif _same(_v, "End Time"):
        parts.append("Velocity profile parameter Peak = End Time")
    elif _same(_v, "Acceleration Time"):
        parts.append("Velocity profile parameter Peak = Acceleration Time")
    else:
        parts.append("Velocity profile parameter Peak = " + _one(_v))
    # Parameter source：选择量，按文档取值分支
    _v = _get(values, "Parameter source")
    if _v is None:
        parts.append("Source for waypoints = Internal")
    elif _same(_v, "Internal"):
        parts.append("Source for waypoints = Internal")
    elif _same(_v, "External"):
        parts.append("Source for waypoints = External")
    else:
        parts.append("Source for waypoints = " + _one(_v))
    # Peak velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak velocity")
    if _v in (None, ''):
        parts.append("Peak velocity of the velocity profile = [1;2]")
    else:
        parts.append("Peak velocity of the velocity profile = " + _one(_v))
    # Acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration")
    if _v in (None, ''):
        parts.append("Acceleration of the velocity profile = [2;2]")
    else:
        parts.append("Acceleration of the velocity profile = " + _one(_v))
    # End time：要填值或数据，取实例值或占位符
    _v = _get(values, "End time")
    if _v in (None, ''):
        parts.append("Duration of trajectory segment = [1;2]")
    else:
        parts.append("Duration of trajectory segment = " + _one(_v))
    # Acceleration time：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration time")
    if _v in (None, ''):
        parts.append("Duration of acceleration phase of velocity profile = [1;1]")
    else:
        parts.append("Duration of acceleration phase of velocity profile = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

