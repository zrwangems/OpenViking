# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Multirate Filters/Channelizer.md
"""块描述：dsp.simulink.Channelizer（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.Channelizer"
TITLE = "Channelizer"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Multirate Filters/Channelizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "多相 FFT 分析滤波器组"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Channelizer 模块使用基于 FFT 的分析滤波器组将宽带输入信号分离为多个窄子带。该滤波器组使用原型低通滤波器，并采用多相结构实现。你可以直接指定滤波器系数，也可以通过设计参数指定。当你指定设计参数时，滤波器使用 designMultirateFIR 函数设计。 此模块接受可变大小输入，因此你可以在仿真期间更改每个输入通道的大小。但是，通道数不能更改。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "宽带信号 L -by-1 column vector | L -by- N matrix"),
    ("coeffs", "input", "原型低通滤波器系数 row vector"),
    ("Output(s)", "output", "多个窄带信号 vector | matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of frequency bands", "Number of frequency bands", "频带数", "value", "8"),
    ("DecimationFactor", "DecimationFactor", "抽取因子", "value", "Number of frequency bands"),
    ("Polyphase filter specification", "Polyphase filter specification", "滤波器设计参数或系数", "choice", "Number of taps per band and stopband attenuation"),
    ("Number of filter taps per frequency band", "Number of filter taps per frequency band", "每个频带的滤波器系数数量", "value", "12"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "阻带衰减", "value", "80"),
    ("Specify coefficients from input port", "Specify coefficients from input port", "用于指定低通滤波器系数的标志", "toggle", "off"),
    ("Prototype lowpass filter coefficients", "Prototype lowpass filter coefficients", "原型低通滤波器的系数", "value", "rcosdesign(0.25,6,8,'sqrt')"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "允许固定大小输入信号的任意帧长度", "toggle", "off"),
    ("Bands as separate output ports (Max. of 16 bands)", "Bands as separate output ports (Max. of 16 bands)", "在单独的输出端口上输出频带", "toggle", "off"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Number of frequency bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of frequency bands")
    if _v in (None, ''):
        parts.append("频带数 = 8")
    else:
        parts.append("频带数 = " + _one(_v))
    # DecimationFactor：要填值或数据，取实例值或占位符
    _v = _get(values, "DecimationFactor")
    if _v in (None, ''):
        parts.append("抽取因子 = Number of frequency bands")
    else:
        parts.append("抽取因子 = " + _one(_v))
    # Polyphase filter specification：选择量，按文档取值分支
    _v = _get(values, "Polyphase filter specification")
    if _v is None:
        parts.append("滤波器设计参数或系数 = Number of taps per band and stopband attenuation")
    elif _same(_v, "Number of taps per band and stopband attenuation"):
        parts.append("滤波器设计参数或系数 = Number of taps per band and stopband attenuation")
    elif _same(_v, "Coefficients"):
        parts.append("滤波器设计参数或系数 = Coefficients")
    else:
        parts.append("滤波器设计参数或系数 = " + _one(_v))
    # Number of filter taps per frequency band：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of filter taps per frequency band")
    if _v in (None, ''):
        parts.append("每个频带的滤波器系数数量 = 12")
    else:
        parts.append("每个频带的滤波器系数数量 = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("阻带衰减 = 80")
    else:
        parts.append("阻带衰减 = " + _one(_v))
    # Specify coefficients from input port：开关量，if/else 分支
    _v = _get(values, "Specify coefficients from input port")
    if _v is None:
        parts.append("用于指定低通滤波器系数的标志 = 关")
    elif _on(_v):
        parts.append("用于指定低通滤波器系数的标志 = 开")
    else:
        parts.append("用于指定低通滤波器系数的标志 = 关")
    # Prototype lowpass filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Prototype lowpass filter coefficients")
    if _v in (None, ''):
        parts.append("原型低通滤波器的系数 = rcosdesign(0.25,6,8,'sqrt')")
    else:
        parts.append("原型低通滤波器的系数 = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    elif _on(_v):
        parts.append("允许固定大小输入信号的任意帧长度 = 开")
    else:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    # Bands as separate output ports (Max. of 16 bands)：开关量，if/else 分支
    _v = _get(values, "Bands as separate output ports (Max. of 16 bands)")
    if _v is None:
        parts.append("在单独的输出端口上输出频带 = 关")
    elif _on(_v):
        parts.append("在单独的输出端口上输出频带 = 开")
    else:
        parts.append("在单独的输出端口上输出频带 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

