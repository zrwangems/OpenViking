# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Math Operations/Reciprocal_Sqrt.md
"""块描述：Sqrt（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sqrt"
TITLE = "Reciprocal Sqrt"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Math Operations/Reciprocal_Sqrt.md",
    "Simulink/Math Operations/Signed_Sqrt.md",
    "Simulink/Math Operations/Sqrt.md",
    "Simulink/Quick Insert/Math Operations/Reciprocal_Square_Root.md",
    "Simulink/Quick Insert/Math Operations/Signed_Square_Root.md",
    "Simulink/Quick Insert/Math Operations/Square_Root.md",
    "HDL Coder/HDL Floating Point Operations/Reciprocal_Sqrt.md",
    "HDL Coder/HDL Floating Point Operations/Sqrt.md",
    "HDL Coder/Math Operations/Reciprocal_Sqrt.md",
    "HDL Coder/Math Operations/Sqrt.md",
    "HDL Coder/HDL Floating Point Operations/SignedSqrt.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算平方根、带符号的平方根或平方根的倒数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sqrt 模块计算输入信号的平方根、有符号平方根或平方根的倒数。从函数下拉列表中选择以下函数之一。 模块图标将发生变化以匹配函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "函数", "模块执行的函数", "choice", "sqrt"),
    ("Output signal type", "输出信号类型", "输出信号类型", "choice", "auto"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Method", "方法", "计算平方根倒数的方法", "choice", "Exact"),
    ("Number of iterations", "迭代次数", "牛顿-拉夫逊算法的迭代次数", "value", "Raphson algorithm 3"),
    ("Intermediate results data type", "中间结果数据类型", "中间结果的数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Output", "输出", "输出数据类型", "value", "Inherit: Same as first input"),
    ("Minimum", "最小", "范围检查的最小输出值", "value", "[]"),
    ("Maximum", "最大", "范围检查的最大输出值", "value", "[]"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "on"),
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
    # 函数：选择量，按文档取值分支
    _v = _get(values, "Function")
    if _v is None:
        parts.append("模块执行的函数 = sqrt")
    elif _same(_v, "sqrt"):
        parts.append("模块执行的函数 = sqrt")
    elif _same(_v, "signedSqrt"):
        parts.append("模块执行的函数 = signedSqrt")
    elif _same(_v, "rSqrt"):
        parts.append("模块执行的函数 = rSqrt")
    else:
        parts.append("模块执行的函数 = " + _one(_v))
    # 输出信号类型：选择量，按文档取值分支
    _v = _get(values, "Output signal type")
    if _v is None:
        parts.append("输出信号类型 = 自动")
    elif _same(_v, "auto"):
        parts.append("输出信号类型 = 自动")
    elif _same(_v, "real"):
        parts.append("输出信号类型 = 实数")
    elif _same(_v, "complex"):
        parts.append("输出信号类型 = 复")
    else:
        parts.append("输出信号类型 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 方法：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("计算平方根倒数的方法 = 完全")
    elif _same(_v, "Exact"):
        parts.append("计算平方根倒数的方法 = 完全")
    elif _same(_v, "Newton-Raphson"):
        parts.append("计算平方根倒数的方法 = 牛顿-拉夫逊")
    else:
        parts.append("计算平方根倒数的方法 = " + _one(_v))
    # 迭代次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("牛顿-拉夫逊算法的迭代次数 = 3")
    else:
        parts.append("牛顿-拉夫逊算法的迭代次数 = " + _one(_v))
    # 中间结果数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Intermediate results data type")
    if _v in (None, ''):
        parts.append("中间结果的数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("中间结果的数据类型 = " + _one(_v))
    # 输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("输出数据类型 = 继承: 与第一个输入相同")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小输出值 = []")
    else:
        parts.append("范围检查的最小输出值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大输出值 = []")
    else:
        parts.append("范围检查的最大输出值 = " + _one(_v))
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = 向下")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 开")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")

