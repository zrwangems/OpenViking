# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Autotuning/Closed_Loop_PID_Autotuner.md
"""块描述：ClosedLoopOnlinePIDTuner（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ClosedLoopOnlinePIDTuner"
TITLE = "Closed-Loop PID Autotuner"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Closed_Loop_PID_Autotuner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Automatically tune PID gains based on plant frequency responses estimated from closed-loop experiment in real time"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Closed-Loop PID Autotuner block lets you tune a PID controller in real time against a physical plant for which you have an initial PID controller that yields a stable loop."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Signal from controller scalar"),
    ("y", "input", "Plant output scalar"),
    ("start/stop", "input", "Start and stop the autotuning experiment scalar"),
    ("bandwidth", "input", "Target bandwidth for tuning scalar"),
    ("target PM", "input", "Target phase margin for tuning scalar"),
    ("signal Amp", "input", "Amplitudes of injected perturbation signals scalar | vector"),
    ("isExpGood", "input", "Disable perturbations and tuning scalar"),
    ("u+Δu", "output", "Signal for plant input scalar"),
    ("Δu", "output", "Plant input perturbation scalar"),
    ("% conv", "output", "Convergence of FRD estimation during experiment scalar"),
    ("pid gains", "output", "Tuned PID coefficients bus"),
    ("estimated PM", "output", "Estimated phase margin with tuned controller scalar"),
    ("frd", "output", "Estimated frequency response vector"),
    ("nominal", "output", "Plant input and output at nominal operating point vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "PID controller actions", "choice", "PI"),
    ("Form", "Form", "PID controller form", "choice", "Parallel"),
    ("Time Domain", "Time Domain", "PID controller time domain", "choice", "discrete-time"),
    ("Controller sample time (sec)", "Controller sample time (sec)", "Sample time of", "value", "PID controller 0.1"),
    ("Tune at different sample time", "Tune at different sample time", "Enable tuning at different sample time from PID controller and experiment", "toggle", "off"),
    ("Tuning sample time (sec)", "Tuning sample time (sec)", "Sample time of tuning algorithm", "value", "0.2"),
    ("Experiment sample time (sec)", "Experiment sample time (sec)", "Sample time for experiment", "value", "0.02"),
    ("Integrator method", "Integrator method", "Discrete integration formula for integrator term Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "Discrete integration formula for derivative filter term Forward", "choice", "Euler"),
    ("Target bandwidth (rad/sec)", "Target bandwidth (rad/sec)", "Target crossover frequency of tuned response", "value", "1"),
    ("Target phase margin (degrees)", "Target phase margin (degrees)", "Target minimum phase margin of open-loop response", "value", "60"),
    ("Experiment Mode", "Experiment Mode", "Perturbation signal type", "choice", "Superposition"),
    ("Plant Type", "Plant Type", "Stability of plant", "choice", "Stable"),
    ("Plant Sign", "Plant Sign", "Sign of plant", "value", None),
    ("Signal Amplitudes", "Signal Amplitudes", "Amplitude of perturbations", "value", "1"),
    ("Reduce memory and avoid task overrun (external mode only)", "Reduce memory and avoid task overrun (external mode only)", "Deploy tuning algorithm only", "toggle", "off"),
    ("Configure block for PLC Coder", "Configure block for PLC Coder", "Configure block for code generation with Simulink PLC Coder", "toggle", "off"),
    ("Output Signal Configuration", "Output Signal Configuration", "Provide control signal plus perturbation or perturbation only control action +", "choice", "perturbation"),
    ("Data Type", "Data Type", "Floating point precision", "choice", "double"),
    ("Clicking \"Update PID Block\" writes tuned gains to the PID block connected to \"u\" port", "Clicking \"Update PID Block\" writes tuned gains to the PID block connected to \"u\" port", "Automatically detect target for writing tuned PID coefficients", "toggle", "on"),
    ("Specify PID block path", "Specify PID block path", "Target PID controller block for writing tuned coefficients", "value", "[]"),
    ("Update PID Block", "Update PID Block", "Write tuned PID gains to target controller block button", "action", None),
    ("Export to MATLAB", "Export to MATLAB", "Send experiment and tuning results to MATLAB ® workspace button", "action", None),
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
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("PID controller actions = PI")
    elif _same(_v, "PI"):
        parts.append("PID controller actions = PI")
    elif _same(_v, "PID"):
        parts.append("PID controller actions = PID")
    elif _same(_v, "PIDF"):
        parts.append("PID controller actions = PIDF")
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
    # Time Domain：选择量，按文档取值分支
    _v = _get(values, "Time Domain")
    if _v is None:
        parts.append("PID controller time domain = discrete-time")
    elif _same(_v, "discrete-time"):
        parts.append("PID controller time domain = discrete-time")
    elif _same(_v, "continuous-time"):
        parts.append("PID controller time domain = continuous-time")
    else:
        parts.append("PID controller time domain = " + _one(_v))
    # Controller sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller sample time (sec)")
    if _v in (None, ''):
        parts.append("Sample time of = PID controller 0.1")
    else:
        parts.append("Sample time of = " + _one(_v))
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
    # Experiment sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Experiment sample time (sec)")
    if _v in (None, ''):
        parts.append("Sample time for experiment = 0.02")
    else:
        parts.append("Sample time for experiment = " + _one(_v))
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
    elif _same(_v, "PRBS (since R2023b)"):
        parts.append("Perturbation signal type = PRBS (since R2023b)")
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
    # Reduce memory and avoid task overrun (external mode only)：开关量，if/else 分支
    _v = _get(values, "Reduce memory and avoid task overrun (external mode only)")
    if _v is None:
        parts.append("Deploy tuning algorithm only = off")
    elif _on(_v):
        parts.append("Deploy tuning algorithm only = on")
    else:
        parts.append("Deploy tuning algorithm only = off")
    # Configure block for PLC Coder：开关量，if/else 分支
    _v = _get(values, "Configure block for PLC Coder")
    if _v is None:
        parts.append("Configure block for code generation with Simulink PLC Coder = off")
    elif _on(_v):
        parts.append("Configure block for code generation with Simulink PLC Coder = on")
    else:
        parts.append("Configure block for code generation with Simulink PLC Coder = off")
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
    # Clicking "Update PID Block" writes tuned gains to the PID block connected to "u" port：开关量，if/else 分支
    _v = _get(values, "Clicking \"Update PID Block\" writes tuned gains to the PID block connected to \"u\" port")
    if _v is None:
        parts.append("Automatically detect target for writing tuned PID coefficients = on")
    elif _on(_v):
        parts.append("Automatically detect target for writing tuned PID coefficients = on")
    else:
        parts.append("Automatically detect target for writing tuned PID coefficients = off")
    # Specify PID block path：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify PID block path")
    if _v in (None, ''):
        parts.append("Target PID controller block for writing tuned coefficients = []")
    else:
        parts.append("Target PID controller block for writing tuned coefficients = " + _one(_v))
    # Update PID Block：按钮型，只有帮助说明
    parts.append("Write tuned PID gains to target controller block")
    # Export to MATLAB：按钮型，只有帮助说明
    parts.append("Send experiment and tuning results to MATLAB ® workspace")

