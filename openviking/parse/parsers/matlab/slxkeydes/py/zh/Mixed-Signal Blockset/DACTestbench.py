# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/DAC/Measurements & Testbenches/DAC_Testbench.md
"""块描述：DACTestbench（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DACTestbench"
TITLE = "DAC Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/DAC/Measurements & Testbenches/DAC_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量 DAC 输出的 DC 和 AC 性能指标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "DAC Testbench 模块同时测量 DAC（数模转换器）的 DC 和 AC 性能指标。DC 性能指标包括偏移误差和增益误差。AC 性能指标包括信噪比 (SNR)、信号与噪声和失真比 (SINAD)、无杂散动态范围 (SFDR)、有效位数 (ENOB) 和噪声底。 DAC Testbench 模块从 Stimulus 选项卡生成用于驱动待测设备 (DUT) 的激励。用于验证 DUT 的设置参数在 Setup 选项卡上定义。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from dac analog", "input", "来自 DAC 输出的模拟信号 scalar"),
    ("to dac digital", "output", "用于 DAC 输入的数字激励信号 scalar"),
    ("to dac start", "output", "用于 DAC 的外部启动转换时钟 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement", "Measurement", "选择是测量 DC 还是 AC 性能指标", "choice", "DC"),
    ("Recommended min. simulation stop time (s)", "Recommended min. simulation stop time (s)", "仿真必须运行以获得有意义结果的最短时间", "value", "2.048e-02"),
    ("Set as model stop time", "Set as model stop time", "自动将推荐的最小仿真停止时间设置为模型停止时间 button", "action", None),
    ("Endpoint", "Endpoint", "使用端点法测量 DNL、INL", "toggle", "on"),
    ("Best fit", "Best fit", "使用最佳拟合方法测量 DNL、INL", "toggle", "on"),
    ("Plot DC analysis result", "Plot DC analysis result", "绘制 DC 分析结果 button", "action", None),
    ("Export measurement result", "Export measurement result", "将详细测试结果存储到基础工作区 button", "action", None),
    ("Digital input frequency (Hz)", "Digital input frequency (Hz)", "DAC 的数字输入信号频率", "value", "DAC 1e4"),
    ("Start conversion frequency (Hz)", "Start conversion frequency (Hz)", "内部启动转换时钟的频率", "value", "1e6"),
    ("Error tolerance (LSB)", "Error tolerance (LSB)", "数字信号相邻采样之间的最大差值", "value", "0.1"),
    ("Autofill setup parameters", "Autofill setup parameters", "从 DAC 自动传播设置参数 button", "action", None),
    ("Number of bits", "Number of bits", "输入字的位数", "value", "10"),
    ("Input polarity", "Input polarity", "DAC 输入信号的极性", "choice", "Bipolar"),
    ("Reference (V)", "Reference (V)", "参考电压", "value", "1"),
    ("Bias (V)", "Bias (V)", "添加到输出的偏置电压", "value", "0"),
    ("Settling time (s)", "Settling time (s)", "输出稳定所需的时间", "value", "0.25/1e-6"),
    ("Settling time tolerance (LSB)", "Settling time tolerance (LSB)", "计算稳定时间的容差", "value", "0.5"),
    ("Hold off time (s)", "Hold off time (s)", "测量分析前的延迟", "value", "0"),
    ("Show spectrum analyzer during simulation", "Show spectrum analyzer during simulation", "在仿真期间显示 Spectrum Analyzer", "toggle", "off"),
    ("Autofill target metric", "Autofill target metric", "从 DAC 自动传播目标指标 button", "action", None),
    ("Offset error", "Offset error", "按特定值移动量化步长 0", "value", "LSB"),
    ("Gain error", "Gain error", "DAC 传输曲线斜率的误差 0", "value", "LSB"),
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
        parts.append("选择是测量 DC 还是 AC 性能指标 = DC")
    elif _same(_v, "DC"):
        parts.append("选择是测量 DC 还是 AC 性能指标 = DC")
    elif _same(_v, "AC"):
        parts.append("选择是测量 DC 还是 AC 性能指标 = AC")
    else:
        parts.append("选择是测量 DC 还是 AC 性能指标 = " + _one(_v))
    # Recommended min. simulation stop time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Recommended min. simulation stop time (s)")
    if _v in (None, ''):
        parts.append("仿真必须运行以获得有意义结果的最短时间 = 2.048e-02")
    else:
        parts.append("仿真必须运行以获得有意义结果的最短时间 = " + _one(_v))
    # Set as model stop time：按钮型，只有帮助说明
    parts.append("自动将推荐的最小仿真停止时间设置为模型停止时间")
    # Endpoint：开关量，if/else 分支
    _v = _get(values, "Endpoint")
    if _v is None:
        parts.append("使用端点法测量 DNL、INL = 开")
    elif _on(_v):
        parts.append("使用端点法测量 DNL、INL = 开")
    else:
        parts.append("使用端点法测量 DNL、INL = 关")
    # Best fit：开关量，if/else 分支
    _v = _get(values, "Best fit")
    if _v is None:
        parts.append("使用最佳拟合方法测量 DNL、INL = 开")
    elif _on(_v):
        parts.append("使用最佳拟合方法测量 DNL、INL = 开")
    else:
        parts.append("使用最佳拟合方法测量 DNL、INL = 关")
    # Plot DC analysis result：按钮型，只有帮助说明
    parts.append("绘制 DC 分析结果")
    # Export measurement result：按钮型，只有帮助说明
    parts.append("将详细测试结果存储到基础工作区")
    # Digital input frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Digital input frequency (Hz)")
    if _v in (None, ''):
        parts.append("DAC 的数字输入信号频率 = 1e4")
    else:
        parts.append("DAC 的数字输入信号频率 = " + _one(_v))
    # Start conversion frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start conversion frequency (Hz)")
    if _v in (None, ''):
        parts.append("内部启动转换时钟的频率 = 1e6")
    else:
        parts.append("内部启动转换时钟的频率 = " + _one(_v))
    # Error tolerance (LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error tolerance (LSB)")
    if _v in (None, ''):
        parts.append("数字信号相邻采样之间的最大差值 = 0.1")
    else:
        parts.append("数字信号相邻采样之间的最大差值 = " + _one(_v))
    # Autofill setup parameters：按钮型，只有帮助说明
    parts.append("从 DAC 自动传播设置参数")
    # Number of bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits")
    if _v in (None, ''):
        parts.append("输入字的位数 = 10")
    else:
        parts.append("输入字的位数 = " + _one(_v))
    # Input polarity：选择量，按文档取值分支
    _v = _get(values, "Input polarity")
    if _v is None:
        parts.append("DAC 输入信号的极性 = Bipolar")
    elif _same(_v, "Bipolar"):
        parts.append("DAC 输入信号的极性 = Bipolar")
    elif _same(_v, "Unipolar"):
        parts.append("DAC 输入信号的极性 = Unipolar")
    else:
        parts.append("DAC 输入信号的极性 = " + _one(_v))
    # Reference (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference (V)")
    if _v in (None, ''):
        parts.append("参考电压 = 1")
    else:
        parts.append("参考电压 = " + _one(_v))
    # Bias (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias (V)")
    if _v in (None, ''):
        parts.append("添加到输出的偏置电压 = 0")
    else:
        parts.append("添加到输出的偏置电压 = " + _one(_v))
    # Settling time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (s)")
    if _v in (None, ''):
        parts.append("输出稳定所需的时间 = 0.25/1e-6")
    else:
        parts.append("输出稳定所需的时间 = " + _one(_v))
    # Settling time tolerance (LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time tolerance (LSB)")
    if _v in (None, ''):
        parts.append("计算稳定时间的容差 = 0.5")
    else:
        parts.append("计算稳定时间的容差 = " + _one(_v))
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("测量分析前的延迟 = 0")
    else:
        parts.append("测量分析前的延迟 = " + _one(_v))
    # Show spectrum analyzer during simulation：开关量，if/else 分支
    _v = _get(values, "Show spectrum analyzer during simulation")
    if _v is None:
        parts.append("在仿真期间显示 Spectrum Analyzer = 关")
    elif _on(_v):
        parts.append("在仿真期间显示 Spectrum Analyzer = 开")
    else:
        parts.append("在仿真期间显示 Spectrum Analyzer = 关")
    # Autofill target metric：按钮型，只有帮助说明
    parts.append("从 DAC 自动传播目标指标")
    # Offset error：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset error")
    if _v in (None, ''):
        parts.append("按特定值移动量化步长 0 = LSB")
    else:
        parts.append("按特定值移动量化步长 0 = " + _one(_v))
    # Gain error：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain error")
    if _v in (None, ''):
        parts.append("DAC 传输曲线斜率的误差 0 = LSB")
    else:
        parts.append("DAC 传输曲线斜率的误差 0 = " + _one(_v))

