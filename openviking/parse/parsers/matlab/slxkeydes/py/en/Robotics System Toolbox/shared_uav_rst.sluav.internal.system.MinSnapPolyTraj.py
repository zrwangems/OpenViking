# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Robotics System Toolbox/Utilities/Minimum_Snap_Polynomial_Trajectory.md
"""块描述：shared_uav_rst.sluav.internal.system.MinSnapPolyTraj（Robotics System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "shared_uav_rst.sluav.internal.system.MinSnapPolyTraj"
TITLE = "Minimum Snap Polynomial Trajectory"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Robotics System Toolbox/Utilities/Minimum_Snap_Polynomial_Trajectory.md",
    "UAV Toolbox/Algorithms/Minimum_Snap_Polynomial_Trajectory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate minimum snap polynomial trajectories through multiple waypoints"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Minimum Snap Polynomial Trajectory block generates minimum snap polynomial trajectories that pass through the waypoints at the times specified in time points."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Time", "input", "Time point along trajectory scalar | vector"),
    ("Waypoints", "input", "Waypoints positions along trajectory n -by- p matrix"),
    ("TimePoints", "input", "Time points for waypoints of trajectory p -element row vector"),
    ("VelBC", "input", "Velocity boundary conditions for waypoints n -by- p matrix"),
    ("AccelBC", "input", "Acceleration boundary conditions for waypoints n -by- p matrix"),
    ("JerkBC", "input", "Jerk boundary conditions for waypoints n -by- p matrix"),
    ("SnapBC", "input", "Snap boundary conditions for waypoints n -by- p matrix"),
    ("q", "output", "Positions of trajectory n -element vector | n -by- m matrix"),
    ("qd", "output", "Velocities of trajectory n -element vector | n -by- m matrix"),
    ("qdd", "output", "Accelerations of trajectory n -element vector | n -by- m matrix"),
    ("qddd", "output", "Jerks of trajectory n -element vector | n -by- m matrix"),
    ("qdddd", "output", "Snaps of trajectory n -element vector | n -by- m matrix"),
    ("TimeOfArrival", "output", "Time of arrival at each waypoint p -element vector"),
    ("PolynomialCoefs", "output", "Polynomial coefficients n ( p – 1 )-by- 10 matrix"),
    ("Status", "output", "Status of trajectory generation three-element vector of the form [ SingularityStatus MaxIterStatus MaxTimeStatus ]"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show boundary conditions input ports", "Show boundary conditions input ports", "Accept boundary condition inputs", "toggle", "off"),
    ("Show polynomial coefficients output port", "Show polynomial coefficients output port", "Output polynomial coefficients", "toggle", "off"),
    ("Show status output port", "Show status output port", "Output status", "toggle", "off"),
    ("Time allocation", "Time allocation", "Enable time allocation", "toggle", "off"),
    ("Time weight", "Time weight", "Weight for time allocation", "value", "100"),
    ("Minimum segment time", "Minimum segment time", "Minimum time segment length", "value", "0.1"),
    ("Maximum segment time", "Maximum segment time", "Maximum time segment length", "value", "1"),
    ("Maximum iterations", "Maximum iterations", "Maximum iterations for solver", "value", "1500"),
    ("Maximum time", "Maximum time", "Maximum time for solver", "value", "10"),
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
    # Show boundary conditions input ports：开关量，if/else 分支
    _v = _get(values, "Show boundary conditions input ports")
    if _v is None:
        parts.append("Accept boundary condition inputs = off")
    elif _on(_v):
        parts.append("Accept boundary condition inputs = on")
    else:
        parts.append("Accept boundary condition inputs = off")
    # Show polynomial coefficients output port：开关量，if/else 分支
    _v = _get(values, "Show polynomial coefficients output port")
    if _v is None:
        parts.append("Output polynomial coefficients = off")
    elif _on(_v):
        parts.append("Output polynomial coefficients = on")
    else:
        parts.append("Output polynomial coefficients = off")
    # Show status output port：开关量，if/else 分支
    _v = _get(values, "Show status output port")
    if _v is None:
        parts.append("Output status = off")
    elif _on(_v):
        parts.append("Output status = on")
    else:
        parts.append("Output status = off")
    # Time allocation：开关量，if/else 分支
    _v = _get(values, "Time allocation")
    if _v is None:
        parts.append("Enable time allocation = off")
    elif _on(_v):
        parts.append("Enable time allocation = on")
    else:
        parts.append("Enable time allocation = off")
    # Time weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Time weight")
    if _v in (None, ''):
        parts.append("Weight for time allocation = 100")
    else:
        parts.append("Weight for time allocation = " + _one(_v))
    # Minimum segment time：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum segment time")
    if _v in (None, ''):
        parts.append("Minimum time segment length = 0.1")
    else:
        parts.append("Minimum time segment length = " + _one(_v))
    # Maximum segment time：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum segment time")
    if _v in (None, ''):
        parts.append("Maximum time segment length = 1")
    else:
        parts.append("Maximum time segment length = " + _one(_v))
    # Maximum iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iterations")
    if _v in (None, ''):
        parts.append("Maximum iterations for solver = 1500")
    else:
        parts.append("Maximum iterations for solver = " + _one(_v))
    # Maximum time：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum time")
    if _v in (None, ''):
        parts.append("Maximum time for solver = 10")
    else:
        parts.append("Maximum time for solver = " + _one(_v))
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

