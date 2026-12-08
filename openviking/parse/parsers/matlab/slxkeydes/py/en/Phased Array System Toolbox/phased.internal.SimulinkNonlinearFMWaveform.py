# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Waveforms/Nonlinear_FM_Waveform.md
"""块描述：phased.internal.SimulinkNonlinearFMWaveform（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkNonlinearFMWaveform"
TITLE = "Nonlinear FM Waveform"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Waveforms/Nonlinear_FM_Waveform.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Nonlinear FM pulse waveform"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Nonlinear FM Waveform block generates a nonlinear FM pulse waveform with specified pulse width, pulse repetition frequency (PRF), and sweep bandwidth. The block outputs an integer number of pulses or an integral number of samples."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PRFIdx", "input", "PRF Index positive integer"),
    ("FreqOffset", "input", "Frequency offset scalar"),
    ("Y", "output", "Pulse waveform complex-valued vector"),
    ("PRF", "output", "Pulse repetition frequency positive scalar"),
    ("Coeff", "output", "Matched filter coefficients vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sample rate of the output waveform", "value", "1e6"),
    ("Method to specify pulse duration", "Method to specify pulse duration", "Pulse duration as time or duty cycle", "choice", "Pulse width"),
    ("Pulse width (s)", "Pulse width (s)", "Time duration of pulse", "value", "50e-6"),
    ("Duty cycle", "Duty cycle", "Waveform duty cycle", "value", "0.5"),
    ("Pulse repetition frequency (Hz)", "Pulse repetition frequency (Hz)", "Pulse repetition frequency", "value", "1e4"),
    ("Enable PRF selection input", "Enable PRF selection input", "Select predefined PRF", "toggle", "off"),
    ("Frequency modulation", "Frequency modulation", "Frequency modulation", "choice", "Polynomial"),
    ("Coefficients of a polynomial FM", "Coefficients of a polynomial FM", "Coefficients of polynomial frequency function", "value", "[1 0 0]"),
    ("Sweep bandwidth (Hz)", "Sweep bandwidth (Hz)", "Bandwidth of nonlinear", "value", "FM sweep 100e3"),
    ("Sweep direction", "Sweep direction", "Direction of nonlinear FM sweep", "choice", "Up"),
    ("Sweep interval", "Sweep interval", "FM frequency sweep interval", "value", None),
    ("Envelope function", "Envelope function", "FM signal amplitude envelope", "value", "Rectangular"),
    ("Source of Frequency Offset", "Source of Frequency Offset", "Source of frequency offset", "choice", "Property"),
    ("Frequency Offset (Hz)", "Frequency Offset (Hz)", "Frequency offset", "value", "0"),
    ("Output signal format", "Output signal format", "Format of the output signal", "choice", "Pulses"),
    ("Number of samples in output", "Number of samples in output", "Number of samples in output", "value", "100"),
    ("Number of pulses in output", "Number of pulses in output", "Number of pulses in output", "value", "1"),
    ("Enable PRF Output", "Enable PRF Output", "Enable output of PRF", "toggle", "off"),
    ("Enable Matched Filter Coefficients Output", "Enable Matched Filter Coefficients Output", "Enable output of matched filter coefficients", "toggle", "off"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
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
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of the output waveform = 1e6")
    else:
        parts.append("Sample rate of the output waveform = " + _one(_v))
    # Method to specify pulse duration：选择量，按文档取值分支
    _v = _get(values, "Method to specify pulse duration")
    if _v is None:
        parts.append("Pulse duration as time or duty cycle = Pulse width")
    elif _same(_v, "Pulse width"):
        parts.append("Pulse duration as time or duty cycle = Pulse width")
    elif _same(_v, "Duty cycle"):
        parts.append("Pulse duration as time or duty cycle = Duty cycle")
    else:
        parts.append("Pulse duration as time or duty cycle = " + _one(_v))
    # Pulse width (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse width (s)")
    if _v in (None, ''):
        parts.append("Time duration of pulse = 50e-6")
    else:
        parts.append("Time duration of pulse = " + _one(_v))
    # Duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle")
    if _v in (None, ''):
        parts.append("Waveform duty cycle = 0.5")
    else:
        parts.append("Waveform duty cycle = " + _one(_v))
    # Pulse repetition frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse repetition frequency (Hz)")
    if _v in (None, ''):
        parts.append("Pulse repetition frequency = 1e4")
    else:
        parts.append("Pulse repetition frequency = " + _one(_v))
    # Enable PRF selection input：开关量，if/else 分支
    _v = _get(values, "Enable PRF selection input")
    if _v is None:
        parts.append("Select predefined PRF = off")
    elif _on(_v):
        parts.append("Select predefined PRF = on")
    else:
        parts.append("Select predefined PRF = off")
    # Frequency modulation：选择量，按文档取值分支
    _v = _get(values, "Frequency modulation")
    if _v is None:
        parts.append("Frequency modulation = Polynomial")
    elif _same(_v, "Polynomial"):
        parts.append("Frequency modulation = Polynomial")
    elif _same(_v, "Hyperbolic"):
        parts.append("Frequency modulation = Hyperbolic")
    elif _same(_v, "Hybrid Linear-Tangent"):
        parts.append("Frequency modulation = Hybrid Linear-Tangent")
    elif _same(_v, "Stepped Price"):
        parts.append("Frequency modulation = Stepped Price")
    else:
        parts.append("Frequency modulation = " + _one(_v))
    # Coefficients of a polynomial FM：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients of a polynomial FM")
    if _v in (None, ''):
        parts.append("Coefficients of polynomial frequency function = [1 0 0]")
    else:
        parts.append("Coefficients of polynomial frequency function = " + _one(_v))
    # Sweep bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sweep bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Bandwidth of nonlinear = FM sweep 100e3")
    else:
        parts.append("Bandwidth of nonlinear = " + _one(_v))
    # Sweep direction：选择量，按文档取值分支
    _v = _get(values, "Sweep direction")
    if _v is None:
        parts.append("Direction of nonlinear FM sweep = Up")
    elif _same(_v, "Up"):
        parts.append("Direction of nonlinear FM sweep = Up")
    elif _same(_v, "Down"):
        parts.append("Direction of nonlinear FM sweep = Down")
    else:
        parts.append("Direction of nonlinear FM sweep = " + _one(_v))
    # Sweep interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Sweep interval")
    if _v not in (None, ''):
        parts.append("FM frequency sweep interval = " + _one(_v))
    # Envelope function：要填值或数据，取实例值或占位符
    _v = _get(values, "Envelope function")
    if _v in (None, ''):
        parts.append("FM signal amplitude envelope = Rectangular")
    else:
        parts.append("FM signal amplitude envelope = " + _one(_v))
    # Source of Frequency Offset：选择量，按文档取值分支
    _v = _get(values, "Source of Frequency Offset")
    if _v is None:
        parts.append("Source of frequency offset = Property")
    elif _same(_v, "Property"):
        parts.append("Source of frequency offset = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of frequency offset = Input port")
    else:
        parts.append("Source of frequency offset = " + _one(_v))
    # Frequency Offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency Offset (Hz)")
    if _v in (None, ''):
        parts.append("Frequency offset = 0")
    else:
        parts.append("Frequency offset = " + _one(_v))
    # Output signal format：选择量，按文档取值分支
    _v = _get(values, "Output signal format")
    if _v is None:
        parts.append("Format of the output signal = Pulses")
    elif _same(_v, "Pulses"):
        parts.append("Format of the output signal = Pulses")
    elif _same(_v, "Samples"):
        parts.append("Format of the output signal = Samples")
    else:
        parts.append("Format of the output signal = " + _one(_v))
    # Number of samples in output：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples in output")
    if _v in (None, ''):
        parts.append("Number of samples in output = 100")
    else:
        parts.append("Number of samples in output = " + _one(_v))
    # Number of pulses in output：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pulses in output")
    if _v in (None, ''):
        parts.append("Number of pulses in output = 1")
    else:
        parts.append("Number of pulses in output = " + _one(_v))
    # Enable PRF Output：开关量，if/else 分支
    _v = _get(values, "Enable PRF Output")
    if _v is None:
        parts.append("Enable output of PRF = off")
    elif _on(_v):
        parts.append("Enable output of PRF = on")
    else:
        parts.append("Enable output of PRF = off")
    # Enable Matched Filter Coefficients Output：开关量，if/else 分支
    _v = _get(values, "Enable Matched Filter Coefficients Output")
    if _v is None:
        parts.append("Enable output of matched filter coefficients = off")
    elif _on(_v):
        parts.append("Enable output of matched filter coefficients = on")
    else:
        parts.append("Enable output of matched filter coefficients = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))

