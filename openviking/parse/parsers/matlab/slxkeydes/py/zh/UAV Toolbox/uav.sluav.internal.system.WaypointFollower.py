# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/UAV Toolbox/Algorithms/Waypoint_Follower.md
"""块描述：uav.sluav.internal.system.WaypointFollower（UAV Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "uav.sluav.internal.system.WaypointFollower"
TITLE = "Waypoint Follower"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "UAV Toolbox/Algorithms/Waypoint_Follower.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "无人机跟随航点"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Waypoint Follower 模块生成前视点、期望航向、期望偏航角和横向轨迹误差。该模块接受无人机位姿、一组航点和前视距离。 指定 UAV type 参数以选择无人机类型。使用 StartFrom 参数指定航点起始行为。指定 Transition radius source 参数以在统一过渡半径和每个航点的可变过渡半径之间选择。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pose", "input", "当前 UAV 位姿 [x y z chi] vector"),
    ("Waypoints", "input", "航点集 n -by-3 matrix | n -by-4 matrix | n -by-5 matrix"),
    ("LookaheadDistance", "input", "前视距离 positive numeric scalar"),
    ("LookaheadPoint", "output", "路径上的预瞄点 [x y z] position vector"),
    ("DesiredCourse", "output", "期望航向 numeric scalar"),
    ("DesiredYaw", "output", "期望偏航角 numeric scalar"),
    ("LookaheadDistFlag", "output", "预瞄距离标志 0 | 1"),
    ("CrossTrackError", "output", "从 UAV 位置到路径的横向轨迹误差 positive numeric scalar"),
    ("Status", "output", "航点导航状态 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("UAV type", "UAV type", "UAV 类型", "choice", "UAV fixed-wing"),
    ("StartFrom", "StartFrom", "航点起始行为", "choice", "first"),
    ("Transition radius source", "Transition radius source", "过渡半径来源", "choice", "internal"),
    ("Transition radius (r)", "Transition radius (r)", "航点的过渡半径", "value", "10"),
    ("Minimum lookahead distance (m)", "Minimum lookahead distance (m)", "最小前视距离", "value", "0.1"),
    ("Hover at last waypoint", "Hover at last waypoint", "最后一个航点处的前视点位置", "toggle", "off"),
    ("Show Yaw input variable", "Show Yaw input variable", "接受航点的偏航角输入", "toggle", "off"),
    ("Show CrossTrackError output port", "Show CrossTrackError output port", "输出横向轨迹误差", "toggle", "off"),
    ("Show UAV Status output port", "Show UAV Status output port", "输出 UAV 航点状态", "toggle", "off"),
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
    # UAV type：选择量，按文档取值分支
    _v = _get(values, "UAV type")
    if _v is None:
        parts.append("UAV 类型 = fixed-wing")
    elif _same(_v, "UAV fixed-wing"):
        parts.append("UAV 类型 = fixed-wing")
    elif _same(_v, "multirotor"):
        parts.append("UAV 类型 = multirotor")
    else:
        parts.append("UAV 类型 = " + _one(_v))
    # StartFrom：选择量，按文档取值分支
    _v = _get(values, "StartFrom")
    if _v is None:
        parts.append("航点起始行为 = first")
    elif _same(_v, "first"):
        parts.append("航点起始行为 = first")
    elif _same(_v, "closest"):
        parts.append("航点起始行为 = closest")
    else:
        parts.append("航点起始行为 = " + _one(_v))
    # Transition radius source：选择量，按文档取值分支
    _v = _get(values, "Transition radius source")
    if _v is None:
        parts.append("过渡半径来源 = internal")
    elif _same(_v, "internal"):
        parts.append("过渡半径来源 = internal")
    elif _same(_v, "external"):
        parts.append("过渡半径来源 = external")
    else:
        parts.append("过渡半径来源 = " + _one(_v))
    # Transition radius (r)：要填值或数据，取实例值或占位符
    _v = _get(values, "Transition radius (r)")
    if _v in (None, ''):
        parts.append("航点的过渡半径 = 10")
    else:
        parts.append("航点的过渡半径 = " + _one(_v))
    # Minimum lookahead distance (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum lookahead distance (m)")
    if _v in (None, ''):
        parts.append("最小前视距离 = 0.1")
    else:
        parts.append("最小前视距离 = " + _one(_v))
    # Hover at last waypoint：开关量，if/else 分支
    _v = _get(values, "Hover at last waypoint")
    if _v is None:
        parts.append("最后一个航点处的前视点位置 = 关")
    elif _on(_v):
        parts.append("最后一个航点处的前视点位置 = 开")
    else:
        parts.append("最后一个航点处的前视点位置 = 关")
    # Show Yaw input variable：开关量，if/else 分支
    _v = _get(values, "Show Yaw input variable")
    if _v is None:
        parts.append("接受航点的偏航角输入 = 关")
    elif _on(_v):
        parts.append("接受航点的偏航角输入 = 开")
    else:
        parts.append("接受航点的偏航角输入 = 关")
    # Show CrossTrackError output port：开关量，if/else 分支
    _v = _get(values, "Show CrossTrackError output port")
    if _v is None:
        parts.append("输出横向轨迹误差 = 关")
    elif _on(_v):
        parts.append("输出横向轨迹误差 = 开")
    else:
        parts.append("输出横向轨迹误差 = 关")
    # Show UAV Status output port：开关量，if/else 分支
    _v = _get(values, "Show UAV Status output port")
    if _v is None:
        parts.append("输出 UAV 航点状态 = 关")
    elif _on(_v):
        parts.append("输出 UAV 航点状态 = 开")
    else:
        parts.append("输出 UAV 航点状态 = 关")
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

