# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Control System Toolbox/State Estimation/Particle_Filter.md
"""块描述：Particle Filter（Control System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Particle Filter"
TITLE = "Particle Filter"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Control System Toolbox/State Estimation/Particle_Filter.md",
    "System Identification Toolbox/Estimators/Particle_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate states of discrete-time nonlinear system using particle filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Particle Filter block estimates the states of a discrete-time nonlinear system using the discrete-time particle filter algorithm. Consider a plant with states x, input u, output m, process noise w, and measurement y."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("y1,y2,y3,y4,y5", "input", "Measured system outputs vector"),
    ("StateTransitionFcnInputs", "input", "Optional input argument to state transition function scalar | vector | matrix"),
    ("MeasurementLikelihoodFcn1Inputs,...,MeasurementLikelihoodFcn5Inputs", "input", "Optional input argument to each measurement likelihood function scalar | vector | matrix"),
    ("Enable1,Enable2,Enable3,Enable4,Enable5", "input", "Enable correction of estimated states when measured data is available scalar"),
    ("xhat", "output", "Estimated states vector"),
    ("P", "output", "State estimation error covariance matrix"),
    ("Particles", "output", "Particle values used for state estimation array"),
    ("Weights", "output", "Particle weights used for state estimation vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "Function", "State transition function name", "choice", "'vdpParticleFilterStateFcn'"),
    ("Number of Particles", "Number of Particles", "Number of particles used in the filter", "value", "1000"),
    ("Distribution", "Distribution", "Initial distribution of particles", "choice", "'Gaussian'"),
    ("Mean", "Mean", "Initial mean value of particles", "value", "[0;0]"),
    ("Covariance", "Covariance", "Initial covariance of particles", "value", "1"),
    ("Circular Variables", "Circular Variables", "Circular variables used for state estimation", "value", "0"),
    ("State Orientation", "State Orientation", "Orientation of input system states", "choice", "'column'"),
    ("State bounds", "State bounds", "Initial bounds on system states", "value", "[-3 3;-3 3]"),
    ("Particles", "Particles", "Custom particle distribution for state estimation", "value", "[]"),
    ("Weights", "Weights", "Custom particle weight values for state estimation", "value", "[]"),
    ("Add Enable Port", "Add Enable Port", "Enable correction of estimated states only when measured data is available", "toggle", "off"),
    ("Resampling method", "Resampling method", "Method used for particle resampling", "choice", "'Multinomial'"),
    ("Trigger method", "Trigger method", "Method to determine when resampling occurs", "choice", "'Ratio'"),
    ("Minimum effective particle ratio", "Minimum effective particle ratio", "Minimum desired ratio of the effective number of particles to the total number of particles", "value", "0.5"),
    ("Sampling Interval", "Sampling Interval", "Fixed interval between resampling", "value", "1"),
    ("Randomness", "Randomness", "Whether the random numbers are repeatable", "choice", "'Repeatable'"),
    ("Seed", "Seed", "Seed value for repeatable random numbers", "value", "0"),
    ("Data type", "Data type", "Data type for block parameters", "choice", "double"),
    ("Sample time", "Sample time", "Block sample time", "value", "1"),
    ("State Estimation Method", "State Estimation Method", "Method used for extracting a state estimate from particles", "choice", "'Mean'"),
    ("Output all particles", "Output all particles", "Output all particles", "choice", "'off'"),
    ("Output weights", "Output weights", "Output particle weights", "choice", "'off'"),
    ("Output state estimation error covariance", "Output state estimation error covariance", "Output state estimation error covariance", "choice", "'off'"),
    ("Use the current measurements to improve state estimates", "Use the current measurements to improve state estimates", "Option to use current measurements for state estimation", "choice", "'on'"),
    ("Enable multirate operation", "Enable multirate operation", "Enable specification of different sample times for state transition and measurement likelihood functions", "choice", "'off'"),
    ("Sample times", "Sample times", "State transition and measurement likelihood function sample times positive scalar", "value", None),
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
        parts.append("State transition function name = 'vdpParticleFilterStateFcn'")
    elif _same(_v, "'vdpParticleFilterStateFcn'"):
        parts.append("State transition function name = 'vdpParticleFilterStateFcn'")
    elif _same(_v, "function name"):
        parts.append("State transition function name = function name")
    else:
        parts.append("State transition function name = " + _one(_v))
    # Number of Particles：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Particles")
    if _v in (None, ''):
        parts.append("Number of particles used in the filter = 1000")
    else:
        parts.append("Number of particles used in the filter = " + _one(_v))
    # Distribution：选择量，按文档取值分支
    _v = _get(values, "Distribution")
    if _v is None:
        parts.append("Initial distribution of particles = 'Gaussian'")
    elif _same(_v, "'Gaussian'"):
        parts.append("Initial distribution of particles = 'Gaussian'")
    elif _same(_v, "'Uniform'"):
        parts.append("Initial distribution of particles = 'Uniform'")
    elif _same(_v, "'Custom'"):
        parts.append("Initial distribution of particles = 'Custom'")
    else:
        parts.append("Initial distribution of particles = " + _one(_v))
    # Mean：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean")
    if _v in (None, ''):
        parts.append("Initial mean value of particles = [0;0]")
    else:
        parts.append("Initial mean value of particles = " + _one(_v))
    # Covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Covariance")
    if _v in (None, ''):
        parts.append("Initial covariance of particles = 1")
    else:
        parts.append("Initial covariance of particles = " + _one(_v))
    # Circular Variables：要填值或数据，取实例值或占位符
    _v = _get(values, "Circular Variables")
    if _v in (None, ''):
        parts.append("Circular variables used for state estimation = 0")
    else:
        parts.append("Circular variables used for state estimation = " + _one(_v))
    # State Orientation：选择量，按文档取值分支
    _v = _get(values, "State Orientation")
    if _v is None:
        parts.append("Orientation of input system states = 'column'")
    elif _same(_v, "'column'"):
        parts.append("Orientation of input system states = 'column'")
    elif _same(_v, "'row'"):
        parts.append("Orientation of input system states = 'row'")
    else:
        parts.append("Orientation of input system states = " + _one(_v))
    # State bounds：要填值或数据，取实例值或占位符
    _v = _get(values, "State bounds")
    if _v in (None, ''):
        parts.append("Initial bounds on system states = [-3 3;-3 3]")
    else:
        parts.append("Initial bounds on system states = " + _one(_v))
    # Particles：要填值或数据，取实例值或占位符
    _v = _get(values, "Particles")
    if _v in (None, ''):
        parts.append("Custom particle distribution for state estimation = []")
    else:
        parts.append("Custom particle distribution for state estimation = " + _one(_v))
    # Weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Weights")
    if _v in (None, ''):
        parts.append("Custom particle weight values for state estimation = []")
    else:
        parts.append("Custom particle weight values for state estimation = " + _one(_v))
    # Add Enable Port：开关量，if/else 分支
    _v = _get(values, "Add Enable Port")
    if _v is None:
        parts.append("Enable correction of estimated states only when measured data is available = off")
    elif _on(_v):
        parts.append("Enable correction of estimated states only when measured data is available = on")
    else:
        parts.append("Enable correction of estimated states only when measured data is available = off")
    # Resampling method：选择量，按文档取值分支
    _v = _get(values, "Resampling method")
    if _v is None:
        parts.append("Method used for particle resampling = 'Multinomial'")
    elif _same(_v, "'Multinomial'"):
        parts.append("Method used for particle resampling = 'Multinomial'")
    elif _same(_v, "'Systemic'"):
        parts.append("Method used for particle resampling = 'Systemic'")
    elif _same(_v, "'Stratified'"):
        parts.append("Method used for particle resampling = 'Stratified'")
    else:
        parts.append("Method used for particle resampling = " + _one(_v))
    # Trigger method：选择量，按文档取值分支
    _v = _get(values, "Trigger method")
    if _v is None:
        parts.append("Method to determine when resampling occurs = 'Ratio'")
    elif _same(_v, "'Ratio'"):
        parts.append("Method to determine when resampling occurs = 'Ratio'")
    elif _same(_v, "'Interval'"):
        parts.append("Method to determine when resampling occurs = 'Interval'")
    else:
        parts.append("Method to determine when resampling occurs = " + _one(_v))
    # Minimum effective particle ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum effective particle ratio")
    if _v in (None, ''):
        parts.append("Minimum desired ratio of the effective number of particles to the total number of particles = 0.5")
    else:
        parts.append("Minimum desired ratio of the effective number of particles to the total number of particles = " + _one(_v))
    # Sampling Interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampling Interval")
    if _v in (None, ''):
        parts.append("Fixed interval between resampling = 1")
    else:
        parts.append("Fixed interval between resampling = " + _one(_v))
    # Randomness：选择量，按文档取值分支
    _v = _get(values, "Randomness")
    if _v is None:
        parts.append("Whether the random numbers are repeatable = 'Repeatable'")
    elif _same(_v, "'Repeatable'"):
        parts.append("Whether the random numbers are repeatable = 'Repeatable'")
    elif _same(_v, "'Not repeatable'"):
        parts.append("Whether the random numbers are repeatable = 'Not repeatable'")
    else:
        parts.append("Whether the random numbers are repeatable = " + _one(_v))
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("Seed value for repeatable random numbers = 0")
    else:
        parts.append("Seed value for repeatable random numbers = " + _one(_v))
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
    # State Estimation Method：选择量，按文档取值分支
    _v = _get(values, "State Estimation Method")
    if _v is None:
        parts.append("Method used for extracting a state estimate from particles = 'Mean'")
    elif _same(_v, "'Mean'"):
        parts.append("Method used for extracting a state estimate from particles = 'Mean'")
    elif _same(_v, "'MaxWeight'"):
        parts.append("Method used for extracting a state estimate from particles = 'MaxWeight'")
    elif _same(_v, "'None'"):
        parts.append("Method used for extracting a state estimate from particles = 'None'")
    else:
        parts.append("Method used for extracting a state estimate from particles = " + _one(_v))
    # Output all particles：选择量，按文档取值分支
    _v = _get(values, "Output all particles")
    if _v is None:
        parts.append("Output all particles = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Output all particles = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Output all particles = 'on'")
    else:
        parts.append("Output all particles = " + _one(_v))
    # Output weights：选择量，按文档取值分支
    _v = _get(values, "Output weights")
    if _v is None:
        parts.append("Output particle weights = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Output particle weights = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Output particle weights = 'on'")
    else:
        parts.append("Output particle weights = " + _one(_v))
    # Output state estimation error covariance：选择量，按文档取值分支
    _v = _get(values, "Output state estimation error covariance")
    if _v is None:
        parts.append("Output state estimation error covariance = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Output state estimation error covariance = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Output state estimation error covariance = 'on'")
    else:
        parts.append("Output state estimation error covariance = " + _one(_v))
    # Use the current measurements to improve state estimates：选择量，按文档取值分支
    _v = _get(values, "Use the current measurements to improve state estimates")
    if _v is None:
        parts.append("Option to use current measurements for state estimation = 'on'")
    elif _same(_v, "'on'"):
        parts.append("Option to use current measurements for state estimation = 'on'")
    elif _same(_v, "'off'"):
        parts.append("Option to use current measurements for state estimation = 'off'")
    else:
        parts.append("Option to use current measurements for state estimation = " + _one(_v))
    # Enable multirate operation：选择量，按文档取值分支
    _v = _get(values, "Enable multirate operation")
    if _v is None:
        parts.append("Enable specification of different sample times for state transition and measurement likelihood functions = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Enable specification of different sample times for state transition and measurement likelihood functions = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Enable specification of different sample times for state transition and measurement likelihood functions = 'on'")
    else:
        parts.append("Enable specification of different sample times for state transition and measurement likelihood functions = " + _one(_v))
    # Sample times：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample times")
    if _v not in (None, ''):
        parts.append("State transition and measurement likelihood function sample times positive scalar = " + _one(_v))

