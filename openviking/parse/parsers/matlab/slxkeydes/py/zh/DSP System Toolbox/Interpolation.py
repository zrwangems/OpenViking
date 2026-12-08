# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Interpolation.md
"""块描述：Interpolation（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interpolation"
TITLE = "Interpolation"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Interpolation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对实数输入样本值进行插值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Interpolation 模块使用线性或 FIR 插值对离散实数输入进行插值。模块接受向量、矩阵或 N 维数组。模块输出标量、向量、矩阵或 N 维数组形式的插值值。 您必须指定插值点，即在从 1 开始索引的插值数组 *I*Pts 中进行插值的时间。*I*Pts 中的条目 1 指输入数据的第一个样本，条目 2.5 指第二个和第三个输入样本之间的中点样本，依此类推。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入信号 scalar | vector | matrix | N -D array"),
    ("Pts", "input", "插值点 scalar | vector | matrix | N -D array"),
    ("Out", "output", "输出信号 scalar | vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of interpolation points", "Source of interpolation points", "插值点输入方法", "choice", "Specify via dialog"),
    ("Interpolation points", "Interpolation points", "插值点", "value", "[1.1 4.8 2.67 1.6 3.2]'"),
    ("Interpolation mode", "Interpolation mode", "插值模式", "choice", "Linear"),
    ("Interpolation filter half-length", "Interpolation filter half-length", "FIR 插值滤波器的半长度", "value", "FIR interpolation filter 3"),
    ("Interpolation points per input sample", "Interpolation points per input sample", "每个采样的插值点数 3", "value", None),
    ("Normalized input bandwidth", "Normalized input bandwidth", "归一化输入带宽", "value", "0.5"),
    ("Out of range interpolation points", "Out of range interpolation points", "超出范围点的错误处理", "choice", "Clip"),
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
    # Source of interpolation points：选择量，按文档取值分支
    _v = _get(values, "Source of interpolation points")
    if _v is None:
        parts.append("插值点输入方法 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("插值点输入方法 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("插值点输入方法 = Input port")
    else:
        parts.append("插值点输入方法 = " + _one(_v))
    # Interpolation points：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation points")
    if _v in (None, ''):
        parts.append("插值点 = [1.1 4.8 2.67 1.6 3.2]'")
    else:
        parts.append("插值点 = " + _one(_v))
    # Interpolation mode：选择量，按文档取值分支
    _v = _get(values, "Interpolation mode")
    if _v is None:
        parts.append("插值模式 = Linear")
    elif _same(_v, "Linear"):
        parts.append("插值模式 = Linear")
    elif _same(_v, "FIR"):
        parts.append("插值模式 = FIR")
    else:
        parts.append("插值模式 = " + _one(_v))
    # Interpolation filter half-length：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation filter half-length")
    if _v in (None, ''):
        parts.append("FIR 插值滤波器的半长度 = 3")
    else:
        parts.append("FIR 插值滤波器的半长度 = " + _one(_v))
    # Interpolation points per input sample：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation points per input sample")
    if _v not in (None, ''):
        parts.append("每个采样的插值点数 3 = " + _one(_v))
    # Normalized input bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized input bandwidth")
    if _v in (None, ''):
        parts.append("归一化输入带宽 = 0.5")
    else:
        parts.append("归一化输入带宽 = " + _one(_v))
    # Out of range interpolation points：选择量，按文档取值分支
    _v = _get(values, "Out of range interpolation points")
    if _v is None:
        parts.append("超出范围点的错误处理 = Clip")
    elif _same(_v, "Clip"):
        parts.append("超出范围点的错误处理 = Clip")
    elif _same(_v, "Clip and warn"):
        parts.append("超出范围点的错误处理 = Clip and warn")
    elif _same(_v, "Error"):
        parts.append("超出范围点的错误处理 = Error")
    else:
        parts.append("超出范围点的错误处理 = " + _one(_v))

