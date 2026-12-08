# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Estimation/Power Spectrum Estimation/Periodogram.md
"""块描述：Periodogram（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Periodogram"
TITLE = "Periodogram"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Power Spectrum Estimation/Periodogram.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用周期图法的功率谱密度或均方谱估计"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Periodogram 模块估计输入的功率谱密度 (PSD) 或均方谱 (MSS)。该模块使用周期图法和 Welch 平均修正周期图法。该模块对在输入的各加窗段上计算得到的 FFT 函数的平方幅值求平均。然后，它用窗样本和的平方对谱平均值进行归一化。有关详细信息，请参阅 Periodogram 和 Welch's Method。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 vector | matrix"),
    ("Port_1", "output", "输出信号 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement", "Measurement", "测量类型", "choice", "Power spectral density"),
    ("Window", "Window", "窗类型", "value", "Hamming"),
    ("Beta", "Beta", "Beta", "value", "5"),
    ("Window sampling", "Window sampling", "窗采样", "choice", "Symmetric"),
    ("FFT implementation", "FFT implementation", "FFT implementation", "choice", "Auto"),
    ("Stopband attenuation in dB", "Stopband attenuation in dB", "阻带衰减", "value", "50"),
    ("Inherit FFT length from input dimensions", "Inherit FFT length from input dimensions", "继承 FFT 长度", "toggle", "off"),
    ("FFT length", "FFT length", "数据点数", "value", "256"),
    ("Number of spectral averages", "Number of spectral averages", "频谱平均次数", "value", "4"),
    ("Inherit sample time from input", "Inherit sample time from input", "从输入继承采样时间", "toggle", "on"),
    ("Sample time of original time series", "Sample time of original time series", "原始时间序列的采样时间", "value", "1"),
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
    # Measurement：选择量，按文档取值分支
    _v = _get(values, "Measurement")
    if _v is None:
        parts.append("测量类型 = Power spectral density")
    elif _same(_v, "Power spectral density"):
        parts.append("测量类型 = Power spectral density")
    elif _same(_v, "Mean-square spectrum"):
        parts.append("测量类型 = Mean-square spectrum")
    else:
        parts.append("测量类型 = " + _one(_v))
    # Window：要填值或数据，取实例值或占位符
    _v = _get(values, "Window")
    if _v in (None, ''):
        parts.append("窗类型 = Hamming")
    else:
        parts.append("窗类型 = " + _one(_v))
    # Beta：要填值或数据，取实例值或占位符
    _v = _get(values, "Beta")
    if _v in (None, ''):
        parts.append("Beta = 5")
    else:
        parts.append("Beta = " + _one(_v))
    # Window sampling：选择量，按文档取值分支
    _v = _get(values, "Window sampling")
    if _v is None:
        parts.append("窗采样 = Symmetric")
    elif _same(_v, "Symmetric"):
        parts.append("窗采样 = Symmetric")
    elif _same(_v, "Periodic"):
        parts.append("窗采样 = Periodic")
    else:
        parts.append("窗采样 = " + _one(_v))
    # FFT implementation：选择量，按文档取值分支
    _v = _get(values, "FFT implementation")
    if _v is None:
        parts.append("FFT implementation = Auto")
    elif _same(_v, "Auto"):
        parts.append("FFT implementation = Auto")
    elif _same(_v, "Radix-2"):
        parts.append("FFT implementation = Radix-2")
    elif _same(_v, "FFTW"):
        parts.append("FFT implementation = FFTW")
    else:
        parts.append("FFT implementation = " + _one(_v))
    # Stopband attenuation in dB：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation in dB")
    if _v in (None, ''):
        parts.append("阻带衰减 = (dB) 50")
    else:
        parts.append("阻带衰减 = " + _one(_v))
    # Inherit FFT length from input dimensions：开关量，if/else 分支
    _v = _get(values, "Inherit FFT length from input dimensions")
    if _v is None:
        parts.append("继承 FFT 长度 = 关")
    elif _on(_v):
        parts.append("继承 FFT 长度 = 开")
    else:
        parts.append("继承 FFT 长度 = 关")
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("数据点数 = 256")
    else:
        parts.append("数据点数 = " + _one(_v))
    # Number of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of spectral averages")
    if _v in (None, ''):
        parts.append("频谱平均次数 = 4")
    else:
        parts.append("频谱平均次数 = " + _one(_v))
    # Inherit sample time from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample time from input")
    if _v is None:
        parts.append("从输入继承采样时间 = 开")
    elif _on(_v):
        parts.append("从输入继承采样时间 = 开")
    else:
        parts.append("从输入继承采样时间 = 关")
    # Sample time of original time series：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time of original time series")
    if _v in (None, ''):
        parts.append("原始时间序列的采样时间 = 1")
    else:
        parts.append("原始时间序列的采样时间 = " + _one(_v))

