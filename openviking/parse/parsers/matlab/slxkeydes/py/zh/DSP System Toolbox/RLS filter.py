# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Adaptive Filters/RLS_Filter.md
"""块描述：RLS filter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RLS filter"
TITLE = "RLS Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Adaptive Filters/RLS_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 RLS 自适应滤波器算法，针对给定输入和期望信号计算滤波输出、滤波器误差和滤波器权重"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "RLS Filter 模块递归计算 FIR 滤波器权重的递归最小二乘估计 (RLS)。该模块估计使输出信号 y(n) 与期望信号 d(n) 之间的误差 e(n) 最小所需的滤波器权重（也称为系数）。有关详细信息，请参阅算法。有关自适应滤波器的详细信息，请参阅自适应滤波器概述和应用。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "输入信号 scalar | column vector"),
    ("Desired", "input", "期望信号 scalar | column vector"),
    ("Lambda", "input", "遗忘因子 scalar in the range [0,1]"),
    ("Adapt", "input", "用于更新滤波器权重的选项 scalar | column vector"),
    ("Reset", "input", "重置信号 scalar"),
    ("Output", "output", "滤波后的信号 scalar | column vector"),
    ("Error", "output", "输出与期望信号之间的差值 scalar | column vector"),
    ("Wts", "output", "自适应滤波器权重 scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter length", "Filter length", "FIR 滤波器系数向量的长度", "value", None),
    ("Specify forgetting factor via", "Specify forgetting factor via", "指定遗忘因子", "choice", "Dialog"),
    ("Forgetting factor (0 to 1)", "Forgetting factor (0 to 1)", "RLS 遗忘因子", "value", "1.0"),
    ("Initial value of filter weights", "Initial value of filter weights", "FIR 滤波器权重的初始值", "value", "FIR filter weights 0"),
    ("Initial input variance estimate", "Initial input variance estimate", "初始输入协方差估计", "value", "0.1"),
    ("Adapt port", "Adapt port", "启用 Adapt 端口", "toggle", "off"),
    ("Reset port", "Reset port", "启用 Reset 端口", "choice", "None"),
    ("Output filter weights", "Output filter weights", "输出滤波器权重", "toggle", "on"),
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
    # Filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter length")
    if _v not in (None, ''):
        parts.append("FIR 滤波器系数向量的长度 = " + _one(_v))
    # Specify forgetting factor via：选择量，按文档取值分支
    _v = _get(values, "Specify forgetting factor via")
    if _v is None:
        parts.append("指定遗忘因子 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("指定遗忘因子 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("指定遗忘因子 = Input port")
    else:
        parts.append("指定遗忘因子 = " + _one(_v))
    # Forgetting factor (0 to 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting factor (0 to 1)")
    if _v in (None, ''):
        parts.append("RLS 遗忘因子 = 1.0")
    else:
        parts.append("RLS 遗忘因子 = " + _one(_v))
    # Initial value of filter weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value of filter weights")
    if _v in (None, ''):
        parts.append("FIR 滤波器权重的初始值 = 0")
    else:
        parts.append("FIR 滤波器权重的初始值 = " + _one(_v))
    # Initial input variance estimate：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial input variance estimate")
    if _v in (None, ''):
        parts.append("初始输入协方差估计 = 0.1")
    else:
        parts.append("初始输入协方差估计 = " + _one(_v))
    # Adapt port：开关量，if/else 分支
    _v = _get(values, "Adapt port")
    if _v is None:
        parts.append("启用 Adapt 端口 = 关")
    elif _on(_v):
        parts.append("启用 Adapt 端口 = 开")
    else:
        parts.append("启用 Adapt 端口 = 关")
    # Reset port：选择量，按文档取值分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("启用 Reset 端口 = None")
    elif _same(_v, "None"):
        parts.append("启用 Reset 端口 = None")
    elif _same(_v, "Rising edge"):
        parts.append("启用 Reset 端口 = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("启用 Reset 端口 = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("启用 Reset 端口 = Either edge")
    elif _same(_v, "Non-zero sample"):
        parts.append("启用 Reset 端口 = Non-zero sample")
    else:
        parts.append("启用 Reset 端口 = " + _one(_v))
    # Output filter weights：开关量，if/else 分支
    _v = _get(values, "Output filter weights")
    if _v is None:
        parts.append("输出滤波器权重 = 开")
    elif _on(_v):
        parts.append("输出滤波器权重 = 开")
    else:
        parts.append("输出滤波器权重 = 关")

