# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Systems/IQ_Modulator.md
"""块描述：IQ Modulator（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IQ Modulator"
TITLE = "IQ Modulator"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Systems/IQ_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Convert baseband signal to RF signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The IQ Modulator converts a baseband signal to RF signal and models an IQ modulator with impairments. I stands for the in-phase component of the signal and Q stands for the quadrature phase component of the signal."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of conversion gain", "Source of conversion gain", "Source parameter of conversion gain", "choice", "Available power gain"),
    ("Available power gain", "Available power gain", "Ratio of power of SSB at output to input power at", "value", "I 0 dB"),
    ("Open circuit voltage gain", "Open circuit voltage gain", "Open circuit voltage gain 0", "value", "dB"),
    ("Polynomial coefficients", "Polynomial coefficients", "Coefficients of polynomial specifying voltage gain", "value", "[0 1]"),
    ("Local oscillator frequency", "Local oscillator frequency", "Local oscillator", "value", "(LO) frequency 0 Hz"),
    ("Input impedance (Ohm)", "Input impedance (Ohm)", "Input impedance of", "value", "IQ modulator 50"),
    ("Output impedance (Ohm)", "Output impedance (Ohm)", "Output impedance of", "value", "IQ modulator 50"),
    ("Add Image Reject filters", "Add Image Reject filters", "Image reject", "choice", "(IR) filter parameters off"),
    ("Add Channel Select filter", "Add Channel Select filter", "Channel select", "choice", "(CS) filter parameters off"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "Ground and hide terminals", "toggle", "on"),
    ("Edit System", "Edit System", "Break IQ modulator block links and replace internal variables by appropriate values button", "action", None),
    ("I/Q gain mismatch", "I/Q gain mismatch", "Gain difference between I and", "value", "Q branches 0 dB"),
    ("I/Q phase mismatch", "I/Q phase mismatch", "Phase difference between I and", "value", "Q branches 0 degrees"),
    ("LO to RF isolation", "LO to RF isolation", "Ratio of magnitude between LO voltage to leaked", "value", "RF voltage inf dB"),
    ("Noise floor (dBm/Hz)", "Noise floor (dBm/Hz)", "Single-sided noise power spectral distribution", "value", "-inf"),
    ("Add phase noise", "Add phase noise", "Add phase noise", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "Phase noise frequency offset", "value", "1"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Phase noise level", "value", "-Inf"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "Impulse response duration 1e-10", "value", "s"),
    ("Plot phase noise characteristics", "Plot phase noise characteristics", "Phase noise magnitude response button", "action", None),
    ("Nonlinear polynomial type", "Nonlinear polynomial type", "Polynomial nonlinearity", "choice", "Even and odd order"),
    ("Intercept points convention", "Intercept points convention", "Intercept points convention", "choice", "Output"),
    ("IP2", "IP2", "Second-order intercept point inf", "value", "dBm"),
    ("IP3", "IP3", "Third-order intercept point inf", "value", "dBm"),
    ("1-dB gain compression power", "1-dB gain compression power", "1-dB gain compression power inf", "value", "dBm"),
    ("Output saturation power", "Output saturation power", "Output saturation power inf", "value", "dBm"),
    ("Gain compression at saturation", "Gain compression at saturation", "Gain compression at saturation inf", "value", "dBm"),
    ("Design method", "Design method", "Simulation type", "choice", "Ideal"),
    ("Filter type", "Filter type", "Filter type", "choice", "Lowpass"),
    ("Implementation", "Implementation", "Implementation LC", "choice", "Tee"),
    ("Passband edge frequency", "Passband edge frequency", "Passband edge frequency 2", "value", "GHz"),
    ("Implement using filter order", "Implement using filter order", "Implement using filter order", "toggle", "on"),
    ("Filter order", "Filter order", "Filter order", "value", "3"),
    ("Passband frequency", "Passband frequency", "Passband frequency for lowpass and highpass filters scalar", "value", None),
    ("Passband frequencies", "Passband frequencies", "Passband frequencies for bandpass filters", "value", "[2 3] GHz"),
    ("Passband attenuation (dB)", "Passband attenuation (dB)", "Passband attenuation", "value", "10*log10(2)"),
    ("Stopband frequencies", "Stopband frequencies", "Stopband frequencies for bandstop filters", "value", "[2.1 2.9] GHz"),
    ("Stopband edge frequencies", "Stopband edge frequencies", "Stopband edge frequencies for ideal bandstop filters", "value", "[2.1 2.9] GHz"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "Stopband attenuation", "value", "40"),
    ("Source impedance (Ohm)", "Source impedance (Ohm)", "Input source resistance", "value", "50"),
    ("Load impedance (Ohm)", "Load impedance (Ohm)", "Output load resistance", "value", "50"),
    ("Export", "Export", "Save filter design to a file button", "action", None),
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
    # Source of conversion gain：选择量，按文档取值分支
    _v = _get(values, "Source of conversion gain")
    if _v is None:
        parts.append("Source parameter of conversion gain = Available power gain")
    elif _same(_v, "Available power gain"):
        parts.append("Source parameter of conversion gain = Available power gain")
    elif _same(_v, "Open circuit voltage gain"):
        parts.append("Source parameter of conversion gain = Open circuit voltage gain")
    elif _same(_v, "Polynomial coefficients"):
        parts.append("Source parameter of conversion gain = Polynomial coefficients")
    else:
        parts.append("Source parameter of conversion gain = " + _one(_v))
    # Available power gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Available power gain")
    if _v in (None, ''):
        parts.append("Ratio of power of SSB at output to input power at = I 0 dB")
    else:
        parts.append("Ratio of power of SSB at output to input power at = " + _one(_v))
    # Open circuit voltage gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage gain")
    if _v in (None, ''):
        parts.append("Open circuit voltage gain 0 = dB")
    else:
        parts.append("Open circuit voltage gain 0 = " + _one(_v))
    # Polynomial coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Polynomial coefficients")
    if _v in (None, ''):
        parts.append("Coefficients of polynomial specifying voltage gain = [0 1]")
    else:
        parts.append("Coefficients of polynomial specifying voltage gain = " + _one(_v))
    # Local oscillator frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Local oscillator frequency")
    if _v in (None, ''):
        parts.append("Local oscillator = (LO) frequency 0 Hz")
    else:
        parts.append("Local oscillator = " + _one(_v))
    # Input impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Input impedance of = IQ modulator 50")
    else:
        parts.append("Input impedance of = " + _one(_v))
    # Output impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Output impedance of = IQ modulator 50")
    else:
        parts.append("Output impedance of = " + _one(_v))
    # Add Image Reject filters：选择量，按文档取值分支
    _v = _get(values, "Add Image Reject filters")
    if _v is None:
        parts.append("Image reject = (IR) filter parameters off")
    elif _same(_v, "(IR) filter parameters off"):
        parts.append("Image reject = (IR) filter parameters off")
    elif _same(_v, "on"):
        parts.append("Image reject = on")
    else:
        parts.append("Image reject = " + _one(_v))
    # Add Channel Select filter：选择量，按文档取值分支
    _v = _get(values, "Add Channel Select filter")
    if _v is None:
        parts.append("Channel select = (CS) filter parameters off")
    elif _same(_v, "(CS) filter parameters off"):
        parts.append("Channel select = (CS) filter parameters off")
    elif _same(_v, "on"):
        parts.append("Channel select = on")
    else:
        parts.append("Channel select = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("Ground and hide terminals = on")
    elif _on(_v):
        parts.append("Ground and hide terminals = on")
    else:
        parts.append("Ground and hide terminals = off")
    # Edit System：按钮型，只有帮助说明
    parts.append("Break IQ modulator block links and replace internal variables by appropriate values")
    # I/Q gain mismatch：要填值或数据，取实例值或占位符
    _v = _get(values, "I/Q gain mismatch")
    if _v in (None, ''):
        parts.append("Gain difference between I and = Q branches 0 dB")
    else:
        parts.append("Gain difference between I and = " + _one(_v))
    # I/Q phase mismatch：要填值或数据，取实例值或占位符
    _v = _get(values, "I/Q phase mismatch")
    if _v in (None, ''):
        parts.append("Phase difference between I and = Q branches 0 degrees")
    else:
        parts.append("Phase difference between I and = " + _one(_v))
    # LO to RF isolation：要填值或数据，取实例值或占位符
    _v = _get(values, "LO to RF isolation")
    if _v in (None, ''):
        parts.append("Ratio of magnitude between LO voltage to leaked = RF voltage inf dB")
    else:
        parts.append("Ratio of magnitude between LO voltage to leaked = " + _one(_v))
    # Noise floor (dBm/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise floor (dBm/Hz)")
    if _v in (None, ''):
        parts.append("Single-sided noise power spectral distribution = -inf")
    else:
        parts.append("Single-sided noise power spectral distribution = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("Add phase noise = off")
    elif _on(_v):
        parts.append("Add phase noise = on")
    else:
        parts.append("Add phase noise = off")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Phase noise frequency offset = 1")
    else:
        parts.append("Phase noise frequency offset = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise level = -Inf")
    else:
        parts.append("Phase noise level = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("Automatically estimate impulse response duration = on")
    elif _on(_v):
        parts.append("Automatically estimate impulse response duration = on")
    else:
        parts.append("Automatically estimate impulse response duration = off")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("Impulse response duration 1e-10 = s")
    else:
        parts.append("Impulse response duration 1e-10 = " + _one(_v))
    # Plot phase noise characteristics：按钮型，只有帮助说明
    parts.append("Phase noise magnitude response")
    # Nonlinear polynomial type：选择量，按文档取值分支
    _v = _get(values, "Nonlinear polynomial type")
    if _v is None:
        parts.append("Polynomial nonlinearity = Even and odd order")
    elif _same(_v, "Even and odd order"):
        parts.append("Polynomial nonlinearity = Even and odd order")
    elif _same(_v, "Odd order"):
        parts.append("Polynomial nonlinearity = Odd order")
    else:
        parts.append("Polynomial nonlinearity = " + _one(_v))
    # Intercept points convention：选择量，按文档取值分支
    _v = _get(values, "Intercept points convention")
    if _v is None:
        parts.append("Intercept points convention = Output")
    elif _same(_v, "Output"):
        parts.append("Intercept points convention = Output")
    elif _same(_v, "Input"):
        parts.append("Intercept points convention = Input")
    else:
        parts.append("Intercept points convention = " + _one(_v))
    # IP2：要填值或数据，取实例值或占位符
    _v = _get(values, "IP2")
    if _v in (None, ''):
        parts.append("Second-order intercept point inf = dBm")
    else:
        parts.append("Second-order intercept point inf = " + _one(_v))
    # IP3：要填值或数据，取实例值或占位符
    _v = _get(values, "IP3")
    if _v in (None, ''):
        parts.append("Third-order intercept point inf = dBm")
    else:
        parts.append("Third-order intercept point inf = " + _one(_v))
    # 1-dB gain compression power：要填值或数据，取实例值或占位符
    _v = _get(values, "1-dB gain compression power")
    if _v in (None, ''):
        parts.append("1-dB gain compression power inf = dBm")
    else:
        parts.append("1-dB gain compression power inf = " + _one(_v))
    # Output saturation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation power")
    if _v in (None, ''):
        parts.append("Output saturation power inf = dBm")
    else:
        parts.append("Output saturation power inf = " + _one(_v))
    # Gain compression at saturation：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain compression at saturation")
    if _v in (None, ''):
        parts.append("Gain compression at saturation inf = dBm")
    else:
        parts.append("Gain compression at saturation inf = " + _one(_v))
    # Design method：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("Simulation type = Ideal")
    elif _same(_v, "Ideal"):
        parts.append("Simulation type = Ideal")
    elif _same(_v, "Butterworth"):
        parts.append("Simulation type = Butterworth")
    elif _same(_v, "Chebyshev"):
        parts.append("Simulation type = Chebyshev")
    else:
        parts.append("Simulation type = " + _one(_v))
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("Filter type = Lowpass")
    elif _same(_v, "Lowpass"):
        parts.append("Filter type = Lowpass")
    elif _same(_v, "Highpass"):
        parts.append("Filter type = Highpass")
    elif _same(_v, "Bandpass"):
        parts.append("Filter type = Bandpass")
    elif _same(_v, "Bandstop"):
        parts.append("Filter type = Bandstop")
    else:
        parts.append("Filter type = " + _one(_v))
    # Implementation：选择量，按文档取值分支
    _v = _get(values, "Implementation")
    if _v is None:
        parts.append("Implementation LC = Tee")
    elif _same(_v, "Tee"):
        parts.append("Implementation LC = Tee")
    elif _same(_v, "LC Pi"):
        parts.append("Implementation LC = LC Pi")
    elif _same(_v, "Transfer function"):
        parts.append("Implementation LC = Transfer function")
    elif _same(_v, "Constant per carrier"):
        parts.append("Implementation LC = Constant per carrier")
    elif _same(_v, "Frequency Domain"):
        parts.append("Implementation LC = Frequency Domain")
    else:
        parts.append("Implementation LC = " + _one(_v))
    # Passband edge frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband edge frequency")
    if _v in (None, ''):
        parts.append("Passband edge frequency 2 = GHz")
    else:
        parts.append("Passband edge frequency 2 = " + _one(_v))
    # Implement using filter order：开关量，if/else 分支
    _v = _get(values, "Implement using filter order")
    if _v is None:
        parts.append("Implement using filter order = on")
    elif _on(_v):
        parts.append("Implement using filter order = on")
    else:
        parts.append("Implement using filter order = off")
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("Filter order = 3")
    else:
        parts.append("Filter order = " + _one(_v))
    # Passband frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband frequency")
    if _v not in (None, ''):
        parts.append("Passband frequency for lowpass and highpass filters scalar = " + _one(_v))
    # Passband frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband frequencies")
    if _v in (None, ''):
        parts.append("Passband frequencies for bandpass filters = [2 3] GHz")
    else:
        parts.append("Passband frequencies for bandpass filters = " + _one(_v))
    # Passband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband attenuation (dB)")
    if _v in (None, ''):
        parts.append("Passband attenuation = 10*log10(2)")
    else:
        parts.append("Passband attenuation = " + _one(_v))
    # Stopband frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband frequencies")
    if _v in (None, ''):
        parts.append("Stopband frequencies for bandstop filters = [2.1 2.9] GHz")
    else:
        parts.append("Stopband frequencies for bandstop filters = " + _one(_v))
    # Stopband edge frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband edge frequencies")
    if _v in (None, ''):
        parts.append("Stopband edge frequencies for ideal bandstop filters = [2.1 2.9] GHz")
    else:
        parts.append("Stopband edge frequencies for ideal bandstop filters = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("Stopband attenuation = 40")
    else:
        parts.append("Stopband attenuation = " + _one(_v))
    # Source impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Input source resistance = 50")
    else:
        parts.append("Input source resistance = " + _one(_v))
    # Load impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Load impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Output load resistance = 50")
    else:
        parts.append("Output load resistance = " + _one(_v))
    # Export：按钮型，只有帮助说明
    parts.append("Save filter design to a file")

