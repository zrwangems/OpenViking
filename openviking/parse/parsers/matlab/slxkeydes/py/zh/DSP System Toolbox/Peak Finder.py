# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Peak_Finder.md
"""块描述：Peak Finder（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Peak Finder"
TITLE = "Peak Finder"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Peak_Finder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "确定输入信号的每个值是局部最小值还是局部最大值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Peak Finder 模块统计实值输入信号每一列中局部极值的数量。该模块在 Cnt 端口输出局部极值的数量。您还可以配置该模块输出极值索引、极值，以及一个二进制值，用于指示极值是最大值还是最小值。要成为极值，某个点必须大于（或小于）其两个相邻点，因此该模块在统计极值时不考虑端点。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "数据输入 column vector of at least three rows | matrix with at least three rows"),
    ("Cnt", "output", "峰值数量 scalar | row vector"),
    ("Idx", "output", "峰值索引 column vector | matrix"),
    ("Val", "output", "峰值 column vector | matrix"),
    ("Pol", "output", "峰值极性 column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Peak type(s)", "Peak type(s)", "要识别的峰值类型 Maxima and", "choice", "Minima"),
    ("Index base", "Index base", "索引基准", "choice", "Zero"),
    ("Output peak indices", "Output peak indices", "启用峰值索引输出", "toggle", "off"),
    ("Output peak values", "Output peak values", "启用峰值输出", "toggle", "off"),
    ("Maximum number of peaks to find", "Maximum number of peaks to find", "要识别的最大峰值数量", "value", "10"),
    ("Ignore peaks within threshold of neighboring values", "Ignore peaks within threshold of neighboring values", "忽略低于阈值的峰值", "toggle", "off"),
    ("Threshold", "Threshold", "低于此阈值的峰值将被忽略", "value", "0"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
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
    # Peak type(s)：选择量，按文档取值分支
    _v = _get(values, "Peak type(s)")
    if _v is None:
        parts.append("要识别的峰值类型 Maxima and = Minima")
    elif _same(_v, "Minima"):
        parts.append("要识别的峰值类型 Maxima and = Minima")
    elif _same(_v, "Maxima"):
        parts.append("要识别的峰值类型 Maxima and = Maxima")
    else:
        parts.append("要识别的峰值类型 Maxima and = " + _one(_v))
    # Index base：选择量，按文档取值分支
    _v = _get(values, "Index base")
    if _v is None:
        parts.append("索引基准 = Zero")
    elif _same(_v, "Zero"):
        parts.append("索引基准 = Zero")
    elif _same(_v, "One"):
        parts.append("索引基准 = One")
    else:
        parts.append("索引基准 = " + _one(_v))
    # Output peak indices：开关量，if/else 分支
    _v = _get(values, "Output peak indices")
    if _v is None:
        parts.append("启用峰值索引输出 = 关")
    elif _on(_v):
        parts.append("启用峰值索引输出 = 开")
    else:
        parts.append("启用峰值索引输出 = 关")
    # Output peak values：开关量，if/else 分支
    _v = _get(values, "Output peak values")
    if _v is None:
        parts.append("启用峰值输出 = 关")
    elif _on(_v):
        parts.append("启用峰值输出 = 开")
    else:
        parts.append("启用峰值输出 = 关")
    # Maximum number of peaks to find：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of peaks to find")
    if _v in (None, ''):
        parts.append("要识别的最大峰值数量 = 10")
    else:
        parts.append("要识别的最大峰值数量 = " + _one(_v))
    # Ignore peaks within threshold of neighboring values：开关量，if/else 分支
    _v = _get(values, "Ignore peaks within threshold of neighboring values")
    if _v is None:
        parts.append("忽略低于阈值的峰值 = 关")
    elif _on(_v):
        parts.append("忽略低于阈值的峰值 = 开")
    else:
        parts.append("忽略低于阈值的峰值 = 关")
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("低于此阈值的峰值将被忽略 = 0")
    else:
        parts.append("低于此阈值的峰值将被忽略 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")

