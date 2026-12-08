# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Sum.md
"""块描述：Sum（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sum"
TITLE = "Sum"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Sum.md",
    "Simulink/Math Operations/Sum.md",
    "Simulink/Math Operations/Sum_of_Elements.md",
    "Simulink/Math Operations/Add.md",
    "Simulink/Math Operations/Subtract.md",
    "Simulink/Quick Insert/Math Operations/Minus.md",
    "Simulink/Quick Insert/Math Operations/Plus.md",
    "HDL Coder/Commonly Used Blocks/Sum.md",
    "HDL Coder/HDL Floating Point Operations/Sum_of_Elements.md",
    "HDL Coder/Math Operations/Sum.md",
    "HDL Coder/Math Operations/Sum_of_Elements.md",
    "DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Matrix Operations/Matrix_Sum.md",
    "HDL Coder/HDL Floating Point Operations/Add.md",
    "HDL Coder/HDL Floating Point Operations/Subtract.md",
    "HDL Coder/Math Operations/Add.md",
    "HDL Coder/Math Operations/Subtract.md",
    "Deep Learning Toolbox/Shallow Neural Networks/Net Input Functions/netsum.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "输入信号的加减运算"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sum 模块对输入信号执行加减运算。Add、Subtract、Sum of Elements 和 Sum 模块是同一模块的替代配置。此模块可对标量、向量或矩阵输入执行加减运算。它还可以缩减信号的元素并执行求和。 您可以使用符号列表参数以及加号 (+)、减号 (-) 和分隔符 (|) 指定模块的运算。 + 和 - 字符的个数等于输入的个数。例如，+-+ 需要三个输入。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "第一个输入操作数信号 标量 | 向量 | 矩阵"),
    ("Port_n", "input", "第 n 个输入操作数信号 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("List of signs", "符号列表", "对输入执行的运算", "value", "+"),
    ("Apply over", "应用于", "如何沿指定维度应用函数", "choice", "All dimensions"),
    ("Dimension", "维度", "要沿其应用求和的维度", "value", "1"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Output minimum", "输出最小值", "范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "输出最大值", "范围检查的最大输出值", "value", "[]"),
    ("Output data type", "输出数据类型", "指定输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Accumulator data type", "累加器数据类型", "累加器的数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Require all inputs to have the same data type", "要求所有输入具有相同的数据类型", "要求所有输入具有相同的数据类型", "toggle", "off"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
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
    # 符号列表：要填值或数据，取实例值或占位符
    _v = _get(values, "List of signs")
    if _v in (None, ''):
        parts.append("对输入执行的运算 = +")
    else:
        parts.append("对输入执行的运算 = " + _one(_v))
    # 应用于：选择量，按文档取值分支
    _v = _get(values, "Apply over")
    if _v is None:
        parts.append("如何沿指定维度应用函数 = 所有维度")
    elif _same(_v, "All dimensions"):
        parts.append("如何沿指定维度应用函数 = 所有维度")
    elif _same(_v, "Specified dimension"):
        parts.append("如何沿指定维度应用函数 = 指定的维度")
    else:
        parts.append("如何沿指定维度应用函数 = " + _one(_v))
    # 维度：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("要沿其应用求和的维度 = 1")
    else:
        parts.append("要沿其应用求和的维度 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小输出值 = []")
    else:
        parts.append("范围检查的最小输出值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大输出值 = []")
    else:
        parts.append("范围检查的最大输出值 = " + _one(_v))
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("指定输出数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("指定输出数据类型 = " + _one(_v))
    # 累加器数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator data type")
    if _v in (None, ''):
        parts.append("累加器的数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("累加器的数据类型 = " + _one(_v))
    # 要求所有输入具有相同的数据类型：开关量，if/else 分支
    _v = _get(values, "Require all inputs to have the same data type")
    if _v is None:
        parts.append("要求所有输入具有相同的数据类型 = 关")
    elif _on(_v):
        parts.append("要求所有输入具有相同的数据类型 = 开")
    else:
        parts.append("要求所有输入具有相同的数据类型 = 关")
    # 锁定数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = 向下")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")

