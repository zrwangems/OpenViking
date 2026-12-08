# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Matrix Operations/Matrix_Square.md
"""块描述：Matrix Square（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Matrix Square"
TITLE = "Matrix Square"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Matrix Operations/Matrix_Square.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算输入矩阵的平方"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Matrix Square 模块通过左乘 Hermitian 转置来计算 M×N 输入矩阵 u 的平方。等效的 MATLAB® 代码为： 该模块将长度为 M 的无方向向量输入视为 M×1 矩阵。当输入为 M×N 矩阵时，该模块的输出为 N×N 矩阵。 Matrix Square 模块可用于多种应用： 一般矩阵平方 — Matrix Square 模块计算输出矩阵 y，而不显式构造 u'。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入矩阵 M -by-1 matrix | 1-by- N matrix | M -by- N matrix"),
    ("Port_1", "output", "输出矩阵 M -by- M matrix | N -by- N matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output minimum", "Output minimum", "用于范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "Output maximum", "用于范围检查的最大输出值", "value", "[]"),
    ("Output data type", "Output data type", "输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "输出数据类型锁定", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "发生整数溢出时的行为", "toggle", "off"),
    ("Mode", "Mode", "要指定的数据类别", "value", "Inherit"),
    ("Signedness", "Signedness", "指定有符号或无符号", "choice", "Signed"),
    ("Scaling", "Scaling", "定点数据的定标方法 Binary point", "value", None),
    ("Data type override", "Data type override", "指定此信号的数据类型覆盖模式", "choice", "Inherit"),
    ("Word length", "Word length", "存放量化整数的字的位数", "value", "16"),
    ("Fraction length", "Fraction length", "指定定点数据类型的小数长度", "value", "0"),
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
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的最小输出值 = []")
    else:
        parts.append("用于范围检查的最小输出值 = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的最大输出值 = []")
    else:
        parts.append("用于范围检查的最大输出值 = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("输出数据类型锁定 = 关")
    elif _on(_v):
        parts.append("输出数据类型锁定 = 开")
    else:
        parts.append("输出数据类型锁定 = 关")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = Floor")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("发生整数溢出时的行为 = 关")
    elif _on(_v):
        parts.append("发生整数溢出时的行为 = 开")
    else:
        parts.append("发生整数溢出时的行为 = 关")
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("要指定的数据类别 = Inherit")
    else:
        parts.append("要指定的数据类别 = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Signed"):
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("指定有符号或无符号 = Unsigned")
    else:
        parts.append("指定有符号或无符号 = " + _one(_v))
    # Scaling：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("定点数据的定标方法 Binary point = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("指定此信号的数据类型覆盖模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("指定此信号的数据类型覆盖模式 = Inherit")
    elif _same(_v, "Off"):
        parts.append("指定此信号的数据类型覆盖模式 = Off")
    else:
        parts.append("指定此信号的数据类型覆盖模式 = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存放量化整数的字的位数 = 16")
    else:
        parts.append("存放量化整数的字的位数 = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("指定定点数据类型的小数长度 = 0")
    else:
        parts.append("指定定点数据类型的小数长度 = " + _one(_v))

