# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Linear Analysis Plots/Linear_Step_Response_Plot.md
"""块描述：Checks_LinearStepResponse（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Checks_LinearStepResponse"
TITLE = "Linear Step Response Plot"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Linear Analysis Plots/Linear_Step_Response_Plot.md",
    "Simulink Control Design/Model Verification/Check_Linear_Step_Response_Characteristics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Step response of linear system computed from nonlinear Simulink model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Linear Step Response Plot and Check Linear Step Response Characteristics blocks compute a linear system from a nonlinear Simulink® model and plot the step response of the linear system during simulation."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Trigger", "input", "External trigger signal scalar"),
    ("z –1", "output", "Assertion signal 1 | 0"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show Plot", "Show Plot", "Open plot button", "action", None),
    ("Show plot on block open", "Show plot on block open", "Open plot when opening block", "toggle", "off"),
    ("Response Optimization", "Response Optimization", "Open Response Optimizer button", "action", None),
    ("Linearization inputs/outputs", "Linearization inputs/outputs", "Specify portion of model to linearize linear analysis points", "value", None),
    ("Enable regular expression", "Enable regular expression", "Enable signal searching using regular expressions", "toggle", "on"),
    ("Show filtered results as a flat list", "Show filtered results as a flat list", "Display filtered bus signal hierarchy using flat list", "toggle", "off"),
    ("Linearize on", "Linearize on", "When to compute linear model", "choice", "Simulation snapshots"),
    ("Snapshot times", "Snapshot times", "Simulation times at which to compute linear model", "value", "0"),
    ("Trigger type", "Trigger type", "Type of external trigger to detect", "choice", "Rising edge"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Enable zero-crossing detection", "toggle", "on"),
    ("Use exact delays", "Use exact delays", "Use exact delays in linear model", "toggle", "off"),
    ("Linear system sample time", "Linear system sample time", "Sample time of linear system", "value", "'auto'"),
    ("Sample time rate conversion method", "Sample time rate conversion method", "Rate conversion method Zero-Order", "choice", "Hold"),
    ("Prewarp frequency", "Prewarp frequency", "Prewarp frequency for Tustin rate conversion", "value", "'10'"),
    ("Use full block names", "Use full block names", "Use full block path in state, input, and output names", "toggle", "off"),
    ("Use bus signal names", "Use bus signal names", "Use bus signal names in linear system", "toggle", "off"),
    ("Include step response bound in assertion", "Include step response bound in assertion", "Check whether step response violates bounds on characteristics", "toggle", "on"),
    ("Final value", "Final value", "Final value of output signal in response to step input finite real scalar", "value", None),
    ("Rise time", "Rise time", "Upper bound on rise time finite positive scalar", "value", None),
    ("% Rise", "% Rise", "Percentage of final value used for computing rise time positive scalar less than (100 - % Settling)", "value", None),
    ("Settling time", "Settling time", "Upper bound on settling time finite scalar greater than rise time", "value", None),
    ("% Settling", "% Settling", "Percentage of final value used for computing settling range positive scalar less than (100 - % Rise)", "value", None),
    ("% Overshoot", "% Overshoot", "Upper bound on overshoot scalar between 0 and 100", "value", None),
    ("% Undershoot", "% Undershoot", "Upper bound on undershoot scalar between 0 and 100", "value", None),
    ("Save data to workspace", "Save data to workspace", "Save linear systems for further analysis", "toggle", "off"),
    ("Variable name", "Variable name", "Name of data structure for saving linear systems", "value", "sys"),
    ("Save operating points for each linearization", "Save operating points for each linearization", "Save operating points with linearization", "toggle", "off"),
    ("Enable assertion", "Enable assertion", "Enable bound checking", "toggle", "on"),
    ("Simulation callback when assertion fails", "Simulation callback when assertion fails", "Expression to evaluate when bounds are violated", "value", "''"),
    ("Stop simulation when assertion fails", "Stop simulation when assertion fails", "Stop simulation when bounds are violated", "toggle", "off"),
    ("Output assertion signal", "Output assertion signal", "Add assertion output port", "toggle", "off"),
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
    # Show Plot：按钮型，只有帮助说明
    parts.append("Open plot")
    # Show plot on block open：开关量，if/else 分支
    _v = _get(values, "Show plot on block open")
    if _v is None:
        parts.append("Open plot when opening block = off")
    elif _on(_v):
        parts.append("Open plot when opening block = on")
    else:
        parts.append("Open plot when opening block = off")
    # Response Optimization：按钮型，只有帮助说明
    parts.append("Open Response Optimizer")
    # Linearization inputs/outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Linearization inputs/outputs")
    if _v not in (None, ''):
        parts.append("Specify portion of model to linearize linear analysis points = " + _one(_v))
    # Enable regular expression：开关量，if/else 分支
    _v = _get(values, "Enable regular expression")
    if _v is None:
        parts.append("Enable signal searching using regular expressions = on")
    elif _on(_v):
        parts.append("Enable signal searching using regular expressions = on")
    else:
        parts.append("Enable signal searching using regular expressions = off")
    # Show filtered results as a flat list：开关量，if/else 分支
    _v = _get(values, "Show filtered results as a flat list")
    if _v is None:
        parts.append("Display filtered bus signal hierarchy using flat list = off")
    elif _on(_v):
        parts.append("Display filtered bus signal hierarchy using flat list = on")
    else:
        parts.append("Display filtered bus signal hierarchy using flat list = off")
    # Linearize on：选择量，按文档取值分支
    _v = _get(values, "Linearize on")
    if _v is None:
        parts.append("When to compute linear model = Simulation snapshots")
    elif _same(_v, "Simulation snapshots"):
        parts.append("When to compute linear model = Simulation snapshots")
    elif _same(_v, "External trigger"):
        parts.append("When to compute linear model = External trigger")
    else:
        parts.append("When to compute linear model = " + _one(_v))
    # Snapshot times：要填值或数据，取实例值或占位符
    _v = _get(values, "Snapshot times")
    if _v in (None, ''):
        parts.append("Simulation times at which to compute linear model = 0")
    else:
        parts.append("Simulation times at which to compute linear model = " + _one(_v))
    # Trigger type：选择量，按文档取值分支
    _v = _get(values, "Trigger type")
    if _v is None:
        parts.append("Type of external trigger to detect = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Type of external trigger to detect = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Type of external trigger to detect = Falling edge")
    else:
        parts.append("Type of external trigger to detect = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Enable zero-crossing detection = on")
    elif _on(_v):
        parts.append("Enable zero-crossing detection = on")
    else:
        parts.append("Enable zero-crossing detection = off")
    # Use exact delays：开关量，if/else 分支
    _v = _get(values, "Use exact delays")
    if _v is None:
        parts.append("Use exact delays in linear model = off")
    elif _on(_v):
        parts.append("Use exact delays in linear model = on")
    else:
        parts.append("Use exact delays in linear model = off")
    # Linear system sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear system sample time")
    if _v in (None, ''):
        parts.append("Sample time of linear system = 'auto'")
    else:
        parts.append("Sample time of linear system = " + _one(_v))
    # Sample time rate conversion method：选择量，按文档取值分支
    _v = _get(values, "Sample time rate conversion method")
    if _v is None:
        parts.append("Rate conversion method Zero-Order = Hold")
    elif _same(_v, "Hold"):
        parts.append("Rate conversion method Zero-Order = Hold")
    elif _same(_v, "Tustin (bilinear)"):
        parts.append("Rate conversion method Zero-Order = Tustin (bilinear)")
    elif _same(_v, "Tustin with Prewarping"):
        parts.append("Rate conversion method Zero-Order = Tustin with Prewarping")
    else:
        parts.append("Rate conversion method Zero-Order = " + _one(_v))
    # Prewarp frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Prewarp frequency")
    if _v in (None, ''):
        parts.append("Prewarp frequency for Tustin rate conversion = '10'")
    else:
        parts.append("Prewarp frequency for Tustin rate conversion = " + _one(_v))
    # Use full block names：开关量，if/else 分支
    _v = _get(values, "Use full block names")
    if _v is None:
        parts.append("Use full block path in state, input, and output names = off")
    elif _on(_v):
        parts.append("Use full block path in state, input, and output names = on")
    else:
        parts.append("Use full block path in state, input, and output names = off")
    # Use bus signal names：开关量，if/else 分支
    _v = _get(values, "Use bus signal names")
    if _v is None:
        parts.append("Use bus signal names in linear system = off")
    elif _on(_v):
        parts.append("Use bus signal names in linear system = on")
    else:
        parts.append("Use bus signal names in linear system = off")
    # Include step response bound in assertion：开关量，if/else 分支
    _v = _get(values, "Include step response bound in assertion")
    if _v is None:
        parts.append("Check whether step response violates bounds on characteristics = on")
    elif _on(_v):
        parts.append("Check whether step response violates bounds on characteristics = on")
    else:
        parts.append("Check whether step response violates bounds on characteristics = off")
    # Final value：要填值或数据，取实例值或占位符
    _v = _get(values, "Final value")
    if _v not in (None, ''):
        parts.append("Final value of output signal in response to step input finite real scalar = " + _one(_v))
    # Rise time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise time")
    if _v not in (None, ''):
        parts.append("Upper bound on rise time finite positive scalar = " + _one(_v))
    # % Rise：要填值或数据，取实例值或占位符
    _v = _get(values, "% Rise")
    if _v not in (None, ''):
        parts.append("Percentage of final value used for computing rise time positive scalar less than (100 - % Settling) = " + _one(_v))
    # Settling time：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time")
    if _v not in (None, ''):
        parts.append("Upper bound on settling time finite scalar greater than rise time = " + _one(_v))
    # % Settling：要填值或数据，取实例值或占位符
    _v = _get(values, "% Settling")
    if _v not in (None, ''):
        parts.append("Percentage of final value used for computing settling range positive scalar less than (100 - % Rise) = " + _one(_v))
    # % Overshoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Overshoot")
    if _v not in (None, ''):
        parts.append("Upper bound on overshoot scalar between 0 and 100 = " + _one(_v))
    # % Undershoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Undershoot")
    if _v not in (None, ''):
        parts.append("Upper bound on undershoot scalar between 0 and 100 = " + _one(_v))
    # Save data to workspace：开关量，if/else 分支
    _v = _get(values, "Save data to workspace")
    if _v is None:
        parts.append("Save linear systems for further analysis = off")
    elif _on(_v):
        parts.append("Save linear systems for further analysis = on")
    else:
        parts.append("Save linear systems for further analysis = off")
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("Name of data structure for saving linear systems = sys")
    else:
        parts.append("Name of data structure for saving linear systems = " + _one(_v))
    # Save operating points for each linearization：开关量，if/else 分支
    _v = _get(values, "Save operating points for each linearization")
    if _v is None:
        parts.append("Save operating points with linearization = off")
    elif _on(_v):
        parts.append("Save operating points with linearization = on")
    else:
        parts.append("Save operating points with linearization = off")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("Enable bound checking = on")
    elif _on(_v):
        parts.append("Enable bound checking = on")
    else:
        parts.append("Enable bound checking = off")
    # Simulation callback when assertion fails：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation callback when assertion fails")
    if _v in (None, ''):
        parts.append("Expression to evaluate when bounds are violated = ''")
    else:
        parts.append("Expression to evaluate when bounds are violated = " + _one(_v))
    # Stop simulation when assertion fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when assertion fails")
    if _v is None:
        parts.append("Stop simulation when bounds are violated = off")
    elif _on(_v):
        parts.append("Stop simulation when bounds are violated = on")
    else:
        parts.append("Stop simulation when bounds are violated = off")
    # Output assertion signal：开关量，if/else 分支
    _v = _get(values, "Output assertion signal")
    if _v is None:
        parts.append("Add assertion output port = off")
    elif _on(_v):
        parts.append("Add assertion output port = on")
    else:
        parts.append("Add assertion output port = off")

