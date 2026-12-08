# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Error Detection and Correction/Puncturer.md
"""块描述：Puncturer（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Puncturer"
TITLE = "Puncturer"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Error Detection and Correction/Puncturer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据打孔向量对数据进行打孔"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Puncturer 模块根据指定的打孔向量对输入数据进行打孔。该模块可从 Input port 或模块的 Property 接受打孔向量，并支持 1/2 至 1/7 的编码器速率。它提供适合 HDL 代码生成和硬件部署的架构。 该模块支持 Continuous 和 Frame 模式操作，并接受标量和向量数据。在 Continuous 模式下，模块接受输入数据和打孔向量，以及控制信号 valid 和 syncPunc，并输出带 valid 信号的打孔数据。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据样本 scalar | column vector of size from 2 to 7"),
    ("valid", "input", "指示有效的输入数据样本 scalar"),
    ("puncVector", "input", "删余向量 column vector of binary values"),
    ("syncPunc", "input", "删余同步信号 scalar"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("data", "output", "打孔输出数据 n-by-1 column vector"),
    ("valid", "output", "输出数据样本的有效性 scalar"),
    ("ctrl", "output", "伴随样本流的控制信号 samplecontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operation mode", "Operation mode", "操作模式", "choice", "Continuous"),
    ("Encoder rate", "Encoder rate", "编码器速率", "choice", "1/2"),
    ("Puncture vector source", "Puncture vector source", "删余向量来源", "choice", "Input port"),
    ("Puncture vector", "Puncture vector", "待打孔数据的位置", "value", "[1;1;1;0;0;1]"),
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
    # Operation mode：选择量，按文档取值分支
    _v = _get(values, "Operation mode")
    if _v is None:
        parts.append("操作模式 = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("操作模式 = Continuous")
    elif _same(_v, "Frame"):
        parts.append("操作模式 = Frame")
    else:
        parts.append("操作模式 = " + _one(_v))
    # Encoder rate：选择量，按文档取值分支
    _v = _get(values, "Encoder rate")
    if _v is None:
        parts.append("编码器速率 = 1/2")
    elif _same(_v, "1/2"):
        parts.append("编码器速率 = 1/2")
    elif _same(_v, "range from 1/2 to 1/7"):
        parts.append("编码器速率 = range from 1/2 to 1/7")
    else:
        parts.append("编码器速率 = " + _one(_v))
    # Puncture vector source：选择量，按文档取值分支
    _v = _get(values, "Puncture vector source")
    if _v is None:
        parts.append("删余向量来源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("删余向量来源 = Input port")
    elif _same(_v, "Property"):
        parts.append("删余向量来源 = Property")
    else:
        parts.append("删余向量来源 = " + _one(_v))
    # Puncture vector：要填值或数据，取实例值或占位符
    _v = _get(values, "Puncture vector")
    if _v in (None, ''):
        parts.append("待打孔数据的位置 = [1;1;1;0;0;1]")
    else:
        parts.append("待打孔数据的位置 = " + _one(_v))

