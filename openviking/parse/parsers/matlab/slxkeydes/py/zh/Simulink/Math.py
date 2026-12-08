# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Math Operations/Math_Function.md
"""块描述：Math（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Math"
TITLE = "Math Function"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Math Operations/Math_Function.md",
    "Simulink/Quick Insert/Math Operations/Conj.md",
    "Simulink/Quick Insert/Math Operations/Exp.md",
    "Simulink/Quick Insert/Math Operations/Hermitian.md",
    "Simulink/Quick Insert/Math Operations/Hypot.md",
    "Simulink/Quick Insert/Math Operations/Log.md",
    "Simulink/Quick Insert/Math Operations/Log10.md",
    "Simulink/Quick Insert/Math Operations/Magnitude_Squared.md",
    "Simulink/Quick Insert/Math Operations/Mod.md",
    "Simulink/Quick Insert/Math Operations/Power.md",
    "Simulink/Quick Insert/Math Operations/Power_of_10.md",
    "Simulink/Quick Insert/Math Operations/Rem.md",
    "Simulink/Quick Insert/Math Operations/Square.md",
    "Simulink/Quick Insert/Math Operations/Transpose.md",
    "Simulink/Quick Insert/Math Operations/ln.md",
    "HDL Coder/Math Operations/Math_Function.md",
    "HDL Coder/HDL Floating Point Operations/Math_Reciprocal.md",
    "HDL Coder/HDL Floating Point Operations/Conjugate.md",
    "HDL Coder/HDL Floating Point Operations/Exp.md",
    "HDL Coder/HDL Floating Point Operations/Hermitian.md",
    "HDL Coder/HDL Floating Point Operations/Hypot.md",
    "HDL Coder/HDL Floating Point Operations/Log.md",
    "HDL Coder/HDL Floating Point Operations/Log10.md",
    "HDL Coder/HDL Floating Point Operations/Magnitude_Square.md",
    "HDL Coder/HDL Floating Point Operations/Mod.md",
    "HDL Coder/HDL Floating Point Operations/Pow.md",
    "HDL Coder/HDL Floating Point Operations/Pow10.md",
    "HDL Coder/HDL Floating Point Operations/Rem.md",
    "HDL Coder/HDL Floating Point Operations/Square.md",
    "HDL Coder/HDL Floating Point Operations/Transpose.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "执行数学函数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Math Function 模块执行许多常见的数学函数。 可以从 Math Function 模块中的函数参数列表中选择以下函数之一。 提示 要执行平方根计算，请使用 Sqrt 模块。 模块输出是对一个或多个输入执行函数运算的结果。这些函数支持以下类型的运算。 函数名称和适当的输入端口数出现在模块上。 提示 当需要向量或矩阵输出时，使用 Math Function 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Port_2", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "对一个或多个输入执行函数运算的结果 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "函数", "数学函数", "value", "exp"),
    ("Algorithm method", "算法方法", "reciprocal 函数的算法方法", "choice", "Exact"),
    ("Signed power", "有符号幂", "幂的符号性", "toggle", "on"),
    ("Output signal type", "输出信号类型", "输出信号的复/实性", "choice", "auto"),
    ("Number of iterations", "迭代次数", "牛顿-拉夫逊迭代次数", "value", "Newton-Raphson iterations 3"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Output minimum", "输出最小值", "范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "输出最大值", "范围检查的最大输出值", "value", "[]"),
    ("Output data type", "输出数据类型", "指定输出数据类型", "value", "Inherit: Same as first input"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "选择发生整数溢出时的行为", "choice", "on"),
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
    # 函数：要填值或数据，取实例值或占位符
    _v = _get(values, "Function")
    if _v in (None, ''):
        parts.append("数学函数 = exp")
    else:
        parts.append("数学函数 = " + _one(_v))
    # 算法方法：选择量，按文档取值分支
    _v = _get(values, "Algorithm method")
    if _v is None:
        parts.append("reciprocal 函数的算法方法 = 完全")
    elif _same(_v, "Exact"):
        parts.append("reciprocal 函数的算法方法 = 完全")
    elif _same(_v, "Newton-Raphson"):
        parts.append("reciprocal 函数的算法方法 = 牛顿-拉夫逊")
    else:
        parts.append("reciprocal 函数的算法方法 = " + _one(_v))
    # 有符号幂：开关量，if/else 分支
    _v = _get(values, "Signed power")
    if _v is None:
        parts.append("幂的符号性 = 开")
    elif _on(_v):
        parts.append("幂的符号性 = 开")
    else:
        parts.append("幂的符号性 = 关")
    # 输出信号类型：选择量，按文档取值分支
    _v = _get(values, "Output signal type")
    if _v is None:
        parts.append("输出信号的复/实性 = 自动")
    elif _same(_v, "auto"):
        parts.append("输出信号的复/实性 = 自动")
    elif _same(_v, "real"):
        parts.append("输出信号的复/实性 = 实数")
    elif _same(_v, "complex"):
        parts.append("输出信号的复/实性 = 复")
    else:
        parts.append("输出信号的复/实性 = " + _one(_v))
    # 迭代次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("牛顿-拉夫逊迭代次数 = 3")
    else:
        parts.append("牛顿-拉夫逊迭代次数 = " + _one(_v))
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
        parts.append("指定输出数据类型 = Inherit: Same as first input")
    else:
        parts.append("指定输出数据类型 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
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
    # 对整数溢出进行饱和处理：选择量，按文档取值分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("选择发生整数溢出时的行为 = on")
    elif _same(_v, "on"):
        parts.append("选择发生整数溢出时的行为 = on")
    elif _same(_v, "boolean"):
        parts.append("选择发生整数溢出时的行为 = 布尔")
    else:
        parts.append("选择发生整数溢出时的行为 = " + _one(_v))

