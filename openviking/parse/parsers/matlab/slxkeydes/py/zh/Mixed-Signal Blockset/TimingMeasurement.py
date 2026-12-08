# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Timing_Measurement.md
"""块描述：TimingMeasurement（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "TimingMeasurement"
TITLE = "Timing Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Timing_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量信号的周期、频率、占空比、上升时间、下降时间和延迟"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Timing Measurement 模块测量信号的基本时序指标，例如周期、频率、占空比、上升时间、下降时间和延迟。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("reference", "input", "输入信号 scalar"),
    ("test", "input", "测试信号 scalar"),
    ("period", "output", "输入信号的周期 scalar"),
    ("frequency", "output", "输入信号的频率 scalar"),
    ("rise time", "output", "输入信号的上升时间 scalar"),
    ("fall time", "output", "输入信号的下降时间 scalar"),
    ("duty cycle", "output", "输入信号的占空比 scalar"),
    ("delay", "output", "输入信号的延迟 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Period", "Period", "测量输入信号的周期", "toggle", "on"),
    ("Frequency", "Frequency", "测量输入信号的频率", "toggle", "off"),
    ("Rise Time", "Rise Time", "测量输入信号的上升时间", "toggle", "off"),
    ("Fall Time", "Fall Time", "测量输入信号的下降时间", "toggle", "off"),
    ("Duty Cycle", "Duty Cycle", "测量输入信号的占空比", "toggle", "off"),
    ("Delay", "Delay", "测量输入信号的延迟", "toggle", "off"),
    ("Use same reference threshold for all measurements", "Use same reference threshold for all measurements", "使用同一参考阈值测量所有时序指标", "toggle", "on"),
    ("Reference threshold (V)", "Reference threshold (V)", "用于测量时序指标的参考阈值", "value", "0"),
    ("Input range (V)", "Input range (V)", "输入信号的峰峰值", "value", "[-1 1]"),
    ("Type", "Type", "用于测量上升/下降时间的输入阈值电平", "choice", "80%/20%"),
    ("Test threshold (V)", "Test threshold (V)", "用于测量延迟的测试信号中的阈值电压电平", "value", "0"),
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
    # Period：开关量，if/else 分支
    _v = _get(values, "Period")
    if _v is None:
        parts.append("测量输入信号的周期 = 开")
    elif _on(_v):
        parts.append("测量输入信号的周期 = 开")
    else:
        parts.append("测量输入信号的周期 = 关")
    # Frequency：开关量，if/else 分支
    _v = _get(values, "Frequency")
    if _v is None:
        parts.append("测量输入信号的频率 = 关")
    elif _on(_v):
        parts.append("测量输入信号的频率 = 开")
    else:
        parts.append("测量输入信号的频率 = 关")
    # Rise Time：开关量，if/else 分支
    _v = _get(values, "Rise Time")
    if _v is None:
        parts.append("测量输入信号的上升时间 = 关")
    elif _on(_v):
        parts.append("测量输入信号的上升时间 = 开")
    else:
        parts.append("测量输入信号的上升时间 = 关")
    # Fall Time：开关量，if/else 分支
    _v = _get(values, "Fall Time")
    if _v is None:
        parts.append("测量输入信号的下降时间 = 关")
    elif _on(_v):
        parts.append("测量输入信号的下降时间 = 开")
    else:
        parts.append("测量输入信号的下降时间 = 关")
    # Duty Cycle：开关量，if/else 分支
    _v = _get(values, "Duty Cycle")
    if _v is None:
        parts.append("测量输入信号的占空比 = 关")
    elif _on(_v):
        parts.append("测量输入信号的占空比 = 开")
    else:
        parts.append("测量输入信号的占空比 = 关")
    # Delay：开关量，if/else 分支
    _v = _get(values, "Delay")
    if _v is None:
        parts.append("测量输入信号的延迟 = 关")
    elif _on(_v):
        parts.append("测量输入信号的延迟 = 开")
    else:
        parts.append("测量输入信号的延迟 = 关")
    # Use same reference threshold for all measurements：开关量，if/else 分支
    _v = _get(values, "Use same reference threshold for all measurements")
    if _v is None:
        parts.append("使用同一参考阈值测量所有时序指标 = 开")
    elif _on(_v):
        parts.append("使用同一参考阈值测量所有时序指标 = 开")
    else:
        parts.append("使用同一参考阈值测量所有时序指标 = 关")
    # Reference threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference threshold (V)")
    if _v in (None, ''):
        parts.append("用于测量时序指标的参考阈值 = 0")
    else:
        parts.append("用于测量时序指标的参考阈值 = " + _one(_v))
    # Input range (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input range (V)")
    if _v in (None, ''):
        parts.append("输入信号的峰峰值 = [-1 1]")
    else:
        parts.append("输入信号的峰峰值 = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("用于测量上升/下降时间的输入阈值电平 = 80%/20%")
    elif _same(_v, "80%/20%"):
        parts.append("用于测量上升/下降时间的输入阈值电平 = 80%/20%")
    elif _same(_v, "90%/10%"):
        parts.append("用于测量上升/下降时间的输入阈值电平 = 90%/10%")
    else:
        parts.append("用于测量上升/下降时间的输入阈值电平 = " + _one(_v))
    # Test threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Test threshold (V)")
    if _v in (None, ''):
        parts.append("用于测量延迟的测试信号中的阈值电压电平 = 0")
    else:
        parts.append("用于测量延迟的测试信号中的阈值电压电平 = " + _one(_v))

