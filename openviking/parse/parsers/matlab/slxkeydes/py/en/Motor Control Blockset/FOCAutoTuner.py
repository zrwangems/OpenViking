# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Controls/Controllers/Field_Oriented_Control_Autotuner.md
"""块描述：FOCAutoTuner（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FOCAutoTuner"
TITLE = "Field Oriented Control Autotuner"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/Field_Oriented_Control_Autotuner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Automatically and sequentially tune multiple PID control loops in field-oriented control application"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Field Oriented Control Autotuner block allows you to automatically tune PID control loops in your field-oriented control (FOC) application in real time. For more information on field-oriented control, see Field-Oriented Control (FOC)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PIDout daxis", "input", "Signal from direct-axis current controller scalar"),
    ("measured feedback daxis", "input", "Measured direct-axis current scalar"),
    ("PIDout qaxis", "input", "Signal from quadrature-axis current controller scalar"),
    ("measured feedback qaxis", "input", "Measured quadrature-axis current scalar"),
    ("PIDout spd", "input", "Signal from speed controller scalar"),
    ("measured feedback spd", "input", "Measured speed scalar"),
    ("PIDout flux", "input", "Signal from flux controller scalar"),
    ("measured feedback flux", "input", "Measured flux scalar"),
    ("start/stop", "input", "Start and stop autotuning experiment scalar"),
    ("ActiveLoop", "input", "Specify active loop for autotuning experiment scalar"),
    ("bandwidth", "input", "Target bandwidth for tuning scalar | vector | bus"),
    ("target PM", "input", "Target phase margin for tuning scalar | vector | bus"),
    ("sine Amp", "input", "Amplitudes of injected sinusoidal perturbation signals vector | matrix"),
    ("perturbation daxis", "output", "Direct-axis current input perturbation scalar"),
    ("perturbation qaxis", "output", "Quadrature-axis current input perturbation scalar"),
    ("perturbation spd", "output", "Speed input perturbation scalar"),
    ("perturbation flux", "output", "Flux input perturbation scalar"),
    ("pid gains", "output", "Tuned PID coefficients bus"),
    ("convergence", "output", "Convergence of FRD estimation during experiment scalar"),
    ("estimated PM", "output", "Estimated phase margin for most recently tuned loop scalar"),
    ("frd", "output", "Estimated frequency response for most recently tuned loop vector"),
    ("nominal", "output", "Plant input and output at nominal operating point for most recently tuned loop vector"),
    ("loop startstops", "output", "Active loop bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tune D-axis current loop", "Tune D-axis current loop", "Enable d-axis current loop tuning", "toggle", "on"),
    ("Tune Q-axis current loop", "Tune Q-axis current loop", "Enable q-axis current loop tuning", "toggle", "on"),
    ("Tune speed loop", "Tune speed loop", "Enable speed loop tuning", "toggle", "on"),
    ("Tune flux loop", "Tune flux loop", "Enable flux loop tuning", "toggle", "on"),
    ("Use same settings for current loop controllers (D-axis + Q-axis)", "Use same settings for current loop controllers (D-axis + Q-axis)", "Enable same tuning and experiment settings for direct-axis and quadrature-axis current loops", "toggle", "off"),
    ("Use same settings for outer loop controllers (Speed + Flux)", "Use same settings for outer loop controllers (Speed + Flux)", "Enable same tuning and experiment settings for speed and flux loops", "toggle", "off"),
    ("Experiment sample time", "Experiment sample time", "Sample time of frequency response estimation experiment", "value", "–1"),
    ("Use different sample time for tuning", "Use different sample time for tuning", "Enable tuning at different sample time from loop PID controller and experiment", "toggle", "off"),
    ("Tuning sample time (sec)", "Tuning sample time (sec)", "Sample time of tuning algorithm", "value", "0.2"),
    ("Type", "Type", "D-axis current loop PID controller actions", "choice", "PI"),
    ("Form", "Form", "D-axis current loop PID controller form", "choice", "Parallel"),
    ("Controller sample time (sec)", "Controller sample time (sec)", "D-axis current loop", "value", "PID controller sample time 0.001"),
    ("Integrator method", "Integrator method", "D-axis current loop controller discrete integration formula for integrator term Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "D-axis current loop controller discrete integration formula for derivative filter term Forward", "choice", "Euler"),
    ("Target bandwidth (rad/sec)", "Target bandwidth (rad/sec)", "D-axis current loop target crossover frequency of tuned response", "value", "100"),
    ("Target phase margin (degrees)", "Target phase margin (degrees)", "D-axis current loop target minimum phase margin", "value", "60"),
    ("D-axis current loop start time (sec)", "D-axis current loop start time (sec)", "Specify direct-axis current loop tuning experiment start time 1", "value", None),
    ("D-axis current loop experiment duration (sec)", "D-axis current loop experiment duration (sec)", "Specify direct-axis current loop tuning experiment duration 0.05", "value", None),
    ("Q-axis current loop start time (sec)", "Q-axis current loop start time (sec)", "Specify quadrature-axis current loop tuning experiment start time 1.1", "value", None),
    ("Q-axis current loop experiment duration (sec)", "Q-axis current loop experiment duration (sec)", "Specify quadrature-axis current loop tuning experiment duration 0.05", "value", None),
    ("Speed loop start time (sec)", "Speed loop start time (sec)", "Specify speed loop tuning experiment start time 2", "value", None),
    ("Speed loop experiment duration (sec)", "Speed loop experiment duration (sec)", "Specify speed loop tuning experiment duration 3", "value", None),
    ("Flux loop start time (sec)", "Flux loop start time (sec)", "Specify flux loop tuning experiment start time 6", "value", None),
    ("Flux loop experiment duration (sec)", "Flux loop experiment duration (sec)", "Specify flux loop tuning experiment duration 3", "value", None),
    ("Experiment Mode", "Experiment Mode", "Sinusoidal perturbation signal type", "choice", "Superposition"),
    ("Plant Type", "Plant Type", "Stability of direct-axis current plant", "choice", "Stable"),
    ("Plant Sign", "Plant Sign", "Sign of direct-axis current plant", "value", None),
    ("Sine Amplitudes", "Sine Amplitudes", "Amplitude of sinusoidal perturbations in direct-axis current loop", "value", "1"),
    ("Use external source for bandwidths", "Use external source for bandwidths", "Supply external signal for target bandwidths", "toggle", "off"),
    ("Use external source for target phase margins", "Use external source for target phase margins", "Supply external signal for target phase margin", "toggle", "off"),
    ("Use external source for start/stops of experiment", "Use external source for start/stops of experiment", "Supply external signal for start and stop of tuning experiment", "toggle", "off"),
    ("Use external source for sine amplitudes", "Use external source for sine amplitudes", "Supply external signal for sinusoidal perturbation amplitude", "toggle", "off"),
    ("Data Type", "Data Type", "Floating point precision", "choice", "double"),
    ("Estimated phase margin achieved by tuned controllers", "Estimated phase margin achieved by tuned controllers", "Phase margin achieved by most recently tuned loop", "toggle", "off"),
    ("Plant frequency responses near bandwidth", "Plant frequency responses near bandwidth", "Estimated frequency response for most recently tuned loop", "toggle", "off"),
    ("Plant nominal input and output", "Plant nominal input and output", "Plant input and output at nominal operating point", "toggle", "off"),
    ("Start/stop of autotuning process", "Start/stop of autotuning process", "Signal indicating start and end of experiment for each tuned loop", "toggle", "off"),
    ("Export to MATLAB", "Export to MATLAB", "Send experiment and tuning results to MATLAB workspace button", "action", None),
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
    # Tune D-axis current loop：开关量，if/else 分支
    _v = _get(values, "Tune D-axis current loop")
    if _v is None:
        parts.append("Enable d-axis current loop tuning = on")
    elif _on(_v):
        parts.append("Enable d-axis current loop tuning = on")
    else:
        parts.append("Enable d-axis current loop tuning = off")
    # Tune Q-axis current loop：开关量，if/else 分支
    _v = _get(values, "Tune Q-axis current loop")
    if _v is None:
        parts.append("Enable q-axis current loop tuning = on")
    elif _on(_v):
        parts.append("Enable q-axis current loop tuning = on")
    else:
        parts.append("Enable q-axis current loop tuning = off")
    # Tune speed loop：开关量，if/else 分支
    _v = _get(values, "Tune speed loop")
    if _v is None:
        parts.append("Enable speed loop tuning = on")
    elif _on(_v):
        parts.append("Enable speed loop tuning = on")
    else:
        parts.append("Enable speed loop tuning = off")
    # Tune flux loop：开关量，if/else 分支
    _v = _get(values, "Tune flux loop")
    if _v is None:
        parts.append("Enable flux loop tuning = on")
    elif _on(_v):
        parts.append("Enable flux loop tuning = on")
    else:
        parts.append("Enable flux loop tuning = off")
    # Use same settings for current loop controllers (D-axis + Q-axis)：开关量，if/else 分支
    _v = _get(values, "Use same settings for current loop controllers (D-axis + Q-axis)")
    if _v is None:
        parts.append("Enable same tuning and experiment settings for direct-axis and quadrature-axis current loops = off")
    elif _on(_v):
        parts.append("Enable same tuning and experiment settings for direct-axis and quadrature-axis current loops = on")
    else:
        parts.append("Enable same tuning and experiment settings for direct-axis and quadrature-axis current loops = off")
    # Use same settings for outer loop controllers (Speed + Flux)：开关量，if/else 分支
    _v = _get(values, "Use same settings for outer loop controllers (Speed + Flux)")
    if _v is None:
        parts.append("Enable same tuning and experiment settings for speed and flux loops = off")
    elif _on(_v):
        parts.append("Enable same tuning and experiment settings for speed and flux loops = on")
    else:
        parts.append("Enable same tuning and experiment settings for speed and flux loops = off")
    # Experiment sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Experiment sample time")
    if _v in (None, ''):
        parts.append("Sample time of frequency response estimation experiment = –1")
    else:
        parts.append("Sample time of frequency response estimation experiment = " + _one(_v))
    # Use different sample time for tuning：开关量，if/else 分支
    _v = _get(values, "Use different sample time for tuning")
    if _v is None:
        parts.append("Enable tuning at different sample time from loop PID controller and experiment = off")
    elif _on(_v):
        parts.append("Enable tuning at different sample time from loop PID controller and experiment = on")
    else:
        parts.append("Enable tuning at different sample time from loop PID controller and experiment = off")
    # Tuning sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tuning sample time (sec)")
    if _v in (None, ''):
        parts.append("Sample time of tuning algorithm = 0.2")
    else:
        parts.append("Sample time of tuning algorithm = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("D-axis current loop PID controller actions = PI")
    elif _same(_v, "PI"):
        parts.append("D-axis current loop PID controller actions = PI")
    elif _same(_v, "PID"):
        parts.append("D-axis current loop PID controller actions = PID")
    elif _same(_v, "PIDF"):
        parts.append("D-axis current loop PID controller actions = PIDF")
    else:
        parts.append("D-axis current loop PID controller actions = " + _one(_v))
    # Form：选择量，按文档取值分支
    _v = _get(values, "Form")
    if _v is None:
        parts.append("D-axis current loop PID controller form = Parallel")
    elif _same(_v, "Parallel"):
        parts.append("D-axis current loop PID controller form = Parallel")
    elif _same(_v, "Ideal"):
        parts.append("D-axis current loop PID controller form = Ideal")
    else:
        parts.append("D-axis current loop PID controller form = " + _one(_v))
    # Controller sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller sample time (sec)")
    if _v in (None, ''):
        parts.append("D-axis current loop = PID controller sample time 0.001")
    else:
        parts.append("D-axis current loop = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("D-axis current loop controller discrete integration formula for integrator term Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("D-axis current loop controller discrete integration formula for integrator term Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("D-axis current loop controller discrete integration formula for integrator term Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("D-axis current loop controller discrete integration formula for integrator term Forward = Trapezoidal")
    else:
        parts.append("D-axis current loop controller discrete integration formula for integrator term Forward = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("D-axis current loop controller discrete integration formula for derivative filter term Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("D-axis current loop controller discrete integration formula for derivative filter term Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("D-axis current loop controller discrete integration formula for derivative filter term Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("D-axis current loop controller discrete integration formula for derivative filter term Forward = Trapezoidal")
    else:
        parts.append("D-axis current loop controller discrete integration formula for derivative filter term Forward = " + _one(_v))
    # Target bandwidth (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target bandwidth (rad/sec)")
    if _v in (None, ''):
        parts.append("D-axis current loop target crossover frequency of tuned response = 100")
    else:
        parts.append("D-axis current loop target crossover frequency of tuned response = " + _one(_v))
    # Target phase margin (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase margin (degrees)")
    if _v in (None, ''):
        parts.append("D-axis current loop target minimum phase margin = 60")
    else:
        parts.append("D-axis current loop target minimum phase margin = " + _one(_v))
    # D-axis current loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current loop start time (sec)")
    if _v not in (None, ''):
        parts.append("Specify direct-axis current loop tuning experiment start time 1 = " + _one(_v))
    # D-axis current loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("Specify direct-axis current loop tuning experiment duration 0.05 = " + _one(_v))
    # Q-axis current loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current loop start time (sec)")
    if _v not in (None, ''):
        parts.append("Specify quadrature-axis current loop tuning experiment start time 1.1 = " + _one(_v))
    # Q-axis current loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("Specify quadrature-axis current loop tuning experiment duration 0.05 = " + _one(_v))
    # Speed loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed loop start time (sec)")
    if _v not in (None, ''):
        parts.append("Specify speed loop tuning experiment start time 2 = " + _one(_v))
    # Speed loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("Specify speed loop tuning experiment duration 3 = " + _one(_v))
    # Flux loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux loop start time (sec)")
    if _v not in (None, ''):
        parts.append("Specify flux loop tuning experiment start time 6 = " + _one(_v))
    # Flux loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("Specify flux loop tuning experiment duration 3 = " + _one(_v))
    # Experiment Mode：选择量，按文档取值分支
    _v = _get(values, "Experiment Mode")
    if _v is None:
        parts.append("Sinusoidal perturbation signal type = Superposition")
    elif _same(_v, "Superposition"):
        parts.append("Sinusoidal perturbation signal type = Superposition")
    elif _same(_v, "Sinestream"):
        parts.append("Sinusoidal perturbation signal type = Sinestream")
    elif _same(_v, "PRBS (since R2024a)"):
        parts.append("Sinusoidal perturbation signal type = PRBS (since R2024a)")
    else:
        parts.append("Sinusoidal perturbation signal type = " + _one(_v))
    # Plant Type：选择量，按文档取值分支
    _v = _get(values, "Plant Type")
    if _v is None:
        parts.append("Stability of direct-axis current plant = Stable")
    elif _same(_v, "Stable"):
        parts.append("Stability of direct-axis current plant = Stable")
    elif _same(_v, "Integrating"):
        parts.append("Stability of direct-axis current plant = Integrating")
    else:
        parts.append("Stability of direct-axis current plant = " + _one(_v))
    # Plant Sign：要填值或数据，取实例值或占位符
    _v = _get(values, "Plant Sign")
    if _v not in (None, ''):
        parts.append("Sign of direct-axis current plant = " + _one(_v))
    # Sine Amplitudes：要填值或数据，取实例值或占位符
    _v = _get(values, "Sine Amplitudes")
    if _v in (None, ''):
        parts.append("Amplitude of sinusoidal perturbations in direct-axis current loop = 1")
    else:
        parts.append("Amplitude of sinusoidal perturbations in direct-axis current loop = " + _one(_v))
    # Use external source for bandwidths：开关量，if/else 分支
    _v = _get(values, "Use external source for bandwidths")
    if _v is None:
        parts.append("Supply external signal for target bandwidths = off")
    elif _on(_v):
        parts.append("Supply external signal for target bandwidths = on")
    else:
        parts.append("Supply external signal for target bandwidths = off")
    # Use external source for target phase margins：开关量，if/else 分支
    _v = _get(values, "Use external source for target phase margins")
    if _v is None:
        parts.append("Supply external signal for target phase margin = off")
    elif _on(_v):
        parts.append("Supply external signal for target phase margin = on")
    else:
        parts.append("Supply external signal for target phase margin = off")
    # Use external source for start/stops of experiment：开关量，if/else 分支
    _v = _get(values, "Use external source for start/stops of experiment")
    if _v is None:
        parts.append("Supply external signal for start and stop of tuning experiment = off")
    elif _on(_v):
        parts.append("Supply external signal for start and stop of tuning experiment = on")
    else:
        parts.append("Supply external signal for start and stop of tuning experiment = off")
    # Use external source for sine amplitudes：开关量，if/else 分支
    _v = _get(values, "Use external source for sine amplitudes")
    if _v is None:
        parts.append("Supply external signal for sinusoidal perturbation amplitude = off")
    elif _on(_v):
        parts.append("Supply external signal for sinusoidal perturbation amplitude = on")
    else:
        parts.append("Supply external signal for sinusoidal perturbation amplitude = off")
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
    # Estimated phase margin achieved by tuned controllers：开关量，if/else 分支
    _v = _get(values, "Estimated phase margin achieved by tuned controllers")
    if _v is None:
        parts.append("Phase margin achieved by most recently tuned loop = off")
    elif _on(_v):
        parts.append("Phase margin achieved by most recently tuned loop = on")
    else:
        parts.append("Phase margin achieved by most recently tuned loop = off")
    # Plant frequency responses near bandwidth：开关量，if/else 分支
    _v = _get(values, "Plant frequency responses near bandwidth")
    if _v is None:
        parts.append("Estimated frequency response for most recently tuned loop = off")
    elif _on(_v):
        parts.append("Estimated frequency response for most recently tuned loop = on")
    else:
        parts.append("Estimated frequency response for most recently tuned loop = off")
    # Plant nominal input and output：开关量，if/else 分支
    _v = _get(values, "Plant nominal input and output")
    if _v is None:
        parts.append("Plant input and output at nominal operating point = off")
    elif _on(_v):
        parts.append("Plant input and output at nominal operating point = on")
    else:
        parts.append("Plant input and output at nominal operating point = off")
    # Start/stop of autotuning process：开关量，if/else 分支
    _v = _get(values, "Start/stop of autotuning process")
    if _v is None:
        parts.append("Signal indicating start and end of experiment for each tuned loop = off")
    elif _on(_v):
        parts.append("Signal indicating start and end of experiment for each tuned loop = on")
    else:
        parts.append("Signal indicating start and end of experiment for each tuned loop = off")
    # Export to MATLAB：按钮型，只有帮助说明
    parts.append("Send experiment and tuning results to MATLAB workspace")

