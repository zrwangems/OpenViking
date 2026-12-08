# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/System Identification Toolbox/Estimators/Recursive_Polynomial_Model_Estimator.md
"""块描述：idEstimatorsPolyModel（System Identification Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "idEstimatorsPolyModel"
TITLE = "Recursive Polynomial Model Estimator"
TOOLBOX = "System Identification Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "System Identification Toolbox/Estimators/Recursive_Polynomial_Model_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate input-output and time-series polynomial model coefficients"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Recursive Polynomial Model Estimator block to estimate discrete-time input-output polynomial and time-series models. These model structures are: AR — A(q)y(t)。 = e(t) ARMA — A(q)y(t)。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Inputs", "input", "Input signal vector | matrix"),
    ("Output", "input", "Measured output signal scalar | vector"),
    ("Enable", "input", "Enable estimation updates true | false"),
    ("Reset", "input", "Reset trigger scalar"),
    ("InitialParameters", "input", "Initial parameter estimates bus object"),
    ("InitialCovariance", "input", "Initial covariance of parameters positive scalar | vector of positive scalars | symmetric positive-definite matrix"),
    ("InitialInputs", "input", "Initial values of the inputs matrix"),
    ("InitialOutputs", "input", "Initial values of the measured outputs buffer vector"),
    ("Parameters", "output", "Estimated parameters bus object"),
    ("Error", "output", "Estimation error scalar | vector"),
    ("Covariance", "output", "Parameter estimation error covariance P matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial Estimate", "Initial Estimate", "Source of initial parameter estimates", "choice", "None"),
    ("Number of Parameters in A(q) (na)", "Number of Parameters in A(q) (na)", "Number of estimated parameters in the A", "value", "( q ) polynomial 1"),
    ("Number of Parameters in B(q) (nb)", "Number of Parameters in B(q) (nb)", "Number of estimated parameters in the B", "value", "( q ) polynomial 1"),
    ("Number of Parameters in C(q) (nc)", "Number of Parameters in C(q) (nc)", "Number of estimated parameters in the C", "value", "( q ) polynomial 1"),
    ("Number of Parameters in D(q) (nd)", "Number of Parameters in D(q) (nd)", "Number of estimated parameters in the D", "value", "( q ) polynomial 1"),
    ("Number of Parameters in F(q) (nf)", "Number of Parameters in F(q) (nf)", "Number of estimated parameters in the F", "value", "( q ) polynomial 1"),
    ("Input Delay (nk)", "Input Delay (nk)", "Input delay", "value", "1"),
    ("Parameter Covariance Matrix", "Parameter Covariance Matrix", "Initial parameter covariance", "value", "1e4"),
    ("Initial A(q)", "Initial A(q)", "Initial values of the A", "value", "( q ) polynomial coefficients [1 eps]"),
    ("Initial B(q)", "Initial B(q)", "Initial values of the B", "value", "( q ) polynomial coefficients [0 eps]"),
    ("Initial C(q)", "Initial C(q)", "Initial values of the C", "value", "( q ) polynomial coefficients [1 eps]"),
    ("Initial D(q)", "Initial D(q)", "Initial values of the D", "value", "( q ) polynomial coefficients [1 eps]"),
    ("Initial F(q)", "Initial F(q)", "Initial values of the F", "value", "( q ) polynomial coefficients [1 eps]"),
    ("Initial Inputs", "Initial Inputs", "Initial values of the inputs buffer", "value", "0"),
    ("Initial Outputs", "Initial Outputs", "Initial values of the measured outputs buffer", "value", "0"),
    ("Input Processing", "Input Processing", "Choose sample-based or frame-based processing", "choice", "Sample-based"),
    ("Sample Time", "Sample Time", "Block sample time", "value", "–1"),
    ("History", "History", "Choose infinite or finite data history", "choice", "Infinite"),
    ("Window Length", "Window Length", "Window size for finite sliding-window estimation", "value", "200"),
    ("Estimation Method", "Estimation Method", "Recursive estimation algorithm Forgetting", "choice", "Factor"),
    ("Forgetting Factor", "Forgetting Factor", "Discount old data using forgetting factor", "value", "1"),
    ("Process Noise Covariance", "Process Noise Covariance", "Process noise covariance for", "value", "Kalman filter estimation method 1"),
    ("Adaptation Gain", "Adaptation Gain", "Adaptation gain specification for gradient estimation methods", "value", "1"),
    ("Normalization Bias", "Normalization Bias", "Bias for adaptation gain scaling for normalized gradient estimation method", "value", "eps"),
    ("Output estimation error", "Output estimation error", "Add Error outport to block", "toggle", "off"),
    ("Output parameter covariance matrix", "Output parameter covariance matrix", "Add covariance outport to block", "toggle", "off"),
    ("Add enable port", "Add enable port", "Add Enable inport to block", "toggle", "off"),
    ("External reset", "External reset", "Specify trigger for external reset", "choice", "None"),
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
    # Initial Estimate：选择量，按文档取值分支
    _v = _get(values, "Initial Estimate")
    if _v is None:
        parts.append("Source of initial parameter estimates = None")
    elif _same(_v, "None"):
        parts.append("Source of initial parameter estimates = None")
    elif _same(_v, "Internal"):
        parts.append("Source of initial parameter estimates = Internal")
    elif _same(_v, "External"):
        parts.append("Source of initial parameter estimates = External")
    else:
        parts.append("Source of initial parameter estimates = " + _one(_v))
    # Number of Parameters in A(q) (na)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Parameters in A(q) (na)")
    if _v in (None, ''):
        parts.append("Number of estimated parameters in the A = ( q ) polynomial 1")
    else:
        parts.append("Number of estimated parameters in the A = " + _one(_v))
    # Number of Parameters in B(q) (nb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Parameters in B(q) (nb)")
    if _v in (None, ''):
        parts.append("Number of estimated parameters in the B = ( q ) polynomial 1")
    else:
        parts.append("Number of estimated parameters in the B = " + _one(_v))
    # Number of Parameters in C(q) (nc)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Parameters in C(q) (nc)")
    if _v in (None, ''):
        parts.append("Number of estimated parameters in the C = ( q ) polynomial 1")
    else:
        parts.append("Number of estimated parameters in the C = " + _one(_v))
    # Number of Parameters in D(q) (nd)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Parameters in D(q) (nd)")
    if _v in (None, ''):
        parts.append("Number of estimated parameters in the D = ( q ) polynomial 1")
    else:
        parts.append("Number of estimated parameters in the D = " + _one(_v))
    # Number of Parameters in F(q) (nf)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Parameters in F(q) (nf)")
    if _v in (None, ''):
        parts.append("Number of estimated parameters in the F = ( q ) polynomial 1")
    else:
        parts.append("Number of estimated parameters in the F = " + _one(_v))
    # Input Delay (nk)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input Delay (nk)")
    if _v in (None, ''):
        parts.append("Input delay = 1")
    else:
        parts.append("Input delay = " + _one(_v))
    # Parameter Covariance Matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter Covariance Matrix")
    if _v in (None, ''):
        parts.append("Initial parameter covariance = 1e4")
    else:
        parts.append("Initial parameter covariance = " + _one(_v))
    # Initial A(q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial A(q)")
    if _v in (None, ''):
        parts.append("Initial values of the A = ( q ) polynomial coefficients [1 eps]")
    else:
        parts.append("Initial values of the A = " + _one(_v))
    # Initial B(q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial B(q)")
    if _v in (None, ''):
        parts.append("Initial values of the B = ( q ) polynomial coefficients [0 eps]")
    else:
        parts.append("Initial values of the B = " + _one(_v))
    # Initial C(q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial C(q)")
    if _v in (None, ''):
        parts.append("Initial values of the C = ( q ) polynomial coefficients [1 eps]")
    else:
        parts.append("Initial values of the C = " + _one(_v))
    # Initial D(q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial D(q)")
    if _v in (None, ''):
        parts.append("Initial values of the D = ( q ) polynomial coefficients [1 eps]")
    else:
        parts.append("Initial values of the D = " + _one(_v))
    # Initial F(q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial F(q)")
    if _v in (None, ''):
        parts.append("Initial values of the F = ( q ) polynomial coefficients [1 eps]")
    else:
        parts.append("Initial values of the F = " + _one(_v))
    # Initial Inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Inputs")
    if _v in (None, ''):
        parts.append("Initial values of the inputs buffer = 0")
    else:
        parts.append("Initial values of the inputs buffer = " + _one(_v))
    # Initial Outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Outputs")
    if _v in (None, ''):
        parts.append("Initial values of the measured outputs buffer = 0")
    else:
        parts.append("Initial values of the measured outputs buffer = " + _one(_v))
    # Input Processing：选择量，按文档取值分支
    _v = _get(values, "Input Processing")
    if _v is None:
        parts.append("Choose sample-based or frame-based processing = Sample-based")
    elif _same(_v, "Sample-based"):
        parts.append("Choose sample-based or frame-based processing = Sample-based")
    elif _same(_v, "Frame-based"):
        parts.append("Choose sample-based or frame-based processing = Frame-based")
    else:
        parts.append("Choose sample-based or frame-based processing = " + _one(_v))
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v in (None, ''):
        parts.append("Block sample time = –1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # History：选择量，按文档取值分支
    _v = _get(values, "History")
    if _v is None:
        parts.append("Choose infinite or finite data history = Infinite")
    elif _same(_v, "Infinite"):
        parts.append("Choose infinite or finite data history = Infinite")
    elif _same(_v, "Finite"):
        parts.append("Choose infinite or finite data history = Finite")
    else:
        parts.append("Choose infinite or finite data history = " + _one(_v))
    # Window Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window Length")
    if _v in (None, ''):
        parts.append("Window size for finite sliding-window estimation = 200")
    else:
        parts.append("Window size for finite sliding-window estimation = " + _one(_v))
    # Estimation Method：选择量，按文档取值分支
    _v = _get(values, "Estimation Method")
    if _v is None:
        parts.append("Recursive estimation algorithm Forgetting = Factor")
    elif _same(_v, "Factor"):
        parts.append("Recursive estimation algorithm Forgetting = Factor")
    elif _same(_v, "Kalman Filter"):
        parts.append("Recursive estimation algorithm Forgetting = Kalman Filter")
    elif _same(_v, "Normalized Gradient"):
        parts.append("Recursive estimation algorithm Forgetting = Normalized Gradient")
    elif _same(_v, "Gradient"):
        parts.append("Recursive estimation algorithm Forgetting = Gradient")
    else:
        parts.append("Recursive estimation algorithm Forgetting = " + _one(_v))
    # Forgetting Factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting Factor")
    if _v in (None, ''):
        parts.append("Discount old data using forgetting factor = 1")
    else:
        parts.append("Discount old data using forgetting factor = " + _one(_v))
    # Process Noise Covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Process Noise Covariance")
    if _v in (None, ''):
        parts.append("Process noise covariance for = Kalman filter estimation method 1")
    else:
        parts.append("Process noise covariance for = " + _one(_v))
    # Adaptation Gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptation Gain")
    if _v in (None, ''):
        parts.append("Adaptation gain specification for gradient estimation methods = 1")
    else:
        parts.append("Adaptation gain specification for gradient estimation methods = " + _one(_v))
    # Normalization Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalization Bias")
    if _v in (None, ''):
        parts.append("Bias for adaptation gain scaling for normalized gradient estimation method = eps")
    else:
        parts.append("Bias for adaptation gain scaling for normalized gradient estimation method = " + _one(_v))
    # Output estimation error：开关量，if/else 分支
    _v = _get(values, "Output estimation error")
    if _v is None:
        parts.append("Add Error outport to block = off")
    elif _on(_v):
        parts.append("Add Error outport to block = on")
    else:
        parts.append("Add Error outport to block = off")
    # Output parameter covariance matrix：开关量，if/else 分支
    _v = _get(values, "Output parameter covariance matrix")
    if _v is None:
        parts.append("Add covariance outport to block = off")
    elif _on(_v):
        parts.append("Add covariance outport to block = on")
    else:
        parts.append("Add covariance outport to block = off")
    # Add enable port：开关量，if/else 分支
    _v = _get(values, "Add enable port")
    if _v is None:
        parts.append("Add Enable inport to block = off")
    elif _on(_v):
        parts.append("Add Enable inport to block = on")
    else:
        parts.append("Add Enable inport to block = off")
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("Specify trigger for external reset = None")
    elif _same(_v, "None"):
        parts.append("Specify trigger for external reset = None")
    elif _same(_v, "Rising"):
        parts.append("Specify trigger for external reset = Rising")
    elif _same(_v, "Falling"):
        parts.append("Specify trigger for external reset = Falling")
    elif _same(_v, "Either"):
        parts.append("Specify trigger for external reset = Either")
    elif _same(_v, "Level"):
        parts.append("Specify trigger for external reset = Level")
    elif _same(_v, "Level hold"):
        parts.append("Specify trigger for external reset = Level hold")
    else:
        parts.append("Specify trigger for external reset = " + _one(_v))

