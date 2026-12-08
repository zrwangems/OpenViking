# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Multirate Filters/CIC_Compensation_Decimator.md
"""块描述：dsp.simulink.CICCompensationDecimator（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.CICCompensationDecimator"
TITLE = "CIC Compensation Decimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Multirate Filters/CIC_Compensation_Decimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compensate for CIC filter using FIR decimator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CIC Compensation Decimator block uses an FIR polyphase decimator as the compensation filter. CIC compensation decimators are multirate FIR filters that you cascade with CIC decimators to mitigate the drawbacks of the CIC filters."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Data input vector | matrix"),
    ("Output", "output", "Filtered and downsampled signal vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rate change factor", "Rate change factor", "Rate-change factor of the", "value", "CIC filter 2"),
    ("Number of sections", "Number of sections", "Number of sections in the", "value", "CIC filter 2"),
    ("Differential delay", "Differential delay", "Differential delay of the", "value", "CIC filter 1"),
    ("Decimation factor", "Decimation factor", "Decimation factor of compensation filter", "value", "2"),
    ("Minimum order filter design", "Minimum order filter design", "Design compensation filter of minimum order or of specified order", "toggle", "on"),
    ("Filter order", "Filter order", "Order of compensation filter", "value", "12"),
    ("Passband edge frequency (Hz)", "Passband edge frequency (Hz)", "Passband edge frequency of compensation filter", "value", "100000"),
    ("Stopband edge frequency (Hz)", "Stopband edge frequency (Hz)", "Stopband edge frequency of compensation filter", "value", "400000"),
    ("Passband ripple (dB)", "Passband ripple (dB)", "Passband ripple of compensation filter", "value", "0.1"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "Stopband attenuation of compensation filter", "value", "60"),
    ("Sample rate mode", "Sample rate mode", "Mode to specify the input sample rate Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Sample rate of input signal", "value", "1200000"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "toggle", "off"),
    ("View Filter Response", "View Filter Response", "View Filter Response button", "action", None),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Rounding mode", "Rounding mode", "Rounding mode for output fixed-point operations", "value", "Floor"),
    ("Coefficients", "Coefficients", "Word and fraction lengths of coefficients", "choice", "fixdt(1,16)"),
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
    # Rate change factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate change factor")
    if _v in (None, ''):
        parts.append("Rate-change factor of the = CIC filter 2")
    else:
        parts.append("Rate-change factor of the = " + _one(_v))
    # Number of sections：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sections")
    if _v in (None, ''):
        parts.append("Number of sections in the = CIC filter 2")
    else:
        parts.append("Number of sections in the = " + _one(_v))
    # Differential delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential delay")
    if _v in (None, ''):
        parts.append("Differential delay of the = CIC filter 1")
    else:
        parts.append("Differential delay of the = " + _one(_v))
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("Decimation factor of compensation filter = 2")
    else:
        parts.append("Decimation factor of compensation filter = " + _one(_v))
    # Minimum order filter design：开关量，if/else 分支
    _v = _get(values, "Minimum order filter design")
    if _v is None:
        parts.append("Design compensation filter of minimum order or of specified order = on")
    elif _on(_v):
        parts.append("Design compensation filter of minimum order or of specified order = on")
    else:
        parts.append("Design compensation filter of minimum order or of specified order = off")
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("Order of compensation filter = 12")
    else:
        parts.append("Order of compensation filter = " + _one(_v))
    # Passband edge frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband edge frequency (Hz)")
    if _v in (None, ''):
        parts.append("Passband edge frequency of compensation filter = 100000")
    else:
        parts.append("Passband edge frequency of compensation filter = " + _one(_v))
    # Stopband edge frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband edge frequency (Hz)")
    if _v in (None, ''):
        parts.append("Stopband edge frequency of compensation filter = 400000")
    else:
        parts.append("Stopband edge frequency of compensation filter = " + _one(_v))
    # Passband ripple (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband ripple (dB)")
    if _v in (None, ''):
        parts.append("Passband ripple of compensation filter = 0.1")
    else:
        parts.append("Passband ripple of compensation filter = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("Stopband attenuation of compensation filter = 60")
    else:
        parts.append("Stopband attenuation of compensation filter = " + _one(_v))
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
        parts.append("Sample rate of input signal = 1200000")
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
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for output fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for output fixed-point operations = " + _one(_v))
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("Word and fraction lengths of coefficients = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Word and fraction lengths of coefficients = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Word and fraction lengths of coefficients = fixdt(1,16,0)")
    else:
        parts.append("Word and fraction lengths of coefficients = " + _one(_v))

