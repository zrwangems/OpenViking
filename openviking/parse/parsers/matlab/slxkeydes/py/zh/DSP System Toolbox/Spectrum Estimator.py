# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Estimation/Power Spectrum Estimation/Spectrum_Estimator.md
"""块描述：Spectrum Estimator（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Spectrum Estimator"
TITLE = "Spectrum Estimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Power Spectrum Estimation/Spectrum_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计功率谱或功率密度谱"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Spectrum Estimator 模块使用平均修正周期图法的 Welch 方法和滤波器组方法，输出实数或复数输入信号的功率谱或功率密度谱。 当您选择滤波器组方法时，该模块使用分析滤波器组来估计功率谱。与 Welch 方法相比，滤波器组方法产生的频谱估计具有更高的分辨率、更准确的噪声底和更精确的峰值，并且频谱泄漏低或没有频谱泄漏。代价是计算量增加且跟踪速度变慢。 当您选择 Welch 方法时，该模块计算平均修正周期图以计算频谱估计。该模块将输入数据缓冲为重叠段。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "输入信号 vector | matrix"),
    ("P", "output", "功率谱或功率密度谱 vector | matrix"),
    ("P_max", "output", "最大保持谱 vector | matrix"),
    ("P_min", "output", "最小保持谱 vector | matrix"),
    ("F", "output", "输出频率 column vector"),
    ("RBW", "output", "有效分辨率带宽 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "Welch 或滤波器组", "choice", "Filter bank"),
    ("Number of taps per band", "Number of taps per band", "每个频带的滤波器抽头数", "value", "12"),
    ("Spectrum type", "Spectrum type", "频谱类型", "choice", "Power"),
    ("Frequency resolution method", "Frequency resolution method", "频率分辨率方法", "choice", "Auto"),
    ("RBW (Hz)", "RBW (Hz)", "分辨率带宽", "value", "5"),
    ("Window length source", "Window length source", "窗口长度来源", "choice", "Same as input frame length"),
    ("Window length", "Window length", "窗口长度", "value", "1024"),
    ("Number of bands source", "Number of bands source", "频带数来源", "choice", "Same as input frame size"),
    ("Number of bands", "Number of bands", "频带数", "value", "1024"),
    ("FFT length source", "FFT length source", "FFT 长度值的来源", "choice", "Auto"),
    ("FFT length", "FFT length", "FFT 长度", "value", "1024"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "从输入继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "输入的采样率", "value", "44100"),
    ("Window function", "Window function", "窗函数", "choice", "Hann"),
    ("Sidelobe attenuation of window (dB)", "Sidelobe attenuation of window (dB)", "窗的旁瓣衰减", "value", "60"),
    ("Averaging method", "Averaging method", "平均方法", "choice", "Exponential"),
    ("Number of spectral averages", "Number of spectral averages", "频谱平均次数", "value", "1"),
    ("Specify forgetting factor from input port", "Specify forgetting factor from input port", "从输入端口指定遗忘因子", "toggle", "off"),
    ("Forgetting factor", "Forgetting factor", "遗忘因子", "value", "0.9"),
    ("Window overlap (%)", "Window overlap (%)", "窗口之间的重叠百分比 0", "value", None),
    ("Reference load (ohms)", "Reference load (ohms)", "参考负载", "value", "1"),
    ("Frequency range", "Frequency range", "频谱估计器的频率范围", "choice", "Centered"),
    ("Power units", "Power units", "功率单位", "choice", "dBm"),
    ("Output max-hold spectrum", "Output max-hold spectrum", "输出最大保持频谱", "toggle", "off"),
    ("Output min-hold spectrum", "Output min-hold spectrum", "输出最小保持频谱", "toggle", "off"),
    ("Output frequency vector", "Output frequency vector", "输出频率向量", "toggle", "off"),
    ("Output effective RBW", "Output effective RBW", "输出有效 RBW", "toggle", "off"),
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
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("Welch 或滤波器组 = Filter bank")
    elif _same(_v, "Filter bank"):
        parts.append("Welch 或滤波器组 = Filter bank")
    elif _same(_v, "Welch"):
        parts.append("Welch 或滤波器组 = Welch")
    else:
        parts.append("Welch 或滤波器组 = " + _one(_v))
    # Number of taps per band：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of taps per band")
    if _v in (None, ''):
        parts.append("每个频带的滤波器抽头数 = 12")
    else:
        parts.append("每个频带的滤波器抽头数 = " + _one(_v))
    # Spectrum type：选择量，按文档取值分支
    _v = _get(values, "Spectrum type")
    if _v is None:
        parts.append("频谱类型 = Power")
    elif _same(_v, "Power"):
        parts.append("频谱类型 = Power")
    elif _same(_v, "Power density"):
        parts.append("频谱类型 = Power density")
    else:
        parts.append("频谱类型 = " + _one(_v))
    # Frequency resolution method：选择量，按文档取值分支
    _v = _get(values, "Frequency resolution method")
    if _v is None:
        parts.append("频率分辨率方法 = Auto")
    elif _same(_v, "Auto"):
        parts.append("频率分辨率方法 = Auto")
    elif _same(_v, "RBW"):
        parts.append("频率分辨率方法 = RBW")
    elif _same(_v, "Number of frequency bands"):
        parts.append("频率分辨率方法 = Number of frequency bands")
    else:
        parts.append("频率分辨率方法 = " + _one(_v))
    # RBW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "RBW (Hz)")
    if _v in (None, ''):
        parts.append("分辨率带宽 = 5")
    else:
        parts.append("分辨率带宽 = " + _one(_v))
    # Window length source：选择量，按文档取值分支
    _v = _get(values, "Window length source")
    if _v is None:
        parts.append("窗口长度来源 = Same as input frame length")
    elif _same(_v, "Same as input frame length"):
        parts.append("窗口长度来源 = Same as input frame length")
    elif _same(_v, "Specify on dialog"):
        parts.append("窗口长度来源 = Specify on dialog")
    else:
        parts.append("窗口长度来源 = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("窗口长度 = 1024")
    else:
        parts.append("窗口长度 = " + _one(_v))
    # Number of bands source：选择量，按文档取值分支
    _v = _get(values, "Number of bands source")
    if _v is None:
        parts.append("频带数来源 = Same as input frame size")
    elif _same(_v, "Same as input frame size"):
        parts.append("频带数来源 = Same as input frame size")
    elif _same(_v, "Specify on dialog"):
        parts.append("频带数来源 = Specify on dialog")
    else:
        parts.append("频带数来源 = " + _one(_v))
    # Number of bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bands")
    if _v in (None, ''):
        parts.append("频带数 = 1024")
    else:
        parts.append("频带数 = " + _one(_v))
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
        parts.append("FFT 长度 = 1024")
    else:
        parts.append("FFT 长度 = " + _one(_v))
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
        parts.append("窗的旁瓣衰减 = 60")
    else:
        parts.append("窗的旁瓣衰减 = " + _one(_v))
    # Averaging method：选择量，按文档取值分支
    _v = _get(values, "Averaging method")
    if _v is None:
        parts.append("平均方法 = Exponential")
    elif _same(_v, "Exponential"):
        parts.append("平均方法 = Exponential")
    elif _same(_v, "Running"):
        parts.append("平均方法 = Running")
    else:
        parts.append("平均方法 = " + _one(_v))
    # Number of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of spectral averages")
    if _v in (None, ''):
        parts.append("频谱平均次数 = 1")
    else:
        parts.append("频谱平均次数 = " + _one(_v))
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
        parts.append("遗忘因子 = 0.9")
    else:
        parts.append("遗忘因子 = " + _one(_v))
    # Window overlap (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window overlap (%)")
    if _v not in (None, ''):
        parts.append("窗口之间的重叠百分比 0 = " + _one(_v))
    # Reference load (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference load (ohms)")
    if _v in (None, ''):
        parts.append("参考负载 = 1")
    else:
        parts.append("参考负载 = " + _one(_v))
    # Frequency range：选择量，按文档取值分支
    _v = _get(values, "Frequency range")
    if _v is None:
        parts.append("频谱估计器的频率范围 = Centered")
    elif _same(_v, "Centered"):
        parts.append("频谱估计器的频率范围 = Centered")
    elif _same(_v, "One-sided"):
        parts.append("频谱估计器的频率范围 = One-sided")
    elif _same(_v, "Two-sided"):
        parts.append("频谱估计器的频率范围 = Two-sided")
    else:
        parts.append("频谱估计器的频率范围 = " + _one(_v))
    # Power units：选择量，按文档取值分支
    _v = _get(values, "Power units")
    if _v is None:
        parts.append("功率单位 = dBm")
    elif _same(_v, "dBm"):
        parts.append("功率单位 = dBm")
    elif _same(_v, "Watts"):
        parts.append("功率单位 = Watts")
    elif _same(_v, "dBW"):
        parts.append("功率单位 = dBW")
    else:
        parts.append("功率单位 = " + _one(_v))
    # Output max-hold spectrum：开关量，if/else 分支
    _v = _get(values, "Output max-hold spectrum")
    if _v is None:
        parts.append("输出最大保持频谱 = 关")
    elif _on(_v):
        parts.append("输出最大保持频谱 = 开")
    else:
        parts.append("输出最大保持频谱 = 关")
    # Output min-hold spectrum：开关量，if/else 分支
    _v = _get(values, "Output min-hold spectrum")
    if _v is None:
        parts.append("输出最小保持频谱 = 关")
    elif _on(_v):
        parts.append("输出最小保持频谱 = 开")
    else:
        parts.append("输出最小保持频谱 = 关")
    # Output frequency vector：开关量，if/else 分支
    _v = _get(values, "Output frequency vector")
    if _v is None:
        parts.append("输出频率向量 = 关")
    elif _on(_v):
        parts.append("输出频率向量 = 开")
    else:
        parts.append("输出频率向量 = 关")
    # Output effective RBW：开关量，if/else 分支
    _v = _get(values, "Output effective RBW")
    if _v is None:
        parts.append("输出有效 RBW = 关")
    elif _on(_v):
        parts.append("输出有效 RBW = 开")
    else:
        parts.append("输出有效 RBW = 关")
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

