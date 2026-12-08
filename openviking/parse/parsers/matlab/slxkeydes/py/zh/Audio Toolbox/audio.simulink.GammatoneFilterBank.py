# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Features/Gammatone_Filter_Bank.md
"""块描述：audio.simulink.GammatoneFilterBank（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.GammatoneFilterBank"
TITLE = "Gammatone Filter Bank"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Features/Gammatone_Filter_Bank.md",
    "Audio Toolbox/Filters/Gammatone_Filter_Bank.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从音频提取梅尔频率倒谱系数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MFCC 模块从音频输入信号中提取包含梅尔频率倒谱系数 (MFCC) 及其 delta 和 delta-delta 特征的特征向量。MFCC 是从语音信号中提取的常用特征，用于分类任务。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "音频输入 column vector | matrix"),
    ("Port_1", "output", "MFCC 特征 matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Window", "Window", "分析窗", "value", "hamming(1024,'periodic')"),
    ("Overlap length", "Overlap length", "相邻窗之间的重叠采样数", "value", "512"),
    ("Number of cepstral coefficients", "Number of cepstral coefficients", "每个特征向量中的倒谱系数数", "value", "13"),
    ("Rectification", "Rectification", "非线性整流类型", "choice", "Logarithm"),
    ("Append delta", "Append delta", "将 MFCC 的 delta 追加到特征向量", "toggle", "on"),
    ("Append delta-delta", "Append delta-delta", "将 MFCC 的 delta-delta 追加到特征向量", "toggle", "on"),
    ("Delta window length", "Delta window length", "用于计算 delta 和 delta-delta 的系数数量", "value", "9"),
    ("Number of feature vectors", "Number of feature vectors", "输出中的", "value", "MFCC feature vectors in output 1"),
    ("Number of overlapped feature vectors", "Number of overlapped feature vectors", "输出中重叠的特征向量数量", "value", "0"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "指定输入采样率的来源", "toggle", "off"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入的采样率", "value", "44.1e3"),
    ("Number of bands", "Number of bands", "mel 滤波器组中的频带数量", "value", "32"),
    ("Auto-determine frequency range", "Auto-determine frequency range", "自动确定频率范围", "toggle", "on"),
    ("Frequency range (Hz)", "Frequency range (Hz)", "mel 滤波器组的频率范围", "value", "[0,22050]"),
    ("Filter bank design domain", "Filter bank design domain", "mel 滤波器组的设计域", "choice", "linear"),
    ("Filter bank normalization", "Filter bank normalization", "滤波器组的归一化方法", "choice", "bandwidth"),
    ("Mel style", "Mel style", "Mel 样式", "choice", "oshaughnessy"),
    ("Normalize window", "Normalize window", "归一化分析窗", "toggle", "on"),
    ("Spectrum type", "Spectrum type", "频谱类型", "choice", "power"),
    ("Auto-determine FFT length", "Auto-determine FFT length", "自动确定 FFT 长度", "toggle", "on"),
    ("FFT length", "FFT length", "DFT 点数", "value", "DFT points 1024"),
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
    # Window：要填值或数据，取实例值或占位符
    _v = _get(values, "Window")
    if _v in (None, ''):
        parts.append("分析窗 = hamming(1024,'periodic')")
    else:
        parts.append("分析窗 = " + _one(_v))
    # Overlap length：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length")
    if _v in (None, ''):
        parts.append("相邻窗之间的重叠采样数 = 512")
    else:
        parts.append("相邻窗之间的重叠采样数 = " + _one(_v))
    # Number of cepstral coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cepstral coefficients")
    if _v in (None, ''):
        parts.append("每个特征向量中的倒谱系数数 = 13")
    else:
        parts.append("每个特征向量中的倒谱系数数 = " + _one(_v))
    # Rectification：选择量，按文档取值分支
    _v = _get(values, "Rectification")
    if _v is None:
        parts.append("非线性整流类型 = Logarithm")
    elif _same(_v, "Logarithm"):
        parts.append("非线性整流类型 = Logarithm")
    elif _same(_v, "Cubic root"):
        parts.append("非线性整流类型 = Cubic root")
    else:
        parts.append("非线性整流类型 = " + _one(_v))
    # Append delta：开关量，if/else 分支
    _v = _get(values, "Append delta")
    if _v is None:
        parts.append("将 MFCC 的 delta 追加到特征向量 = 开")
    elif _on(_v):
        parts.append("将 MFCC 的 delta 追加到特征向量 = 开")
    else:
        parts.append("将 MFCC 的 delta 追加到特征向量 = 关")
    # Append delta-delta：开关量，if/else 分支
    _v = _get(values, "Append delta-delta")
    if _v is None:
        parts.append("将 MFCC 的 delta-delta 追加到特征向量 = 开")
    elif _on(_v):
        parts.append("将 MFCC 的 delta-delta 追加到特征向量 = 开")
    else:
        parts.append("将 MFCC 的 delta-delta 追加到特征向量 = 关")
    # Delta window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Delta window length")
    if _v in (None, ''):
        parts.append("用于计算 delta 和 delta-delta 的系数数量 = 9")
    else:
        parts.append("用于计算 delta 和 delta-delta 的系数数量 = " + _one(_v))
    # Number of feature vectors：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of feature vectors")
    if _v in (None, ''):
        parts.append("输出中的 = MFCC 特征向量数量 1")
    else:
        parts.append("输出中的 = " + _one(_v))
    # Number of overlapped feature vectors：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of overlapped feature vectors")
    if _v in (None, ''):
        parts.append("输出中重叠的特征向量数量 = 0")
    else:
        parts.append("输出中重叠的特征向量数量 = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("指定输入采样率的来源 = 关")
    elif _on(_v):
        parts.append("指定输入采样率的来源 = 开")
    else:
        parts.append("指定输入采样率的来源 = 关")
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入的采样率 = 44.1e3")
    else:
        parts.append("输入的采样率 = " + _one(_v))
    # Number of bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bands")
    if _v in (None, ''):
        parts.append("mel 滤波器组中的频带数量 = 32")
    else:
        parts.append("mel 滤波器组中的频带数量 = " + _one(_v))
    # Auto-determine frequency range：开关量，if/else 分支
    _v = _get(values, "Auto-determine frequency range")
    if _v is None:
        parts.append("自动确定频率范围 = 开")
    elif _on(_v):
        parts.append("自动确定频率范围 = 开")
    else:
        parts.append("自动确定频率范围 = 关")
    # Frequency range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency range (Hz)")
    if _v in (None, ''):
        parts.append("mel 滤波器组的频率范围 = [0,22050]")
    else:
        parts.append("mel 滤波器组的频率范围 = " + _one(_v))
    # Filter bank design domain：选择量，按文档取值分支
    _v = _get(values, "Filter bank design domain")
    if _v is None:
        parts.append("mel 滤波器组的设计域 = linear")
    elif _same(_v, "linear"):
        parts.append("mel 滤波器组的设计域 = linear")
    elif _same(_v, "warped"):
        parts.append("mel 滤波器组的设计域 = warped")
    else:
        parts.append("mel 滤波器组的设计域 = " + _one(_v))
    # Filter bank normalization：选择量，按文档取值分支
    _v = _get(values, "Filter bank normalization")
    if _v is None:
        parts.append("滤波器组的归一化方法 = bandwidth")
    elif _same(_v, "bandwidth"):
        parts.append("滤波器组的归一化方法 = bandwidth")
    elif _same(_v, "area"):
        parts.append("滤波器组的归一化方法 = area")
    elif _same(_v, "none"):
        parts.append("滤波器组的归一化方法 = none")
    else:
        parts.append("滤波器组的归一化方法 = " + _one(_v))
    # Mel style：选择量，按文档取值分支
    _v = _get(values, "Mel style")
    if _v is None:
        parts.append("Mel 样式 = oshaughnessy")
    elif _same(_v, "oshaughnessy"):
        parts.append("Mel 样式 = oshaughnessy")
    elif _same(_v, "slaney"):
        parts.append("Mel 样式 = slaney")
    else:
        parts.append("Mel 样式 = " + _one(_v))
    # Normalize window：开关量，if/else 分支
    _v = _get(values, "Normalize window")
    if _v is None:
        parts.append("归一化分析窗 = 开")
    elif _on(_v):
        parts.append("归一化分析窗 = 开")
    else:
        parts.append("归一化分析窗 = 关")
    # Spectrum type：选择量，按文档取值分支
    _v = _get(values, "Spectrum type")
    if _v is None:
        parts.append("频谱类型 = power")
    elif _same(_v, "power"):
        parts.append("频谱类型 = power")
    elif _same(_v, "magnitude"):
        parts.append("频谱类型 = magnitude")
    else:
        parts.append("频谱类型 = " + _one(_v))
    # Auto-determine FFT length：开关量，if/else 分支
    _v = _get(values, "Auto-determine FFT length")
    if _v is None:
        parts.append("自动确定 FFT 长度 = 开")
    elif _on(_v):
        parts.append("自动确定 FFT 长度 = 开")
    else:
        parts.append("自动确定 FFT 长度 = 关")
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("DFT 点数 = 1024")
    else:
        parts.append("DFT 点数 = " + _one(_v))

