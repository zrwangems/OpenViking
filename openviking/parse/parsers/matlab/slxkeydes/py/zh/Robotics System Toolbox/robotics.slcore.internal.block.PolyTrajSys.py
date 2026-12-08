# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Robotics System Toolbox/Utilities/Polynomial_Trajectory.md
"""块描述：robotics.slcore.internal.block.PolyTrajSys（Robotics System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "robotics.slcore.internal.block.PolyTrajSys"
TITLE = "Polynomial Trajectory"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Robotics System Toolbox/Utilities/Polynomial_Trajectory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过路点生成多项式轨迹"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Polynomial Trajectory 模块使用三次、五次或 B-spline 多项式生成通过路点的轨迹，并在给定时间点行进。该模块根据 Time 输入输出用于实现该轨迹的位置、速度和加速度。对于 B-spline 多项式，路点实际上定义 B-spline 凸包的控制点，而不是实际路点，但仍会经过第一个和最后一个路点。 在 Time points 定义的时间段之外，初始值和最终值保持恒定。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Time", "input", "沿轨迹的时间点 scalar | vector"),
    ("Waypoints", "input", "沿轨迹的路点位置 n -by- p matrix"),
    ("TimePoints", "input", "轨迹路点的时间点 p -element vector"),
    ("VelBC", "input", "路点的速度边界条件 n -by- p matrix"),
    ("AccelBC", "input", "轨迹的加速度边界条件 n -by- p matrix"),
    ("q", "output", "轨迹的位置 scalar | vector | matrix"),
    ("qd", "output", "轨迹的速度 scalar | vector | matrix"),
    ("qdd", "output", "轨迹的加速度 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Waypoint source", "Waypoint source", "路点来源", "choice", "Internal"),
    ("Waypoints", "Waypoints", "沿轨迹的路点位置 n -by- p matrix", "value", None),
    ("Time points", "Time points", "轨迹路点的时间点 p -element vector", "value", None),
    ("Method", "Method", "轨迹生成方法 Cubic", "choice", "Polynomial"),
    ("Parameter source", "Parameter source", "路点来源", "choice", "Internal"),
    ("Velocity boundary conditions", "Velocity boundary conditions", "路点的速度边界条件", "value", "zeroes(2,5)"),
    ("Acceleration boundary conditions", "Acceleration boundary conditions", "轨迹的加速度边界条件 n -by- p matrix", "value", None),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
        parts.append("路点来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("路点来源 = Internal")
    elif _same(_v, "External"):
        parts.append("路点来源 = External")
    else:
        parts.append("路点来源 = " + _one(_v))
    # Waypoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Waypoints")
    if _v not in (None, ''):
        parts.append("沿轨迹的路点位置 n -by- p matrix = " + _one(_v))
    # Time points：要填值或数据，取实例值或占位符
    _v = _get(values, "Time points")
    if _v not in (None, ''):
        parts.append("轨迹路点的时间点 p -element vector = " + _one(_v))
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("轨迹生成方法 Cubic = Polynomial")
    elif _same(_v, "Polynomial"):
        parts.append("轨迹生成方法 Cubic = Polynomial")
    elif _same(_v, "Quintic Polynomial"):
        parts.append("轨迹生成方法 Cubic = Quintic Polynomial")
    elif _same(_v, "B-Spline"):
        parts.append("轨迹生成方法 Cubic = B-Spline")
    else:
        parts.append("轨迹生成方法 Cubic = " + _one(_v))
    # Parameter source：选择量，按文档取值分支
    _v = _get(values, "Parameter source")
    if _v is None:
        parts.append("路点来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("路点来源 = Internal")
    elif _same(_v, "External"):
        parts.append("路点来源 = External")
    else:
        parts.append("路点来源 = " + _one(_v))
    # Velocity boundary conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity boundary conditions")
    if _v in (None, ''):
        parts.append("路点的速度边界条件 = zeroes(2,5)")
    else:
        parts.append("路点的速度边界条件 = " + _one(_v))
    # Acceleration boundary conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration boundary conditions")
    if _v not in (None, ''):
        parts.append("轨迹的加速度边界条件 n -by- p matrix = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

