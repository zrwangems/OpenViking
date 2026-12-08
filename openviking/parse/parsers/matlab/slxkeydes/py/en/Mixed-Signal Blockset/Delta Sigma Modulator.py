# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/ADC/Building Blocks/Delta_Sigma_Modulator.md
"""块描述：Delta Sigma Modulator（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Delta Sigma Modulator"
TITLE = "Delta Sigma Modulator"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Building Blocks/Delta_Sigma_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "ADC based on delta-sigma modulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Delta Sigma Modulator block models an ADC based on delta-sigma modulator using four different sets of architectures."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("input", "input", "Analog input signal scalar"),
    ("reset", "input", "Reset delta-sigma modulator scalar"),
    ("feedback", "input", "Output from next stage scalar"),
    ("dsmOut", "output", "Digital output signal scalar"),
    ("filterOut", "output", "Output of loop filter scalar"),
    ("quantOut", "output", "Output of quantizer scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Delta Sigma Modulator architecture", "Delta Sigma Modulator architecture", "Architecture of delta-sigma modulator", "choice", "CIFB"),
    ("Delta Sigma Modulator order", "Delta Sigma Modulator order", "Order of delta-sigma modulator 2nd", "choice", "order"),
    ("System bandwidth (Hz)", "System bandwidth (Hz)", "Bandwidth of delta-sigma modulator system", "value", "1000"),
    ("OSR", "OSR", "Ratio of delta-sigma modulator sampling rate to", "value", "Nyquist rate 64"),
    ("Sampling frequency (Hz)", "Sampling frequency (Hz)", "Sampling frequency of delta-sigma modulator", "value", "128e3"),
    ("Quantizer levels", "Quantizer levels", "Number of quantizer levels in delta-sigma modulator", "value", "2"),
    ("Quantizer output", "Quantizer output", "Range of quantizer output", "value", "[-1,1]"),
    ("Enable dynamic range scaling", "Enable dynamic range scaling", "Enable dynamic range scaling of coefficients", "toggle", "off"),
    ("Use custom coefficient values", "Use custom coefficient values", "Option to use custom values for coefficients", "choice", "'a', 'g', 'b', and 'c' off"),
    ("Coefficient 'a'", "Coefficient 'a'", "Feedback/feed-forward coefficients from/to the quantizer", "value", "[0.1601 0.6515]"),
    ("Coefficient 'g'", "Coefficient 'g'", "Resonator coefficients", "value", "[0.0000]"),
    ("Coefficient 'b'", "Coefficient 'b'", "Feed-in coefficients from the modulator input to each integrator", "value", "[0.1601 0.6515 1.0000]"),
    ("Coefficient 'c'", "Coefficient 'c'", "Integrator inter-stage coefficients", "value", "[1.0000 1.0000]"),
    ("Integrator opamp gain", "Integrator opamp gain", "Open loop gain of op-amp", "value", "Inf"),
    ("Enable Noise Impairment", "Enable Noise Impairment", "Enable noise calculations in delta-sigma modulator ADC", "toggle", "off"),
    ("Thermal noise value", "Thermal noise value", "Thermal noise density", "value", "200e-6"),
    ("Reference resistance (ohm)", "Reference resistance (ohm)", "Reference resistance for power calculation", "value", "50"),
    ("1/f corner frequency (Hz)", "1/f corner frequency (Hz)", "Corner frequency for flicker noise", "value", "1000"),
    ("NTF zeros opitimization flag", "NTF zeros opitimization flag", "Method to optimize zeros in", "choice", "NTF 2"),
    ("Modulator passband", "Modulator passband", "Type of modulator passband", "choice", "Lowpass"),
    ("Center frequency", "Center frequency", "Center frequency of modulator", "value", "0"),
    ("Use custom value of H_inf", "Use custom value of H_inf", "Option to use custom value of H_inf", "toggle", "off"),
    ("Maximum out-of-band H_inf", "Maximum out-of-band H_inf", "Maximum out-of-band gain of", "value", "NTF 1.4"),
    ("Noise transfer function (NTF)", "Noise transfer function (NTF)", "Plot NTF", "toggle", "on"),
    ("NTF pole-zero plot", "NTF pole-zero plot", "Visualize pole and zero locations of NTF", "toggle", "off"),
    ("Signal transfer function (STF)", "Signal transfer function (STF)", "Plot", "choice", "STF"),
    ("Predict SNR", "Predict SNR", "Predict SNR for binary modulators", "toggle", "off"),
    ("Append plots", "Append plots", "Append plots to current figure", "toggle", "off"),
    ("Generate analysis plots", "Generate analysis plots", "Plot selected analysis functions button", "action", None),
    ("Export analysis data to workspace", "Export analysis data to workspace", "Export analyzed data to base workspace", "toggle", "off"),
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
    # Delta Sigma Modulator architecture：选择量，按文档取值分支
    _v = _get(values, "Delta Sigma Modulator architecture")
    if _v is None:
        parts.append("Architecture of delta-sigma modulator = CIFB")
    elif _same(_v, "CIFB"):
        parts.append("Architecture of delta-sigma modulator = CIFB")
    elif _same(_v, "CRFB"):
        parts.append("Architecture of delta-sigma modulator = CRFB")
    elif _same(_v, "CIFF"):
        parts.append("Architecture of delta-sigma modulator = CIFF")
    elif _same(_v, "CRFF"):
        parts.append("Architecture of delta-sigma modulator = CRFF")
    else:
        parts.append("Architecture of delta-sigma modulator = " + _one(_v))
    # Delta Sigma Modulator order：选择量，按文档取值分支
    _v = _get(values, "Delta Sigma Modulator order")
    if _v is None:
        parts.append("Order of delta-sigma modulator 2nd = order")
    elif _same(_v, "order"):
        parts.append("Order of delta-sigma modulator 2nd = order")
    elif _same(_v, "1st order"):
        parts.append("Order of delta-sigma modulator 2nd = 1st order")
    elif _same(_v, "3rd order"):
        parts.append("Order of delta-sigma modulator 2nd = 3rd order")
    elif _same(_v, "4th order"):
        parts.append("Order of delta-sigma modulator 2nd = 4th order")
    elif _same(_v, "5th order"):
        parts.append("Order of delta-sigma modulator 2nd = 5th order")
    elif _same(_v, "6th order"):
        parts.append("Order of delta-sigma modulator 2nd = 6th order")
    else:
        parts.append("Order of delta-sigma modulator 2nd = " + _one(_v))
    # System bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "System bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Bandwidth of delta-sigma modulator system = 1000")
    else:
        parts.append("Bandwidth of delta-sigma modulator system = " + _one(_v))
    # OSR：要填值或数据，取实例值或占位符
    _v = _get(values, "OSR")
    if _v in (None, ''):
        parts.append("Ratio of delta-sigma modulator sampling rate to = Nyquist rate 64")
    else:
        parts.append("Ratio of delta-sigma modulator sampling rate to = " + _one(_v))
    # Sampling frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampling frequency (Hz)")
    if _v in (None, ''):
        parts.append("Sampling frequency of delta-sigma modulator = 128e3")
    else:
        parts.append("Sampling frequency of delta-sigma modulator = " + _one(_v))
    # Quantizer levels：要填值或数据，取实例值或占位符
    _v = _get(values, "Quantizer levels")
    if _v in (None, ''):
        parts.append("Number of quantizer levels in delta-sigma modulator = 2")
    else:
        parts.append("Number of quantizer levels in delta-sigma modulator = " + _one(_v))
    # Quantizer output：要填值或数据，取实例值或占位符
    _v = _get(values, "Quantizer output")
    if _v in (None, ''):
        parts.append("Range of quantizer output = [-1,1]")
    else:
        parts.append("Range of quantizer output = " + _one(_v))
    # Enable dynamic range scaling：开关量，if/else 分支
    _v = _get(values, "Enable dynamic range scaling")
    if _v is None:
        parts.append("Enable dynamic range scaling of coefficients = off")
    elif _on(_v):
        parts.append("Enable dynamic range scaling of coefficients = on")
    else:
        parts.append("Enable dynamic range scaling of coefficients = off")
    # Use custom coefficient values：选择量，按文档取值分支
    _v = _get(values, "Use custom coefficient values")
    if _v is None:
        parts.append("Option to use custom values for coefficients = 'a', 'g', 'b', and 'c' off")
    elif _same(_v, "'a', 'g', 'b', and 'c' off"):
        parts.append("Option to use custom values for coefficients = 'a', 'g', 'b', and 'c' off")
    elif _same(_v, "on"):
        parts.append("Option to use custom values for coefficients = on")
    else:
        parts.append("Option to use custom values for coefficients = " + _one(_v))
    # Coefficient 'a'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'a'")
    if _v in (None, ''):
        parts.append("Feedback/feed-forward coefficients from/to the quantizer = [0.1601 0.6515]")
    else:
        parts.append("Feedback/feed-forward coefficients from/to the quantizer = " + _one(_v))
    # Coefficient 'g'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'g'")
    if _v in (None, ''):
        parts.append("Resonator coefficients = [0.0000]")
    else:
        parts.append("Resonator coefficients = " + _one(_v))
    # Coefficient 'b'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'b'")
    if _v in (None, ''):
        parts.append("Feed-in coefficients from the modulator input to each integrator = [0.1601 0.6515 1.0000]")
    else:
        parts.append("Feed-in coefficients from the modulator input to each integrator = " + _one(_v))
    # Coefficient 'c'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'c'")
    if _v in (None, ''):
        parts.append("Integrator inter-stage coefficients = [1.0000 1.0000]")
    else:
        parts.append("Integrator inter-stage coefficients = " + _one(_v))
    # Integrator opamp gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integrator opamp gain")
    if _v in (None, ''):
        parts.append("Open loop gain of op-amp = Inf")
    else:
        parts.append("Open loop gain of op-amp = " + _one(_v))
    # Enable Noise Impairment：开关量，if/else 分支
    _v = _get(values, "Enable Noise Impairment")
    if _v is None:
        parts.append("Enable noise calculations in delta-sigma modulator ADC = off")
    elif _on(_v):
        parts.append("Enable noise calculations in delta-sigma modulator ADC = on")
    else:
        parts.append("Enable noise calculations in delta-sigma modulator ADC = off")
    # Thermal noise value：要填值或数据，取实例值或占位符
    _v = _get(values, "Thermal noise value")
    if _v in (None, ''):
        parts.append("Thermal noise density = 200e-6")
    else:
        parts.append("Thermal noise density = " + _one(_v))
    # Reference resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference resistance (ohm)")
    if _v in (None, ''):
        parts.append("Reference resistance for power calculation = 50")
    else:
        parts.append("Reference resistance for power calculation = " + _one(_v))
    # 1/f corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "1/f corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("Corner frequency for flicker noise = 1000")
    else:
        parts.append("Corner frequency for flicker noise = " + _one(_v))
    # NTF zeros opitimization flag：选择量，按文档取值分支
    _v = _get(values, "NTF zeros opitimization flag")
    if _v is None:
        parts.append("Method to optimize zeros in = NTF 2")
    elif _same(_v, "NTF 2"):
        parts.append("Method to optimize zeros in = NTF 2")
    elif _same(_v, "0"):
        parts.append("Method to optimize zeros in = 0")
    elif _same(_v, "1"):
        parts.append("Method to optimize zeros in = 1")
    else:
        parts.append("Method to optimize zeros in = " + _one(_v))
    # Modulator passband：选择量，按文档取值分支
    _v = _get(values, "Modulator passband")
    if _v is None:
        parts.append("Type of modulator passband = Lowpass")
    elif _same(_v, "Lowpass"):
        parts.append("Type of modulator passband = Lowpass")
    elif _same(_v, "Bandpass"):
        parts.append("Type of modulator passband = Bandpass")
    else:
        parts.append("Type of modulator passband = " + _one(_v))
    # Center frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency")
    if _v in (None, ''):
        parts.append("Center frequency of modulator = 0")
    else:
        parts.append("Center frequency of modulator = " + _one(_v))
    # Use custom value of H_inf：开关量，if/else 分支
    _v = _get(values, "Use custom value of H_inf")
    if _v is None:
        parts.append("Option to use custom value of H_inf = off")
    elif _on(_v):
        parts.append("Option to use custom value of H_inf = on")
    else:
        parts.append("Option to use custom value of H_inf = off")
    # Maximum out-of-band H_inf：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum out-of-band H_inf")
    if _v in (None, ''):
        parts.append("Maximum out-of-band gain of = NTF 1.4")
    else:
        parts.append("Maximum out-of-band gain of = " + _one(_v))
    # Noise transfer function (NTF)：开关量，if/else 分支
    _v = _get(values, "Noise transfer function (NTF)")
    if _v is None:
        parts.append("Plot NTF = on")
    elif _on(_v):
        parts.append("Plot NTF = on")
    else:
        parts.append("Plot NTF = off")
    # NTF pole-zero plot：开关量，if/else 分支
    _v = _get(values, "NTF pole-zero plot")
    if _v is None:
        parts.append("Visualize pole and zero locations of NTF = off")
    elif _on(_v):
        parts.append("Visualize pole and zero locations of NTF = on")
    else:
        parts.append("Visualize pole and zero locations of NTF = off")
    # Signal transfer function (STF)：选择量，按文档取值分支
    _v = _get(values, "Signal transfer function (STF)")
    if _v is None:
        parts.append("Plot = STF")
    elif _same(_v, "STF"):
        parts.append("Plot = STF")
    else:
        parts.append("Plot = " + _one(_v))
    # Predict SNR：开关量，if/else 分支
    _v = _get(values, "Predict SNR")
    if _v is None:
        parts.append("Predict SNR for binary modulators = off")
    elif _on(_v):
        parts.append("Predict SNR for binary modulators = on")
    else:
        parts.append("Predict SNR for binary modulators = off")
    # Append plots：开关量，if/else 分支
    _v = _get(values, "Append plots")
    if _v is None:
        parts.append("Append plots to current figure = off")
    elif _on(_v):
        parts.append("Append plots to current figure = on")
    else:
        parts.append("Append plots to current figure = off")
    # Generate analysis plots：按钮型，只有帮助说明
    parts.append("Plot selected analysis functions")
    # Export analysis data to workspace：开关量，if/else 分支
    _v = _get(values, "Export analysis data to workspace")
    if _v is None:
        parts.append("Export analyzed data to base workspace = off")
    elif _on(_v):
        parts.append("Export analyzed data to base workspace = on")
    else:
        parts.append("Export analyzed data to base workspace = off")

