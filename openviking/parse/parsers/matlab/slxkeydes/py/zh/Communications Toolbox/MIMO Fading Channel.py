# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Channels/MIMO_Fading_Channel.md
"""块描述：MIMO Fading Channel（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MIMO Fading Channel"
TITLE = "MIMO Fading Channel"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Channels/MIMO_Fading_Channel.md",
    "Communications Toolbox/MIMO/MIMO_Fading_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过 MIMO 多径衰落信道对输入信号进行滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MIMO Fading Channel 模块使用多输入/多输出 (MIMO) 多径衰落信道对输入信号进行滤波。该模块对 Rayleigh 和 Rician 衰落进行建模，并采用 Kronecker 模型对链路之间的空间相关性进行建模。有关处理详细信息，请参阅算法部分。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("in", "input", "输入数据信号 vector"),
    ("Tx Sel", "input", "选择活动发射天线 binary vector"),
    ("Rx Sel", "input", "选择活动接收天线 binary vector"),
    ("Init Time", "input", "初始时间偏移 nonnegative scalar"),
    ("Out", "output", "衰落信道的输出数据信号 vector"),
    ("Gain", "output", "离散路径增益 4-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Inherit sample rate from input", "Inherit sample rate from input", "用于从输入继承采样率的选项", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "输入信号采样率", "value", "1"),
    ("Discrete path delays (s)", "Discrete path delays (s)", "每个离散路径的延迟", "value", "0"),
    ("Average path gains (dB)", "Average path gains (dB)", "每个离散路径的平均增益", "value", "0"),
    ("Normalize average path gains to 0 dB", "Normalize average path gains to 0 dB", "用于将平均路径增益归一化为 0 dB 的选项", "toggle", "on"),
    ("Fading distribution", "Fading distribution", "信道的衰落分布", "choice", "Rayleigh"),
    ("K-factors", "K-factors", "Rician 衰落信道的", "value", "Rician fading channel 3"),
    ("LOS path Doppler shifts (Hz)", "LOS path Doppler shifts (Hz)", "视距分量的多普勒频移", "value", "0"),
    ("LOS path initial phases (rad)", "LOS path initial phases (rad)", "视距分量的初始相位", "value", "0"),
    ("Maximum Doppler shift (Hz)", "Maximum Doppler shift (Hz)", "所有信道路径的最大多普勒频移", "value", "Doppler shift for all channel paths 0.001"),
    ("Doppler spectrum", "Doppler spectrum", "所有信道路径的多普勒频谱形状", "value", "doppler('Jakes')"),
    ("Specify spatial correlation", "Specify spatial correlation", "空间相关模式", "choice", "None"),
    ("Number of transmit antennas", "Number of transmit antennas", "发射天线数量", "value", "2"),
    ("Number of receive antennas", "Number of receive antennas", "接收天线数量", "value", "2"),
    ("Transmit spatial correlation", "Transmit spatial correlation", "发射机的空间相关", "value", "[1 0; 0 1]"),
    ("Receive spatial correlation", "Receive spatial correlation", "接收机的空间相关", "value", "[1 0; 0 1]"),
    ("Combined spatial correlation", "Combined spatial correlation", "组合空间相关矩阵", "value", "[1 0 0 0; 0 1 0 0; 0 0 1 0; 0 0 0 1]"),
    ("Normalize outputs by number of receive antennas", "Normalize outputs by number of receive antennas", "归一化信道输出", "toggle", "on"),
    ("Simulate using", "Simulate using", "编译类型", "choice", "Interpreted execution"),
    ("Antenna selection scheme", "Antenna selection scheme", "天线选择方案", "choice", "Off"),
    ("Technique for generating fading samples", "Technique for generating fading samples", "信道建模技术 Filtered", "choice", "Gaussian noise"),
    ("Number of sinusoids", "Number of sinusoids", "使用的正弦波数量", "value", "48"),
    ("Initial time source", "Initial time source", "初始时间偏移的来源", "choice", "Property"),
    ("Initial time (s)", "Initial time (s)", "初始时间偏移", "value", "0"),
    ("Initial seed", "Initial seed", "随机数生成器初始种子", "value", "73"),
    ("Output channel path gains", "Output channel path gains", "用于输出信道路径增益的选项", "toggle", "off"),
    ("Channel visualization", "Channel visualization", "选择信道可视化", "choice", "Off"),
    ("Antenna pair to display", "Antenna pair to display", "要显示的发射-接收天线对", "value", "[1,1]"),
    ("Percentage of samples to display", "Percentage of samples to display", "要显示的样本百分比", "choice", "25%"),
    ("Path for Doppler spectrum display", "Path for Doppler spectrum display", "显示", "value", "Doppler spectrum is displayed 1"),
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
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("用于从输入继承采样率的选项 = 开")
    elif _on(_v):
        parts.append("用于从输入继承采样率的选项 = 开")
    else:
        parts.append("用于从输入继承采样率的选项 = 关")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入信号采样率 = 1")
    else:
        parts.append("输入信号采样率 = " + _one(_v))
    # Discrete path delays (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete path delays (s)")
    if _v in (None, ''):
        parts.append("每个离散路径的延迟 = 0")
    else:
        parts.append("每个离散路径的延迟 = " + _one(_v))
    # Average path gains (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Average path gains (dB)")
    if _v in (None, ''):
        parts.append("每个离散路径的平均增益 = 0")
    else:
        parts.append("每个离散路径的平均增益 = " + _one(_v))
    # Normalize average path gains to 0 dB：开关量，if/else 分支
    _v = _get(values, "Normalize average path gains to 0 dB")
    if _v is None:
        parts.append("用于将平均路径增益归一化为 0 dB 的选项 = 开")
    elif _on(_v):
        parts.append("用于将平均路径增益归一化为 0 dB 的选项 = 开")
    else:
        parts.append("用于将平均路径增益归一化为 0 dB 的选项 = 关")
    # Fading distribution：选择量，按文档取值分支
    _v = _get(values, "Fading distribution")
    if _v is None:
        parts.append("信道的衰落分布 = Rayleigh")
    elif _same(_v, "Rayleigh"):
        parts.append("信道的衰落分布 = Rayleigh")
    elif _same(_v, "Rician"):
        parts.append("信道的衰落分布 = Rician")
    else:
        parts.append("信道的衰落分布 = " + _one(_v))
    # K-factors：要填值或数据，取实例值或占位符
    _v = _get(values, "K-factors")
    if _v in (None, ''):
        parts.append("Rician 衰落信道的 = K 因子 3")
    else:
        parts.append("Rician 衰落信道的 = " + _one(_v))
    # LOS path Doppler shifts (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "LOS path Doppler shifts (Hz)")
    if _v in (None, ''):
        parts.append("视距分量的多普勒频移 = 0")
    else:
        parts.append("视距分量的多普勒频移 = " + _one(_v))
    # LOS path initial phases (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "LOS path initial phases (rad)")
    if _v in (None, ''):
        parts.append("视距分量的初始相位 = 0")
    else:
        parts.append("视距分量的初始相位 = " + _one(_v))
    # Maximum Doppler shift (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Doppler shift (Hz)")
    if _v in (None, ''):
        parts.append("所有信道路径的最大多普勒频移 = 0.001")
    else:
        parts.append("所有信道路径的最大多普勒频移 = " + _one(_v))
    # Doppler spectrum：要填值或数据，取实例值或占位符
    _v = _get(values, "Doppler spectrum")
    if _v in (None, ''):
        parts.append("所有信道路径的多普勒频谱形状 = doppler('Jakes')")
    else:
        parts.append("所有信道路径的多普勒频谱形状 = " + _one(_v))
    # Specify spatial correlation：选择量，按文档取值分支
    _v = _get(values, "Specify spatial correlation")
    if _v is None:
        parts.append("空间相关模式 = None")
    elif _same(_v, "None"):
        parts.append("空间相关模式 = None")
    elif _same(_v, "Separate Tx Rx"):
        parts.append("空间相关模式 = Separate Tx Rx")
    elif _same(_v, "Combined"):
        parts.append("空间相关模式 = Combined")
    else:
        parts.append("空间相关模式 = " + _one(_v))
    # Number of transmit antennas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of transmit antennas")
    if _v in (None, ''):
        parts.append("发射天线数量 = 2")
    else:
        parts.append("发射天线数量 = " + _one(_v))
    # Number of receive antennas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of receive antennas")
    if _v in (None, ''):
        parts.append("接收天线数量 = 2")
    else:
        parts.append("接收天线数量 = " + _one(_v))
    # Transmit spatial correlation：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmit spatial correlation")
    if _v in (None, ''):
        parts.append("发射机的空间相关 = [1 0; 0 1]")
    else:
        parts.append("发射机的空间相关 = " + _one(_v))
    # Receive spatial correlation：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive spatial correlation")
    if _v in (None, ''):
        parts.append("接收机的空间相关 = [1 0; 0 1]")
    else:
        parts.append("接收机的空间相关 = " + _one(_v))
    # Combined spatial correlation：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined spatial correlation")
    if _v in (None, ''):
        parts.append("组合空间相关矩阵 = [1 0 0 0; 0 1 0 0; 0 0 1 0; 0 0 0 1]")
    else:
        parts.append("组合空间相关矩阵 = " + _one(_v))
    # Normalize outputs by number of receive antennas：开关量，if/else 分支
    _v = _get(values, "Normalize outputs by number of receive antennas")
    if _v is None:
        parts.append("归一化信道输出 = 开")
    elif _on(_v):
        parts.append("归一化信道输出 = 开")
    else:
        parts.append("归一化信道输出 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("编译类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("编译类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("编译类型 = Code generation")
    else:
        parts.append("编译类型 = " + _one(_v))
    # Antenna selection scheme：选择量，按文档取值分支
    _v = _get(values, "Antenna selection scheme")
    if _v is None:
        parts.append("天线选择方案 = Off")
    elif _same(_v, "Off"):
        parts.append("天线选择方案 = Off")
    elif _same(_v, "Tx"):
        parts.append("天线选择方案 = Tx")
    elif _same(_v, "Rx"):
        parts.append("天线选择方案 = Rx")
    elif _same(_v, "Tx and Rx"):
        parts.append("天线选择方案 = Tx and Rx")
    else:
        parts.append("天线选择方案 = " + _one(_v))
    # Technique for generating fading samples：选择量，按文档取值分支
    _v = _get(values, "Technique for generating fading samples")
    if _v is None:
        parts.append("信道建模技术 Filtered = Gaussian noise")
    elif _same(_v, "Gaussian noise"):
        parts.append("信道建模技术 Filtered = Gaussian noise")
    elif _same(_v, "Sum of sinusoids"):
        parts.append("信道建模技术 Filtered = Sum of sinusoids")
    else:
        parts.append("信道建模技术 Filtered = " + _one(_v))
    # Number of sinusoids：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sinusoids")
    if _v in (None, ''):
        parts.append("使用的正弦波数量 = 48")
    else:
        parts.append("使用的正弦波数量 = " + _one(_v))
    # Initial time source：选择量，按文档取值分支
    _v = _get(values, "Initial time source")
    if _v is None:
        parts.append("初始时间偏移的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("初始时间偏移的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("初始时间偏移的来源 = Input port")
    else:
        parts.append("初始时间偏移的来源 = " + _one(_v))
    # Initial time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial time (s)")
    if _v in (None, ''):
        parts.append("初始时间偏移 = 0")
    else:
        parts.append("初始时间偏移 = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("随机数生成器初始种子 = 73")
    else:
        parts.append("随机数生成器初始种子 = " + _one(_v))
    # Output channel path gains：开关量，if/else 分支
    _v = _get(values, "Output channel path gains")
    if _v is None:
        parts.append("用于输出信道路径增益的选项 = 关")
    elif _on(_v):
        parts.append("用于输出信道路径增益的选项 = 开")
    else:
        parts.append("用于输出信道路径增益的选项 = 关")
    # Channel visualization：选择量，按文档取值分支
    _v = _get(values, "Channel visualization")
    if _v is None:
        parts.append("选择信道可视化 = Off")
    elif _same(_v, "Off"):
        parts.append("选择信道可视化 = Off")
    elif _same(_v, "Impulse response"):
        parts.append("选择信道可视化 = Impulse response")
    elif _same(_v, "Frequency response"):
        parts.append("选择信道可视化 = Frequency response")
    elif _same(_v, "Doppler spectrum"):
        parts.append("选择信道可视化 = Doppler spectrum")
    elif _same(_v, "Impulse and frequency responses"):
        parts.append("选择信道可视化 = Impulse and frequency responses")
    else:
        parts.append("选择信道可视化 = " + _one(_v))
    # Antenna pair to display：要填值或数据，取实例值或占位符
    _v = _get(values, "Antenna pair to display")
    if _v in (None, ''):
        parts.append("要显示的发射-接收天线对 = [1,1]")
    else:
        parts.append("要显示的发射-接收天线对 = " + _one(_v))
    # Percentage of samples to display：选择量，按文档取值分支
    _v = _get(values, "Percentage of samples to display")
    if _v is None:
        parts.append("要显示的样本百分比 = 25%")
    elif _same(_v, "25%"):
        parts.append("要显示的样本百分比 = 25%")
    elif _same(_v, "10%"):
        parts.append("要显示的样本百分比 = 10%")
    elif _same(_v, "50%"):
        parts.append("要显示的样本百分比 = 50%")
    elif _same(_v, "100%"):
        parts.append("要显示的样本百分比 = 100%")
    else:
        parts.append("要显示的样本百分比 = " + _one(_v))
    # Path for Doppler spectrum display：要填值或数据，取实例值或占位符
    _v = _get(values, "Path for Doppler spectrum display")
    if _v in (None, ''):
        parts.append("显示 = Doppler 频谱的路径 1")
    else:
        parts.append("显示 = " + _one(_v))

