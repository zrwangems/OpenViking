# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Management/Buffers/Delay_Line.md
"""块描述：Delay Line（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Delay Line"
TITLE = "Delay Line"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Management/Buffers/Delay_Line.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "重新缓冲输入序列"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Delay Line 模块将一串 Mi×N 矩阵输入重新缓冲为一串 Mo×N 矩阵输出，其中 Mo 是您在 Delay line size 参数中指定的输出帧大小。根据 Mo 大于、小于还是等于输入帧大小 Mi，输出帧可以欠重叠或重叠。该模块始终执行基于帧的处理，并独立地重新缓冲 N 个输入通道中的每一个。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入信号 vector | matrix"),
    ("En_Out", "input", "线性化模块输出 true | false"),
    ("Out", "output", "重新缓冲后的输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Delay line size", "Delay line size", "延迟线大小", "value", "64"),
    ("Initial conditions", "Initial conditions", "初始条件", "value", "0"),
    ("Allow directfeedthrough", "Allow directfeedthrough", "允许直接馈通", "toggle", "off"),
    ("Show En_Out port for selectively enabling output", "Show En_Out port for selectively enabling output", "显示 En_Out 端口以选择性启用输出", "toggle", "off"),
    ("Hold previous value when the output is disabled", "Hold previous value when the output is disabled", "输出禁用时保持上一值", "toggle", "off"),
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
    # Delay line size：要填值或数据，取实例值或占位符
    _v = _get(values, "Delay line size")
    if _v in (None, ''):
        parts.append("延迟线大小 = 64")
    else:
        parts.append("延迟线大小 = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("初始条件 = 0")
    else:
        parts.append("初始条件 = " + _one(_v))
    # Allow directfeedthrough：开关量，if/else 分支
    _v = _get(values, "Allow directfeedthrough")
    if _v is None:
        parts.append("允许直接馈通 = 关")
    elif _on(_v):
        parts.append("允许直接馈通 = 开")
    else:
        parts.append("允许直接馈通 = 关")
    # Show En_Out port for selectively enabling output：开关量，if/else 分支
    _v = _get(values, "Show En_Out port for selectively enabling output")
    if _v is None:
        parts.append("显示 En_Out 端口以选择性启用输出 = 关")
    elif _on(_v):
        parts.append("显示 En_Out 端口以选择性启用输出 = 开")
    else:
        parts.append("显示 En_Out 端口以选择性启用输出 = 关")
    # Hold previous value when the output is disabled：开关量，if/else 分支
    _v = _get(values, "Hold previous value when the output is disabled")
    if _v is None:
        parts.append("输出禁用时保持上一值 = 关")
    elif _on(_v):
        parts.append("输出禁用时保持上一值 = 开")
    else:
        parts.append("输出禁用时保持上一值 = 关")

