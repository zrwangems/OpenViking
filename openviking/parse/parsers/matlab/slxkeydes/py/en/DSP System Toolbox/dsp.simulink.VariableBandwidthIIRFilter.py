# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Filter Designs/Variable_Bandwidth_IIR_Filter.md
"""块描述：dsp.simulink.VariableBandwidthIIRFilter（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.VariableBandwidthIIRFilter"
TITLE = "Variable Bandwidth IIR Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Designs/Variable_Bandwidth_IIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Design tunable bandwidth IIR filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Variable Bandwidth IIR Filter block filters each channel of the input signal over time using the IIR filter specifications."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "Data input vector | matrix"),
    ("Fp", "input", "Filter passband frequency positive scalar"),
    ("Fc", "input", "Filter center frequency positive scalar"),
    ("BW", "input", "Filter bandwidth positive scalar"),
    ("Port_1", "output", "Filtered output vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter type", "Filter type", "Filter type", "choice", "Lowpass"),
    ("IIR filter order", "IIR filter order", "IIR filter order", "value", "8"),
    ("Specify passband frequency from input port", "Specify passband frequency from input port", "Specify passband frequency from input port", "toggle", "off"),
    ("Filter passband frequency", "Filter passband frequency", "Filter passband frequency", "value", "512"),
    ("Specify center frequency from input port", "Specify center frequency from input port", "Specify center frequency from input port", "toggle", "off"),
    ("Filter center frequency", "Filter center frequency", "Filter center frequency", "value", "44100/4"),
    ("Specify bandwidth from input port", "Specify bandwidth from input port", "Specify bandwidth from input port", "toggle", "off"),
    ("Filter bandwidth", "Filter bandwidth", "Filter bandwidth", "value", "7680"),
    ("Filter passband ripple (dB)", "Filter passband ripple (dB)", "Filter passband ripple", "value", "1"),
    ("Filter Stopband attenuation (dB)", "Filter Stopband attenuation (dB)", "Filter", "value", "Stopband attenuation 60"),
    ("Sample rate mode", "Sample rate mode", "Mode to specify the input sample rate Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Input sample rate", "value", "44100"),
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
    # IIR filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "IIR filter order")
    if _v in (None, ''):
        parts.append("IIR filter order = 8")
    else:
        parts.append("IIR filter order = " + _one(_v))
    # Specify passband frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify passband frequency from input port")
    if _v is None:
        parts.append("Specify passband frequency from input port = off")
    elif _on(_v):
        parts.append("Specify passband frequency from input port = on")
    else:
        parts.append("Specify passband frequency from input port = off")
    # Filter passband frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter passband frequency")
    if _v in (None, ''):
        parts.append("Filter passband frequency = 512")
    else:
        parts.append("Filter passband frequency = " + _one(_v))
    # Specify center frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify center frequency from input port")
    if _v is None:
        parts.append("Specify center frequency from input port = off")
    elif _on(_v):
        parts.append("Specify center frequency from input port = on")
    else:
        parts.append("Specify center frequency from input port = off")
    # Filter center frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter center frequency")
    if _v in (None, ''):
        parts.append("Filter center frequency = 44100/4")
    else:
        parts.append("Filter center frequency = " + _one(_v))
    # Specify bandwidth from input port：开关量，if/else 分支
    _v = _get(values, "Specify bandwidth from input port")
    if _v is None:
        parts.append("Specify bandwidth from input port = off")
    elif _on(_v):
        parts.append("Specify bandwidth from input port = on")
    else:
        parts.append("Specify bandwidth from input port = off")
    # Filter bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter bandwidth")
    if _v in (None, ''):
        parts.append("Filter bandwidth = 7680")
    else:
        parts.append("Filter bandwidth = " + _one(_v))
    # Filter passband ripple (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter passband ripple (dB)")
    if _v in (None, ''):
        parts.append("Filter passband ripple = 1")
    else:
        parts.append("Filter passband ripple = " + _one(_v))
    # Filter Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("Filter = Stopband attenuation 60")
    else:
        parts.append("Filter = " + _one(_v))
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
        parts.append("Input sample rate = 44100")
    else:
        parts.append("Input sample rate = " + _one(_v))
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

