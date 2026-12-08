# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/ADC/Measurements & Testbenches/ADC_AC_Measurement.md
"""块描述：ADCACMeasurement（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ADCACMeasurement"
TITLE = "ADC AC Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Measurements & Testbenches/ADC_AC_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量 ADC 输出的 AC 性能指标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "ADC AC Measurement 模块可测量 ADC 的 AC 性能指标，例如 信噪比 (SNR)、信号与噪声加失真比 (SINAD)、无杂散 动态范围 (SFDR)、有效位数 (ENOB)、噪声底和转换延迟。您 可以使用 ADC AC Measurement 模块验证 Mixed-Signal Blockset™ 中提供的 ADC 架构模型， 也可以使用您自己实现的 ADC。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("digital", "input", "来自 ADC 的转换后数字信号 scalar"),
    ("ready", "input", "指示模数转换是否完成 scalar"),
    ("start", "input", "外部转换启动时钟 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Distortion measurement type", "Distortion measurement type", "要测量的失真类型", "choice", "Harmonic"),
    ("Analog stimulus frequency (Hz)", "Analog stimulus frequency (Hz)", "ADC 模拟输入信号的频率 positive real", "value", None),
    ("Spectrum estimation method", "Spectrum estimation method", "频谱估计方法", "choice", "Welch"),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "分辨率带宽 positive real scalar", "value", None),
    ("Start conversion frequency (Hz)", "Start conversion frequency (Hz)", "ADC 启动转换时钟的频率", "value", "ADC 1e6"),
    ("Hold off time (s)", "Hold off time (s)", "延迟测量分析以避免瞬态破坏", "value", "0"),
    ("Recommended min. simulation stop time (s)", "Recommended min. simulation stop time (s)", "仿真必须运行以获得有意义结果的最短时间 positive real scalar", "value", None),
    ("Set as model stop time", "Set as model stop time", "自动将推荐的最小仿真停止时间设置为模型停止时间 button", "action", None),
    ("Output result to base workspace", "Output result to base workspace", "将详细测试结果存储到基础工作区", "toggle", "off"),
    ("Workspace variable name", "Workspace variable name", "存储详细测试结果的变量名称", "choice", "adc_ac_out"),
    ("Show spectrum analyzer during simulation", "Show spectrum analyzer during simulation", "在仿真期间显示频谱分析仪", "toggle", "off"),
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
    # Distortion measurement type：选择量，按文档取值分支
    _v = _get(values, "Distortion measurement type")
    if _v is None:
        parts.append("要测量的失真类型 = Harmonic")
    elif _same(_v, "Harmonic"):
        parts.append("要测量的失真类型 = Harmonic")
    elif _same(_v, "Intermodulation"):
        parts.append("要测量的失真类型 = Intermodulation")
    else:
        parts.append("要测量的失真类型 = " + _one(_v))
    # Analog stimulus frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Analog stimulus frequency (Hz)")
    if _v not in (None, ''):
        parts.append("ADC 模拟输入信号的频率 positive real = " + _one(_v))
    # Spectrum estimation method：选择量，按文档取值分支
    _v = _get(values, "Spectrum estimation method")
    if _v is None:
        parts.append("频谱估计方法 = Welch")
    elif _same(_v, "Welch"):
        parts.append("频谱估计方法 = Welch")
    elif _same(_v, "Filter bank"):
        parts.append("频谱估计方法 = Filter bank")
    else:
        parts.append("频谱估计方法 = " + _one(_v))
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v not in (None, ''):
        parts.append("分辨率带宽 positive real scalar = " + _one(_v))
    # Start conversion frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start conversion frequency (Hz)")
    if _v in (None, ''):
        parts.append("ADC 启动转换时钟的频率 = 1e6")
    else:
        parts.append("ADC 启动转换时钟的频率 = " + _one(_v))
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("延迟测量分析以避免瞬态破坏 = 0")
    else:
        parts.append("延迟测量分析以避免瞬态破坏 = " + _one(_v))
    # Recommended min. simulation stop time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Recommended min. simulation stop time (s)")
    if _v not in (None, ''):
        parts.append("仿真必须运行以获得有意义结果的最短时间 positive real scalar = " + _one(_v))
    # Set as model stop time：按钮型，只有帮助说明
    parts.append("自动将推荐的最小仿真停止时间设置为模型停止时间")
    # Output result to base workspace：开关量，if/else 分支
    _v = _get(values, "Output result to base workspace")
    if _v is None:
        parts.append("将详细测试结果存储到基础工作区 = 关")
    elif _on(_v):
        parts.append("将详细测试结果存储到基础工作区 = 开")
    else:
        parts.append("将详细测试结果存储到基础工作区 = 关")
    # Workspace variable name：选择量，按文档取值分支
    _v = _get(values, "Workspace variable name")
    if _v is None:
        parts.append("存储详细测试结果的变量名称 = adc_ac_out")
    elif _same(_v, "adc_ac_out"):
        parts.append("存储详细测试结果的变量名称 = adc_ac_out")
    elif _same(_v, "character string"):
        parts.append("存储详细测试结果的变量名称 = character string")
    else:
        parts.append("存储详细测试结果的变量名称 = " + _one(_v))
    # Show spectrum analyzer during simulation：开关量，if/else 分支
    _v = _get(values, "Show spectrum analyzer during simulation")
    if _v is None:
        parts.append("在仿真期间显示频谱分析仪 = 关")
    elif _on(_v):
        parts.append("在仿真期间显示频谱分析仪 = 开")
    else:
        parts.append("在仿真期间显示频谱分析仪 = 关")

