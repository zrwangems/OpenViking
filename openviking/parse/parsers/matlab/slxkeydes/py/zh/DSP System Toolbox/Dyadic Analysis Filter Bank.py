# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Multirate Filters/Dyadic_Analysis_Filter_Bank.md
"""块描述：Dyadic Analysis Filter Bank（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Dyadic Analysis Filter Bank"
TITLE = "Dyadic Analysis Filter Bank"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Multirate Filters/Dyadic_Analysis_Filter_Bank.md",
    "DSP System Toolbox/Transforms/DWT.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将信号分解为带宽更小且采样率更低的子带，或计算离散小波变换 (DWT)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "您可以将此模块配置为将宽带信号分解为一组带宽更小且采样率更低的子带。该模块使用一系列高通和低通 FIR 滤波器反复划分输入频率范围，如 Multilevel Filter Banks（非对称）中所示。 您可以通过提供滤波器系数向量来指定滤波器组的高通和低通滤波器。您可以直接在模块封装上执行此操作。如果您拥有 Wavelet Toolbox™ 许可证，则可以通过从 Filter 参数中选择小波来指定基于小波的滤波器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "数据输入 column vector | matrix"),
    ("Output 1", "output", "二进子带分解输出 column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter", "Filter", "子带分解中使用的滤波器类型", "value", "User-defined"),
    ("Filter order [synthesis / analysis]", "Filter order [synthesis / analysis]", "双正交滤波器的分析和合成滤波器阶数", "value", "[1 / 1]"),
    ("Wavelet order", "Wavelet order", "正交 wavelet 的阶数", "value", "2"),
    ("Lowpass FIR filter coefficients", "Lowpass FIR filter coefficients", "Lowpass FIR filter coefficients", "value", "[0.0352 -0.0854 -0.1350 0.4599 0.8069 0.3327]"),
    ("Highpass FIR filter coefficients", "Highpass FIR filter coefficients", "Highpass FIR filter coefficients", "value", "[-0.3327 0.8069 -0.4599 -0.1350 0.0854 0.0352]"),
    ("Number of levels", "Number of levels", "分析（分解）中使用的滤波器组级数", "value", "(decomposition) 2"),
    ("Tree structure", "Tree structure", "滤波器组的结构", "choice", "Asymmetric"),
    ("Output", "Output", "单端口或多端口", "choice", "Multiple ports"),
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
    # Filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter")
    if _v in (None, ''):
        parts.append("子带分解中使用的滤波器类型 = User-defined")
    else:
        parts.append("子带分解中使用的滤波器类型 = " + _one(_v))
    # Filter order [synthesis / analysis]：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order [synthesis / analysis]")
    if _v in (None, ''):
        parts.append("双正交滤波器的分析和合成滤波器阶数 = [1 / 1]")
    else:
        parts.append("双正交滤波器的分析和合成滤波器阶数 = " + _one(_v))
    # Wavelet order：要填值或数据，取实例值或占位符
    _v = _get(values, "Wavelet order")
    if _v in (None, ''):
        parts.append("正交 wavelet 的阶数 = 2")
    else:
        parts.append("正交 wavelet 的阶数 = " + _one(_v))
    # Lowpass FIR filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Lowpass FIR filter coefficients")
    if _v in (None, ''):
        parts.append("Lowpass FIR filter coefficients = [0.0352 -0.0854 -0.1350 0.4599 0.8069 0.3327]")
    else:
        parts.append("Lowpass FIR filter coefficients = " + _one(_v))
    # Highpass FIR filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Highpass FIR filter coefficients")
    if _v in (None, ''):
        parts.append("Highpass FIR filter coefficients = [-0.3327 0.8069 -0.4599 -0.1350 0.0854 0.0352]")
    else:
        parts.append("Highpass FIR filter coefficients = " + _one(_v))
    # Number of levels：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of levels")
    if _v in (None, ''):
        parts.append("分析（分解）中使用的滤波器组级数 = 2")
    else:
        parts.append("分析（分解）中使用的滤波器组级数 = " + _one(_v))
    # Tree structure：选择量，按文档取值分支
    _v = _get(values, "Tree structure")
    if _v is None:
        parts.append("滤波器组的结构 = Asymmetric")
    elif _same(_v, "Asymmetric"):
        parts.append("滤波器组的结构 = Asymmetric")
    elif _same(_v, "Symmetric"):
        parts.append("滤波器组的结构 = Symmetric")
    else:
        parts.append("滤波器组的结构 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("单端口或多端口 = Multiple ports")
    elif _same(_v, "Multiple ports"):
        parts.append("单端口或多端口 = Multiple ports")
    elif _same(_v, "Single port"):
        parts.append("单端口或多端口 = Single port")
    else:
        parts.append("单端口或多端口 = " + _one(_v))

