# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Adaptive Control/Model_Reference_Adaptive_Control.md
"""块描述：Model Reference Adaptive Control（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Model Reference Adaptive Control"
TITLE = "Model Reference Adaptive Control"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Adaptive Control/Model_Reference_Adaptive_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute control actions to make controlled system track reference model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Model Reference Adaptive Control block computes control actions to make an uncertain controlled system track the behavior of a given reference plant model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("r", "input", "Reference signal scalar signal | vector signal"),
    ("state", "input", "Controlled system state vector signal"),
    ("phi", "input", "Disturbance model features vector signal | matrix signal"),
    ("u", "output", "Control input scalar signal | matrix signal"),
    ("u_ad", "output", "Disturbance and uncertainty estimate scalar signal | matrix signal"),
    ("Ahat", "output", "Estimator state matrix matrix signal"),
    ("Bhat", "output", "Estimator control effective matrix vector signal | matrix signal"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("A", "A", "Nominal model state matrix", "value", "0"),
    ("B", "B", "Nominal model control effective matrix", "value", "1"),
    ("Am", "Am", "Reference model state matrix", "value", "-1"),
    ("Bm", "Bm", "Reference model control effective matrix", "value", "1"),
    ("Ahat", "Ahat", "Estimator plant model state matrix", "value", "0"),
    ("Adapt Ahat", "Adapt Ahat", "Option to adapt estimator plant model state matrix", "toggle", "on"),
    ("Learning rate (gamma_a)", "Learning rate (gamma_a)", "Learning rate for adapting estimator plant model state matrix", "value", "1"),
    ("Use learning modification", "Use learning modification", "Option to enable learning modification for updating the estimator model state matrix", "toggle", "on"),
    ("Bhat", "Bhat", "Estimator plant model control effective matrix", "value", "1"),
    ("Adapt Bhat", "Adapt Bhat", "Option to adapt estimator plant model control effective matrix", "toggle", "on"),
    ("Learning rate (gamma_b)", "Learning rate (gamma_b)", "Learning rate for adapting estimator plant model control effective matrix", "value", "1"),
    ("Specify estimator feedback gain", "Specify estimator feedback gain", "Option to enable specification of estimator feedback gain", "toggle", "off"),
    ("Estimator feedback gain", "Estimator feedback gain", "Estimator feedback gain", "value", "-1"),
    ("Output estimated parameters", "Output estimated parameters", "Option to output estimator state and control effective matrices", "toggle", "off"),
    ("Feedback gains", "Feedback gains", "Feedback gains for model matching", "value", "0"),
    ("Adapt feedback gains", "Adapt feedback gains", "Option to adapt feedback gains", "toggle", "on"),
    ("Learning rate (gamma_x)", "Learning rate (gamma_x)", "Learning rate for adapting feedback gains", "value", "1"),
    ("Feedforward gains", "Feedforward gains", "Feedforward gains for model matching", "value", "0"),
    ("Adapt feedforward gains", "Adapt feedforward gains", "Option to adapt feedforward gains", "toggle", "on"),
    ("Learning rate (gamma_r)", "Learning rate (gamma_r)", "Learning rate for adapting feedforward gains", "value", "1"),
    ("Enable disturbance adaptation", "Enable disturbance adaptation", "Option to enable adaptation to system disturbances and uncertainties", "toggle", "on"),
    ("Learning rate (gamma_w)", "Learning rate (gamma_w)", "Learning rate for adapting disturbance model parameters", "value", "1"),
    ("Channel learning rate (Q)", "Channel learning rate (Q)", "Channel learning rate used for the", "value", "Lyapunov solution 1"),
    ("Feature type", "Feature type", "Disturbance model feature type", "choice", "State"),
    ("Number of RBF centers", "Number of RBF centers", "Number of radial basis function centers for disturbance model", "value", "20"),
    ("Centers min", "Centers min", "Lower limit for radial basis function centers", "value", "-1"),
    ("Centers max", "Centers max", "Upper limit for radial basis function centers", "value", "1"),
    ("Bandwidth", "Bandwidth", "Radial basis function standard deviation", "value", "5"),
    ("Number of neurons in hidden layer", "Number of neurons in hidden layer", "Number of neurons", "value", "10"),
    ("Hidden layer learning rate (gamma_v)", "Hidden layer learning rate (gamma_v)", "Learning rate for updating neural network weights", "value", "0.1"),
    ("Output disturbance/uncertancy estimate", "Output disturbance/uncertancy estimate", "Option to output disturbance and uncertainty estimate", "toggle", "on"),
    ("Modification Methods", "Modification Methods", "Modification method for updating parameters", "choice", "None"),
    ("Sigma", "Sigma", "Momentum weight for parameter updates", "value", "0.1"),
    ("Use discrete-time integration in adaptation", "Use discrete-time integration in adaptation", "Use discrete-time integration in adaptation", "toggle", "off"),
    ("Sample time", "Sample time", "Sample time", "value", "0.05"),
    ("Integration method", "Integration method", "Discrete integration method Forward", "choice", "Euler"),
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
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v in (None, ''):
        parts.append("Nominal model state matrix = 0")
    else:
        parts.append("Nominal model state matrix = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v in (None, ''):
        parts.append("Nominal model control effective matrix = 1")
    else:
        parts.append("Nominal model control effective matrix = " + _one(_v))
    # Am：要填值或数据，取实例值或占位符
    _v = _get(values, "Am")
    if _v in (None, ''):
        parts.append("Reference model state matrix = -1")
    else:
        parts.append("Reference model state matrix = " + _one(_v))
    # Bm：要填值或数据，取实例值或占位符
    _v = _get(values, "Bm")
    if _v in (None, ''):
        parts.append("Reference model control effective matrix = 1")
    else:
        parts.append("Reference model control effective matrix = " + _one(_v))
    # Ahat：要填值或数据，取实例值或占位符
    _v = _get(values, "Ahat")
    if _v in (None, ''):
        parts.append("Estimator plant model state matrix = 0")
    else:
        parts.append("Estimator plant model state matrix = " + _one(_v))
    # Adapt Ahat：开关量，if/else 分支
    _v = _get(values, "Adapt Ahat")
    if _v is None:
        parts.append("Option to adapt estimator plant model state matrix = on")
    elif _on(_v):
        parts.append("Option to adapt estimator plant model state matrix = on")
    else:
        parts.append("Option to adapt estimator plant model state matrix = off")
    # Learning rate (gamma_a)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_a)")
    if _v in (None, ''):
        parts.append("Learning rate for adapting estimator plant model state matrix = 1")
    else:
        parts.append("Learning rate for adapting estimator plant model state matrix = " + _one(_v))
    # Use learning modification：开关量，if/else 分支
    _v = _get(values, "Use learning modification")
    if _v is None:
        parts.append("Option to enable learning modification for updating the estimator model state matrix = on")
    elif _on(_v):
        parts.append("Option to enable learning modification for updating the estimator model state matrix = on")
    else:
        parts.append("Option to enable learning modification for updating the estimator model state matrix = off")
    # Bhat：要填值或数据，取实例值或占位符
    _v = _get(values, "Bhat")
    if _v in (None, ''):
        parts.append("Estimator plant model control effective matrix = 1")
    else:
        parts.append("Estimator plant model control effective matrix = " + _one(_v))
    # Adapt Bhat：开关量，if/else 分支
    _v = _get(values, "Adapt Bhat")
    if _v is None:
        parts.append("Option to adapt estimator plant model control effective matrix = on")
    elif _on(_v):
        parts.append("Option to adapt estimator plant model control effective matrix = on")
    else:
        parts.append("Option to adapt estimator plant model control effective matrix = off")
    # Learning rate (gamma_b)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_b)")
    if _v in (None, ''):
        parts.append("Learning rate for adapting estimator plant model control effective matrix = 1")
    else:
        parts.append("Learning rate for adapting estimator plant model control effective matrix = " + _one(_v))
    # Specify estimator feedback gain：开关量，if/else 分支
    _v = _get(values, "Specify estimator feedback gain")
    if _v is None:
        parts.append("Option to enable specification of estimator feedback gain = off")
    elif _on(_v):
        parts.append("Option to enable specification of estimator feedback gain = on")
    else:
        parts.append("Option to enable specification of estimator feedback gain = off")
    # Estimator feedback gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Estimator feedback gain")
    if _v in (None, ''):
        parts.append("Estimator feedback gain = -1")
    else:
        parts.append("Estimator feedback gain = " + _one(_v))
    # Output estimated parameters：开关量，if/else 分支
    _v = _get(values, "Output estimated parameters")
    if _v is None:
        parts.append("Option to output estimator state and control effective matrices = off")
    elif _on(_v):
        parts.append("Option to output estimator state and control effective matrices = on")
    else:
        parts.append("Option to output estimator state and control effective matrices = off")
    # Feedback gains：要填值或数据，取实例值或占位符
    _v = _get(values, "Feedback gains")
    if _v in (None, ''):
        parts.append("Feedback gains for model matching = 0")
    else:
        parts.append("Feedback gains for model matching = " + _one(_v))
    # Adapt feedback gains：开关量，if/else 分支
    _v = _get(values, "Adapt feedback gains")
    if _v is None:
        parts.append("Option to adapt feedback gains = on")
    elif _on(_v):
        parts.append("Option to adapt feedback gains = on")
    else:
        parts.append("Option to adapt feedback gains = off")
    # Learning rate (gamma_x)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_x)")
    if _v in (None, ''):
        parts.append("Learning rate for adapting feedback gains = 1")
    else:
        parts.append("Learning rate for adapting feedback gains = " + _one(_v))
    # Feedforward gains：要填值或数据，取实例值或占位符
    _v = _get(values, "Feedforward gains")
    if _v in (None, ''):
        parts.append("Feedforward gains for model matching = 0")
    else:
        parts.append("Feedforward gains for model matching = " + _one(_v))
    # Adapt feedforward gains：开关量，if/else 分支
    _v = _get(values, "Adapt feedforward gains")
    if _v is None:
        parts.append("Option to adapt feedforward gains = on")
    elif _on(_v):
        parts.append("Option to adapt feedforward gains = on")
    else:
        parts.append("Option to adapt feedforward gains = off")
    # Learning rate (gamma_r)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_r)")
    if _v in (None, ''):
        parts.append("Learning rate for adapting feedforward gains = 1")
    else:
        parts.append("Learning rate for adapting feedforward gains = " + _one(_v))
    # Enable disturbance adaptation：开关量，if/else 分支
    _v = _get(values, "Enable disturbance adaptation")
    if _v is None:
        parts.append("Option to enable adaptation to system disturbances and uncertainties = on")
    elif _on(_v):
        parts.append("Option to enable adaptation to system disturbances and uncertainties = on")
    else:
        parts.append("Option to enable adaptation to system disturbances and uncertainties = off")
    # Learning rate (gamma_w)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_w)")
    if _v in (None, ''):
        parts.append("Learning rate for adapting disturbance model parameters = 1")
    else:
        parts.append("Learning rate for adapting disturbance model parameters = " + _one(_v))
    # Channel learning rate (Q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Channel learning rate (Q)")
    if _v in (None, ''):
        parts.append("Channel learning rate used for the = Lyapunov solution 1")
    else:
        parts.append("Channel learning rate used for the = " + _one(_v))
    # Feature type：选择量，按文档取值分支
    _v = _get(values, "Feature type")
    if _v is None:
        parts.append("Disturbance model feature type = State")
    elif _same(_v, "State"):
        parts.append("Disturbance model feature type = State")
    elif _same(_v, "Radial Basis Function"):
        parts.append("Disturbance model feature type = Radial Basis Function")
    elif _same(_v, "Single Hidden Layer Network"):
        parts.append("Disturbance model feature type = Single Hidden Layer Network")
    elif _same(_v, "Use External Source for Feature"):
        parts.append("Disturbance model feature type = Use External Source for Feature")
    else:
        parts.append("Disturbance model feature type = " + _one(_v))
    # Number of RBF centers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of RBF centers")
    if _v in (None, ''):
        parts.append("Number of radial basis function centers for disturbance model = 20")
    else:
        parts.append("Number of radial basis function centers for disturbance model = " + _one(_v))
    # Centers min：要填值或数据，取实例值或占位符
    _v = _get(values, "Centers min")
    if _v in (None, ''):
        parts.append("Lower limit for radial basis function centers = -1")
    else:
        parts.append("Lower limit for radial basis function centers = " + _one(_v))
    # Centers max：要填值或数据，取实例值或占位符
    _v = _get(values, "Centers max")
    if _v in (None, ''):
        parts.append("Upper limit for radial basis function centers = 1")
    else:
        parts.append("Upper limit for radial basis function centers = " + _one(_v))
    # Bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth")
    if _v in (None, ''):
        parts.append("Radial basis function standard deviation = 5")
    else:
        parts.append("Radial basis function standard deviation = " + _one(_v))
    # Number of neurons in hidden layer：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of neurons in hidden layer")
    if _v in (None, ''):
        parts.append("Number of neurons = 10")
    else:
        parts.append("Number of neurons = " + _one(_v))
    # Hidden layer learning rate (gamma_v)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hidden layer learning rate (gamma_v)")
    if _v in (None, ''):
        parts.append("Learning rate for updating neural network weights = 0.1")
    else:
        parts.append("Learning rate for updating neural network weights = " + _one(_v))
    # Output disturbance/uncertancy estimate：开关量，if/else 分支
    _v = _get(values, "Output disturbance/uncertancy estimate")
    if _v is None:
        parts.append("Option to output disturbance and uncertainty estimate = on")
    elif _on(_v):
        parts.append("Option to output disturbance and uncertainty estimate = on")
    else:
        parts.append("Option to output disturbance and uncertainty estimate = off")
    # Modification Methods：选择量，按文档取值分支
    _v = _get(values, "Modification Methods")
    if _v is None:
        parts.append("Modification method for updating parameters = None")
    elif _same(_v, "None"):
        parts.append("Modification method for updating parameters = None")
    elif _same(_v, "e-Modification"):
        parts.append("Modification method for updating parameters = e-Modification")
    elif _same(_v, "Sigma Modification"):
        parts.append("Modification method for updating parameters = Sigma Modification")
    else:
        parts.append("Modification method for updating parameters = " + _one(_v))
    # Sigma：要填值或数据，取实例值或占位符
    _v = _get(values, "Sigma")
    if _v in (None, ''):
        parts.append("Momentum weight for parameter updates = 0.1")
    else:
        parts.append("Momentum weight for parameter updates = " + _one(_v))
    # Use discrete-time integration in adaptation：开关量，if/else 分支
    _v = _get(values, "Use discrete-time integration in adaptation")
    if _v is None:
        parts.append("Use discrete-time integration in adaptation = off")
    elif _on(_v):
        parts.append("Use discrete-time integration in adaptation = on")
    else:
        parts.append("Use discrete-time integration in adaptation = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = 0.05")
    else:
        parts.append("Sample time = " + _one(_v))
    # Integration method：选择量，按文档取值分支
    _v = _get(values, "Integration method")
    if _v is None:
        parts.append("Discrete integration method Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Discrete integration method Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Discrete integration method Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Discrete integration method Forward = Trapezoidal")
    else:
        parts.append("Discrete integration method Forward = " + _one(_v))

