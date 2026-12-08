# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Velocity_Profiler.md
"""块描述：driving.internal.planning.VelocityProfiler（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "driving.internal.planning.VelocityProfiler"
TITLE = "Velocity Profiler"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Velocity_Profiler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在给定运动学约束下生成车辆路径的速度曲线"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Velocity Profiler 模块生成行驶路径的速度曲线，该速度曲线满足以下一组指定的运动学约束： 车辆的最大允许速度、车辆的最大纵向加速度和减速度、车辆的最大纵向加加速度、车辆的最大横向加速度。 指定沿路径的累积长度以及沿路径每个点处的行驶方向和曲率。您可以从 Path Smoother Spline 模块的输出中获取这些值。还要指定车辆在路径起点和终点处的纵向速度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Directions", "input", "沿路径的行驶方向 M -by-1 vector of 1s (forward motion) and –1s (reverse motion)"),
    ("CumLengths", "input", "累积路径长度 M -by-1 vector of monotonically increasing real-valued elements"),
    ("Curvatures", "input", "沿路径的带符号路径曲率 M -by-1 real-valued vector"),
    ("StartVelocity", "input", "车辆在路径起点处的纵向速度 real scalar"),
    ("EndVelocity", "input", "车辆在路径终点处的纵向速度 real scalar"),
    ("Velocities", "output", "沿路径的速度分布 M -by-1 real-valued vector"),
    ("Times", "output", "速度分布的车辆到达时间 M -by-1 real-valued vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maximum longitudinal acceleration (m/s^2)", "Maximum longitudinal acceleration (m/s^2)", "车辆最大纵向加速度", "value", "3"),
    ("Maximum longitudinal deceleration (m/s^2)", "Maximum longitudinal deceleration (m/s^2)", "车辆最大纵向减速度", "value", "6"),
    ("Maximum allowable speed (m/s)", "Maximum allowable speed (m/s)", "沿路径的最大允许速度", "value", "10"),
    ("Maximum longitudinal jerk (m/s^3)", "Maximum longitudinal jerk (m/s^3)", "最大纵向加加速度", "value", "1"),
    ("Maximum lateral acceleration (m/s^2)", "Maximum lateral acceleration (m/s^2)", "最大横向加速度", "value", "1"),
    ("Show Times output port", "Show Times output port", "速度分布的输出到达时间", "toggle", "off"),
    ("Sample time", "Sample time", "模块的采样时间", "value", "-1"),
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
    # Maximum longitudinal acceleration (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal acceleration (m/s^2)")
    if _v in (None, ''):
        parts.append("车辆最大纵向加速度 = 3")
    else:
        parts.append("车辆最大纵向加速度 = " + _one(_v))
    # Maximum longitudinal deceleration (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal deceleration (m/s^2)")
    if _v in (None, ''):
        parts.append("车辆最大纵向减速度 = 6")
    else:
        parts.append("车辆最大纵向减速度 = " + _one(_v))
    # Maximum allowable speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum allowable speed (m/s)")
    if _v in (None, ''):
        parts.append("沿路径的最大允许速度 = 10")
    else:
        parts.append("沿路径的最大允许速度 = " + _one(_v))
    # Maximum longitudinal jerk (m/s^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal jerk (m/s^3)")
    if _v in (None, ''):
        parts.append("最大纵向加加速度 = 1")
    else:
        parts.append("最大纵向加加速度 = " + _one(_v))
    # Maximum lateral acceleration (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum lateral acceleration (m/s^2)")
    if _v in (None, ''):
        parts.append("最大横向加速度 = 1")
    else:
        parts.append("最大横向加速度 = " + _one(_v))
    # Show Times output port：开关量，if/else 分支
    _v = _get(values, "Show Times output port")
    if _v is None:
        parts.append("速度分布的输出到达时间 = 关")
    elif _on(_v):
        parts.append("速度分布的输出到达时间 = 开")
    else:
        parts.append("速度分布的输出到达时间 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("模块的采样时间 = -1")
    else:
        parts.append("模块的采样时间 = " + _one(_v))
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

