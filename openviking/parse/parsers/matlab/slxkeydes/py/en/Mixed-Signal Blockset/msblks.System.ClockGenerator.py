# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/Utilities/Clock_Generator.md
"""块描述：msblks.System.ClockGenerator（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "msblks.System.ClockGenerator"
TITLE = "Clock Generator"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Clock_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate clock signal with one or more phases"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Clock Generator block generates a clock signal with multiple output phases and detailed phase noise modeling. The signals at two output ports together model the output clock signal for each phase."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("vctrl", "input", "Voltage to control output frequency scalar | vector"),
    ("ReferenceOffset", "input", "Reference frequency offset scalar"),
    ("PhaseOffset", "input", "Duty cycle phase offset scalar"),
    ("clock0", "output", "Saturated output clock signal scalar"),
    ("clockTime0", "output", "Simulation time at last clock transition scalar"),
    ("Phase", "output", "Most recent clock phase of fundamental clock scalar"),
    ("clockValid", "output", "Variable-step discrete-sampled clock scalar"),
    ("clockTime", "output", "Absolute clock time of most recent clock change scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify using", "Specify using", "Define control sensitivity of clock generator", "choice", "Voltage sensitivity"),
    ("Voltage sensitivity (Hz/V)", "Voltage sensitivity (Hz/V)", "Measure of change in output frequency", "value", "100e6"),
    ("Free running frequency (Hz)", "Free running frequency (Hz)", "Output frequency without control voltage", "value", "10e9"),
    ("Control voltage (V)", "Control voltage (V)", "Control voltage values", "value", "[-5 0 5]"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "Clock generator output frequency values", "value", "[9.9e9 10e9 10.5e9]"),
    ("Output amplitude (V)", "Output amplitude (V)", "Maximum amplitude of clock generator output voltage", "value", "1"),
    ("Phase unit", "Phase unit", "Units of output phase and duty cycle", "choice", "Degrees"),
    ("Output phase", "Output phase", "Phases of output clock signals", "value", "[0]"),
    ("Output duty cycle", "Output duty cycle", "Duty cycle of the output clock signals", "value", "[180]"),
    ("PhaseOffsetPort", "PhaseOffsetPort", "Define duty cycle phase offset through an input port", "toggle", "on"),
    ("Phase offset (symbol time)", "Phase offset (symbol time)", "Duty cycle phase offset", "value", "0"),
    ("ReferenceOffsetPort", "ReferenceOffsetPort", "Define reference frequency offset through an input port", "toggle", "on"),
    ("Reference clock frequency offset (ppm)", "Reference clock frequency offset (ppm)", "Factor by which nominal output frequency is to be offset", "value", "0"),
    ("Simulate using", "Simulate using", "Select simulation mode", "choice", "Code generation"),
    ("Add phase noise", "Add phase noise", "Add phase noise as a function of frequency", "toggle", "on"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "Frequency offsets of specified phase noise from carrier frequency", "value", "[30e3 100e3 1e6 3e6 10e6]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Specified phase noise power at phase noise frequency offsets relative to the carrier", "value", "[-56 -106 -132 -143 -152]"),
    ("Estimate phase noise parameters", "Estimate phase noise parameters", "Estimate phase noise parameters from measured phase noise data button", "action", None),
    ("Period jitter (S)", "Period jitter (S)", "Standard deviation of period jitter", "value", "1.7e-15"),
    ("Flicker corner frequency (Hz)", "Flicker corner frequency (Hz)", "Corner frequency of flicker noise", "value", "0"),
    ("Customize flicker exponent (Advanced feature)", "Customize flicker exponent (Advanced feature)", "Customize flicker noise power spectral distribution", "toggle", "off"),
    ("Flicker exponent", "Flicker exponent", "Flicker noise power exponent", "value", "1.0"),
    ("Plot fit", "Plot fit", "Plot fitted phase noise profile button", "action", None),
    ("Symbol time (s)", "Symbol time (s)", "Time of single symbol duration", "value", "100e-12"),
    ("Sample interval (s)", "Sample interval (s)", "Uniform time step of waveform", "value", "6.25e-12"),
    ("Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "Modulation scheme", "choice", "2"),
    ("Input waveform type", "Input waveform type", "Type of input waveform", "choice", "Sample"),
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
    # Specify using：选择量，按文档取值分支
    _v = _get(values, "Specify using")
    if _v is None:
        parts.append("Define control sensitivity of clock generator = Voltage sensitivity")
    elif _same(_v, "Voltage sensitivity"):
        parts.append("Define control sensitivity of clock generator = Voltage sensitivity")
    elif _same(_v, "Output frequency vs. control voltage"):
        parts.append("Define control sensitivity of clock generator = Output frequency vs. control voltage")
    elif _same(_v, "Period offset"):
        parts.append("Define control sensitivity of clock generator = Period offset")
    else:
        parts.append("Define control sensitivity of clock generator = " + _one(_v))
    # Voltage sensitivity (Hz/V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sensitivity (Hz/V)")
    if _v in (None, ''):
        parts.append("Measure of change in output frequency = 100e6")
    else:
        parts.append("Measure of change in output frequency = " + _one(_v))
    # Free running frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Free running frequency (Hz)")
    if _v in (None, ''):
        parts.append("Output frequency without control voltage = 10e9")
    else:
        parts.append("Output frequency without control voltage = " + _one(_v))
    # Control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control voltage (V)")
    if _v in (None, ''):
        parts.append("Control voltage values = [-5 0 5]")
    else:
        parts.append("Control voltage values = " + _one(_v))
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("Clock generator output frequency values = [9.9e9 10e9 10.5e9]")
    else:
        parts.append("Clock generator output frequency values = " + _one(_v))
    # Output amplitude (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output amplitude (V)")
    if _v in (None, ''):
        parts.append("Maximum amplitude of clock generator output voltage = 1")
    else:
        parts.append("Maximum amplitude of clock generator output voltage = " + _one(_v))
    # Phase unit：选择量，按文档取值分支
    _v = _get(values, "Phase unit")
    if _v is None:
        parts.append("Units of output phase and duty cycle = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("Units of output phase and duty cycle = Degrees")
    elif _same(_v, "Fraction of a clock cycle"):
        parts.append("Units of output phase and duty cycle = Fraction of a clock cycle")
    else:
        parts.append("Units of output phase and duty cycle = " + _one(_v))
    # Output phase：要填值或数据，取实例值或占位符
    _v = _get(values, "Output phase")
    if _v in (None, ''):
        parts.append("Phases of output clock signals = [0]")
    else:
        parts.append("Phases of output clock signals = " + _one(_v))
    # Output duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Output duty cycle")
    if _v in (None, ''):
        parts.append("Duty cycle of the output clock signals = [180]")
    else:
        parts.append("Duty cycle of the output clock signals = " + _one(_v))
    # PhaseOffsetPort：开关量，if/else 分支
    _v = _get(values, "PhaseOffsetPort")
    if _v is None:
        parts.append("Define duty cycle phase offset through an input port = on")
    elif _on(_v):
        parts.append("Define duty cycle phase offset through an input port = on")
    else:
        parts.append("Define duty cycle phase offset through an input port = off")
    # Phase offset (symbol time)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (symbol time)")
    if _v in (None, ''):
        parts.append("Duty cycle phase offset = 0")
    else:
        parts.append("Duty cycle phase offset = " + _one(_v))
    # ReferenceOffsetPort：开关量，if/else 分支
    _v = _get(values, "ReferenceOffsetPort")
    if _v is None:
        parts.append("Define reference frequency offset through an input port = on")
    elif _on(_v):
        parts.append("Define reference frequency offset through an input port = on")
    else:
        parts.append("Define reference frequency offset through an input port = off")
    # Reference clock frequency offset (ppm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference clock frequency offset (ppm)")
    if _v in (None, ''):
        parts.append("Factor by which nominal output frequency is to be offset = 0")
    else:
        parts.append("Factor by which nominal output frequency is to be offset = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Select simulation mode = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Select simulation mode = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Select simulation mode = Interpreted execution")
    else:
        parts.append("Select simulation mode = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("Add phase noise as a function of frequency = on")
    elif _on(_v):
        parts.append("Add phase noise as a function of frequency = on")
    else:
        parts.append("Add phase noise as a function of frequency = off")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Frequency offsets of specified phase noise from carrier frequency = [30e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("Frequency offsets of specified phase noise from carrier frequency = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Specified phase noise power at phase noise frequency offsets relative to the carrier = [-56 -106 -132 -143 -152]")
    else:
        parts.append("Specified phase noise power at phase noise frequency offsets relative to the carrier = " + _one(_v))
    # Estimate phase noise parameters：按钮型，只有帮助说明
    parts.append("Estimate phase noise parameters from measured phase noise data")
    # Period jitter (S)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period jitter (S)")
    if _v in (None, ''):
        parts.append("Standard deviation of period jitter = 1.7e-15")
    else:
        parts.append("Standard deviation of period jitter = " + _one(_v))
    # Flicker corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("Corner frequency of flicker noise = 0")
    else:
        parts.append("Corner frequency of flicker noise = " + _one(_v))
    # Customize flicker exponent (Advanced feature)：开关量，if/else 分支
    _v = _get(values, "Customize flicker exponent (Advanced feature)")
    if _v is None:
        parts.append("Customize flicker noise power spectral distribution = off")
    elif _on(_v):
        parts.append("Customize flicker noise power spectral distribution = on")
    else:
        parts.append("Customize flicker noise power spectral distribution = off")
    # Flicker exponent：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker exponent")
    if _v in (None, ''):
        parts.append("Flicker noise power exponent = 1.0")
    else:
        parts.append("Flicker noise power exponent = " + _one(_v))
    # Plot fit：按钮型，只有帮助说明
    parts.append("Plot fitted phase noise profile")
    # Symbol time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol time (s)")
    if _v in (None, ''):
        parts.append("Time of single symbol duration = 100e-12")
    else:
        parts.append("Time of single symbol duration = " + _one(_v))
    # Sample interval (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample interval (s)")
    if _v in (None, ''):
        parts.append("Uniform time step of waveform = 6.25e-12")
    else:
        parts.append("Uniform time step of waveform = " + _one(_v))
    # Modulation (2:NRZ, 3:PAM3, 4:PAM4)：选择量，按文档取值分支
    _v = _get(values, "Modulation (2:NRZ, 3:PAM3, 4:PAM4)")
    if _v is None:
        parts.append("Modulation scheme = 2")
    elif _same(_v, "2"):
        parts.append("Modulation scheme = 2")
    elif _same(_v, "3"):
        parts.append("Modulation scheme = 3")
    elif _same(_v, "4"):
        parts.append("Modulation scheme = 4")
    else:
        parts.append("Modulation scheme = " + _one(_v))
    # Input waveform type：选择量，按文档取值分支
    _v = _get(values, "Input waveform type")
    if _v is None:
        parts.append("Type of input waveform = Sample")
    elif _same(_v, "Sample"):
        parts.append("Type of input waveform = Sample")
    elif _same(_v, "Impulse"):
        parts.append("Type of input waveform = Impulse")
    else:
        parts.append("Type of input waveform = " + _one(_v))

