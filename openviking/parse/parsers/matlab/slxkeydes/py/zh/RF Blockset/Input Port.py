# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Equivalent Baseband/Input_Output Ports/Input_Port.md
"""块描述：Input Port（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Input Port"
TITLE = "Input Port"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Equivalent Baseband/Input_Output Ports/Input_Port.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 Simulink 环境到 RF 物理模块的连接模块"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Input Port 模块是从模型的 Simulink®（即数学）部分连接到模型的 RF 物理部分的连接端口。Input Port 模块允许您提供计算物理子系统的建模频率和基带等效冲激响应所需的参数数据。它还允许您指定有关如何解释传入的 Simulink 信号的信息。 有关 Input Port 模块如何将数学 Simulink 信号转换为物理建模环境信号的详细信息，请参阅与 Simulink 信号相互转换。 注意 某些 RF 模块使用采样时间来执行基带建模计算。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Treat input Simulink signal as", "Treat input Simulink signal as", "用于解释输入的选项", "value", "Source voltage"),
    ("Source impedance (ohms)", "Source impedance (ohms)", "RF 网络的源阻抗", "value", "RF network 50"),
    ("Finite impulse response filter length", "Finite impulse response filter length", "基带等效冲激响应的期望长度", "value", "128"),
    ("Fractional bandwidth of guard bands", "Fractional bandwidth of guard bands", "建模带宽的比例", "value", "0"),
    ("Modeling delay (samples)", "Modeling delay (samples)", "用于延迟基带等效模型冲激响应的时间采样数", "value", "0"),
    ("Center frequency (Hz)", "Center frequency (Hz)", "建模频率的中心", "value", "2e9"),
    ("Sample time (s)", "Sample time (s)", "连续采样之间的时间间隔", "value", "1e-7"),
    ("Input Processing", "Input Processing", "指定处理模式的类型 Elements as channels", "choice", "(sample based)"),
    ("Add noise", "Add noise", "向模块添加噪声数据", "toggle", "on"),
    ("Initial seed", "Initial seed", "随机数生成器模块的初始种子", "value", "67987"),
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
    # Treat input Simulink signal as：要填值或数据，取实例值或占位符
    _v = _get(values, "Treat input Simulink signal as")
    if _v in (None, ''):
        parts.append("用于解释输入的选项 = Source voltage")
    else:
        parts.append("用于解释输入的选项 = " + _one(_v))
    # Source impedance (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source impedance (ohms)")
    if _v in (None, ''):
        parts.append("RF 网络的源阻抗 = 50")
    else:
        parts.append("RF 网络的源阻抗 = " + _one(_v))
    # Finite impulse response filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "Finite impulse response filter length")
    if _v in (None, ''):
        parts.append("基带等效冲激响应的期望长度 = 128")
    else:
        parts.append("基带等效冲激响应的期望长度 = " + _one(_v))
    # Fractional bandwidth of guard bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional bandwidth of guard bands")
    if _v in (None, ''):
        parts.append("建模带宽的比例 = 0")
    else:
        parts.append("建模带宽的比例 = " + _one(_v))
    # Modeling delay (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Modeling delay (samples)")
    if _v in (None, ''):
        parts.append("用于延迟基带等效模型冲激响应的时间采样数 = 0")
    else:
        parts.append("用于延迟基带等效模型冲激响应的时间采样数 = " + _one(_v))
    # Center frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency (Hz)")
    if _v in (None, ''):
        parts.append("建模频率的中心 = 2e9")
    else:
        parts.append("建模频率的中心 = " + _one(_v))
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("连续采样之间的时间间隔 = 1e-7")
    else:
        parts.append("连续采样之间的时间间隔 = " + _one(_v))
    # Input Processing：选择量，按文档取值分支
    _v = _get(values, "Input Processing")
    if _v is None:
        parts.append("指定处理模式的类型 Elements as channels = (sample based)")
    elif _same(_v, "(sample based)"):
        parts.append("指定处理模式的类型 Elements as channels = (sample based)")
    elif _same(_v, "Columns as channels (frame based)"):
        parts.append("指定处理模式的类型 Elements as channels = Columns as channels (frame based)")
    else:
        parts.append("指定处理模式的类型 Elements as channels = " + _one(_v))
    # Add noise：开关量，if/else 分支
    _v = _get(values, "Add noise")
    if _v is None:
        parts.append("向模块添加噪声数据 = 开")
    elif _on(_v):
        parts.append("向模块添加噪声数据 = 开")
    else:
        parts.append("向模块添加噪声数据 = 关")
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("随机数生成器模块的初始种子 = 67987")
    else:
        parts.append("随机数生成器模块的初始种子 = " + _one(_v))

