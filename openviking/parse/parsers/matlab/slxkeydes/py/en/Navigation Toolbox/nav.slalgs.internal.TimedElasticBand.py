# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Navigation Toolbox/Control Algorithms/Timed_Elastic_Band_TEB.md
"""块描述：nav.slalgs.internal.TimedElasticBand（Navigation Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "nav.slalgs.internal.TimedElasticBand"
TITLE = "Timed Elastic Band (TEB)"
TOOLBOX = "Navigation Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Navigation Toolbox/Control Algorithms/Timed_Elastic_Band_TEB.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Plan path to avoid obstacles and generate time-optimal trajectories"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Timed Elastic Band (TEB) block computes a feasible path that avoids obstacles while guiding the vehicle towards a specified reference path. The reference path is typically computed using a global path planner like plannerRRTStar."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pose", "input", "Current pose of robot three-element vector of form [ x y theta ]"),
    ("Vel", "input", "Current velocity of robot two-element vector of form [ v w ]"),
    ("MapInfo", "input", "Local map information bus"),
    ("RefPath", "input", "Reference path to follow N -by-3 matrix"),
    ("MaxVel", "input", "Maximum limits of linear and angular velocity [0.8, 1.6] | two-element positive vector"),
    ("MaxRevVel", "input", "Maximum velocity for reverse motion NaN | positive scalar"),
    ("MaxAccel", "input", "Maximum limits of linear and angular acceleration [2.4, 4.8] | two-element positive vector"),
    ("MinTurnRad", "input", "Minimum turning radius for vehicle on optimized path 0 | nonnegative scalar"),
    ("TimeWeight", "input", "Weight for time 10 | positive scalar"),
    ("SmoothWeight", "input", "Weight for smooth motion 1000 | positive scalar"),
    ("ObstWeight", "input", "Weight for safe distance from obstacles 50 | positive scalar"),
    ("ObstMargin", "input", "Safe distance between robot and obstacles 0.5 | positive scalar"),
    ("NumIter", "input", "Number of iterations to optimize trajectory 2 | positive integer"),
    ("LookAheadTime", "input", "Lookahead time 5 | positive scalar"),
    ("GoalTol", "input", "Tolerance around goal pose [0.1,0.1,0.1] | three-element column vector"),
    ("RefDelTime", "input", "Reference delta time 0.3 | positive scalar"),
    ("VelCmds", "output", "Velocity commands N -by-2 matrix"),
    ("Timestamps", "output", "Timestamps corresponding to velocity commands N -element column vector"),
    ("OptPath", "output", "Optimized path N -by-3 matrix"),
    ("SolnInfo", "output", "Extra information bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time (s)", "Sample time (s)", "Sample time of controller", "value", "1"),
    ("Specify lookahead time using input port", "Specify lookahead time using input port", "Add input port for lookahead time", "toggle", "off"),
    ("Lookahead time (s)", "Lookahead time (s)", "Lookahead time", "value", "5"),
    ("Specify goal tolerance using input port", "Specify goal tolerance using input port", "Add input port for goal tolerance", "toggle", "off"),
    ("Goal tolerance ([m m rad])", "Goal tolerance ([m m rad])", "Tolerance around goal pose", "value", "[0.1, 0.1, 0.1]"),
    ("Shape", "Shape", "Shape of robot", "choice", "Rectangle"),
    ("Dimension ([m m])", "Dimension ([m m])", "Size of robot", "value", "[1, 0.67]"),
    ("Fixed transform ([m m rad])", "Fixed transform ([m m rad])", "Transformation matrix", "value", "se2"),
    ("Specify obstacle safety margin using input port", "Specify obstacle safety margin using input port", "Add input port for obstacle safety margin", "toggle", "off"),
    ("Obstacle safety margin (m)", "Obstacle safety margin (m)", "Safe distance between robot and obstacles", "value", "0.5"),
    ("Specify max velocity using input port", "Specify max velocity using input port", "Add input port for maximum velocity", "toggle", "off"),
    ("Maximum velocity ([m/s rad/s])", "Maximum velocity ([m/s rad/s])", "Maximum limits of linear and angular velocity", "value", "[0.8, 1.6]"),
    ("Specify max reverse velocity using input port", "Specify max reverse velocity using input port", "Add input port for maximum reverse velocity", "toggle", "off"),
    ("Maximum reverse velocity (m/s)", "Maximum reverse velocity (m/s)", "Maximum velocity for reverse motion", "value", "NaN"),
    ("Specify max acceleration using input port", "Specify max acceleration using input port", "Add input port for maximum acceleration", "toggle", "off"),
    ("Maximum acceleration ([m/s^2 rad/s^2])", "Maximum acceleration ([m/s^2 rad/s^2])", "Maximum limits of linear and angular acceleration", "value", "[2.4,4.8]"),
    ("Specify min turning radius using input port", "Specify min turning radius using input port", "Add input port for minimum turning radius", "toggle", "off"),
    ("Minimum turning radius (m)", "Minimum turning radius (m)", "Minimum turning radius for vehicle on optimized path", "value", "0"),
    ("Specify reference delta time using input port", "Specify reference delta time using input port", "Add input port for reference delta time", "toggle", "off"),
    ("Reference delta time (s)", "Reference delta time (s)", "Reference delta time", "value", "0.3"),
    ("Specify number of iterations using input port", "Specify number of iterations using input port", "Add input port for number of iterations", "toggle", "off"),
    ("Number of iterations", "Number of iterations", "Number of iterations to optimize trajectory", "value", "2"),
    ("Specify time weight using input port", "Specify time weight using input port", "Add input port for time weight", "toggle", "off"),
    ("Time weight", "Time weight", "Cost function weight for time", "value", "10"),
    ("Specify smoothness weight using input port", "Specify smoothness weight using input port", "Add input port for smoothness weight", "toggle", "off"),
    ("Smoothness weight", "Smoothness weight", "Weight for smooth motion", "value", "1000"),
    ("Specify obstacle weight using input port", "Specify obstacle weight using input port", "Add input port for obstacle weight", "toggle", "off"),
    ("Obstacle weight", "Obstacle weight", "Weight for safe distance from obstacles", "value", "50"),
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
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("Sample time of controller = 1")
    else:
        parts.append("Sample time of controller = " + _one(_v))
    # Specify lookahead time using input port：开关量，if/else 分支
    _v = _get(values, "Specify lookahead time using input port")
    if _v is None:
        parts.append("Add input port for lookahead time = off")
    elif _on(_v):
        parts.append("Add input port for lookahead time = on")
    else:
        parts.append("Add input port for lookahead time = off")
    # Lookahead time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lookahead time (s)")
    if _v in (None, ''):
        parts.append("Lookahead time = 5")
    else:
        parts.append("Lookahead time = " + _one(_v))
    # Specify goal tolerance using input port：开关量，if/else 分支
    _v = _get(values, "Specify goal tolerance using input port")
    if _v is None:
        parts.append("Add input port for goal tolerance = off")
    elif _on(_v):
        parts.append("Add input port for goal tolerance = on")
    else:
        parts.append("Add input port for goal tolerance = off")
    # Goal tolerance ([m m rad])：要填值或数据，取实例值或占位符
    _v = _get(values, "Goal tolerance ([m m rad])")
    if _v in (None, ''):
        parts.append("Tolerance around goal pose = [0.1, 0.1, 0.1]")
    else:
        parts.append("Tolerance around goal pose = " + _one(_v))
    # Shape：选择量，按文档取值分支
    _v = _get(values, "Shape")
    if _v is None:
        parts.append("Shape of robot = Rectangle")
    elif _same(_v, "Rectangle"):
        parts.append("Shape of robot = Rectangle")
    elif _same(_v, "Point"):
        parts.append("Shape of robot = Point")
    else:
        parts.append("Shape of robot = " + _one(_v))
    # Dimension ([m m])：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension ([m m])")
    if _v in (None, ''):
        parts.append("Size of robot = [1, 0.67]")
    else:
        parts.append("Size of robot = " + _one(_v))
    # Fixed transform ([m m rad])：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed transform ([m m rad])")
    if _v in (None, ''):
        parts.append("Transformation matrix = se2")
    else:
        parts.append("Transformation matrix = " + _one(_v))
    # Specify obstacle safety margin using input port：开关量，if/else 分支
    _v = _get(values, "Specify obstacle safety margin using input port")
    if _v is None:
        parts.append("Add input port for obstacle safety margin = off")
    elif _on(_v):
        parts.append("Add input port for obstacle safety margin = on")
    else:
        parts.append("Add input port for obstacle safety margin = off")
    # Obstacle safety margin (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Obstacle safety margin (m)")
    if _v in (None, ''):
        parts.append("Safe distance between robot and obstacles = 0.5")
    else:
        parts.append("Safe distance between robot and obstacles = " + _one(_v))
    # Specify max velocity using input port：开关量，if/else 分支
    _v = _get(values, "Specify max velocity using input port")
    if _v is None:
        parts.append("Add input port for maximum velocity = off")
    elif _on(_v):
        parts.append("Add input port for maximum velocity = on")
    else:
        parts.append("Add input port for maximum velocity = off")
    # Maximum velocity ([m/s rad/s])：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum velocity ([m/s rad/s])")
    if _v in (None, ''):
        parts.append("Maximum limits of linear and angular velocity = [0.8, 1.6]")
    else:
        parts.append("Maximum limits of linear and angular velocity = " + _one(_v))
    # Specify max reverse velocity using input port：开关量，if/else 分支
    _v = _get(values, "Specify max reverse velocity using input port")
    if _v is None:
        parts.append("Add input port for maximum reverse velocity = off")
    elif _on(_v):
        parts.append("Add input port for maximum reverse velocity = on")
    else:
        parts.append("Add input port for maximum reverse velocity = off")
    # Maximum reverse velocity (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum reverse velocity (m/s)")
    if _v in (None, ''):
        parts.append("Maximum velocity for reverse motion = NaN")
    else:
        parts.append("Maximum velocity for reverse motion = " + _one(_v))
    # Specify max acceleration using input port：开关量，if/else 分支
    _v = _get(values, "Specify max acceleration using input port")
    if _v is None:
        parts.append("Add input port for maximum acceleration = off")
    elif _on(_v):
        parts.append("Add input port for maximum acceleration = on")
    else:
        parts.append("Add input port for maximum acceleration = off")
    # Maximum acceleration ([m/s^2 rad/s^2])：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum acceleration ([m/s^2 rad/s^2])")
    if _v in (None, ''):
        parts.append("Maximum limits of linear and angular acceleration = [2.4,4.8]")
    else:
        parts.append("Maximum limits of linear and angular acceleration = " + _one(_v))
    # Specify min turning radius using input port：开关量，if/else 分支
    _v = _get(values, "Specify min turning radius using input port")
    if _v is None:
        parts.append("Add input port for minimum turning radius = off")
    elif _on(_v):
        parts.append("Add input port for minimum turning radius = on")
    else:
        parts.append("Add input port for minimum turning radius = off")
    # Minimum turning radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum turning radius (m)")
    if _v in (None, ''):
        parts.append("Minimum turning radius for vehicle on optimized path = 0")
    else:
        parts.append("Minimum turning radius for vehicle on optimized path = " + _one(_v))
    # Specify reference delta time using input port：开关量，if/else 分支
    _v = _get(values, "Specify reference delta time using input port")
    if _v is None:
        parts.append("Add input port for reference delta time = off")
    elif _on(_v):
        parts.append("Add input port for reference delta time = on")
    else:
        parts.append("Add input port for reference delta time = off")
    # Reference delta time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference delta time (s)")
    if _v in (None, ''):
        parts.append("Reference delta time = 0.3")
    else:
        parts.append("Reference delta time = " + _one(_v))
    # Specify number of iterations using input port：开关量，if/else 分支
    _v = _get(values, "Specify number of iterations using input port")
    if _v is None:
        parts.append("Add input port for number of iterations = off")
    elif _on(_v):
        parts.append("Add input port for number of iterations = on")
    else:
        parts.append("Add input port for number of iterations = off")
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("Number of iterations to optimize trajectory = 2")
    else:
        parts.append("Number of iterations to optimize trajectory = " + _one(_v))
    # Specify time weight using input port：开关量，if/else 分支
    _v = _get(values, "Specify time weight using input port")
    if _v is None:
        parts.append("Add input port for time weight = off")
    elif _on(_v):
        parts.append("Add input port for time weight = on")
    else:
        parts.append("Add input port for time weight = off")
    # Time weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Time weight")
    if _v in (None, ''):
        parts.append("Cost function weight for time = 10")
    else:
        parts.append("Cost function weight for time = " + _one(_v))
    # Specify smoothness weight using input port：开关量，if/else 分支
    _v = _get(values, "Specify smoothness weight using input port")
    if _v is None:
        parts.append("Add input port for smoothness weight = off")
    elif _on(_v):
        parts.append("Add input port for smoothness weight = on")
    else:
        parts.append("Add input port for smoothness weight = off")
    # Smoothness weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothness weight")
    if _v in (None, ''):
        parts.append("Weight for smooth motion = 1000")
    else:
        parts.append("Weight for smooth motion = " + _one(_v))
    # Specify obstacle weight using input port：开关量，if/else 分支
    _v = _get(values, "Specify obstacle weight using input port")
    if _v is None:
        parts.append("Add input port for obstacle weight = off")
    elif _on(_v):
        parts.append("Add input port for obstacle weight = on")
    else:
        parts.append("Add input port for obstacle weight = off")
    # Obstacle weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Obstacle weight")
    if _v in (None, ''):
        parts.append("Weight for safe distance from obstacles = 50")
    else:
        parts.append("Weight for safe distance from obstacles = " + _one(_v))

