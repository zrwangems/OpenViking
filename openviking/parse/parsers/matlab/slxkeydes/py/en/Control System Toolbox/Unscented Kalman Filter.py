# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Control System Toolbox/State Estimation/Unscented_Kalman_Filter.md
"""块描述：Unscented Kalman Filter（Control System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Unscented Kalman Filter"
TITLE = "Unscented Kalman Filter"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Control System Toolbox/State Estimation/Unscented_Kalman_Filter.md",
    "System Identification Toolbox/Estimators/Unscented_Kalman_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate states of discrete-time nonlinear system using unscented Kalman filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Unscented Kalman Filter block estimates the states of a discrete-time nonlinear system using the discrete-time unscented Kalman filter algorithm."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("y1,y2,y3,y4,y5", "input", "Measured system outputs vector"),
    ("StateTransitionFcnInputs", "input", "Additional optional input argument to state transition function scalar | vector | matrix"),
    ("MeasurementFcn1Inputs,MeasurementFcn2Inputs,MeasurementFcn3Inputs,MeasurementFcn4Inputs,MeasurementFcn5Inputs", "input", "Additional optional input argument to each measurement function scalar | vector | matrix"),
    ("Q", "input", "Time-varying process noise covariance scalar | vector | matrix"),
    ("R1,R2,R3,R4,R5", "input", "Time-varying measurement noise covariance matrix"),
    ("Enable1,Enable2,Enable3,Enable4,Enable5", "input", "Enable correction of estimated states when measured data is available scalar"),
    ("xhat", "output", "Estimated states vector"),
    ("P", "output", "State estimation error covariance matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "Function", "State transition function name", "choice", "myStateTransitionFcn"),
    ("Process noise", "Process noise", "Process noise characteristics", "choice", "Additive"),
    ("Covariance", "Covariance", "Time-invariant process noise covariance", "value", "1"),
    ("Time-varying", "Time-varying", "Time-varying process noise covariance", "choice", "'off'"),
    ("Initial state", "Initial state", "Initial state estimate", "value", "0"),
    ("Initial covariance", "Initial covariance", "State estimation error covariance", "value", "1"),
    ("Alpha", "Alpha", "Spread of sigma points", "value", "1e-3"),
    ("Beta", "Beta", "Characterization of state distribution", "value", "2"),
    ("Kappa", "Kappa", "Spread of sigma points", "value", "0"),
    ("Measurement noise", "Measurement noise", "Measurement noise characteristics", "choice", "Additive"),
    ("Enable measurement wrapping", "Enable measurement wrapping", "Enable measurement wrapping", "toggle", "off"),
    ("Add Enable Port", "Add Enable Port", "Enable correction of estimated states only when measured data is available", "toggle", "off"),
    ("Use the current measurements to improve state estimates", "Use the current measurements to improve state estimates", "Choose between corrected or predicted state estimate", "toggle", "on"),
    ("Output state estimation error covariance", "Output state estimation error covariance", "Output state estimation error covariance", "toggle", "off"),
    ("Data type", "Data type", "Data type for block parameters", "choice", "double"),
    ("Sample time", "Sample time", "Block sample time", "value", "1"),
    ("Enable multirate operation", "Enable multirate operation", "Enable specification of different sample times for state transition and measurement functions", "toggle", "off"),
    ("Sample times", "Sample times", "State transition and measurement function sample times positive scalar", "value", None),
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
    # Function：选择量，按文档取值分支
    _v = _get(values, "Function")
    if _v is None:
        parts.append("State transition function name = myStateTransitionFcn")
    elif _same(_v, "myStateTransitionFcn"):
        parts.append("State transition function name = myStateTransitionFcn")
    elif _same(_v, "function name"):
        parts.append("State transition function name = function name")
    else:
        parts.append("State transition function name = " + _one(_v))
    # Process noise：选择量，按文档取值分支
    _v = _get(values, "Process noise")
    if _v is None:
        parts.append("Process noise characteristics = Additive")
    elif _same(_v, "Additive"):
        parts.append("Process noise characteristics = Additive")
    elif _same(_v, "Nonadditive"):
        parts.append("Process noise characteristics = Nonadditive")
    else:
        parts.append("Process noise characteristics = " + _one(_v))
    # Covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Covariance")
    if _v in (None, ''):
        parts.append("Time-invariant process noise covariance = 1")
    else:
        parts.append("Time-invariant process noise covariance = " + _one(_v))
    # Time-varying：选择量，按文档取值分支
    _v = _get(values, "Time-varying")
    if _v is None:
        parts.append("Time-varying process noise covariance = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Time-varying process noise covariance = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Time-varying process noise covariance = 'on'")
    else:
        parts.append("Time-varying process noise covariance = " + _one(_v))
    # Initial state：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state")
    if _v in (None, ''):
        parts.append("Initial state estimate = 0")
    else:
        parts.append("Initial state estimate = " + _one(_v))
    # Initial covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial covariance")
    if _v in (None, ''):
        parts.append("State estimation error covariance = 1")
    else:
        parts.append("State estimation error covariance = " + _one(_v))
    # Alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Alpha")
    if _v in (None, ''):
        parts.append("Spread of sigma points = 1e-3")
    else:
        parts.append("Spread of sigma points = " + _one(_v))
    # Beta：要填值或数据，取实例值或占位符
    _v = _get(values, "Beta")
    if _v in (None, ''):
        parts.append("Characterization of state distribution = 2")
    else:
        parts.append("Characterization of state distribution = " + _one(_v))
    # Kappa：要填值或数据，取实例值或占位符
    _v = _get(values, "Kappa")
    if _v in (None, ''):
        parts.append("Spread of sigma points = 0")
    else:
        parts.append("Spread of sigma points = " + _one(_v))
    # Measurement noise：选择量，按文档取值分支
    _v = _get(values, "Measurement noise")
    if _v is None:
        parts.append("Measurement noise characteristics = Additive")
    elif _same(_v, "Additive"):
        parts.append("Measurement noise characteristics = Additive")
    elif _same(_v, "Nonadditive"):
        parts.append("Measurement noise characteristics = Nonadditive")
    else:
        parts.append("Measurement noise characteristics = " + _one(_v))
    # Enable measurement wrapping：开关量，if/else 分支
    _v = _get(values, "Enable measurement wrapping")
    if _v is None:
        parts.append("Enable measurement wrapping = off")
    elif _on(_v):
        parts.append("Enable measurement wrapping = on")
    else:
        parts.append("Enable measurement wrapping = off")
    # Add Enable Port：开关量，if/else 分支
    _v = _get(values, "Add Enable Port")
    if _v is None:
        parts.append("Enable correction of estimated states only when measured data is available = off")
    elif _on(_v):
        parts.append("Enable correction of estimated states only when measured data is available = on")
    else:
        parts.append("Enable correction of estimated states only when measured data is available = off")
    # Use the current measurements to improve state estimates：开关量，if/else 分支
    _v = _get(values, "Use the current measurements to improve state estimates")
    if _v is None:
        parts.append("Choose between corrected or predicted state estimate = on")
    elif _on(_v):
        parts.append("Choose between corrected or predicted state estimate = on")
    else:
        parts.append("Choose between corrected or predicted state estimate = off")
    # Output state estimation error covariance：开关量，if/else 分支
    _v = _get(values, "Output state estimation error covariance")
    if _v is None:
        parts.append("Output state estimation error covariance = off")
    elif _on(_v):
        parts.append("Output state estimation error covariance = on")
    else:
        parts.append("Output state estimation error covariance = off")
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Data type for block parameters = double")
    elif _same(_v, "double"):
        parts.append("Data type for block parameters = double")
    elif _same(_v, "single"):
        parts.append("Data type for block parameters = single")
    else:
        parts.append("Data type for block parameters = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Block sample time = 1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Enable multirate operation：开关量，if/else 分支
    _v = _get(values, "Enable multirate operation")
    if _v is None:
        parts.append("Enable specification of different sample times for state transition and measurement functions = off")
    elif _on(_v):
        parts.append("Enable specification of different sample times for state transition and measurement functions = on")
    else:
        parts.append("Enable specification of different sample times for state transition and measurement functions = off")
    # Sample times：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample times")
    if _v not in (None, ''):
        parts.append("State transition and measurement function sample times positive scalar = " + _one(_v))

