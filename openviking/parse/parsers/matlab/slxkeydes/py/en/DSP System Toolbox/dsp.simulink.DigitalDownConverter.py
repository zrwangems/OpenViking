# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Operations/Digital_Down_Converter.md
"""块描述：dsp.simulink.DigitalDownConverter（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.DigitalDownConverter"
TITLE = "Digital Down-Converter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Digital_Down_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Translate digital signal from intermediate frequency (IF) band to baseband and decimate it"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Digital Down-Converter (DDC) block converts a digitized real signal centered at an intermediate frequency (IF) to a baseband complex signal centered at zero frequency."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "Data input column vector | matrix"),
    ("Osc", "input", "Oscillator signal column vector | matrix"),
    ("Output 1", "output", "Downconverted and downsampled signal column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Decimation factor", "Decimation factor", "Decimation factor", "value", "100"),
    ("Minimum order filter design", "Minimum order filter design", "Design minimum-order filter", "toggle", "on"),
    ("Number of sections of CIC decimator", "Number of sections of CIC decimator", "Number of sections in", "value", "CIC decimator 3"),
    ("Order of third filter stage", "Order of third filter stage", "Order of third filter stage", "value", "10"),
    ("Source of stopband frequency", "Source of stopband frequency", "Source of stopband frequency", "choice", "Auto"),
    ("Type of oscillator", "Type of oscillator", "Type of oscillator", "choice", "Sine wave"),
    ("Center frequency of output signal", "Center frequency of output signal", "Center frequency of output signal", "value", "0.9333"),
    ("Order of CIC compensation filter stage", "Order of CIC compensation filter stage", "Order of", "value", "CIC compensation filter stage 12"),
    ("Two-sided bandwidth of input signal", "Two-sided bandwidth of input signal", "Two-sided bandwidth of input signal", "value", "0.0133"),
    ("Stopband frequency", "Stopband frequency", "Stopband frequency", "value", "0.01"),
    ("Passband ripple of cascade response (dB)", "Passband ripple of cascade response (dB)", "Passband ripple of cascade response", "value", "0.1"),
    ("Stopband attenuation of cascade response (dB)", "Stopband attenuation of cascade response (dB)", "Stopband attenuation of cascade response", "value", "60"),
    ("Number of NCO accumulator bits", "Number of NCO accumulator bits", "Number of", "value", "NCO accumulator bits 16"),
    ("Number of NCO quantized accumulator bits", "Number of NCO quantized accumulator bits", "Number of", "value", "NCO quantized accumulator bits 12"),
    ("Dither control for NCO", "Dither control for NCO", "Dither control for NCO", "toggle", "on"),
    ("Number of NCO dither bits", "Number of NCO dither bits", "Number of", "value", "NCO dither bits 4"),
    ("Sample rate mode", "Sample rate mode", "Mode to specify the input sample rate Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Sample rate of input signal", "value", "30e6"),
    ("View Filter Response", "View Filter Response", "View Filter Response button", "action", None),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Stage input", "Stage input", "Stage input", "choice", "Inherit: Same as input"),
    ("Output", "Output", "Output", "choice", "Inherit: Same as input"),
    ("Minimum", "Minimum", "Minimum", "value", "[]"),
    ("Maximum", "Maximum", "Maximum", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("Decimation factor = 100")
    else:
        parts.append("Decimation factor = " + _one(_v))
    # Minimum order filter design：开关量，if/else 分支
    _v = _get(values, "Minimum order filter design")
    if _v is None:
        parts.append("Design minimum-order filter = on")
    elif _on(_v):
        parts.append("Design minimum-order filter = on")
    else:
        parts.append("Design minimum-order filter = off")
    # Number of sections of CIC decimator：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sections of CIC decimator")
    if _v in (None, ''):
        parts.append("Number of sections in = CIC decimator 3")
    else:
        parts.append("Number of sections in = " + _one(_v))
    # Order of third filter stage：要填值或数据，取实例值或占位符
    _v = _get(values, "Order of third filter stage")
    if _v in (None, ''):
        parts.append("Order of third filter stage = 10")
    else:
        parts.append("Order of third filter stage = " + _one(_v))
    # Source of stopband frequency：选择量，按文档取值分支
    _v = _get(values, "Source of stopband frequency")
    if _v is None:
        parts.append("Source of stopband frequency = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of stopband frequency = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of stopband frequency = Property")
    else:
        parts.append("Source of stopband frequency = " + _one(_v))
    # Type of oscillator：选择量，按文档取值分支
    _v = _get(values, "Type of oscillator")
    if _v is None:
        parts.append("Type of oscillator = Sine wave")
    elif _same(_v, "Sine wave"):
        parts.append("Type of oscillator = Sine wave")
    elif _same(_v, "NCO"):
        parts.append("Type of oscillator = NCO")
    elif _same(_v, "Input port"):
        parts.append("Type of oscillator = Input port")
    elif _same(_v, "None"):
        parts.append("Type of oscillator = None")
    else:
        parts.append("Type of oscillator = " + _one(_v))
    # Center frequency of output signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency of output signal")
    if _v in (None, ''):
        parts.append("Center frequency of output signal = 0.9333")
    else:
        parts.append("Center frequency of output signal = " + _one(_v))
    # Order of CIC compensation filter stage：要填值或数据，取实例值或占位符
    _v = _get(values, "Order of CIC compensation filter stage")
    if _v in (None, ''):
        parts.append("Order of = CIC compensation filter stage 12")
    else:
        parts.append("Order of = " + _one(_v))
    # Two-sided bandwidth of input signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Two-sided bandwidth of input signal")
    if _v in (None, ''):
        parts.append("Two-sided bandwidth of input signal = 0.0133")
    else:
        parts.append("Two-sided bandwidth of input signal = " + _one(_v))
    # Stopband frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband frequency")
    if _v in (None, ''):
        parts.append("Stopband frequency = 0.01")
    else:
        parts.append("Stopband frequency = " + _one(_v))
    # Passband ripple of cascade response (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband ripple of cascade response (dB)")
    if _v in (None, ''):
        parts.append("Passband ripple of cascade response = 0.1")
    else:
        parts.append("Passband ripple of cascade response = " + _one(_v))
    # Stopband attenuation of cascade response (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation of cascade response (dB)")
    if _v in (None, ''):
        parts.append("Stopband attenuation of cascade response = 60")
    else:
        parts.append("Stopband attenuation of cascade response = " + _one(_v))
    # Number of NCO accumulator bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of NCO accumulator bits")
    if _v in (None, ''):
        parts.append("Number of = NCO accumulator bits 16")
    else:
        parts.append("Number of = " + _one(_v))
    # Number of NCO quantized accumulator bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of NCO quantized accumulator bits")
    if _v in (None, ''):
        parts.append("Number of = NCO quantized accumulator bits 12")
    else:
        parts.append("Number of = " + _one(_v))
    # Dither control for NCO：开关量，if/else 分支
    _v = _get(values, "Dither control for NCO")
    if _v is None:
        parts.append("Dither control for NCO = on")
    elif _on(_v):
        parts.append("Dither control for NCO = on")
    else:
        parts.append("Dither control for NCO = off")
    # Number of NCO dither bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of NCO dither bits")
    if _v in (None, ''):
        parts.append("Number of = NCO dither bits 4")
    else:
        parts.append("Number of = " + _one(_v))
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
        parts.append("Sample rate of input signal = 30e6")
    else:
        parts.append("Sample rate of input signal = " + _one(_v))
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
    # Stage input：选择量，按文档取值分支
    _v = _get(values, "Stage input")
    if _v is None:
        parts.append("Stage input = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Stage input = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Stage input = fixdt([],16,0)")
    else:
        parts.append("Stage input = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Output = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Output = fixdt([],16,0)")
    else:
        parts.append("Output = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum = []")
    else:
        parts.append("Minimum = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum = []")
    else:
        parts.append("Maximum = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

