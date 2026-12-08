# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Clock_Jitter_Measurement.md
"""块描述：ClockJitterMeasurement（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ClockJitterMeasurement"
TITLE = "Clock Jitter Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Clock_Jitter_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量周期性信号中的抖动"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Clock Jitter Measurement 模块测量时钟信号中的 RMS（均方根）周期性抖动。您还可以测量周期间 (C2C) 抖动和占空比失真 (DCD)。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("clock", "input", "输入时钟信号 scalar"),
    ("Period Jitter", "output", "周期抖动的运行 RMS 值 scalar"),
    ("C2C", "output", "周期间抖动的运行 RMS 值 scalar"),
    ("DCD", "output", "实际占空比与 50% 值之间的差 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Clock Frequency", "Clock Frequency", "输入时钟信号的频率", "value", "1e6"),
    ("Threshold", "Threshold", "阈值信号电平", "value", "0"),
    ("Period Jitter", "Period Jitter", "RMS 周期抖动", "toggle", "on"),
    ("Cycle-2-Cycle (C2C) Jitter", "Cycle-2-Cycle (C2C) Jitter", "RMS 周期间抖动", "toggle", "off"),
    ("Duty Cycle Distortion (DCD)", "Duty Cycle Distortion (DCD)", "每个周期的占空比失真", "toggle", "off"),
    ("Simulate using", "Simulate using", "选择仿真模式", "choice", "Code generation"),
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
    # Clock Frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock Frequency")
    if _v in (None, ''):
        parts.append("输入时钟信号的频率 = 1e6")
    else:
        parts.append("输入时钟信号的频率 = " + _one(_v))
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("阈值信号电平 = 0")
    else:
        parts.append("阈值信号电平 = " + _one(_v))
    # Period Jitter：开关量，if/else 分支
    _v = _get(values, "Period Jitter")
    if _v is None:
        parts.append("RMS 周期抖动 = 开")
    elif _on(_v):
        parts.append("RMS 周期抖动 = 开")
    else:
        parts.append("RMS 周期抖动 = 关")
    # Cycle-2-Cycle (C2C) Jitter：开关量，if/else 分支
    _v = _get(values, "Cycle-2-Cycle (C2C) Jitter")
    if _v is None:
        parts.append("RMS 周期间抖动 = 关")
    elif _on(_v):
        parts.append("RMS 周期间抖动 = 开")
    else:
        parts.append("RMS 周期间抖动 = 关")
    # Duty Cycle Distortion (DCD)：开关量，if/else 分支
    _v = _get(values, "Duty Cycle Distortion (DCD)")
    if _v is None:
        parts.append("每个周期的占空比失真 = 关")
    elif _on(_v):
        parts.append("每个周期的占空比失真 = 开")
    else:
        parts.append("每个周期的占空比失真 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("选择仿真模式 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("选择仿真模式 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("选择仿真模式 = Interpreted execution")
    else:
        parts.append("选择仿真模式 = " + _one(_v))

