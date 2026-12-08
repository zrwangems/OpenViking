# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Constant_Radius.md
"""块描述：Constant Radius（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Constant Radius"
TITLE = "Constant Radius"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Drive Cycle and Maneuvers/Constant_Radius.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate commands for tracking constant radius path"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Constant Radius block generates an open-loop longitudinal velocity reference and a reference pose using vehicle feedback to track a constant radius path, which is helpful to characterize a vehicle's roll and understeer responses, usuall…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Longitudinal position vehicle center of mass scalar"),
    ("Y", "input", "Lateral position vehicle center of mass scalar"),
    ("psi", "input", "Vehicle yaw angle scalar"),
    ("ay", "input", "Vehicle lateral acceleration scalar"),
    ("DrvRef", "output", "Driver reference data bus"),
    ("DrvCmd", "output", "Driver command data bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maneuver start time, tStart [s]", "Maneuver start time, tStart [s]", "Start time", "value", "2"),
    ("Longitudinal velocity setpoint, velRef", "Longitudinal velocity setpoint, velRef", "Target velocity", "value", "35"),
    ("Longitudinal velocity setpoint units, velRefUnit []", "Longitudinal velocity setpoint units, velRefUnit []", "Units mph", "value", None),
    ("R", "R", "Radius to be tracked", "value", "100"),
    ("Initial longitudinal position, X_o [m]", "Initial longitudinal position, X_o [m]", "Initial longitudinal start point", "value", "0"),
    ("Initial lateral position, Y_o [m]", "Initial lateral position, Y_o [m]", "Initial lateral start point", "value", "0"),
    ("Initial yaw angle, psi_o [rad]", "Initial yaw angle, psi_o [rad]", "Starting heading angle", "value", "0"),
    ("Distance between inside and outside cone boundaries, radialConeDist [m]", "Distance between inside and outside cone boundaries, radialConeDist [m]", "Radial distance between cones", "value", "6"),
    ("Lateral acceleration absolute threshold, ayMax [g]", "Lateral acceleration absolute threshold, ayMax [g]", "Maximum allowable lateral acceleration before simulation is stopped", "value", "0.5"),
    ("Maneuver direction, steerDir", "Maneuver direction, steerDir", "Maneuver direction", "choice", "Right"),
    ("Stop simulation at lateral acceleration threshold", "Stop simulation at lateral acceleration threshold", "Option to stop simulation at lateral acceleration threshold", "toggle", "off"),
    ("Instantiate 3D cones (Simulation 3D Scene Configuration required)", "Instantiate 3D cones (Simulation 3D Scene Configuration required)", "Option to instantiate 3D cones", "toggle", "off"),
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
    # Maneuver start time, tStart [s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maneuver start time, tStart [s]")
    if _v in (None, ''):
        parts.append("Start time = 2")
    else:
        parts.append("Start time = " + _one(_v))
    # Longitudinal velocity setpoint, velRef：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity setpoint, velRef")
    if _v in (None, ''):
        parts.append("Target velocity = 35")
    else:
        parts.append("Target velocity = " + _one(_v))
    # Longitudinal velocity setpoint units, velRefUnit []：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal velocity setpoint units, velRefUnit []")
    if _v not in (None, ''):
        parts.append("Units mph = " + _one(_v))
    # R：要填值或数据，取实例值或占位符
    _v = _get(values, "R")
    if _v in (None, ''):
        parts.append("Radius to be tracked = 100")
    else:
        parts.append("Radius to be tracked = " + _one(_v))
    # Initial longitudinal position, X_o [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial longitudinal position, X_o [m]")
    if _v in (None, ''):
        parts.append("Initial longitudinal start point = 0")
    else:
        parts.append("Initial longitudinal start point = " + _one(_v))
    # Initial lateral position, Y_o [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial lateral position, Y_o [m]")
    if _v in (None, ''):
        parts.append("Initial lateral start point = 0")
    else:
        parts.append("Initial lateral start point = " + _one(_v))
    # Initial yaw angle, psi_o [rad]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial yaw angle, psi_o [rad]")
    if _v in (None, ''):
        parts.append("Starting heading angle = 0")
    else:
        parts.append("Starting heading angle = " + _one(_v))
    # Distance between inside and outside cone boundaries, radialConeDist [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance between inside and outside cone boundaries, radialConeDist [m]")
    if _v in (None, ''):
        parts.append("Radial distance between cones = 6")
    else:
        parts.append("Radial distance between cones = " + _one(_v))
    # Lateral acceleration absolute threshold, ayMax [g]：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral acceleration absolute threshold, ayMax [g]")
    if _v in (None, ''):
        parts.append("Maximum allowable lateral acceleration before simulation is stopped = 0.5")
    else:
        parts.append("Maximum allowable lateral acceleration before simulation is stopped = " + _one(_v))
    # Maneuver direction, steerDir：选择量，按文档取值分支
    _v = _get(values, "Maneuver direction, steerDir")
    if _v is None:
        parts.append("Maneuver direction = Right")
    elif _same(_v, "Right"):
        parts.append("Maneuver direction = Right")
    elif _same(_v, "Left"):
        parts.append("Maneuver direction = Left")
    else:
        parts.append("Maneuver direction = " + _one(_v))
    # Stop simulation at lateral acceleration threshold：开关量，if/else 分支
    _v = _get(values, "Stop simulation at lateral acceleration threshold")
    if _v is None:
        parts.append("Option to stop simulation at lateral acceleration threshold = off")
    elif _on(_v):
        parts.append("Option to stop simulation at lateral acceleration threshold = on")
    else:
        parts.append("Option to stop simulation at lateral acceleration threshold = off")
    # Instantiate 3D cones (Simulation 3D Scene Configuration required)：开关量，if/else 分支
    _v = _get(values, "Instantiate 3D cones (Simulation 3D Scene Configuration required)")
    if _v is None:
        parts.append("Option to instantiate 3D cones = off")
    elif _on(_v):
        parts.append("Option to instantiate 3D cones = on")
    else:
        parts.append("Option to instantiate 3D cones = off")

