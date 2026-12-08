# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/PLL/Measurements & Testbenches/PLL_Testbench.md
"""块描述：PLLTestbench（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PLLTestbench"
TITLE = "PLL Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Measurements & Testbenches/PLL_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过测量工作频率、锁定时间和相位噪声来验证 PLL 系统"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PLL Testbench 模块以时钟 信号的形式向锁相环 (PLL) 系统提供输入激励。该测试台还通过将工作频率、锁定时间和相位噪声与 目标指标进行比较，来验证 PLL 系统的性能。 PLL Testbench 模块从 Stimulus 选项卡生成用于驱动被测设备 (DUT) 的激励。用于验证 DUT 的设置参数在 Setup 选项卡中定义，目标验证指标在 Target Metric 选项卡中定义。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from pll", "input", "输入时钟信号 scalar"),
    ("to pll", "output", "输出时钟信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Set stop time", "Set stop time", "将建议的最小仿真停止时间设置为模型停止时间 button", "action", None),
    ("Plot phase noise profile", "Plot phase noise profile", "绘制 PLL DUT 的相位噪声曲线 button", "action", None),
    ("Export measurement results", "Export measurement results", "仿真后导出测量结果 button", "action", None),
    ("Amplitude (V)", "Amplitude (V)", "PLL 输入处激励信号的最大值", "value", "PLL input 1"),
    ("Frequency (Hz)", "Frequency (Hz)", "PLL 输入处激励信号的频率", "value", "PLL input 30e6"),
    ("Add phase noise", "Add phase noise", "添加作为频率函数的相位噪声", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声相对于载波频率的频率偏移", "value", "[500 1e3 10e3 100e3]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "在相对于载波的指定频率偏移处的相位噪声功率", "value", "[-115 -122 -142 -161]"),
    ("Estimate phase noise parameters", "Estimate phase noise parameters", "自动估计相位噪声参数", "toggle", "on"),
    ("Period jitter (S)", "Period jitter (S)", "周期抖动的标准差", "value", "4.8666e-15"),
    ("Flicker corner frequency (Hz)", "Flicker corner frequency (Hz)", "闪烁噪声的转角频率", "value", "517103.8168"),
    ("Plot fit", "Plot fit", "绘制指定的和预期的输出相位噪声密度 button", "action", None),
    ("Frequency of operation", "Frequency of operation", "测量 PLL DUT 的工作频率", "toggle", "on"),
    ("Lock time", "Lock time", "测量 PLL DUT 的锁定时间", "toggle", "off"),
    ("Target frequency of operation (Hz)", "Target frequency of operation (Hz)", "用于计算锁定时间的 PLL", "value", "DUT to calculate lock time 2.1e9"),
    ("Error tolerance (Hz)", "Error tolerance (Hz)", "锁定时间测量的误差容差", "value", "1e6"),
    ("Phase noise", "Phase noise", "测量 PLL DUT 的相位噪声水平", "toggle", "off"),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "可分辨的最小正频率", "value", "200e3"),
    ("No. of spectral averages", "No. of spectral averages", "频谱平均次数", "value", "4"),
    ("Hold off time (s)", "Hold off time (s)", "延迟测量分析以避免瞬态", "value", "0"),
    ("Frequency offset vector (Hz)", "Frequency offset vector (Hz)", "相对于基频计算相位噪声的频率点", "value", "[300e3 1e6 3e6 10e6]"),
    ("Lock time (s)", "Lock time (s)", "PLL", "value", "DUT needs to get locked 3e-6"),
    ("Phase noise (dBc/Hz)", "Phase noise (dBc/Hz)", "与频率偏移向量对应的目标噪声功率", "value", "[-85,-125,-150,-180]"),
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
    # Set stop time：按钮型，只有帮助说明
    parts.append("将建议的最小仿真停止时间设置为模型停止时间")
    # Plot phase noise profile：按钮型，只有帮助说明
    parts.append("绘制 PLL DUT 的相位噪声曲线")
    # Export measurement results：按钮型，只有帮助说明
    parts.append("仿真后导出测量结果")
    # Amplitude (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude (V)")
    if _v in (None, ''):
        parts.append("PLL 输入处激励信号的最大值 = 1")
    else:
        parts.append("PLL 输入处激励信号的最大值 = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("PLL 输入处激励信号的频率 = 30e6")
    else:
        parts.append("PLL 输入处激励信号的频率 = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("添加作为频率函数的相位噪声 = 关")
    elif _on(_v):
        parts.append("添加作为频率函数的相位噪声 = 开")
    else:
        parts.append("添加作为频率函数的相位噪声 = 关")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("相位噪声相对于载波频率的频率偏移 = [500 1e3 10e3 100e3]")
    else:
        parts.append("相位噪声相对于载波频率的频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("在相对于载波的指定频率偏移处的相位噪声功率 = [-115 -122 -142 -161]")
    else:
        parts.append("在相对于载波的指定频率偏移处的相位噪声功率 = " + _one(_v))
    # Estimate phase noise parameters：开关量，if/else 分支
    _v = _get(values, "Estimate phase noise parameters")
    if _v is None:
        parts.append("自动估计相位噪声参数 = 开")
    elif _on(_v):
        parts.append("自动估计相位噪声参数 = 开")
    else:
        parts.append("自动估计相位噪声参数 = 关")
    # Period jitter (S)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period jitter (S)")
    if _v in (None, ''):
        parts.append("周期抖动的标准差 = 4.8666e-15")
    else:
        parts.append("周期抖动的标准差 = " + _one(_v))
    # Flicker corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("闪烁噪声的转角频率 = 517103.8168")
    else:
        parts.append("闪烁噪声的转角频率 = " + _one(_v))
    # Plot fit：按钮型，只有帮助说明
    parts.append("绘制指定的和预期的输出相位噪声密度")
    # Frequency of operation：开关量，if/else 分支
    _v = _get(values, "Frequency of operation")
    if _v is None:
        parts.append("测量 PLL DUT 的工作频率 = 开")
    elif _on(_v):
        parts.append("测量 PLL DUT 的工作频率 = 开")
    else:
        parts.append("测量 PLL DUT 的工作频率 = 关")
    # Lock time：开关量，if/else 分支
    _v = _get(values, "Lock time")
    if _v is None:
        parts.append("测量 PLL DUT 的锁定时间 = 关")
    elif _on(_v):
        parts.append("测量 PLL DUT 的锁定时间 = 开")
    else:
        parts.append("测量 PLL DUT 的锁定时间 = 关")
    # Target frequency of operation (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target frequency of operation (Hz)")
    if _v in (None, ''):
        parts.append("用于计算锁定时间的 PLL = DUT 目标工作频率 2.1e9")
    else:
        parts.append("用于计算锁定时间的 PLL = " + _one(_v))
    # Error tolerance (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error tolerance (Hz)")
    if _v in (None, ''):
        parts.append("锁定时间测量的误差容差 = 1e6")
    else:
        parts.append("锁定时间测量的误差容差 = " + _one(_v))
    # Phase noise：开关量，if/else 分支
    _v = _get(values, "Phase noise")
    if _v is None:
        parts.append("测量 PLL DUT 的相位噪声水平 = 关")
    elif _on(_v):
        parts.append("测量 PLL DUT 的相位噪声水平 = 开")
    else:
        parts.append("测量 PLL DUT 的相位噪声水平 = 关")
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("可分辨的最小正频率 = 200e3")
    else:
        parts.append("可分辨的最小正频率 = " + _one(_v))
    # No. of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "No. of spectral averages")
    if _v in (None, ''):
        parts.append("频谱平均次数 = 4")
    else:
        parts.append("频谱平均次数 = " + _one(_v))
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("延迟测量分析以避免瞬态 = 0")
    else:
        parts.append("延迟测量分析以避免瞬态 = " + _one(_v))
    # Frequency offset vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency offset vector (Hz)")
    if _v in (None, ''):
        parts.append("相对于基频计算相位噪声的频率点 = [300e3 1e6 3e6 10e6]")
    else:
        parts.append("相对于基频计算相位噪声的频率点 = " + _one(_v))
    # Lock time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock time (s)")
    if _v in (None, ''):
        parts.append("PLL = DUT 实现锁定所需的最长时间 3e-6")
    else:
        parts.append("PLL = " + _one(_v))
    # Phase noise (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise (dBc/Hz)")
    if _v in (None, ''):
        parts.append("与频率偏移向量对应的目标噪声功率 = [-85,-125,-150,-180]")
    else:
        parts.append("与频率偏移向量对应的目标噪声功率 = " + _one(_v))

