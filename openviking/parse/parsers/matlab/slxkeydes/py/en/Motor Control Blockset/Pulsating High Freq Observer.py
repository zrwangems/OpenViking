# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Sensorless Estimators/Pulsating_High_Freq_Observer.md
"""块描述：Pulsating High Freq Observer（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Pulsating High Freq Observer"
TITLE = "Pulsating High Freq Observer"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensorless Estimators/Pulsating_High_Freq_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate initial rotor electrical position of interior PMSM using pulsating high frequency (PHF) injection"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Pulsating High Frequency Observer block estimates the initial position (in electrical radians) of a stationary interior PMSM by using pulsating high-frequency (PHF) injection and dual-pulse (DP) techniques."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I ab hf", "input", "PHF current response vector"),
    ("Enable", "input", "Input to trigger block operation scalar"),
    ("θ in", "input", "Initial rotor position scalar"),
    ("IPE En", "input", "Enable stage 1 initial position estimation (IPE) operation scalar"),
    ("V αβ hf", "output", "PHF output scalar"),
    ("θ est", "output", "Estimated rotor position scalar"),
    ("Pos En", "output", "Status of θ est port scalar"),
    ("Info", "output", "Bus signal bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Input units", "Input units", "Unit of block inputs", "choice", "Per-unit"),
    ("Datatype", "Datatype", "Input and output data type", "choice", "single"),
    ("Compute PHF parameters automatically using motor parameters", "Compute PHF parameters automatically using motor parameters", "Automatically compute PHF parameters", "toggle", "off"),
    ("Compute DP parameters automatically using motor parameters", "Compute DP parameters automatically using motor parameters", "Automatically compute DP parameters", "toggle", "off"),
    ("Stator resistance (ohm)", "Stator resistance (ohm)", "Motor resistance", "value", "0.1458"),
    ("Stator d-axis inductance (H)", "Stator d-axis inductance (H)", "Motor inductance", "value", "0.00013016"),
    ("Stator q-axis inductance (H)", "Stator q-axis inductance (H)", "Motor inductance", "value", "0.00014098"),
    ("Base voltage (V)", "Base voltage (V)", "Rated voltage", "value", "13.8564"),
    ("Base current (A)", "Base current (A)", "Rated current", "value", "21.4286"),
    ("Compute PHF parameters", "Compute PHF parameters", "Compute PHF parameters manually button", "action", None),
    ("Compute DP parameters", "Compute DP parameters", "Compute DP parameters manually button", "action", None),
    ("PHF peak voltage (PU)", "PHF peak voltage (PU)", "Peak voltage of", "value", "PHF 0.2"),
    ("PHF frequency (Hz)", "PHF frequency (Hz)", "PHF voltage frequency", "value", "2000"),
    ("LP filter cutoff frequency (Hz)", "LP filter cutoff frequency (Hz)", "Cutoff frequency for lowpass filter of", "value", "PHF 131.9037"),
    ("Select tuning parameters", "Select tuning parameters", "Select control parameters for manual tuning", "choice", "Controller gains"),
    ("Proportional gain", "Proportional gain", "Proportional gain for PI controller of", "value", "PHF 1954.6647"),
    ("Integral gain", "Integral gain", "Integral gain for PI controller of", "value", "PHF 7392.5303"),
    ("Expected settling time (s)", "Expected settling time (s)", "Expected settling time of estimated position", "value", "0.66794"),
    ("Expected damping ratio", "Expected damping ratio", "Expected damping ratio of block output θ est", "value", "0.99"),
    ("Compute Control Parameters", "Compute Control Parameters", "Compute disabled control parameters button", "action", None),
    ("Open loop duration (s)", "Open loop duration (s)", "Duration of open-loop PHF injection during stage 1 part", "value", "A 0.0066794"),
    ("Closed loop duration (s)", "Closed loop duration (s)", "Duration of closed-loop PHF injection during stage 1 part", "value", "B 0.66794"),
    ("Idle time (s)", "Idle time (s)", "Duration between algorithm steps", "value", "0.0066794"),
    ("Error threshold (rad)", "Error threshold (rad)", "Minimum error threshold for θ err", "value", "4e-4"),
    ("Pulse voltage (PU)", "Pulse voltage (PU)", "Amplitude of injected pulses", "value", "0.5"),
    ("Pulse duration (s)", "Pulse duration (s)", "Duration of injected pulses", "value", "0.00066955"),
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
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Input units：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("Unit of block inputs = Per-unit")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of block inputs = Per-unit")
    elif _same(_v, "SI"):
        parts.append("Unit of block inputs = SI")
    else:
        parts.append("Unit of block inputs = " + _one(_v))
    # Datatype：选择量，按文档取值分支
    _v = _get(values, "Datatype")
    if _v is None:
        parts.append("Input and output data type = single")
    elif _same(_v, "single"):
        parts.append("Input and output data type = single")
    elif _same(_v, "double"):
        parts.append("Input and output data type = double")
    elif _same(_v, "fixed point"):
        parts.append("Input and output data type = fixed point")
    else:
        parts.append("Input and output data type = " + _one(_v))
    # Compute PHF parameters automatically using motor parameters：开关量，if/else 分支
    _v = _get(values, "Compute PHF parameters automatically using motor parameters")
    if _v is None:
        parts.append("Automatically compute PHF parameters = off")
    elif _on(_v):
        parts.append("Automatically compute PHF parameters = on")
    else:
        parts.append("Automatically compute PHF parameters = off")
    # Compute DP parameters automatically using motor parameters：开关量，if/else 分支
    _v = _get(values, "Compute DP parameters automatically using motor parameters")
    if _v is None:
        parts.append("Automatically compute DP parameters = off")
    elif _on(_v):
        parts.append("Automatically compute DP parameters = on")
    else:
        parts.append("Automatically compute DP parameters = off")
    # Stator resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (ohm)")
    if _v in (None, ''):
        parts.append("Motor resistance = 0.1458")
    else:
        parts.append("Motor resistance = " + _one(_v))
    # Stator d-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Motor inductance = 0.00013016")
    else:
        parts.append("Motor inductance = " + _one(_v))
    # Stator q-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Motor inductance = 0.00014098")
    else:
        parts.append("Motor inductance = " + _one(_v))
    # Base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("Rated voltage = 13.8564")
    else:
        parts.append("Rated voltage = " + _one(_v))
    # Base current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("Rated current = 21.4286")
    else:
        parts.append("Rated current = " + _one(_v))
    # Compute PHF parameters：按钮型，只有帮助说明
    parts.append("Compute PHF parameters manually")
    # Compute DP parameters：按钮型，只有帮助说明
    parts.append("Compute DP parameters manually")
    # PHF peak voltage (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "PHF peak voltage (PU)")
    if _v in (None, ''):
        parts.append("Peak voltage of = PHF 0.2")
    else:
        parts.append("Peak voltage of = " + _one(_v))
    # PHF frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "PHF frequency (Hz)")
    if _v in (None, ''):
        parts.append("PHF voltage frequency = 2000")
    else:
        parts.append("PHF voltage frequency = " + _one(_v))
    # LP filter cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "LP filter cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Cutoff frequency for lowpass filter of = PHF 131.9037")
    else:
        parts.append("Cutoff frequency for lowpass filter of = " + _one(_v))
    # Select tuning parameters：选择量，按文档取值分支
    _v = _get(values, "Select tuning parameters")
    if _v is None:
        parts.append("Select control parameters for manual tuning = Controller gains")
    elif _same(_v, "Controller gains"):
        parts.append("Select control parameters for manual tuning = Controller gains")
    elif _same(_v, "Time response variables"):
        parts.append("Select control parameters for manual tuning = Time response variables")
    else:
        parts.append("Select control parameters for manual tuning = " + _one(_v))
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain for PI controller of = PHF 1954.6647")
    else:
        parts.append("Proportional gain for PI controller of = " + _one(_v))
    # Integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("Integral gain for PI controller of = PHF 7392.5303")
    else:
        parts.append("Integral gain for PI controller of = " + _one(_v))
    # Expected settling time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Expected settling time (s)")
    if _v in (None, ''):
        parts.append("Expected settling time of estimated position = 0.66794")
    else:
        parts.append("Expected settling time of estimated position = " + _one(_v))
    # Expected damping ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Expected damping ratio")
    if _v in (None, ''):
        parts.append("Expected damping ratio of block output θ est = 0.99")
    else:
        parts.append("Expected damping ratio of block output θ est = " + _one(_v))
    # Compute Control Parameters：按钮型，只有帮助说明
    parts.append("Compute disabled control parameters")
    # Open loop duration (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Open loop duration (s)")
    if _v in (None, ''):
        parts.append("Duration of open-loop PHF injection during stage 1 part = A 0.0066794")
    else:
        parts.append("Duration of open-loop PHF injection during stage 1 part = " + _one(_v))
    # Closed loop duration (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed loop duration (s)")
    if _v in (None, ''):
        parts.append("Duration of closed-loop PHF injection during stage 1 part = B 0.66794")
    else:
        parts.append("Duration of closed-loop PHF injection during stage 1 part = " + _one(_v))
    # Idle time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle time (s)")
    if _v in (None, ''):
        parts.append("Duration between algorithm steps = 0.0066794")
    else:
        parts.append("Duration between algorithm steps = " + _one(_v))
    # Error threshold (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error threshold (rad)")
    if _v in (None, ''):
        parts.append("Minimum error threshold for θ err = 4e-4")
    else:
        parts.append("Minimum error threshold for θ err = " + _one(_v))
    # Pulse voltage (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse voltage (PU)")
    if _v in (None, ''):
        parts.append("Amplitude of injected pulses = 0.5")
    else:
        parts.append("Amplitude of injected pulses = " + _one(_v))
    # Pulse duration (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse duration (s)")
    if _v in (None, ''):
        parts.append("Duration of injected pulses = 0.00066955")
    else:
        parts.append("Duration of injected pulses = " + _one(_v))

