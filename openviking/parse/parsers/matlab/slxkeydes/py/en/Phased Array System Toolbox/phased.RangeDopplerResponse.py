# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Detection/Range_Doppler_Response.md
"""块描述：phased.RangeDopplerResponse（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.RangeDopplerResponse"
TITLE = "Range Doppler Response"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/Range_Doppler_Response.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Range-Doppler response"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Range-Doppler Response block computes the range-Doppler map of an input signal. The output response is a matrix whose rows represent range gates and whose columns represent Doppler bins."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Input complex-valued K -by- L matrix | K -by- N -by- L array"),
    ("Coeff", "input", "Matched filter coefficients column vector"),
    ("XRef", "input", "Reference signal vector"),
    ("PRF", "input", "Pulse repetition frequency positive scalar"),
    ("Resp", "output", "Range-Doppler response complex"),
    ("Range", "output", "Range samples vector"),
    ("Dop", "output", "Doppler or speed samples vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement mode", "Measurement mode", "Measurement mode", "choice", "Monostatic"),
    ("Range processing method", "Range processing method", "Range processing method", "choice", "Matched filter"),
    ("Propagation speed (m/s)", "Propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate from upstream blocks", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sampling rate of signal", "value", "1e6"),
    ("Reference range (m)", "Reference range (m)", "Reference range 0", "value", None),
    ("Source of pulse repetition frequency", "Source of pulse repetition frequency", "Source of pulse repetition frequency", "choice", "Auto"),
    ("Pulse repetition frequency of the input signal (Hz)", "Pulse repetition frequency of the input signal (Hz)", "Pulse repetition frequency of the input signal 10e3", "value", None),
    ("Source of FFT length in Doppler processing", "Source of FFT length in Doppler processing", "Source of FFT length in Doppler processing", "choice", "Auto"),
    ("FFT length in Doppler processing", "FFT length in Doppler processing", "FFT length in Doppler processing 1024", "value", None),
    ("Doppler processing window", "Doppler processing window", "Doppler processing window", "choice", "None"),
    ("Doppler sidelobe attenuation level", "Doppler sidelobe attenuation level", "Doppler sidelobe attenuation level 30", "value", None),
    ("Doppler output", "Doppler output", "Doppler output", "choice", "Frequency"),
    ("Signal carrier frequency (Hz)", "Signal carrier frequency (Hz)", "Signal carrier frequency", "value", "3e8"),
    ("FM sweep slope (Hz/s)", "FM sweep slope (Hz/s)", "FM sweep slope 1e9", "value", None),
    ("Dechirp input signal", "Dechirp input signal", "Dechirp input signal", "toggle", "off"),
    ("Source of FFT length in range processing", "Source of FFT length in range processing", "Source of FFT length in range processing", "choice", "Auto"),
    ("FFT length in range processing", "FFT length in range processing", "FFT length in range processing 1024", "value", None),
    ("Range processing window", "Range processing window", "Range processing window", "choice", "None"),
    ("Set reference range at center", "Set reference range at center", "Set reference range at center", "toggle", "on"),
    ("Range sidelobe attenuation level", "Range sidelobe attenuation level", "Range sidelobe attenuation level 30", "value", None),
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
    # Measurement mode：选择量，按文档取值分支
    _v = _get(values, "Measurement mode")
    if _v is None:
        parts.append("Measurement mode = Monostatic")
    elif _same(_v, "Monostatic"):
        parts.append("Measurement mode = Monostatic")
    elif _same(_v, "Bistatic"):
        parts.append("Measurement mode = Bistatic")
    else:
        parts.append("Measurement mode = " + _one(_v))
    # Range processing method：选择量，按文档取值分支
    _v = _get(values, "Range processing method")
    if _v is None:
        parts.append("Range processing method = Matched filter")
    elif _same(_v, "Matched filter"):
        parts.append("Range processing method = Matched filter")
    elif _same(_v, "FFT"):
        parts.append("Range processing method = FFT")
    else:
        parts.append("Range processing method = " + _one(_v))
    # Propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate from upstream blocks = on")
    elif _on(_v):
        parts.append("Inherit sample rate from upstream blocks = on")
    else:
        parts.append("Inherit sample rate from upstream blocks = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sampling rate of signal = 1e6")
    else:
        parts.append("Sampling rate of signal = " + _one(_v))
    # Reference range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference range (m)")
    if _v not in (None, ''):
        parts.append("Reference range 0 = " + _one(_v))
    # Source of pulse repetition frequency：选择量，按文档取值分支
    _v = _get(values, "Source of pulse repetition frequency")
    if _v is None:
        parts.append("Source of pulse repetition frequency = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of pulse repetition frequency = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of pulse repetition frequency = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of pulse repetition frequency = Input port")
    else:
        parts.append("Source of pulse repetition frequency = " + _one(_v))
    # Pulse repetition frequency of the input signal (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse repetition frequency of the input signal (Hz)")
    if _v not in (None, ''):
        parts.append("Pulse repetition frequency of the input signal 10e3 = " + _one(_v))
    # Source of FFT length in Doppler processing：选择量，按文档取值分支
    _v = _get(values, "Source of FFT length in Doppler processing")
    if _v is None:
        parts.append("Source of FFT length in Doppler processing = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of FFT length in Doppler processing = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of FFT length in Doppler processing = Property")
    else:
        parts.append("Source of FFT length in Doppler processing = " + _one(_v))
    # FFT length in Doppler processing：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length in Doppler processing")
    if _v not in (None, ''):
        parts.append("FFT length in Doppler processing 1024 = " + _one(_v))
    # Doppler processing window：选择量，按文档取值分支
    _v = _get(values, "Doppler processing window")
    if _v is None:
        parts.append("Doppler processing window = None")
    elif _same(_v, "None"):
        parts.append("Doppler processing window = None")
    elif _same(_v, "Hamming"):
        parts.append("Doppler processing window = Hamming")
    elif _same(_v, "Chebyshev"):
        parts.append("Doppler processing window = Chebyshev")
    elif _same(_v, "Hann"):
        parts.append("Doppler processing window = Hann")
    elif _same(_v, "Kaiser"):
        parts.append("Doppler processing window = Kaiser")
    elif _same(_v, "Taylor"):
        parts.append("Doppler processing window = Taylor")
    else:
        parts.append("Doppler processing window = " + _one(_v))
    # Doppler sidelobe attenuation level：要填值或数据，取实例值或占位符
    _v = _get(values, "Doppler sidelobe attenuation level")
    if _v not in (None, ''):
        parts.append("Doppler sidelobe attenuation level 30 = " + _one(_v))
    # Doppler output：选择量，按文档取值分支
    _v = _get(values, "Doppler output")
    if _v is None:
        parts.append("Doppler output = Frequency")
    elif _same(_v, "Frequency"):
        parts.append("Doppler output = Frequency")
    elif _same(_v, "Range rate"):
        parts.append("Doppler output = Range rate")
    elif _same(_v, "Speed"):
        parts.append("Doppler output = Speed")
    else:
        parts.append("Doppler output = " + _one(_v))
    # Signal carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("Signal carrier frequency = 3e8")
    else:
        parts.append("Signal carrier frequency = " + _one(_v))
    # FM sweep slope (Hz/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "FM sweep slope (Hz/s)")
    if _v not in (None, ''):
        parts.append("FM sweep slope 1e9 = " + _one(_v))
    # Dechirp input signal：开关量，if/else 分支
    _v = _get(values, "Dechirp input signal")
    if _v is None:
        parts.append("Dechirp input signal = off")
    elif _on(_v):
        parts.append("Dechirp input signal = on")
    else:
        parts.append("Dechirp input signal = off")
    # Source of FFT length in range processing：选择量，按文档取值分支
    _v = _get(values, "Source of FFT length in range processing")
    if _v is None:
        parts.append("Source of FFT length in range processing = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of FFT length in range processing = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of FFT length in range processing = Property")
    else:
        parts.append("Source of FFT length in range processing = " + _one(_v))
    # FFT length in range processing：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length in range processing")
    if _v not in (None, ''):
        parts.append("FFT length in range processing 1024 = " + _one(_v))
    # Range processing window：选择量，按文档取值分支
    _v = _get(values, "Range processing window")
    if _v is None:
        parts.append("Range processing window = None")
    elif _same(_v, "None"):
        parts.append("Range processing window = None")
    elif _same(_v, "Hamming"):
        parts.append("Range processing window = Hamming")
    elif _same(_v, "Chebyshev"):
        parts.append("Range processing window = Chebyshev")
    elif _same(_v, "Hann"):
        parts.append("Range processing window = Hann")
    elif _same(_v, "Kaiser"):
        parts.append("Range processing window = Kaiser")
    elif _same(_v, "Taylor"):
        parts.append("Range processing window = Taylor")
    else:
        parts.append("Range processing window = " + _one(_v))
    # Set reference range at center：开关量，if/else 分支
    _v = _get(values, "Set reference range at center")
    if _v is None:
        parts.append("Set reference range at center = on")
    elif _on(_v):
        parts.append("Set reference range at center = on")
    else:
        parts.append("Set reference range at center = off")
    # Range sidelobe attenuation level：要填值或数据，取实例值或占位符
    _v = _get(values, "Range sidelobe attenuation level")
    if _v not in (None, ''):
        parts.append("Range sidelobe attenuation level 30 = " + _one(_v))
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

