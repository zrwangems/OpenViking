# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Sensor Decoders/Hall_Validity.md
"""块描述：Hall Validity（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Hall Validity"
TITLE = "Hall Validity"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensor Decoders/Hall_Validity.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算转子旋转方向和霍尔传感器序列有效性"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Hall Validity 模块会检查并验证霍尔传感器输出序列的每个状态。该模块能识别一个或多个霍尔传感器处于无效状态时的情况。 当霍尔传感器输出状态（或霍尔状态）发生变化时，该模块便会执行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("HallVal", "input", "当前霍尔传感器输出状态 标量"),
    ("PrevHallVal", "input", "先前的霍尔传感器输出状态 标量"),
    ("Cnt", "input", "外部计数器值 标量"),
    ("PrevDir", "input", "之前的霍尔状态期间的转子旋转方向 标量"),
    ("Invalid", "output", "霍尔状态有效性指示符 标量"),
    ("SpdCnt", "output", "霍尔状态更改时的计数 标量"),
    ("Dir", "output", "当前霍尔状态下的转子旋转方向 标量"),
    ("SpdVal", "output", "当前和先前霍尔状态与转速计算的有效性 标量"),
    ("HallChng", "output", "将标志设置为 1，指示霍尔状态发生变化 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Expected hall sequence in positive direction", "预期正向霍尔序列", "指示正方向的序列", "choice", "ABC"),
    ("Sequence", "序列", "指示正方向的自定义序列", "value", "[5,4,6,2,3,1]"),
    ("Counter size", "计数器大小", "外部计数器寄存器的大小 16", "choice", "bits"),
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
    # 预期正向霍尔序列：选择量，按文档取值分支
    _v = _get(values, "Expected hall sequence in positive direction")
    if _v is None:
        parts.append("指示正方向的序列 = ABC")
    elif _same(_v, "ABC"):
        parts.append("指示正方向的序列 = ABC")
    elif _same(_v, "CBA"):
        parts.append("指示正方向的序列 = CBA")
    elif _same(_v, "Custom sequence"):
        parts.append("指示正方向的序列 = 自定义序列")
    else:
        parts.append("指示正方向的序列 = " + _one(_v))
    # 序列：要填值或数据，取实例值或占位符
    _v = _get(values, "Sequence")
    if _v in (None, ''):
        parts.append("指示正方向的自定义序列 = [5,4,6,2,3,1]")
    else:
        parts.append("指示正方向的自定义序列 = " + _one(_v))
    # 计数器大小：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("外部计数器寄存器的大小 16 = 位")
    elif _same(_v, "bits"):
        parts.append("外部计数器寄存器的大小 16 = 位")
    elif _same(_v, "8 bits"):
        parts.append("外部计数器寄存器的大小 16 = 8 位")
    elif _same(_v, "32 bits"):
        parts.append("外部计数器寄存器的大小 16 = 32 位")
    else:
        parts.append("外部计数器寄存器的大小 16 = " + _one(_v))

