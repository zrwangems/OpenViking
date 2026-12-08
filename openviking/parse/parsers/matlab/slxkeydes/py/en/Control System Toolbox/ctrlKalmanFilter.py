# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Control System Toolbox/State Estimation/Kalman_Filter.md
"""块描述：ctrlKalmanFilter（Control System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ctrlKalmanFilter"
TITLE = "Kalman Filter"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Control System Toolbox/State Estimation/Kalman_Filter.md",
    "System Identification Toolbox/Estimators/Kalman_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate states of discrete-time or continuous-time linear system"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Kalman Filter block to estimate states of a state-space plant model given process and measurement noise covariance data. The state-space model can be time-varying."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Known inputs scalar | vector"),
    ("y", "input", "Measured outputs scalar | vector"),
    ("A", "input", "State matrix real matrix"),
    ("B", "input", "Input matrix real matrix"),
    ("C", "input", "Output matrix real matrix"),
    ("D", "input", "Feedthrough matrix real matrix"),
    ("G", "input", "Measured outputs real matrix"),
    ("H", "input", "Measured outputs real matrix"),
    ("Q", "input", "Process noise covariance matrix scalar | vector | matrix"),
    ("R", "input", "Measurement noise covariance matrix scalar | vector | matrix"),
    ("N", "input", "Process and measurement noise cross-covariance matrix scalar | vector | matrix"),
    ("P0", "input", "Initial state estimation error covariance scalar | vector | matrix"),
    ("X0", "input", "Initial state estimates scalar | vector"),
    ("Enable", "input", "Control signal to enable measurement updates scalar"),
    ("Reset", "input", "Control signal to reset state estimates scalar"),
    ("xhat", "output", "Estimated states scalar | vector"),
    ("yhat", "output", "Estimated outputs scalar | vector"),
    ("Z", "output", "State estimation error covariance matrix"),
    ("P", "output", "State estimation error covariance matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time domain", "Time domain", "Specify whether to estimate continuous-time or discrete-time states", "choice", "Discrete-Time"),
    ("Use the current measurement y[n] to improve xhat[n]", "Use the current measurement y[n] to improve xhat[n]", "Update output state estimates using the measure outputs", "toggle", "on"),
    ("Sample Time", "Sample Time", "Block sample time", "value", "-1"),
    ("Model source", "Model source", "Specify how the A, B, C, D matrices are provided to the block LTI State-Space", "choice", "Variable"),
    ("A", "A", "State Matrix 0.95", "value", None),
    ("B", "B", "Input Matrix 1", "value", None),
    ("C", "C", "Output Matrix 1", "value", None),
    ("D", "D", "Feedthrough Matrix 0", "value", None),
    ("Number of states", "Number of states", "Number of states to be estimated", "value", "1"),
    ("Number of inputs", "Number of inputs", "Number of known inputs", "value", "1"),
    ("Number of outputs", "Number of outputs", "Number of measured output", "value", "1"),
    ("Source", "Source", "Specify how to enter the initial state estimates and initial state estimation error covariance", "choice", "Dialog"),
    ("Initial states x[0]", "Initial states x[0]", "Specify the initial state estimate", "value", "0"),
    ("State estimation error covariance P[0]", "State estimation error covariance P[0]", "Specify the initial state estimation error covariance", "value", "10"),
    ("Use the Kalman Gain K from the model variable", "Use the Kalman Gain K from the model variable", "Specify whether to use pre-identified Kalman Gain contained in state-space plant model", "toggle", "off"),
    ("Use G and H matrices (default G=I and H=0)", "Use G and H matrices (default G=I and H=0)", "Specify whether to use non-default values for G and H matrices", "toggle", "off"),
    ("G", "G", "Specify the", "value", None),
    ("Time-invariant G", "Time-invariant G", "Specify the G matrix is time invariant", "toggle", "on"),
    ("H", "H", "Specify the", "value", None),
    ("Time-invariant H", "Time-invariant H", "Specify the H matrix is time invariant", "toggle", "on"),
    ("Number of process noise inputs", "Number of process noise inputs", "Process noise inputs", "value", "1"),
    ("Q", "Q", "Process noise covariance matrix", "value", "0.05"),
    ("Time-invariant Q", "Time-invariant Q", "Specify if Q matrix is time invariant", "toggle", "on"),
    ("R", "R", "Measurement noise covariance matrix", "value", "1"),
    ("Time-invariant R", "Time-invariant R", "Specify if R matrix is time invariant", "toggle", "on"),
    ("N", "N", "Process and measurement noise cross-covariance matrix", "value", "0"),
    ("Time-invariant N", "Time-invariant N", "Specify if N matrix is time invariant", "toggle", "on"),
    ("Add input port u", "Add input port u", "Specify if model contains known inputs", "toggle", "on"),
    ("Add input port Enable to control measurement updates", "Add input port Enable to control measurement updates", "Control the measurement updates", "toggle", "off"),
    ("External Reset", "External Reset", "Option to reset estimated states and parameter covariance matrix using specified initial values", "choice", "None"),
    ("Output estimated model output y", "Output estimated model output y", "Include estimated model outputs", "toggle", "off"),
    ("Output state estimation error covariance Z", "Output state estimation error covariance Z", "Add Z output port to the block", "toggle", "off"),
    ("Output state estimation error covariance P", "Output state estimation error covariance P", "Add P output port to the block", "toggle", "off"),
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
    # Time domain：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("Specify whether to estimate continuous-time or discrete-time states = Discrete-Time")
    elif _same(_v, "Discrete-Time"):
        parts.append("Specify whether to estimate continuous-time or discrete-time states = Discrete-Time")
    elif _same(_v, "Continuous-Time"):
        parts.append("Specify whether to estimate continuous-time or discrete-time states = Continuous-Time")
    else:
        parts.append("Specify whether to estimate continuous-time or discrete-time states = " + _one(_v))
    # Use the current measurement y[n] to improve xhat[n]：开关量，if/else 分支
    _v = _get(values, "Use the current measurement y[n] to improve xhat[n]")
    if _v is None:
        parts.append("Update output state estimates using the measure outputs = on")
    elif _on(_v):
        parts.append("Update output state estimates using the measure outputs = on")
    else:
        parts.append("Update output state estimates using the measure outputs = off")
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Model source：选择量，按文档取值分支
    _v = _get(values, "Model source")
    if _v is None:
        parts.append("Specify how the A, B, C, D matrices are provided to the block LTI State-Space = Variable")
    elif _same(_v, "Variable"):
        parts.append("Specify how the A, B, C, D matrices are provided to the block LTI State-Space = Variable")
    elif _same(_v, "Individual A, B, C, D matrices"):
        parts.append("Specify how the A, B, C, D matrices are provided to the block LTI State-Space = Individual A, B, C, D matrices")
    elif _same(_v, "Input port"):
        parts.append("Specify how the A, B, C, D matrices are provided to the block LTI State-Space = Input port")
    else:
        parts.append("Specify how the A, B, C, D matrices are provided to the block LTI State-Space = " + _one(_v))
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v not in (None, ''):
        parts.append("State Matrix 0.95 = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v not in (None, ''):
        parts.append("Input Matrix 1 = " + _one(_v))
    # C：要填值或数据，取实例值或占位符
    _v = _get(values, "C")
    if _v not in (None, ''):
        parts.append("Output Matrix 1 = " + _one(_v))
    # D：要填值或数据，取实例值或占位符
    _v = _get(values, "D")
    if _v not in (None, ''):
        parts.append("Feedthrough Matrix 0 = " + _one(_v))
    # Number of states：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of states")
    if _v in (None, ''):
        parts.append("Number of states to be estimated = 1")
    else:
        parts.append("Number of states to be estimated = " + _one(_v))
    # Number of inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("Number of known inputs = 1")
    else:
        parts.append("Number of known inputs = " + _one(_v))
    # Number of outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of outputs")
    if _v in (None, ''):
        parts.append("Number of measured output = 1")
    else:
        parts.append("Number of measured output = " + _one(_v))
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("Specify how to enter the initial state estimates and initial state estimation error covariance = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Specify how to enter the initial state estimates and initial state estimation error covariance = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Specify how to enter the initial state estimates and initial state estimation error covariance = Input port")
    else:
        parts.append("Specify how to enter the initial state estimates and initial state estimation error covariance = " + _one(_v))
    # Initial states x[0]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states x[0]")
    if _v in (None, ''):
        parts.append("Specify the initial state estimate = 0")
    else:
        parts.append("Specify the initial state estimate = " + _one(_v))
    # State estimation error covariance P[0]：要填值或数据，取实例值或占位符
    _v = _get(values, "State estimation error covariance P[0]")
    if _v in (None, ''):
        parts.append("Specify the initial state estimation error covariance = 10")
    else:
        parts.append("Specify the initial state estimation error covariance = " + _one(_v))
    # Use the Kalman Gain K from the model variable：开关量，if/else 分支
    _v = _get(values, "Use the Kalman Gain K from the model variable")
    if _v is None:
        parts.append("Specify whether to use pre-identified Kalman Gain contained in state-space plant model = off")
    elif _on(_v):
        parts.append("Specify whether to use pre-identified Kalman Gain contained in state-space plant model = on")
    else:
        parts.append("Specify whether to use pre-identified Kalman Gain contained in state-space plant model = off")
    # Use G and H matrices (default G=I and H=0)：开关量，if/else 分支
    _v = _get(values, "Use G and H matrices (default G=I and H=0)")
    if _v is None:
        parts.append("Specify whether to use non-default values for G and H matrices = off")
    elif _on(_v):
        parts.append("Specify whether to use non-default values for G and H matrices = on")
    else:
        parts.append("Specify whether to use non-default values for G and H matrices = off")
    # G：要填值或数据，取实例值或占位符
    _v = _get(values, "G")
    if _v not in (None, ''):
        parts.append("Specify the = " + _one(_v))
    # Time-invariant G：开关量，if/else 分支
    _v = _get(values, "Time-invariant G")
    if _v is None:
        parts.append("Specify the G matrix is time invariant = on")
    elif _on(_v):
        parts.append("Specify the G matrix is time invariant = on")
    else:
        parts.append("Specify the G matrix is time invariant = off")
    # H：要填值或数据，取实例值或占位符
    _v = _get(values, "H")
    if _v not in (None, ''):
        parts.append("Specify the = " + _one(_v))
    # Time-invariant H：开关量，if/else 分支
    _v = _get(values, "Time-invariant H")
    if _v is None:
        parts.append("Specify the H matrix is time invariant = on")
    elif _on(_v):
        parts.append("Specify the H matrix is time invariant = on")
    else:
        parts.append("Specify the H matrix is time invariant = off")
    # Number of process noise inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of process noise inputs")
    if _v in (None, ''):
        parts.append("Process noise inputs = 1")
    else:
        parts.append("Process noise inputs = " + _one(_v))
    # Q：要填值或数据，取实例值或占位符
    _v = _get(values, "Q")
    if _v in (None, ''):
        parts.append("Process noise covariance matrix = 0.05")
    else:
        parts.append("Process noise covariance matrix = " + _one(_v))
    # Time-invariant Q：开关量，if/else 分支
    _v = _get(values, "Time-invariant Q")
    if _v is None:
        parts.append("Specify if Q matrix is time invariant = on")
    elif _on(_v):
        parts.append("Specify if Q matrix is time invariant = on")
    else:
        parts.append("Specify if Q matrix is time invariant = off")
    # R：要填值或数据，取实例值或占位符
    _v = _get(values, "R")
    if _v in (None, ''):
        parts.append("Measurement noise covariance matrix = 1")
    else:
        parts.append("Measurement noise covariance matrix = " + _one(_v))
    # Time-invariant R：开关量，if/else 分支
    _v = _get(values, "Time-invariant R")
    if _v is None:
        parts.append("Specify if R matrix is time invariant = on")
    elif _on(_v):
        parts.append("Specify if R matrix is time invariant = on")
    else:
        parts.append("Specify if R matrix is time invariant = off")
    # N：要填值或数据，取实例值或占位符
    _v = _get(values, "N")
    if _v in (None, ''):
        parts.append("Process and measurement noise cross-covariance matrix = 0")
    else:
        parts.append("Process and measurement noise cross-covariance matrix = " + _one(_v))
    # Time-invariant N：开关量，if/else 分支
    _v = _get(values, "Time-invariant N")
    if _v is None:
        parts.append("Specify if N matrix is time invariant = on")
    elif _on(_v):
        parts.append("Specify if N matrix is time invariant = on")
    else:
        parts.append("Specify if N matrix is time invariant = off")
    # Add input port u：开关量，if/else 分支
    _v = _get(values, "Add input port u")
    if _v is None:
        parts.append("Specify if model contains known inputs = on")
    elif _on(_v):
        parts.append("Specify if model contains known inputs = on")
    else:
        parts.append("Specify if model contains known inputs = off")
    # Add input port Enable to control measurement updates：开关量，if/else 分支
    _v = _get(values, "Add input port Enable to control measurement updates")
    if _v is None:
        parts.append("Control the measurement updates = off")
    elif _on(_v):
        parts.append("Control the measurement updates = on")
    else:
        parts.append("Control the measurement updates = off")
    # External Reset：选择量，按文档取值分支
    _v = _get(values, "External Reset")
    if _v is None:
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = None")
    elif _same(_v, "None"):
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = None")
    elif _same(_v, "Rising"):
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = Rising")
    elif _same(_v, "Falling"):
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = Falling")
    elif _same(_v, "Either"):
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = Either")
    elif _same(_v, "Level"):
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = Level")
    elif _same(_v, "Level hold"):
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = Level hold")
    else:
        parts.append("Option to reset estimated states and parameter covariance matrix using specified initial values = " + _one(_v))
    # Output estimated model output y：开关量，if/else 分支
    _v = _get(values, "Output estimated model output y")
    if _v is None:
        parts.append("Include estimated model outputs = off")
    elif _on(_v):
        parts.append("Include estimated model outputs = on")
    else:
        parts.append("Include estimated model outputs = off")
    # Output state estimation error covariance Z：开关量，if/else 分支
    _v = _get(values, "Output state estimation error covariance Z")
    if _v is None:
        parts.append("Add Z output port to the block = off")
    elif _on(_v):
        parts.append("Add Z output port to the block = on")
    else:
        parts.append("Add Z output port to the block = off")
    # Output state estimation error covariance P：开关量，if/else 分支
    _v = _get(values, "Output state estimation error covariance P")
    if _v is None:
        parts.append("Add P output port to the block = off")
    elif _on(_v):
        parts.append("Add P output port to the block = on")
    else:
        parts.append("Add P output port to the block = off")

