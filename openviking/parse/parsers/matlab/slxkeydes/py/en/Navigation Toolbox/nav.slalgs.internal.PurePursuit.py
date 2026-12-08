# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Navigation Toolbox/Control Algorithms/Pure_Pursuit.md
"""块描述：nav.slalgs.internal.PurePursuit（Navigation Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "nav.slalgs.internal.PurePursuit"
TITLE = "Pure Pursuit"
TOOLBOX = "Navigation Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Navigation Toolbox/Control Algorithms/Pure_Pursuit.md",
    "Robotics System Toolbox/Mobile Robot Algorithms/Pure_Pursuit.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Linear and angular velocity control commands"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Pure Pursuit block computes linear and angular velocity commands for following a path using a set of waypoints and the current pose of a car-like or differential-drive vehicle."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pose", "input", "Current vehicle pose [x y theta] vector"),
    ("Waypoints", "input", "Waypoints [ ] | n -by-2 array"),
    ("Desired Linear Velocity", "input", "Linear velocity scalar in meters per second"),
    ("Lookahead Distance", "input", "Look-ahead distance scalar in meters per second"),
    ("Linear Velocity", "output", "Linear velocity scalar in meters per second"),
    ("Angular Velocity", "output", "Angular velocity scalar in radians per second"),
    ("Target Direction", "output", "Target direction for vehicle scalar in radians"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify desired linear velocity from input port", "Specify desired linear velocity from input port", "Enable input port for desired linear velocities", "toggle", "off"),
    ("Desired linear velocity (m/s)", "Desired linear velocity (m/s)", "Linear velocity", "value", "0.1"),
    ("Maximum angular velocity (rad/s)", "Maximum angular velocity (rad/s)", "Angular velocity", "value", "1.0"),
    ("Specify lookahead distance from input port", "Specify lookahead distance from input port", "Enable input port for look-ahead distances", "toggle", "off"),
    ("Lookahead distance (m)", "Lookahead distance (m)", "Look-ahead distance", "value", "1.0"),
    ("Show Target Direction output port", "Show Target Direction output port", "Target direction indicator", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Code generation"),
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
    # Specify desired linear velocity from input port：开关量，if/else 分支
    _v = _get(values, "Specify desired linear velocity from input port")
    if _v is None:
        parts.append("Enable input port for desired linear velocities = off")
    elif _on(_v):
        parts.append("Enable input port for desired linear velocities = on")
    else:
        parts.append("Enable input port for desired linear velocities = off")
    # Desired linear velocity (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Desired linear velocity (m/s)")
    if _v in (None, ''):
        parts.append("Linear velocity = 0.1")
    else:
        parts.append("Linear velocity = " + _one(_v))
    # Maximum angular velocity (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum angular velocity (rad/s)")
    if _v in (None, ''):
        parts.append("Angular velocity = 1.0")
    else:
        parts.append("Angular velocity = " + _one(_v))
    # Specify lookahead distance from input port：开关量，if/else 分支
    _v = _get(values, "Specify lookahead distance from input port")
    if _v is None:
        parts.append("Enable input port for look-ahead distances = off")
    elif _on(_v):
        parts.append("Enable input port for look-ahead distances = on")
    else:
        parts.append("Enable input port for look-ahead distances = off")
    # Lookahead distance (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lookahead distance (m)")
    if _v in (None, ''):
        parts.append("Look-ahead distance = 1.0")
    else:
        parts.append("Look-ahead distance = " + _one(_v))
    # Show Target Direction output port：开关量，if/else 分支
    _v = _get(values, "Show Target Direction output port")
    if _v is None:
        parts.append("Target direction indicator = off")
    elif _on(_v):
        parts.append("Target direction indicator = on")
    else:
        parts.append("Target direction indicator = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

