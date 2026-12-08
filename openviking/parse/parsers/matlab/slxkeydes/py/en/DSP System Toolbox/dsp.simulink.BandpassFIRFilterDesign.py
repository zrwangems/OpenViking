# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Filter Sources/Bandpass_FIR_Filter_Design.md
"""块描述：dsp.simulink.BandpassFIRFilterDesign（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.BandpassFIRFilterDesign"
TITLE = "Bandpass FIR Filter Design"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Sources/Bandpass_FIR_Filter_Design.md",
    "DSP System Toolbox/Filtering/Filter Designs/Bandpass_FIR_Filter_Design.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Design bandpass FIR filter with tunable filter specifications"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Bandpass FIR Filter Design block to design a bandpass FIR filter using the Hann, Hamming, Blackman, Blackman-Harris, Chebyshev, and Kaiser windowing methods."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("N", "input", "Filter order even positive integer"),
    ("Fc", "input", "Filter center frequency positive scalar ≤ 1"),
    ("BW", "input", "Filter bandwidth positive scalar ≤ 1"),
    ("r", "input", "Sidelobe attenuation in dB positive scalar"),
    ("beta", "input", "Kaiser window parameter nonnegative scalar"),
    ("Num", "output", "Numerator coefficients row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Smooth tuned filter parameters", "Smooth tuned filter parameters", "Smooth tuned filter parameters", "toggle", "off"),
    ("Smoothing factor", "Smoothing factor", "Smoothing factor", "value", "0.6"),
    ("Specify filter order from input port", "Specify filter order from input port", "Flag to specify filter order from input port", "toggle", "off"),
    ("Filter order (must be even)", "Filter order (must be even)", "Filter order", "value", "100"),
    ("Filter maximum order (must be even)", "Filter maximum order (must be even)", "Maximum order of filter", "value", "100"),
    ("Specify center frequency from input port", "Specify center frequency from input port", "Flag to specify center frequency from input port", "toggle", "off"),
    ("Center frequency", "Center frequency", "Center frequency", "value", "0.5"),
    ("Specify bandwidth from input port", "Specify bandwidth from input port", "Flag to specify bandwidth from input port", "toggle", "off"),
    ("Bandwidth", "Bandwidth", "Filter bandwidth", "value", "0.1"),
    ("Window function", "Window function", "Window function", "choice", "Hann"),
    ("Specify sidelobe attenuation from input port", "Specify sidelobe attenuation from input port", "Flag to specify sidelobe attenuation from input port", "toggle", "off"),
    ("Sidelobe attenuation (dB)", "Sidelobe attenuation (dB)", "Sidelobe attenuation in dB", "value", "60"),
    ("Specify kaiser window parameter from input port", "Specify kaiser window parameter from input port", "Flag to specify Kaiser window parameter from input port", "toggle", "off"),
    ("Kaiser window parameter", "Kaiser window parameter", "Kaiser window parameter", "value", "0.5"),
    ("Sample time (−1 for inherited)", "Sample time (−1 for inherited)", "Sample time in seconds", "value", "-1"),
    ("Output data type", "Output data type", "Data type of filter coefficients", "choice", "double"),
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
    # Smooth tuned filter parameters：开关量，if/else 分支
    _v = _get(values, "Smooth tuned filter parameters")
    if _v is None:
        parts.append("Smooth tuned filter parameters = off")
    elif _on(_v):
        parts.append("Smooth tuned filter parameters = on")
    else:
        parts.append("Smooth tuned filter parameters = off")
    # Smoothing factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothing factor")
    if _v in (None, ''):
        parts.append("Smoothing factor = 0.6")
    else:
        parts.append("Smoothing factor = " + _one(_v))
    # Specify filter order from input port：开关量，if/else 分支
    _v = _get(values, "Specify filter order from input port")
    if _v is None:
        parts.append("Flag to specify filter order from input port = off")
    elif _on(_v):
        parts.append("Flag to specify filter order from input port = on")
    else:
        parts.append("Flag to specify filter order from input port = off")
    # Filter order (must be even)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order (must be even)")
    if _v in (None, ''):
        parts.append("Filter order = 100")
    else:
        parts.append("Filter order = " + _one(_v))
    # Filter maximum order (must be even)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter maximum order (must be even)")
    if _v in (None, ''):
        parts.append("Maximum order of filter = 100")
    else:
        parts.append("Maximum order of filter = " + _one(_v))
    # Specify center frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify center frequency from input port")
    if _v is None:
        parts.append("Flag to specify center frequency from input port = off")
    elif _on(_v):
        parts.append("Flag to specify center frequency from input port = on")
    else:
        parts.append("Flag to specify center frequency from input port = off")
    # Center frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency")
    if _v in (None, ''):
        parts.append("Center frequency = 0.5")
    else:
        parts.append("Center frequency = " + _one(_v))
    # Specify bandwidth from input port：开关量，if/else 分支
    _v = _get(values, "Specify bandwidth from input port")
    if _v is None:
        parts.append("Flag to specify bandwidth from input port = off")
    elif _on(_v):
        parts.append("Flag to specify bandwidth from input port = on")
    else:
        parts.append("Flag to specify bandwidth from input port = off")
    # Bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth")
    if _v in (None, ''):
        parts.append("Filter bandwidth = 0.1")
    else:
        parts.append("Filter bandwidth = " + _one(_v))
    # Window function：选择量，按文档取值分支
    _v = _get(values, "Window function")
    if _v is None:
        parts.append("Window function = Hann")
    elif _same(_v, "Hann"):
        parts.append("Window function = Hann")
    elif _same(_v, "Hamming"):
        parts.append("Window function = Hamming")
    elif _same(_v, "Blackman"):
        parts.append("Window function = Blackman")
    elif _same(_v, "Blackman-Harris"):
        parts.append("Window function = Blackman-Harris")
    elif _same(_v, "Chebyshev"):
        parts.append("Window function = Chebyshev")
    elif _same(_v, "Kaiser"):
        parts.append("Window function = Kaiser")
    else:
        parts.append("Window function = " + _one(_v))
    # Specify sidelobe attenuation from input port：开关量，if/else 分支
    _v = _get(values, "Specify sidelobe attenuation from input port")
    if _v is None:
        parts.append("Flag to specify sidelobe attenuation from input port = off")
    elif _on(_v):
        parts.append("Flag to specify sidelobe attenuation from input port = on")
    else:
        parts.append("Flag to specify sidelobe attenuation from input port = off")
    # Sidelobe attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sidelobe attenuation (dB)")
    if _v in (None, ''):
        parts.append("Sidelobe attenuation in dB = 60")
    else:
        parts.append("Sidelobe attenuation in dB = " + _one(_v))
    # Specify kaiser window parameter from input port：开关量，if/else 分支
    _v = _get(values, "Specify kaiser window parameter from input port")
    if _v is None:
        parts.append("Flag to specify Kaiser window parameter from input port = off")
    elif _on(_v):
        parts.append("Flag to specify Kaiser window parameter from input port = on")
    else:
        parts.append("Flag to specify Kaiser window parameter from input port = off")
    # Kaiser window parameter：要填值或数据，取实例值或占位符
    _v = _get(values, "Kaiser window parameter")
    if _v in (None, ''):
        parts.append("Kaiser window parameter = 0.5")
    else:
        parts.append("Kaiser window parameter = " + _one(_v))
    # Sample time (−1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (−1 for inherited)")
    if _v in (None, ''):
        parts.append("Sample time in seconds = -1")
    else:
        parts.append("Sample time in seconds = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Data type of filter coefficients = double")
    elif _same(_v, "double"):
        parts.append("Data type of filter coefficients = double")
    elif _same(_v, "single"):
        parts.append("Data type of filter coefficients = single")
    else:
        parts.append("Data type of filter coefficients = " + _one(_v))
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

