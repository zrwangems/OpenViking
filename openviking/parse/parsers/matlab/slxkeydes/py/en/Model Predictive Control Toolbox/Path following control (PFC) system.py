# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Model Predictive Control Toolbox/Automated Driving/Path_Following_Control_System.md
"""块描述：Path following control (PFC) system（Model Predictive Control Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Path following control (PFC) system"
TITLE = "Path Following Control System"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/Automated Driving/Path_Following_Control_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Simulate path-following control using adaptive model predictive controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Path Following Control System block simulates a path-following control (PFC) system that keeps an ego vehicle traveling along the center of a straight or curved road while tracking a set velocity and maintaining a safe distance from a l…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Set velocity", "input", "Ego vehicle velocity setpoint nonnegative scalar"),
    ("Time gap", "input", "Safe time gap nonnegative scalar"),
    ("Relative distance", "input", "Distance between lead vehicle and ego vehicle positive scalar"),
    ("Relative velocity", "input", "Velocity difference between lead vehicle and ego vehicle scalar"),
    ("Longitudinal velocity", "input", "Ego vehicle velocity nonnegative scalar"),
    ("Curvature", "input", "Road curvature scalar | vector"),
    ("Lateral deviation", "input", "Ego vehicle lateral deviation scalar"),
    ("Relative yaw angle", "input", "Angle from lane centerline scalar"),
    ("Minimum longitudinal acceleration", "input", "Minimum ego vehicle acceleration scalar"),
    ("Maximum longitudinal acceleration", "input", "Maximum ego vehicle acceleration scalar"),
    ("Minimum steering angle", "input", "Minimum front steering angle scalar"),
    ("Maximum steering angle", "input", "Maximum front steering angle scalar"),
    ("Enable optimization", "input", "Controller optimization enable signal scalar"),
    ("External control signal", "input", "Control signals applied to ego vehicle vector of length two"),
    ("Vehicle dynamics matrix A", "input", "State matrix of ego vehicle predictive model square matrix"),
    ("Vehicle dynamics matrix B", "input", "Input-to-state matrix of ego vehicle predictive model matrix with two columns"),
    ("Vehicle dynamics matrix C", "input", "State-to-output matrix of ego vehicle predictive model matrix with three rows"),
    ("Longitudinal acceleration", "output", "Acceleration control signal scalar"),
    ("Steering angle", "output", "Front steering angle control signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use vehicle parameters", "Use vehicle parameters", "Define ego vehicle model using vehicle properties", "toggle", "on"),
    ("Use vehicle model", "Use vehicle model", "Define ego vehicle model using state-space matrices", "toggle", "off"),
    ("Total mass", "Total mass", "Ego vehicle mass", "value", "1575"),
    ("Yaw moment of inertia", "Yaw moment of inertia", "Moment of inertia about the ego vehicle vertical axis", "value", "2875"),
    ("Longitudinal distance from center of gravity to front tires", "Longitudinal distance from center of gravity to front tires", "Distance from the ego vehicle center of mass to its front tires", "value", "1.2"),
    ("Longitudinal distance from center of gravity to rear tires", "Longitudinal distance from center of gravity to rear tires", "Distance from the ego vehicle center of mass to its rear tires", "value", "1.6"),
    ("Cornering stiffness of front tires", "Cornering stiffness of front tires", "Front tire stiffness", "value", "19000"),
    ("Cornering stiffness of rear tires", "Cornering stiffness of rear tires", "Rear tire stiffness", "value", "33000"),
    ("Longitudinal acceleration tracking time constant", "Longitudinal acceleration tracking time constant", "Time constant for acceleration tracking", "value", "0.5"),
    ("A", "A", "Initial state matrix of ego vehicle predictive model square matrix", "value", None),
    ("B", "B", "Initial input-to-state matrix of ego vehicle predictive model matrix with two columns", "value", None),
    ("C", "C", "Initial state-to-output matrix of ego vehicle predictive model matrix with three rows", "value", None),
    ("Initial longitudinal velocity", "Initial longitudinal velocity", "Initial velocity of the ego vehicle model", "value", "15"),
    ("Transport lag between model inputs and outputs", "Transport lag between model inputs and outputs", "Total transport lag in ego vehicle model", "value", "0"),
    ("Maintain safe distance between lead vehicle and ego vehicle", "Maintain safe distance between lead vehicle and ego vehicle", "Enable spacing control", "toggle", "on"),
    ("Default spacing", "Default spacing", "Minimum spacing to lead vehicle", "value", "10"),
    ("Minimum steering angle", "Minimum steering angle", "Minimum front steering angle", "value", "-0.26"),
    ("Maximum steering angle", "Maximum steering angle", "Maximum front steering angle", "value", "0.26"),
    ("Minimum longitudinal acceleration", "Minimum longitudinal acceleration", "Minimum ego vehicle acceleration", "value", "-3"),
    ("Maximum longitudinal acceleration", "Maximum longitudinal acceleration", "Maximum ego vehicle acceleration", "value", "2"),
    ("Sample time", "Sample time", "Controller sample time", "value", "0.1"),
    ("Prediction horizon", "Prediction horizon", "Controller prediction horizon", "value", "10"),
    ("Control horizon", "Control horizon", "Controller control horizon", "value", "3"),
    ("Weight on velocity tracking", "Weight on velocity tracking", "Tuning weight for longitudinal velocity tracking", "value", "0.1"),
    ("Weight on lateral error", "Weight on lateral error", "Tuning weight for lateral error", "value", "1"),
    ("Weight on change of longitudinal acceleration", "Weight on change of longitudinal acceleration", "Tuning weight for change in longitudinal acceleration", "value", "0.1"),
    ("Weight on change of steering angle", "Weight on change of steering angle", "Tuning weight for change in steering angle", "value", "0.1"),
    ("Use suboptimal solution", "Use suboptimal solution", "Apply suboptimal solution after specified number of iterations", "toggle", "off"),
    ("Maximum iteration number", "Maximum iteration number", "Maximum optimization iterations", "value", "10"),
    ("Use external signal to enable or disable optimization", "Use external signal to enable or disable optimization", "Add port for enabling optimization", "toggle", "off"),
    ("Use external signal for bumpless transfer between PFC and other controllers", "Use external signal for bumpless transfer between PFC and other controllers", "Add external control signal input port", "toggle", "off"),
    ("Create PFC subsystem", "Create PFC subsystem", "Create custom controller button", "action", None),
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
    # Use vehicle parameters：开关量，if/else 分支
    _v = _get(values, "Use vehicle parameters")
    if _v is None:
        parts.append("Define ego vehicle model using vehicle properties = on")
    elif _on(_v):
        parts.append("Define ego vehicle model using vehicle properties = on")
    else:
        parts.append("Define ego vehicle model using vehicle properties = off")
    # Use vehicle model：开关量，if/else 分支
    _v = _get(values, "Use vehicle model")
    if _v is None:
        parts.append("Define ego vehicle model using state-space matrices = off")
    elif _on(_v):
        parts.append("Define ego vehicle model using state-space matrices = on")
    else:
        parts.append("Define ego vehicle model using state-space matrices = off")
    # Total mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Total mass")
    if _v in (None, ''):
        parts.append("Ego vehicle mass = 1575")
    else:
        parts.append("Ego vehicle mass = " + _one(_v))
    # Yaw moment of inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw moment of inertia")
    if _v in (None, ''):
        parts.append("Moment of inertia about the ego vehicle vertical axis = 2875")
    else:
        parts.append("Moment of inertia about the ego vehicle vertical axis = " + _one(_v))
    # Longitudinal distance from center of gravity to front tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of gravity to front tires")
    if _v in (None, ''):
        parts.append("Distance from the ego vehicle center of mass to its front tires = 1.2")
    else:
        parts.append("Distance from the ego vehicle center of mass to its front tires = " + _one(_v))
    # Longitudinal distance from center of gravity to rear tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of gravity to rear tires")
    if _v in (None, ''):
        parts.append("Distance from the ego vehicle center of mass to its rear tires = 1.6")
    else:
        parts.append("Distance from the ego vehicle center of mass to its rear tires = " + _one(_v))
    # Cornering stiffness of front tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness of front tires")
    if _v in (None, ''):
        parts.append("Front tire stiffness = 19000")
    else:
        parts.append("Front tire stiffness = " + _one(_v))
    # Cornering stiffness of rear tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness of rear tires")
    if _v in (None, ''):
        parts.append("Rear tire stiffness = 33000")
    else:
        parts.append("Rear tire stiffness = " + _one(_v))
    # Longitudinal acceleration tracking time constant：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal acceleration tracking time constant")
    if _v in (None, ''):
        parts.append("Time constant for acceleration tracking = 0.5")
    else:
        parts.append("Time constant for acceleration tracking = " + _one(_v))
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v not in (None, ''):
        parts.append("Initial state matrix of ego vehicle predictive model square matrix = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v not in (None, ''):
        parts.append("Initial input-to-state matrix of ego vehicle predictive model matrix with two columns = " + _one(_v))
    # C：要填值或数据，取实例值或占位符
    _v = _get(values, "C")
    if _v not in (None, ''):
        parts.append("Initial state-to-output matrix of ego vehicle predictive model matrix with three rows = " + _one(_v))
    # Initial longitudinal velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial longitudinal velocity")
    if _v in (None, ''):
        parts.append("Initial velocity of the ego vehicle model = 15")
    else:
        parts.append("Initial velocity of the ego vehicle model = " + _one(_v))
    # Transport lag between model inputs and outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Transport lag between model inputs and outputs")
    if _v in (None, ''):
        parts.append("Total transport lag in ego vehicle model = 0")
    else:
        parts.append("Total transport lag in ego vehicle model = " + _one(_v))
    # Maintain safe distance between lead vehicle and ego vehicle：开关量，if/else 分支
    _v = _get(values, "Maintain safe distance between lead vehicle and ego vehicle")
    if _v is None:
        parts.append("Enable spacing control = on")
    elif _on(_v):
        parts.append("Enable spacing control = on")
    else:
        parts.append("Enable spacing control = off")
    # Default spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Default spacing")
    if _v in (None, ''):
        parts.append("Minimum spacing to lead vehicle = 10")
    else:
        parts.append("Minimum spacing to lead vehicle = " + _one(_v))
    # Minimum steering angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum steering angle")
    if _v in (None, ''):
        parts.append("Minimum front steering angle = -0.26")
    else:
        parts.append("Minimum front steering angle = " + _one(_v))
    # Maximum steering angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum steering angle")
    if _v in (None, ''):
        parts.append("Maximum front steering angle = 0.26")
    else:
        parts.append("Maximum front steering angle = " + _one(_v))
    # Minimum longitudinal acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum longitudinal acceleration")
    if _v in (None, ''):
        parts.append("Minimum ego vehicle acceleration = -3")
    else:
        parts.append("Minimum ego vehicle acceleration = " + _one(_v))
    # Maximum longitudinal acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal acceleration")
    if _v in (None, ''):
        parts.append("Maximum ego vehicle acceleration = 2")
    else:
        parts.append("Maximum ego vehicle acceleration = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Controller sample time = 0.1")
    else:
        parts.append("Controller sample time = " + _one(_v))
    # Prediction horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Prediction horizon")
    if _v in (None, ''):
        parts.append("Controller prediction horizon = 10")
    else:
        parts.append("Controller prediction horizon = " + _one(_v))
    # Control horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Control horizon")
    if _v in (None, ''):
        parts.append("Controller control horizon = 3")
    else:
        parts.append("Controller control horizon = " + _one(_v))
    # Weight on velocity tracking：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on velocity tracking")
    if _v in (None, ''):
        parts.append("Tuning weight for longitudinal velocity tracking = 0.1")
    else:
        parts.append("Tuning weight for longitudinal velocity tracking = " + _one(_v))
    # Weight on lateral error：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on lateral error")
    if _v in (None, ''):
        parts.append("Tuning weight for lateral error = 1")
    else:
        parts.append("Tuning weight for lateral error = " + _one(_v))
    # Weight on change of longitudinal acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on change of longitudinal acceleration")
    if _v in (None, ''):
        parts.append("Tuning weight for change in longitudinal acceleration = 0.1")
    else:
        parts.append("Tuning weight for change in longitudinal acceleration = " + _one(_v))
    # Weight on change of steering angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on change of steering angle")
    if _v in (None, ''):
        parts.append("Tuning weight for change in steering angle = 0.1")
    else:
        parts.append("Tuning weight for change in steering angle = " + _one(_v))
    # Use suboptimal solution：开关量，if/else 分支
    _v = _get(values, "Use suboptimal solution")
    if _v is None:
        parts.append("Apply suboptimal solution after specified number of iterations = off")
    elif _on(_v):
        parts.append("Apply suboptimal solution after specified number of iterations = on")
    else:
        parts.append("Apply suboptimal solution after specified number of iterations = off")
    # Maximum iteration number：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iteration number")
    if _v in (None, ''):
        parts.append("Maximum optimization iterations = 10")
    else:
        parts.append("Maximum optimization iterations = " + _one(_v))
    # Use external signal to enable or disable optimization：开关量，if/else 分支
    _v = _get(values, "Use external signal to enable or disable optimization")
    if _v is None:
        parts.append("Add port for enabling optimization = off")
    elif _on(_v):
        parts.append("Add port for enabling optimization = on")
    else:
        parts.append("Add port for enabling optimization = off")
    # Use external signal for bumpless transfer between PFC and other controllers：开关量，if/else 分支
    _v = _get(values, "Use external signal for bumpless transfer between PFC and other controllers")
    if _v is None:
        parts.append("Add external control signal input port = off")
    elif _on(_v):
        parts.append("Add external control signal input port = on")
    else:
        parts.append("Add external control signal input port = off")
    # Create PFC subsystem：按钮型，只有帮助说明
    parts.append("Create custom controller")

