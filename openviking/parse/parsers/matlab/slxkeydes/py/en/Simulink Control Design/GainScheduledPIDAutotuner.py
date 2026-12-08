# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Autotuning/Gain_Scheduled_PID_Autotuner.md
"""块描述：GainScheduledPIDAutotuner（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "GainScheduledPIDAutotuner"
TITLE = "Gain-Scheduled PID Autotuner"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Gain_Scheduled_PID_Autotuner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Automatically tune PID gains at multiple operating points"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the new Gain-Scheduled PID Autotuner block from the Autotuning library to automatically tune PID gains at multiple operating points based on plant frequency responses estimated from closed-loop experiment."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Signal from controller scalar"),
    ("y", "input", "Plant output scalar"),
    ("start/stop", "input", "Start and stop the autotuning experiment scalar"),
    ("bandwidth", "input", "Target bandwidth for tuning scalar"),
    ("target PM", "input", "Target phase margin for tuning scalar"),
    ("signal Amp", "input", "Amplitudes of injected perturbation signals scalar | vector"),
    ("scheduling Variable", "input", "Scheduling variable scalar"),
    ("Breakpoints", "input", "Breakpoint data vector"),
    ("Update Trigger", "input", "Trigger control signal scalar"),
    ("u+Δu", "output", "Signal for plant input scalar"),
    ("Δu", "output", "Plant input perturbation scalar"),
    ("pid gains", "output", "Tuned PID coefficients bus"),
    ("estimated PM", "output", "Estimated phase margin with tuned controller scalar"),
    ("frd", "output", "Estimated frequency response vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Controller type", "Controller type", "PID controller actions", "value", "PIDN"),
    ("Form", "Form", "PID controller form", "choice", "Parallel"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Sample time of", "value", "PID controller 0.1"),
    ("Data Type", "Data Type", "Floating point precision", "choice", "double"),
    ("Tune at different sample time", "Tune at different sample time", "Enable tuning at different sample time from PID controller and experiment", "toggle", "off"),
    ("Tuning sample time (sec)", "Tuning sample time (sec)", "Sample time of tuning algorithm", "value", "0.2"),
    ("Integrator method", "Integrator method", "Discrete integration formula for integrator term Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "Discrete integration formula for derivative filter term Forward", "choice", "Euler"),
    ("Target bandwidth (rad/sec)", "Target bandwidth (rad/sec)", "Target crossover frequency of tuned response", "value", "1"),
    ("Target phase margin (degrees)", "Target phase margin (degrees)", "Target minimum phase margin of open-loop response", "value", "60"),
    ("Experiment Mode", "Experiment Mode", "Perturbation signal type", "choice", "Superposition"),
    ("Plant Type", "Plant Type", "Stability of plant", "choice", "Stable"),
    ("Plant Sign", "Plant Sign", "Sign of plant", "value", None),
    ("Signal Amplitudes", "Signal Amplitudes", "Amplitude of perturbations", "value", "1"),
    ("Breakpoints", "Breakpoints", "Gain scheduling breakpoints", "value", "[1 2 3]"),
    ("Use external signal", "Use external signal", "Specify breakpoints from input port", "toggle", "off"),
    ("Number of breakpoints", "Number of breakpoints", "Number of breakpoints", "value", "3"),
    ("Gain index tolerance", "Gain index tolerance", "Gain index tolerance", "value", "1e-3"),
    ("Use y as scheduling variable", "Use y as scheduling variable", "Schedule breakpoints using plant output", "toggle", "on"),
    ("Method of storing gains", "Method of storing gains", "Method of storing gains", "choice", "Internal to block"),
    ("P Gain initial conditions", "P Gain initial conditions", "Proportional gain initial value", "value", "0"),
    ("P Gain Parameter Name", "P Gain Parameter Name", "Proportional gain data name", "choice", "PGain"),
    ("I Gain initial conditions", "I Gain initial conditions", "Integral gain initial value", "value", "0"),
    ("I Gain Parameter Name", "I Gain Parameter Name", "Integral gain data name", "choice", "IGain"),
    ("D Gain initial conditions", "D Gain initial conditions", "Derivative gain initial value", "value", "0"),
    ("D Gain Parameter Name", "D Gain Parameter Name", "Derivative gain data name", "choice", "DGain"),
    ("N Gain initial conditions", "N Gain initial conditions", "Filter gain initial value", "value", "100"),
    ("N Gain Parameter Name", "N Gain Parameter Name", "Filter gain data name", "choice", "NGain"),
    ("Save breakpoints in gain array", "Save breakpoints in gain array", "Save breakpoints along with PID gains", "toggle", "off"),
    ("Method to trigger gain update", "Method to trigger gain update", "Update trigger method Detect change in", "choice", "PID gains"),
    ("Number of samples to delay update", "Number of samples to delay update", "Number of samples to delay update", "value", "1"),
    ("P gain lookup method", "P gain lookup method", "Proportional gain lookup method Interpolation-Use End", "choice", "Values"),
    ("I gain lookup method", "I gain lookup method", "Integral gain lookup method Interpolation-Use End", "choice", "Values"),
    ("D gain lookup method", "D gain lookup method", "Derivative gain lookup method Interpolation-Use End", "choice", "Values"),
    ("N gain lookup method", "N gain lookup method", "Derivative filter gain lookup method Interpolation-Use End", "choice", "Values"),
    ("Saturate to max or min when overflows occur", "Saturate to max or min when overflows occur", "Method of overflow action", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding Output data type", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Output Signal Configuration", "Output Signal Configuration", "Provide control signal plus perturbation or perturbation only control action +", "choice", "perturbation"),
    ("Display Bode plot", "Display Bode plot", "Plot estimated frequency response", "toggle", "off"),
    ("Baseline plant model", "Baseline plant model", "Baseline model for Bode plot", "value", "[]"),
    ("Display gain surface plot", "Display gain surface plot", "Display gain surface plot", "toggle", "off"),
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
    # Controller type：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller type")
    if _v in (None, ''):
        parts.append("PID controller actions = PIDN")
    else:
        parts.append("PID controller actions = " + _one(_v))
    # Form：选择量，按文档取值分支
    _v = _get(values, "Form")
    if _v is None:
        parts.append("PID controller form = Parallel")
    elif _same(_v, "Parallel"):
        parts.append("PID controller form = Parallel")
    elif _same(_v, "Ideal"):
        parts.append("PID controller form = Ideal")
    else:
        parts.append("PID controller form = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Sample time of = PID controller 0.1")
    else:
        parts.append("Sample time of = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("Floating point precision = double")
    elif _same(_v, "double"):
        parts.append("Floating point precision = double")
    elif _same(_v, "single"):
        parts.append("Floating point precision = single")
    else:
        parts.append("Floating point precision = " + _one(_v))
    # Tune at different sample time：开关量，if/else 分支
    _v = _get(values, "Tune at different sample time")
    if _v is None:
        parts.append("Enable tuning at different sample time from PID controller and experiment = off")
    elif _on(_v):
        parts.append("Enable tuning at different sample time from PID controller and experiment = on")
    else:
        parts.append("Enable tuning at different sample time from PID controller and experiment = off")
    # Tuning sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tuning sample time (sec)")
    if _v in (None, ''):
        parts.append("Sample time of tuning algorithm = 0.2")
    else:
        parts.append("Sample time of tuning algorithm = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("Discrete integration formula for integrator term Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Discrete integration formula for integrator term Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Discrete integration formula for integrator term Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Discrete integration formula for integrator term Forward = Trapezoidal")
    else:
        parts.append("Discrete integration formula for integrator term Forward = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("Discrete integration formula for derivative filter term Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Discrete integration formula for derivative filter term Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Discrete integration formula for derivative filter term Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Discrete integration formula for derivative filter term Forward = Trapezoidal")
    else:
        parts.append("Discrete integration formula for derivative filter term Forward = " + _one(_v))
    # Target bandwidth (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target bandwidth (rad/sec)")
    if _v in (None, ''):
        parts.append("Target crossover frequency of tuned response = 1")
    else:
        parts.append("Target crossover frequency of tuned response = " + _one(_v))
    # Target phase margin (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase margin (degrees)")
    if _v in (None, ''):
        parts.append("Target minimum phase margin of open-loop response = 60")
    else:
        parts.append("Target minimum phase margin of open-loop response = " + _one(_v))
    # Experiment Mode：选择量，按文档取值分支
    _v = _get(values, "Experiment Mode")
    if _v is None:
        parts.append("Perturbation signal type = Superposition")
    elif _same(_v, "Superposition"):
        parts.append("Perturbation signal type = Superposition")
    elif _same(_v, "Sinestream"):
        parts.append("Perturbation signal type = Sinestream")
    elif _same(_v, "PRBS"):
        parts.append("Perturbation signal type = PRBS")
    else:
        parts.append("Perturbation signal type = " + _one(_v))
    # Plant Type：选择量，按文档取值分支
    _v = _get(values, "Plant Type")
    if _v is None:
        parts.append("Stability of plant = Stable")
    elif _same(_v, "Stable"):
        parts.append("Stability of plant = Stable")
    elif _same(_v, "Integrating"):
        parts.append("Stability of plant = Integrating")
    else:
        parts.append("Stability of plant = " + _one(_v))
    # Plant Sign：要填值或数据，取实例值或占位符
    _v = _get(values, "Plant Sign")
    if _v not in (None, ''):
        parts.append("Sign of plant = " + _one(_v))
    # Signal Amplitudes：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal Amplitudes")
    if _v in (None, ''):
        parts.append("Amplitude of perturbations = 1")
    else:
        parts.append("Amplitude of perturbations = " + _one(_v))
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("Gain scheduling breakpoints = [1 2 3]")
    else:
        parts.append("Gain scheduling breakpoints = " + _one(_v))
    # Use external signal：开关量，if/else 分支
    _v = _get(values, "Use external signal")
    if _v is None:
        parts.append("Specify breakpoints from input port = off")
    elif _on(_v):
        parts.append("Specify breakpoints from input port = on")
    else:
        parts.append("Specify breakpoints from input port = off")
    # Number of breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of breakpoints")
    if _v in (None, ''):
        parts.append("Number of breakpoints = 3")
    else:
        parts.append("Number of breakpoints = " + _one(_v))
    # Gain index tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain index tolerance")
    if _v in (None, ''):
        parts.append("Gain index tolerance = 1e-3")
    else:
        parts.append("Gain index tolerance = " + _one(_v))
    # Use y as scheduling variable：开关量，if/else 分支
    _v = _get(values, "Use y as scheduling variable")
    if _v is None:
        parts.append("Schedule breakpoints using plant output = on")
    elif _on(_v):
        parts.append("Schedule breakpoints using plant output = on")
    else:
        parts.append("Schedule breakpoints using plant output = off")
    # Method of storing gains：选择量，按文档取值分支
    _v = _get(values, "Method of storing gains")
    if _v is None:
        parts.append("Method of storing gains = Internal to block")
    elif _same(_v, "Internal to block"):
        parts.append("Method of storing gains = Internal to block")
    elif _same(_v, "Data store memory"):
        parts.append("Method of storing gains = Data store memory")
    else:
        parts.append("Method of storing gains = " + _one(_v))
    # P Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "P Gain initial conditions")
    if _v in (None, ''):
        parts.append("Proportional gain initial value = 0")
    else:
        parts.append("Proportional gain initial value = " + _one(_v))
    # P Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "P Gain Parameter Name")
    if _v is None:
        parts.append("Proportional gain data name = PGain")
    elif _same(_v, "PGain"):
        parts.append("Proportional gain data name = PGain")
    elif _same(_v, "string"):
        parts.append("Proportional gain data name = string")
    else:
        parts.append("Proportional gain data name = " + _one(_v))
    # I Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "I Gain initial conditions")
    if _v in (None, ''):
        parts.append("Integral gain initial value = 0")
    else:
        parts.append("Integral gain initial value = " + _one(_v))
    # I Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "I Gain Parameter Name")
    if _v is None:
        parts.append("Integral gain data name = IGain")
    elif _same(_v, "IGain"):
        parts.append("Integral gain data name = IGain")
    elif _same(_v, "string"):
        parts.append("Integral gain data name = string")
    else:
        parts.append("Integral gain data name = " + _one(_v))
    # D Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "D Gain initial conditions")
    if _v in (None, ''):
        parts.append("Derivative gain initial value = 0")
    else:
        parts.append("Derivative gain initial value = " + _one(_v))
    # D Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "D Gain Parameter Name")
    if _v is None:
        parts.append("Derivative gain data name = DGain")
    elif _same(_v, "DGain"):
        parts.append("Derivative gain data name = DGain")
    elif _same(_v, "string"):
        parts.append("Derivative gain data name = string")
    else:
        parts.append("Derivative gain data name = " + _one(_v))
    # N Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "N Gain initial conditions")
    if _v in (None, ''):
        parts.append("Filter gain initial value = 100")
    else:
        parts.append("Filter gain initial value = " + _one(_v))
    # N Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "N Gain Parameter Name")
    if _v is None:
        parts.append("Filter gain data name = NGain")
    elif _same(_v, "NGain"):
        parts.append("Filter gain data name = NGain")
    elif _same(_v, "string"):
        parts.append("Filter gain data name = string")
    else:
        parts.append("Filter gain data name = " + _one(_v))
    # Save breakpoints in gain array：开关量，if/else 分支
    _v = _get(values, "Save breakpoints in gain array")
    if _v is None:
        parts.append("Save breakpoints along with PID gains = off")
    elif _on(_v):
        parts.append("Save breakpoints along with PID gains = on")
    else:
        parts.append("Save breakpoints along with PID gains = off")
    # Method to trigger gain update：选择量，按文档取值分支
    _v = _get(values, "Method to trigger gain update")
    if _v is None:
        parts.append("Update trigger method Detect change in = PID gains")
    elif _same(_v, "PID gains"):
        parts.append("Update trigger method Detect change in = PID gains")
    elif _same(_v, "External trigger"):
        parts.append("Update trigger method Detect change in = External trigger")
    else:
        parts.append("Update trigger method Detect change in = " + _one(_v))
    # Number of samples to delay update：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to delay update")
    if _v in (None, ''):
        parts.append("Number of samples to delay update = 1")
    else:
        parts.append("Number of samples to delay update = " + _one(_v))
    # P gain lookup method：选择量，按文档取值分支
    _v = _get(values, "P gain lookup method")
    if _v is None:
        parts.append("Proportional gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("Proportional gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("Proportional gain lookup method Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("Proportional gain lookup method Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("Proportional gain lookup method Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("Proportional gain lookup method Interpolation-Use End = Use Input Above")
    else:
        parts.append("Proportional gain lookup method Interpolation-Use End = " + _one(_v))
    # I gain lookup method：选择量，按文档取值分支
    _v = _get(values, "I gain lookup method")
    if _v is None:
        parts.append("Integral gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("Integral gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("Integral gain lookup method Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("Integral gain lookup method Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("Integral gain lookup method Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("Integral gain lookup method Interpolation-Use End = Use Input Above")
    else:
        parts.append("Integral gain lookup method Interpolation-Use End = " + _one(_v))
    # D gain lookup method：选择量，按文档取值分支
    _v = _get(values, "D gain lookup method")
    if _v is None:
        parts.append("Derivative gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("Derivative gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("Derivative gain lookup method Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("Derivative gain lookup method Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("Derivative gain lookup method Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("Derivative gain lookup method Interpolation-Use End = Use Input Above")
    else:
        parts.append("Derivative gain lookup method Interpolation-Use End = " + _one(_v))
    # N gain lookup method：选择量，按文档取值分支
    _v = _get(values, "N gain lookup method")
    if _v is None:
        parts.append("Derivative filter gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("Derivative filter gain lookup method Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("Derivative filter gain lookup method Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("Derivative filter gain lookup method Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("Derivative filter gain lookup method Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("Derivative filter gain lookup method Interpolation-Use End = Use Input Above")
    else:
        parts.append("Derivative filter gain lookup method Interpolation-Use End = " + _one(_v))
    # Saturate to max or min when overflows occur：开关量，if/else 分支
    _v = _get(values, "Saturate to max or min when overflows occur")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding Output data type = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Output Signal Configuration：选择量，按文档取值分支
    _v = _get(values, "Output Signal Configuration")
    if _v is None:
        parts.append("Provide control signal plus perturbation or perturbation only control action + = perturbation")
    elif _same(_v, "perturbation"):
        parts.append("Provide control signal plus perturbation or perturbation only control action + = perturbation")
    elif _same(_v, "perturbation only"):
        parts.append("Provide control signal plus perturbation or perturbation only control action + = perturbation only")
    else:
        parts.append("Provide control signal plus perturbation or perturbation only control action + = " + _one(_v))
    # Display Bode plot：开关量，if/else 分支
    _v = _get(values, "Display Bode plot")
    if _v is None:
        parts.append("Plot estimated frequency response = off")
    elif _on(_v):
        parts.append("Plot estimated frequency response = on")
    else:
        parts.append("Plot estimated frequency response = off")
    # Baseline plant model：要填值或数据，取实例值或占位符
    _v = _get(values, "Baseline plant model")
    if _v in (None, ''):
        parts.append("Baseline model for Bode plot = []")
    else:
        parts.append("Baseline model for Bode plot = " + _one(_v))
    # Display gain surface plot：开关量，if/else 分支
    _v = _get(values, "Display gain surface plot")
    if _v is None:
        parts.append("Display gain surface plot = off")
    elif _on(_v):
        parts.append("Display gain surface plot = on")
    else:
        parts.append("Display gain surface plot = off")

