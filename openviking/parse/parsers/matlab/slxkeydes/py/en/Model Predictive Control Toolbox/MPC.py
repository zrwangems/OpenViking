# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Model Predictive Control Toolbox/MPC_Controller.md
"""块描述：MPC（Model Predictive Control Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MPC"
TITLE = "MPC Controller"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/MPC_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Simulate model predictive controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The MPC Controller block receives the current measured output signal (mo), reference signal (ref), and optional measured disturbance signal (md)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mo", "input", "Measured outputs vector"),
    ("x[k|k]", "input", "Custom state estimate vector"),
    ("ref", "input", "Model output reference values row vector | matrix"),
    ("md", "input", "input row vector | matrix"),
    ("ext.mv", "input", "Control signals used in plant at previous control interval vector"),
    ("switch", "input", "Enable or disable optimization scalar"),
    ("mv.target", "input", "Manipulated variable targets vector"),
    ("ymin", "input", "Minimum output variable constraints vector | matrix"),
    ("ymax", "input", "Maximum output variable constraints vector | matrix"),
    ("umin", "input", "Minimum manipulated variable constraints vector | matrix"),
    ("umax", "input", "Maximum manipulated variable constraints vector | matrix"),
    ("E", "input", "Manipulated variable constraint matrix matrix"),
    ("F", "input", "Controlled output constraint matrix matrix"),
    ("G", "input", "Custom constraint vector row vector"),
    ("S", "input", "Measured disturbance constraint matrix matrix"),
    ("y.wt", "input", "Output variable tuning weights row vector | matrix"),
    ("u.wt", "input", "Manipulated variable tuning weights row vector | matrix"),
    ("du.wt", "input", "Manipulated variable rate tuning weights row vector | matrix"),
    ("ecr.wt", "input", "Slack variable tuning weight scalar"),
    ("p", "input", "Prediction horizon positive integer"),
    ("m", "input", "Control horizon positive integer | vector"),
    ("mv", "output", "Optimal manipulated variable control action column vector"),
    ("cost", "output", "Objective function cost nonnegative scalar"),
    ("qp.status", "output", "Optimization status integer"),
    ("est.state", "output", "Estimated controller states vector"),
    ("mv.seq", "output", "Optimal manipulated variable sequence matrix"),
    ("x.seq", "output", "Optimal prediction model state sequence matrix"),
    ("y.seq", "output", "Optimal output variable sequence matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("MPC Controller", "MPC Controller", "Controller object mpc object name", "value", None),
    ("Initial Controller State", "Initial Controller State", "Initial state mpcstate object name", "value", None),
    ("Design", "Design", "Interactively design controller button", "action", None),
    ("Review", "Review", "Review controller for stability and robustness issues button", "action", None),
    ("Measured disturbance", "Measured disturbance", "Add measured disturbance input port", "toggle", "on"),
    ("External manipulated variable", "External manipulated variable", "Add external manipulated variable input port", "toggle", "off"),
    ("Targets for manipulated variables", "Targets for manipulated variables", "Add manipulated variable target input port", "toggle", "off"),
    ("Optimal cost", "Optimal cost", "Add optimal cost output port", "toggle", "off"),
    ("Optimization status", "Optimization status", "Add optimization status output port", "toggle", "off"),
    ("Estimated controller states", "Estimated controller states", "Add estimated states output port", "toggle", "off"),
    ("Optimal control sequence", "Optimal control sequence", "Add optimal control sequence output port", "toggle", "off"),
    ("Optimal state sequence", "Optimal state sequence", "Add optimal state sequence output port", "toggle", "off"),
    ("Optimal output sequence", "Optimal output sequence", "Add optimal output sequence output port", "toggle", "off"),
    ("Use custom state estimation instead of using the built-in Kalman filter", "Use custom state estimation instead of using the built-in Kalman filter", "Use custom state estimate input port", "toggle", "off"),
    ("Lower OV limits", "Lower OV limits", "Add minimum OV constraint input port", "toggle", "off"),
    ("Upper OV limits", "Upper OV limits", "Add maximum OV constraint input port", "toggle", "off"),
    ("Lower MV limits", "Lower MV limits", "Add minimum MV constraint input port", "toggle", "off"),
    ("Upper MV limits", "Upper MV limits", "Add maximum MV constraint input port", "toggle", "off"),
    ("Custom constraints", "Custom constraints", "Add input ports for mixed input/output linear constraints matrices", "toggle", "off"),
    ("OV weights", "OV weights", "Add OV tuning weights input port", "toggle", "off"),
    ("MV weights", "MV weights", "Add MV tuning weights input port", "toggle", "off"),
    ("MVRate weights", "MVRate weights", "Add MV rate tuning weights input port", "toggle", "off"),
    ("Slack variable weight", "Slack variable weight", "Add ECR tuning weight input port", "toggle", "off"),
    ("Adjust prediction horizon and control horizon at run time", "Adjust prediction horizon and control horizon at run time", "Add horizon input ports", "toggle", "off"),
    ("Maximum prediction horizon", "Maximum prediction horizon", "Add horizon input ports", "value", "10"),
    ("Sample time", "Sample time", "Default block sample time", "value", "1"),
    ("Prediction horizon", "Prediction horizon", "Default prediction horizon", "value", "10"),
    ("Number of manipulated variables", "Number of manipulated variables", "Default number of manipulated variables", "value", "1"),
    ("Number of measured disturbances", "Number of measured disturbances", "Default number of measured disturbances", "value", "1"),
    ("Number of unmeasured disturbances", "Number of unmeasured disturbances", "Default number of unmeasured disturbances", "value", "0"),
    ("Number of measured outputs", "Number of measured outputs", "Default number of measured outputs", "value", "1"),
    ("Number of unmeasured outputs", "Number of unmeasured outputs", "Default number of unmeasured outputs", "value", "0"),
    ("Block data type", "Block data type", "Specify data type of manipulated variables", "value", "double"),
    ("Inherit sample time", "Inherit sample time", "Inherit block sample time from parent subsystem", "toggle", "off"),
    ("Use external signal to enable or disable optimization", "Use external signal to enable or disable optimization", "Add switch input port", "toggle", "off"),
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
    # MPC Controller：要填值或数据，取实例值或占位符
    _v = _get(values, "MPC Controller")
    if _v not in (None, ''):
        parts.append("Controller object mpc object name = " + _one(_v))
    # Initial Controller State：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Controller State")
    if _v not in (None, ''):
        parts.append("Initial state mpcstate object name = " + _one(_v))
    # Design：按钮型，只有帮助说明
    parts.append("Interactively design controller")
    # Review：按钮型，只有帮助说明
    parts.append("Review controller for stability and robustness issues")
    # Measured disturbance：开关量，if/else 分支
    _v = _get(values, "Measured disturbance")
    if _v is None:
        parts.append("Add measured disturbance input port = on")
    elif _on(_v):
        parts.append("Add measured disturbance input port = on")
    else:
        parts.append("Add measured disturbance input port = off")
    # External manipulated variable：开关量，if/else 分支
    _v = _get(values, "External manipulated variable")
    if _v is None:
        parts.append("Add external manipulated variable input port = off")
    elif _on(_v):
        parts.append("Add external manipulated variable input port = on")
    else:
        parts.append("Add external manipulated variable input port = off")
    # Targets for manipulated variables：开关量，if/else 分支
    _v = _get(values, "Targets for manipulated variables")
    if _v is None:
        parts.append("Add manipulated variable target input port = off")
    elif _on(_v):
        parts.append("Add manipulated variable target input port = on")
    else:
        parts.append("Add manipulated variable target input port = off")
    # Optimal cost：开关量，if/else 分支
    _v = _get(values, "Optimal cost")
    if _v is None:
        parts.append("Add optimal cost output port = off")
    elif _on(_v):
        parts.append("Add optimal cost output port = on")
    else:
        parts.append("Add optimal cost output port = off")
    # Optimization status：开关量，if/else 分支
    _v = _get(values, "Optimization status")
    if _v is None:
        parts.append("Add optimization status output port = off")
    elif _on(_v):
        parts.append("Add optimization status output port = on")
    else:
        parts.append("Add optimization status output port = off")
    # Estimated controller states：开关量，if/else 分支
    _v = _get(values, "Estimated controller states")
    if _v is None:
        parts.append("Add estimated states output port = off")
    elif _on(_v):
        parts.append("Add estimated states output port = on")
    else:
        parts.append("Add estimated states output port = off")
    # Optimal control sequence：开关量，if/else 分支
    _v = _get(values, "Optimal control sequence")
    if _v is None:
        parts.append("Add optimal control sequence output port = off")
    elif _on(_v):
        parts.append("Add optimal control sequence output port = on")
    else:
        parts.append("Add optimal control sequence output port = off")
    # Optimal state sequence：开关量，if/else 分支
    _v = _get(values, "Optimal state sequence")
    if _v is None:
        parts.append("Add optimal state sequence output port = off")
    elif _on(_v):
        parts.append("Add optimal state sequence output port = on")
    else:
        parts.append("Add optimal state sequence output port = off")
    # Optimal output sequence：开关量，if/else 分支
    _v = _get(values, "Optimal output sequence")
    if _v is None:
        parts.append("Add optimal output sequence output port = off")
    elif _on(_v):
        parts.append("Add optimal output sequence output port = on")
    else:
        parts.append("Add optimal output sequence output port = off")
    # Use custom state estimation instead of using the built-in Kalman filter：开关量，if/else 分支
    _v = _get(values, "Use custom state estimation instead of using the built-in Kalman filter")
    if _v is None:
        parts.append("Use custom state estimate input port = off")
    elif _on(_v):
        parts.append("Use custom state estimate input port = on")
    else:
        parts.append("Use custom state estimate input port = off")
    # Lower OV limits：开关量，if/else 分支
    _v = _get(values, "Lower OV limits")
    if _v is None:
        parts.append("Add minimum OV constraint input port = off")
    elif _on(_v):
        parts.append("Add minimum OV constraint input port = on")
    else:
        parts.append("Add minimum OV constraint input port = off")
    # Upper OV limits：开关量，if/else 分支
    _v = _get(values, "Upper OV limits")
    if _v is None:
        parts.append("Add maximum OV constraint input port = off")
    elif _on(_v):
        parts.append("Add maximum OV constraint input port = on")
    else:
        parts.append("Add maximum OV constraint input port = off")
    # Lower MV limits：开关量，if/else 分支
    _v = _get(values, "Lower MV limits")
    if _v is None:
        parts.append("Add minimum MV constraint input port = off")
    elif _on(_v):
        parts.append("Add minimum MV constraint input port = on")
    else:
        parts.append("Add minimum MV constraint input port = off")
    # Upper MV limits：开关量，if/else 分支
    _v = _get(values, "Upper MV limits")
    if _v is None:
        parts.append("Add maximum MV constraint input port = off")
    elif _on(_v):
        parts.append("Add maximum MV constraint input port = on")
    else:
        parts.append("Add maximum MV constraint input port = off")
    # Custom constraints：开关量，if/else 分支
    _v = _get(values, "Custom constraints")
    if _v is None:
        parts.append("Add input ports for mixed input/output linear constraints matrices = off")
    elif _on(_v):
        parts.append("Add input ports for mixed input/output linear constraints matrices = on")
    else:
        parts.append("Add input ports for mixed input/output linear constraints matrices = off")
    # OV weights：开关量，if/else 分支
    _v = _get(values, "OV weights")
    if _v is None:
        parts.append("Add OV tuning weights input port = off")
    elif _on(_v):
        parts.append("Add OV tuning weights input port = on")
    else:
        parts.append("Add OV tuning weights input port = off")
    # MV weights：开关量，if/else 分支
    _v = _get(values, "MV weights")
    if _v is None:
        parts.append("Add MV tuning weights input port = off")
    elif _on(_v):
        parts.append("Add MV tuning weights input port = on")
    else:
        parts.append("Add MV tuning weights input port = off")
    # MVRate weights：开关量，if/else 分支
    _v = _get(values, "MVRate weights")
    if _v is None:
        parts.append("Add MV rate tuning weights input port = off")
    elif _on(_v):
        parts.append("Add MV rate tuning weights input port = on")
    else:
        parts.append("Add MV rate tuning weights input port = off")
    # Slack variable weight：开关量，if/else 分支
    _v = _get(values, "Slack variable weight")
    if _v is None:
        parts.append("Add ECR tuning weight input port = off")
    elif _on(_v):
        parts.append("Add ECR tuning weight input port = on")
    else:
        parts.append("Add ECR tuning weight input port = off")
    # Adjust prediction horizon and control horizon at run time：开关量，if/else 分支
    _v = _get(values, "Adjust prediction horizon and control horizon at run time")
    if _v is None:
        parts.append("Add horizon input ports = off")
    elif _on(_v):
        parts.append("Add horizon input ports = on")
    else:
        parts.append("Add horizon input ports = off")
    # Maximum prediction horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum prediction horizon")
    if _v in (None, ''):
        parts.append("Add horizon input ports = 10")
    else:
        parts.append("Add horizon input ports = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Default block sample time = 1")
    else:
        parts.append("Default block sample time = " + _one(_v))
    # Prediction horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Prediction horizon")
    if _v in (None, ''):
        parts.append("Default prediction horizon = 10")
    else:
        parts.append("Default prediction horizon = " + _one(_v))
    # Number of manipulated variables：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of manipulated variables")
    if _v in (None, ''):
        parts.append("Default number of manipulated variables = 1")
    else:
        parts.append("Default number of manipulated variables = " + _one(_v))
    # Number of measured disturbances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of measured disturbances")
    if _v in (None, ''):
        parts.append("Default number of measured disturbances = 1")
    else:
        parts.append("Default number of measured disturbances = " + _one(_v))
    # Number of unmeasured disturbances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of unmeasured disturbances")
    if _v in (None, ''):
        parts.append("Default number of unmeasured disturbances = 0")
    else:
        parts.append("Default number of unmeasured disturbances = " + _one(_v))
    # Number of measured outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of measured outputs")
    if _v in (None, ''):
        parts.append("Default number of measured outputs = 1")
    else:
        parts.append("Default number of measured outputs = " + _one(_v))
    # Number of unmeasured outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of unmeasured outputs")
    if _v in (None, ''):
        parts.append("Default number of unmeasured outputs = 0")
    else:
        parts.append("Default number of unmeasured outputs = " + _one(_v))
    # Block data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Block data type")
    if _v in (None, ''):
        parts.append("Specify data type of manipulated variables = double")
    else:
        parts.append("Specify data type of manipulated variables = " + _one(_v))
    # Inherit sample time：开关量，if/else 分支
    _v = _get(values, "Inherit sample time")
    if _v is None:
        parts.append("Inherit block sample time from parent subsystem = off")
    elif _on(_v):
        parts.append("Inherit block sample time from parent subsystem = on")
    else:
        parts.append("Inherit block sample time from parent subsystem = off")
    # Use external signal to enable or disable optimization：开关量，if/else 分支
    _v = _get(values, "Use external signal to enable or disable optimization")
    if _v is None:
        parts.append("Add switch input port = off")
    elif _on(_v):
        parts.append("Add switch input port = on")
    else:
        parts.append("Add switch input port = off")

