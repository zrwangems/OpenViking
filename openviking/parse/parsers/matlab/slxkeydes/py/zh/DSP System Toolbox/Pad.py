# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Pad.md
"""块描述：Pad（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Pad"
TITLE = "Pad"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Pad.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "填充或截断指定维度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Pad 模块通过沿输入信号的列、行、列和行，或沿您指定的任何其他维度进行填充或截断，来扩展或裁剪输入信号的维度。当您指定的输出维度短于对应的输入维度时，模块会截断输入。如果输入和输出长度相同，则模块充当直通。 您可以在模块封装中输入填充值，或通过输入端口输入。您可以在模块封装中输入输出大小，也可以让模块对指定维度进行填充，直到其长度为下一个最高的 2 的幂。Pad signal at 参数控制模块是在输入信号维度的开头、末尾还是两端进行填充或截断。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "数据输入 scalar | vector | matrix | N -D array"),
    ("Output 1", "output", "填充或截断后的输出 scalar | vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Pad over", "Pad over", "填充或截断所沿的维度", "choice", "Columns"),
    ("Dimensions to pad", "Dimensions to pad", "指定填充或截断所沿的维度", "value", "1"),
    ("Pad value source", "Pad value source", "填充值的来源", "choice", "Specify via dialog"),
    ("Pad value", "Pad value", "填充值", "value", "0"),
    ("Output column mode", "Output column mode", "指定列长度的模式", "choice", "User-specified"),
    ("Column size", "Column size", "输出的列长度", "value", "1"),
    ("Output row mode", "Output row mode", "指定行长度的方式", "choice", "User-specified"),
    ("Row size", "Row size", "输出的行长度", "value", "1"),
    ("Specify", "Specify", "指定输出大小或填充大小", "choice", "Output size"),
    ("Output size mode", "Output size mode", "指定输出长度的方式", "choice", "User-specified"),
    ("Output size", "Output size", "沿指定维度的输出长度", "value", "1"),
    ("Pad size at beginning", "Pad size at beginning", "指定要添加到输入信号开头的值数目", "value", "0"),
    ("Pad size at end", "Pad size at end", "指定要添加到输入信号末尾的值数目", "value", "0"),
    ("Pad signal at", "Pad signal at", "指定在何处填充或截断信号", "choice", "End"),
    ("Action when truncation occurs", "Action when truncation occurs", "发生截断时采取的操作", "choice", "None"),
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
    # Pad over：选择量，按文档取值分支
    _v = _get(values, "Pad over")
    if _v is None:
        parts.append("填充或截断所沿的维度 = Columns")
    elif _same(_v, "Columns"):
        parts.append("填充或截断所沿的维度 = Columns")
    elif _same(_v, "Rows"):
        parts.append("填充或截断所沿的维度 = Rows")
    elif _same(_v, "Columns and rows"):
        parts.append("填充或截断所沿的维度 = Columns and rows")
    elif _same(_v, "None"):
        parts.append("填充或截断所沿的维度 = None")
    elif _same(_v, "Specified dimensions"):
        parts.append("填充或截断所沿的维度 = Specified dimensions")
    else:
        parts.append("填充或截断所沿的维度 = " + _one(_v))
    # Dimensions to pad：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions to pad")
    if _v in (None, ''):
        parts.append("指定填充或截断所沿的维度 = 1")
    else:
        parts.append("指定填充或截断所沿的维度 = " + _one(_v))
    # Pad value source：选择量，按文档取值分支
    _v = _get(values, "Pad value source")
    if _v is None:
        parts.append("填充值的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("填充值的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("填充值的来源 = Input port")
    else:
        parts.append("填充值的来源 = " + _one(_v))
    # Pad value：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad value")
    if _v in (None, ''):
        parts.append("填充值 = 0")
    else:
        parts.append("填充值 = " + _one(_v))
    # Output column mode：选择量，按文档取值分支
    _v = _get(values, "Output column mode")
    if _v is None:
        parts.append("指定列长度的模式 = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("指定列长度的模式 = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("指定列长度的模式 = Next power of two")
    else:
        parts.append("指定列长度的模式 = " + _one(_v))
    # Column size：要填值或数据，取实例值或占位符
    _v = _get(values, "Column size")
    if _v in (None, ''):
        parts.append("输出的列长度 = 1")
    else:
        parts.append("输出的列长度 = " + _one(_v))
    # Output row mode：选择量，按文档取值分支
    _v = _get(values, "Output row mode")
    if _v is None:
        parts.append("指定行长度的方式 = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("指定行长度的方式 = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("指定行长度的方式 = Next power of two")
    else:
        parts.append("指定行长度的方式 = " + _one(_v))
    # Row size：要填值或数据，取实例值或占位符
    _v = _get(values, "Row size")
    if _v in (None, ''):
        parts.append("输出的行长度 = 1")
    else:
        parts.append("输出的行长度 = " + _one(_v))
    # Specify：选择量，按文档取值分支
    _v = _get(values, "Specify")
    if _v is None:
        parts.append("指定输出大小或填充大小 = Output size")
    elif _same(_v, "Output size"):
        parts.append("指定输出大小或填充大小 = Output size")
    elif _same(_v, "Pad size"):
        parts.append("指定输出大小或填充大小 = Pad size")
    else:
        parts.append("指定输出大小或填充大小 = " + _one(_v))
    # Output size mode：选择量，按文档取值分支
    _v = _get(values, "Output size mode")
    if _v is None:
        parts.append("指定输出长度的方式 = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("指定输出长度的方式 = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("指定输出长度的方式 = Next power of two")
    else:
        parts.append("指定输出长度的方式 = " + _one(_v))
    # Output size：要填值或数据，取实例值或占位符
    _v = _get(values, "Output size")
    if _v in (None, ''):
        parts.append("沿指定维度的输出长度 = 1")
    else:
        parts.append("沿指定维度的输出长度 = " + _one(_v))
    # Pad size at beginning：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad size at beginning")
    if _v in (None, ''):
        parts.append("指定要添加到输入信号开头的值数目 = 0")
    else:
        parts.append("指定要添加到输入信号开头的值数目 = " + _one(_v))
    # Pad size at end：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad size at end")
    if _v in (None, ''):
        parts.append("指定要添加到输入信号末尾的值数目 = 0")
    else:
        parts.append("指定要添加到输入信号末尾的值数目 = " + _one(_v))
    # Pad signal at：选择量，按文档取值分支
    _v = _get(values, "Pad signal at")
    if _v is None:
        parts.append("指定在何处填充或截断信号 = End")
    elif _same(_v, "End"):
        parts.append("指定在何处填充或截断信号 = End")
    elif _same(_v, "Beginning"):
        parts.append("指定在何处填充或截断信号 = Beginning")
    elif _same(_v, "Beginning and end"):
        parts.append("指定在何处填充或截断信号 = Beginning and end")
    else:
        parts.append("指定在何处填充或截断信号 = " + _one(_v))
    # Action when truncation occurs：选择量，按文档取值分支
    _v = _get(values, "Action when truncation occurs")
    if _v is None:
        parts.append("发生截断时采取的操作 = None")
    elif _same(_v, "None"):
        parts.append("发生截断时采取的操作 = None")
    elif _same(_v, "Warning"):
        parts.append("发生截断时采取的操作 = Warning")
    elif _same(_v, "Error"):
        parts.append("发生截断时采取的操作 = Error")
    else:
        parts.append("发生截断时采取的操作 = " + _one(_v))

