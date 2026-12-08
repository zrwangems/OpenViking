# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Constant_Ramp.md
"""块描述：Constant Ramp（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Constant Ramp"
TITLE = "Constant Ramp"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Constant_Ramp.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据输入维度生成具有相应长度的斜坡信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Constant Ramp 模块生成恒定斜坡信号 其中 m 是由标量 Slope 参数指定的斜率，b 是由标量 Offset 参数指定的 y 轴截距。 对于无向向量输入，L 等于输入向量的长度。对于 N 维输入数组，输出斜坡的长度 L 等于输入在 Ramp length equals number of 或 Dimension 参数所指定维度上的长度。输出 y 始终为无向向量。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 scalar | vector | matrix | N-D array"),
    ("Port_1", "output", "输出信号 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Ramp length equals number of", "Ramp length equals number of", "用于确定斜坡长度的维度", "choice", "Rows"),
    ("Dimension", "Dimension", "确定输出斜坡长度的维度", "value", "1"),
    ("Slope", "Slope", "斜坡的斜率", "value", "1"),
    ("Offset", "Offset", "斜坡的 y 轴截距", "value", "0"),
    ("Output data type", "Output data type", "输出数据类型", "value", "Inherit: Same as input"),
    ("Mode", "Mode", "数据类型模式", "value", "Inherit"),
    ("Signedness", "Signedness", "定点数据的有符号性", "choice", "Signed"),
    ("Word length", "Word length", "存放量化整数的字的位数", "value", "16"),
    ("Scaling", "Scaling", "定点数据的定标方法", "choice", "Best precision"),
    ("Data type override", "Data type override", "数据类型覆盖模式", "choice", "Inherit"),
    ("Fraction length", "Fraction length", "定点数据类型的小数长度", "value", "0"),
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
    # Ramp length equals number of：选择量，按文档取值分支
    _v = _get(values, "Ramp length equals number of")
    if _v is None:
        parts.append("用于确定斜坡长度的维度 = Rows")
    elif _same(_v, "Rows"):
        parts.append("用于确定斜坡长度的维度 = Rows")
    elif _same(_v, "Columns"):
        parts.append("用于确定斜坡长度的维度 = Columns")
    elif _same(_v, "Elements in specified dimension"):
        parts.append("用于确定斜坡长度的维度 = Elements in specified dimension")
    else:
        parts.append("用于确定斜坡长度的维度 = " + _one(_v))
    # Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("确定输出斜坡长度的维度 = 1")
    else:
        parts.append("确定输出斜坡长度的维度 = " + _one(_v))
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("斜坡的斜率 = 1")
    else:
        parts.append("斜坡的斜率 = " + _one(_v))
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("斜坡的 y 轴截距 = 0")
    else:
        parts.append("斜坡的 y 轴截距 = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: Same as input")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("数据类型模式 = Inherit")
    else:
        parts.append("数据类型模式 = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("定点数据的有符号性 = Signed")
    elif _same(_v, "Signed"):
        parts.append("定点数据的有符号性 = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("定点数据的有符号性 = Unsigned")
    else:
        parts.append("定点数据的有符号性 = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存放量化整数的字的位数 = 16")
    else:
        parts.append("存放量化整数的字的位数 = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("定点数据的定标方法 = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("定点数据的定标方法 = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("定点数据的定标方法 = Binary point")
    else:
        parts.append("定点数据的定标方法 = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("数据类型覆盖模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("数据类型覆盖模式 = Inherit")
    elif _same(_v, "Off"):
        parts.append("数据类型覆盖模式 = Off")
    else:
        parts.append("数据类型覆盖模式 = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("定点数据类型的小数长度 = 0")
    else:
        parts.append("定点数据类型的小数长度 = " + _one(_v))

