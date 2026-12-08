# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Estimation/Power Spectrum Estimation/Cross_Spectrum_Estimator.md
"""块描述：Cross-Spectrum Estimator（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Cross-Spectrum Estimator"
TITLE = "Cross-Spectrum Estimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Power Spectrum Estimation/Cross_Spectrum_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计互功率谱密度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Cross-Spectrum Estimator 模块使用 Welch 平均修正周期图法估计两个输入信号 x 和 y 的互功率谱密度。该模块将输入数据缓冲为重叠段。您可以通过模块对话框中的参数设置数据段的长度以及段之间的数据重叠量。该模块使用您在 Averaging method 参数中指定的方法，通过对之前的功率谱估计进行平均来计算当前功率谱估计。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "第一个数据输入 vector | matrix"),
    ("y", "input", "第二个数据输入 vector | matrix"),
    ("Output", "output", "互功率谱密度 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Window length source", "Window length source", "窗长度来源", "choice", "Same as input frame length"),
    ("Window length", "Window length", "窗长度，以样本为单位", "value", "1024"),
    ("Window overlap (%)", "Window overlap (%)", "窗口之间的重叠百分比", "value", "0"),
    ("Averaging method", "Averaging method", "平均方法", "choice", "Running"),
    ("Specify forgetting factor from input port", "Specify forgetting factor from input port", "从输入端口指定遗忘因子", "toggle", "off"),
    ("Forgetting factor", "Forgetting factor", "指数加权遗忘因子", "value", "0.9"),
    ("Number of spectral averages", "Number of spectral averages", "频谱平均次数", "value", "1"),
    ("FFT length source", "FFT length source", "FFT 长度值的来源", "choice", "Auto"),
    ("FFT length", "FFT length", "FFT 长度", "value", "128"),
    ("Window function", "Window function", "窗函数", "choice", "Hann"),
    ("Sidelobe attenuation of window (dB)", "Sidelobe attenuation of window (dB)", "窗的旁瓣衰减", "value", "60"),
    ("Frequency range", "Frequency range", "互谱估计的频率范围", "choice", "Centered"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "从输入继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "输入的采样率", "value", "44100"),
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
    # Window length source：选择量，按文档取值分支
    _v = _get(values, "Window length source")
    if _v is None:
        parts.append("窗长度来源 = Same as input frame length")
    elif _same(_v, "Same as input frame length"):
        parts.append("窗长度来源 = Same as input frame length")
    elif _same(_v, "Specify on dialog"):
        parts.append("窗长度来源 = Specify on dialog")
    else:
        parts.append("窗长度来源 = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("窗长度，以样本为单位 = 1024")
    else:
        parts.append("窗长度，以样本为单位 = " + _one(_v))
    # Window overlap (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window overlap (%)")
    if _v in (None, ''):
        parts.append("窗口之间的重叠百分比 = 0")
    else:
        parts.append("窗口之间的重叠百分比 = " + _one(_v))
    # Averaging method：选择量，按文档取值分支
    _v = _get(values, "Averaging method")
    if _v is None:
        parts.append("平均方法 = Running")
    elif _same(_v, "Running"):
        parts.append("平均方法 = Running")
    elif _same(_v, "Exponential"):
        parts.append("平均方法 = Exponential")
    else:
        parts.append("平均方法 = " + _one(_v))
    # Specify forgetting factor from input port：开关量，if/else 分支
    _v = _get(values, "Specify forgetting factor from input port")
    if _v is None:
        parts.append("从输入端口指定遗忘因子 = 关")
    elif _on(_v):
        parts.append("从输入端口指定遗忘因子 = 开")
    else:
        parts.append("从输入端口指定遗忘因子 = 关")
    # Forgetting factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting factor")
    if _v in (None, ''):
        parts.append("指数加权遗忘因子 = 0.9")
    else:
        parts.append("指数加权遗忘因子 = " + _one(_v))
    # Number of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of spectral averages")
    if _v in (None, ''):
        parts.append("频谱平均次数 = 1")
    else:
        parts.append("频谱平均次数 = " + _one(_v))
    # FFT length source：选择量，按文档取值分支
    _v = _get(values, "FFT length source")
    if _v is None:
        parts.append("FFT 长度值的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("FFT 长度值的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("FFT 长度值的来源 = Property")
    else:
        parts.append("FFT 长度值的来源 = " + _one(_v))
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("FFT 长度 = 128")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Window function：选择量，按文档取值分支
    _v = _get(values, "Window function")
    if _v is None:
        parts.append("窗函数 = Hann")
    elif _same(_v, "Hann"):
        parts.append("窗函数 = Hann")
    elif _same(_v, "Chebyshev"):
        parts.append("窗函数 = Chebyshev")
    elif _same(_v, "Flat Top"):
        parts.append("窗函数 = Flat Top")
    elif _same(_v, "Hamming"):
        parts.append("窗函数 = Hamming")
    elif _same(_v, "Kaiser"):
        parts.append("窗函数 = Kaiser")
    elif _same(_v, "Rectangular"):
        parts.append("窗函数 = Rectangular")
    else:
        parts.append("窗函数 = " + _one(_v))
    # Sidelobe attenuation of window (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sidelobe attenuation of window (dB)")
    if _v in (None, ''):
        parts.append("窗的旁瓣衰减 = (dB) 60")
    else:
        parts.append("窗的旁瓣衰减 = " + _one(_v))
    # Frequency range：选择量，按文档取值分支
    _v = _get(values, "Frequency range")
    if _v is None:
        parts.append("互谱估计的频率范围 = Centered")
    elif _same(_v, "Centered"):
        parts.append("互谱估计的频率范围 = Centered")
    elif _same(_v, "One-sided"):
        parts.append("互谱估计的频率范围 = One-sided")
    elif _same(_v, "Two-sided"):
        parts.append("互谱估计的频率范围 = Two-sided")
    else:
        parts.append("互谱估计的频率范围 = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("从输入继承采样率 = 开")
    elif _on(_v):
        parts.append("从输入继承采样率 = 开")
    else:
        parts.append("从输入继承采样率 = 关")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入的采样率 = 44100")
    else:
        parts.append("输入的采样率 = " + _one(_v))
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

