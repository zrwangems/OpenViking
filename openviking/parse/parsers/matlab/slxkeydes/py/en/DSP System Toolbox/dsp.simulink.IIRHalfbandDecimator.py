# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Multirate Filters/IIR_Halfband_Decimator.md
"""块描述：dsp.simulink.IIRHalfbandDecimator（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.IIRHalfbandDecimator"
TITLE = "IIR Halfband Decimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Multirate Filters/IIR_Halfband_Decimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decimate signal using polyphase IIR halfband filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The IIR Halfband Decimator block performs polyphase decimation of the input signal by a factor of 2. To design the halfband filter, you can specify the block to use an elliptic design or a quasi-linear phase design."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "Input signal column vector | matrix"),
    ("coeffs1", "input", "Branch 1 allpass polynomial coefficients N -by- 1 vector | N -by- 2 matrix"),
    ("coeffs2", "input", "Branch 2 allpass polynomial coefficients N -by- 1 vector | N -by- 2 matrix"),
    ("LP", "output", "Lowpass subband of decimator output column vector | matrix"),
    ("HP", "output", "Highpass subband of decimator output column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter specification", "Filter specification", "Filter design parameters", "choice", "Transition width and stopband attenuation"),
    ("Transition width (Hz)", "Transition width (Hz)", "Transition width in", "value", "Hz 4.1e3"),
    ("Filter order", "Filter order", "Order of the", "value", "IIR halfband filter 9"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "Minimum attenuation needed in stopband", "value", "80"),
    ("Design method", "Design method", "Design method", "choice", "Elliptic"),
    ("Internal allpass structure", "Internal allpass structure", "Internal allpass filter implementation structure", "choice", "Minimum multiplier"),
    ("Make the first branch a pure delay", "Make the first branch a pure delay", "Make first branch a pure delay", "toggle", "off"),
    ("Delay length in samples for branch 1", "Delay length in samples for branch 1", "Length of delay", "value", "1"),
    ("Specify coefficients from input port", "Specify coefficients from input port", "Specify coefficients from input port", "toggle", "off"),
    ("Branch 1 allpass polynomial coefficients", "Branch 1 allpass polynomial coefficients", "Allpass polynomial filter coefficients of first branch", "choice", "[0.1284563; 0.7906755]"),
    ("Branch 2 allpass polynomial coefficients", "Branch 2 allpass polynomial coefficients", "Allpass polynomial filter coefficients of second branch", "choice", "[0.4295667]"),
    ("Branch 1 Wave Digital coefficients", "Branch 1 Wave Digital coefficients", "Allpass filter coefficients of first branch in wave digital filter form", "choice", "[0.1284563; 0.7906755]"),
    ("Branch 2 Wave Digital coefficients", "Branch 2 Wave Digital coefficients", "Allpass filter coefficients of second branch in wave digital filter form", "choice", "[0.4295667]"),
    ("Last section of branch 2 is first order", "Last section of branch 2 is first order", "Last section of branch 2 is first order", "toggle", "off"),
    ("Output highpass subband", "Output highpass subband", "Output highpass subband", "toggle", "off"),
    ("Sample rate mode", "Sample rate mode", "Mode to specify the input sample rate Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Sample rate of input signal", "value", "44100"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "toggle", "off"),
    ("View Filter Response", "View Filter Response", "View Filter Response button", "action", None),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Filter specification：选择量，按文档取值分支
    _v = _get(values, "Filter specification")
    if _v is None:
        parts.append("Filter design parameters = Transition width and stopband attenuation")
    elif _same(_v, "Transition width and stopband attenuation"):
        parts.append("Filter design parameters = Transition width and stopband attenuation")
    elif _same(_v, "Filter order and transition width"):
        parts.append("Filter design parameters = Filter order and transition width")
    elif _same(_v, "Filter order and stopband attenuation"):
        parts.append("Filter design parameters = Filter order and stopband attenuation")
    elif _same(_v, "Coefficients"):
        parts.append("Filter design parameters = Coefficients")
    else:
        parts.append("Filter design parameters = " + _one(_v))
    # Transition width (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Transition width (Hz)")
    if _v in (None, ''):
        parts.append("Transition width in = Hz 4.1e3")
    else:
        parts.append("Transition width in = " + _one(_v))
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("Order of the = IIR halfband filter 9")
    else:
        parts.append("Order of the = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("Minimum attenuation needed in stopband = 80")
    else:
        parts.append("Minimum attenuation needed in stopband = " + _one(_v))
    # Design method：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("Design method = Elliptic")
    elif _same(_v, "Elliptic"):
        parts.append("Design method = Elliptic")
    elif _same(_v, "Quasi-linear phase"):
        parts.append("Design method = Quasi-linear phase")
    else:
        parts.append("Design method = " + _one(_v))
    # Internal allpass structure：选择量，按文档取值分支
    _v = _get(values, "Internal allpass structure")
    if _v is None:
        parts.append("Internal allpass filter implementation structure = Minimum multiplier")
    elif _same(_v, "Minimum multiplier"):
        parts.append("Internal allpass filter implementation structure = Minimum multiplier")
    elif _same(_v, "Wave Digital Filter"):
        parts.append("Internal allpass filter implementation structure = Wave Digital Filter")
    else:
        parts.append("Internal allpass filter implementation structure = " + _one(_v))
    # Make the first branch a pure delay：开关量，if/else 分支
    _v = _get(values, "Make the first branch a pure delay")
    if _v is None:
        parts.append("Make first branch a pure delay = off")
    elif _on(_v):
        parts.append("Make first branch a pure delay = on")
    else:
        parts.append("Make first branch a pure delay = off")
    # Delay length in samples for branch 1：要填值或数据，取实例值或占位符
    _v = _get(values, "Delay length in samples for branch 1")
    if _v in (None, ''):
        parts.append("Length of delay = 1")
    else:
        parts.append("Length of delay = " + _one(_v))
    # Specify coefficients from input port：开关量，if/else 分支
    _v = _get(values, "Specify coefficients from input port")
    if _v is None:
        parts.append("Specify coefficients from input port = off")
    elif _on(_v):
        parts.append("Specify coefficients from input port = on")
    else:
        parts.append("Specify coefficients from input port = off")
    # Branch 1 allpass polynomial coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 1 allpass polynomial coefficients")
    if _v is None:
        parts.append("Allpass polynomial filter coefficients of first branch = [0.1284563; 0.7906755]")
    elif _same(_v, "[0.1284563; 0.7906755]"):
        parts.append("Allpass polynomial filter coefficients of first branch = [0.1284563; 0.7906755]")
    elif _same(_v, "N -by- 1"):
        parts.append("Allpass polynomial filter coefficients of first branch = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("Allpass polynomial filter coefficients of first branch = N -by- 2")
    else:
        parts.append("Allpass polynomial filter coefficients of first branch = " + _one(_v))
    # Branch 2 allpass polynomial coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 2 allpass polynomial coefficients")
    if _v is None:
        parts.append("Allpass polynomial filter coefficients of second branch = [0.4295667]")
    elif _same(_v, "[0.4295667]"):
        parts.append("Allpass polynomial filter coefficients of second branch = [0.4295667]")
    elif _same(_v, "N -by- 1"):
        parts.append("Allpass polynomial filter coefficients of second branch = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("Allpass polynomial filter coefficients of second branch = N -by- 2")
    else:
        parts.append("Allpass polynomial filter coefficients of second branch = " + _one(_v))
    # Branch 1 Wave Digital coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 1 Wave Digital coefficients")
    if _v is None:
        parts.append("Allpass filter coefficients of first branch in wave digital filter form = [0.1284563; 0.7906755]")
    elif _same(_v, "[0.1284563; 0.7906755]"):
        parts.append("Allpass filter coefficients of first branch in wave digital filter form = [0.1284563; 0.7906755]")
    elif _same(_v, "N -by- 1"):
        parts.append("Allpass filter coefficients of first branch in wave digital filter form = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("Allpass filter coefficients of first branch in wave digital filter form = N -by- 2")
    else:
        parts.append("Allpass filter coefficients of first branch in wave digital filter form = " + _one(_v))
    # Branch 2 Wave Digital coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 2 Wave Digital coefficients")
    if _v is None:
        parts.append("Allpass filter coefficients of second branch in wave digital filter form = [0.4295667]")
    elif _same(_v, "[0.4295667]"):
        parts.append("Allpass filter coefficients of second branch in wave digital filter form = [0.4295667]")
    elif _same(_v, "N -by- 1"):
        parts.append("Allpass filter coefficients of second branch in wave digital filter form = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("Allpass filter coefficients of second branch in wave digital filter form = N -by- 2")
    else:
        parts.append("Allpass filter coefficients of second branch in wave digital filter form = " + _one(_v))
    # Last section of branch 2 is first order：开关量，if/else 分支
    _v = _get(values, "Last section of branch 2 is first order")
    if _v is None:
        parts.append("Last section of branch 2 is first order = off")
    elif _on(_v):
        parts.append("Last section of branch 2 is first order = on")
    else:
        parts.append("Last section of branch 2 is first order = off")
    # Output highpass subband：开关量，if/else 分支
    _v = _get(values, "Output highpass subband")
    if _v is None:
        parts.append("Output highpass subband = off")
    elif _on(_v):
        parts.append("Output highpass subband = on")
    else:
        parts.append("Output highpass subband = off")
    # Sample rate mode：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("Mode to specify the input sample rate Use normalized frequency = (0 to 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("Mode to specify the input sample rate Use normalized frequency = (0 to 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("Mode to specify the input sample rate Use normalized frequency = Specify on dialog")
    elif _same(_v, "Inherit from input port"):
        parts.append("Mode to specify the input sample rate Use normalized frequency = Inherit from input port")
    else:
        parts.append("Mode to specify the input sample rate Use normalized frequency = " + _one(_v))
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of input signal = 44100")
    else:
        parts.append("Sample rate of input signal = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    elif _on(_v):
        parts.append("Allow arbitrary frame length for fixed-size input signals = on")
    else:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View Filter Response")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

