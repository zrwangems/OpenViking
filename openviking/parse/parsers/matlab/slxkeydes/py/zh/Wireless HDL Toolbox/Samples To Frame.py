# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/I_O Interfaces/Samples_To_Frame.md
"""块描述：Samples To Frame（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Samples To Frame"
TITLE = "Samples To Frame"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/I_O Interfaces/Samples_To_Frame.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将样本流转换为基于帧的数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Samples To Frame 模块根据样本流及其对应的控制信号重建基于帧的数据。它会从数据中移除任何空闲或无效样本。有关流格式的详细信息，请参阅流式样本接口。 使用此模块处理面向 HDL 代码生成的子系统的输出。此模块不支持 HDL 代码生成。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("sample", "input", "样本流 scalar | vector"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("frame", "output", "输出样本的帧 column vector"),
    ("valid", "output", "输出帧的有效性 scalar"),
    ("len", "output", "输出帧中的有效样本数 integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input size", "Input size", "表示每个样本的值的数量", "value", "1"),
    ("Frame search window", "Frame search window", "要缓冲的输入周期数", "value", "1"),
    ("Output size", "Output size", "每帧最大样本数", "value", "1024"),
    ("Compose output from interleaved input samples", "Compose output from interleaved input samples", "输出样本相对于输入顺序的顺序", "toggle", "off"),
    ("Enable frame length output port", "Enable frame length output port", "输出有效样本数", "toggle", "off"),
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
    # Input size：要填值或数据，取实例值或占位符
    _v = _get(values, "Input size")
    if _v in (None, ''):
        parts.append("表示每个样本的值的数量 = 1")
    else:
        parts.append("表示每个样本的值的数量 = " + _one(_v))
    # Frame search window：要填值或数据，取实例值或占位符
    _v = _get(values, "Frame search window")
    if _v in (None, ''):
        parts.append("要缓冲的输入周期数 = 1")
    else:
        parts.append("要缓冲的输入周期数 = " + _one(_v))
    # Output size：要填值或数据，取实例值或占位符
    _v = _get(values, "Output size")
    if _v in (None, ''):
        parts.append("每帧最大样本数 = 1024")
    else:
        parts.append("每帧最大样本数 = " + _one(_v))
    # Compose output from interleaved input samples：开关量，if/else 分支
    _v = _get(values, "Compose output from interleaved input samples")
    if _v is None:
        parts.append("输出样本相对于输入顺序的顺序 = 关")
    elif _on(_v):
        parts.append("输出样本相对于输入顺序的顺序 = 开")
    else:
        parts.append("输出样本相对于输入顺序的顺序 = 关")
    # Enable frame length output port：开关量，if/else 分支
    _v = _get(values, "Enable frame length output port")
    if _v is None:
        parts.append("输出有效样本数 = 关")
    elif _on(_v):
        parts.append("输出有效样本数 = 开")
    else:
        parts.append("输出有效样本数 = 关")

