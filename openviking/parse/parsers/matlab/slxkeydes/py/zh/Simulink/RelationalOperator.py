# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Relational_Operator.md
"""块描述：RelationalOperator（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RelationalOperator"
TITLE = "Relational Operator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Relational_Operator.md",
    "Simulink/Logic and Bit Operations/Relational_Operator.md",
    "Simulink/Quick Insert/Logic and Bit Operations/Equal.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GT.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GTE.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GreaterThan.md",
    "Simulink/Quick Insert/Logic and Bit Operations/GreaterThanOrEqual.md",
    "Simulink/Quick Insert/Logic and Bit Operations/IsFinite.md",
    "Simulink/Quick Insert/Logic and Bit Operations/IsInf.md",
    "Simulink/Quick Insert/Logic and Bit Operations/IsNaN.md",
    "Simulink/Quick Insert/Logic and Bit Operations/LT.md",
    "Simulink/Quick Insert/Logic and Bit Operations/LTE.md",
    "Simulink/Quick Insert/Logic and Bit Operations/LessThanOrEqual.md",
    "Simulink/Quick Insert/Logic and Bit Operations/Less_Than.md",
    "Simulink/Quick Insert/Logic and Bit Operations/NotEqual.md",
    "HDL Coder/Commonly Used Blocks/Relational_Operator.md",
    "HDL Coder/HDL Floating Point Operations/Relational_Operator.md",
    "HDL Coder/Logic and Bit Operations/Relational_Operator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对输入执行指定的关系运算"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Relational Operator 模块对输入执行指定的关系运算。为关系运算符参数选择的值确定模块是接受一个还是两个输入信号。 默认情况下，Relational Operator 模块使用您指定的关系运算符参数比较两个输入。第一个输入对应于上面的输入端口，第二个输入对应于下面的输入端口。（有关各种模块方向的端口顺序的描述，请参阅标识旋转或翻转模块上的端口位置。） 您可以在双输入模式中指定以下运算之一： 您可以将输入指定为标量、数组或者标量与数组的组合。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "第一个输入信号 标量 | 向量 | 矩阵"),
    ("Port_2", "input", "第二个输入信号 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Relational operator", "关系运算符", "关系运算符", "value", "<="),
    ("Enable zero-crossing detection", "启用过零检测", "启用过零检测", "toggle", "on"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Require all inputs to have the same data type", "要求所有输入具有相同的数据类型", "要求所有输入都有相同的数据类型", "toggle", "off"),
    ("Output data type", "输出数据类型", "输出数据类型", "value", "boolean"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Simplest"),
    ("Mode", "模式", "要指定的数据的类别", "value", "Built in"),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Signedness", "符号性", "定点数据的符号性", "choice", "Signed"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Scaling", "定标", "定标的方法 整数", "value", None),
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
    # 关系运算符：要填值或数据，取实例值或占位符
    _v = _get(values, "Relational operator")
    if _v in (None, ''):
        parts.append("关系运算符 = <=")
    else:
        parts.append("关系运算符 = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 开")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 要求所有输入具有相同的数据类型：开关量，if/else 分支
    _v = _get(values, "Require all inputs to have the same data type")
    if _v is None:
        parts.append("要求所有输入都有相同的数据类型 = 关")
    elif _on(_v):
        parts.append("要求所有输入都有相同的数据类型 = 开")
    else:
        parts.append("要求所有输入都有相同的数据类型 = 关")
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = boolean")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = 最简")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # 模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("要指定的数据的类别 = 内置")
    else:
        parts.append("要指定的数据的类别 = " + _one(_v))
    # 数据类型覆盖：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("为此信号指定数据类型覆盖模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("为此信号指定数据类型覆盖模式 = Inherit")
    elif _same(_v, "Off"):
        parts.append("为此信号指定数据类型覆盖模式 = Off")
    else:
        parts.append("为此信号指定数据类型覆盖模式 = " + _one(_v))
    # 符号性：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("定点数据的符号性 = 有符号")
    elif _same(_v, "Signed"):
        parts.append("定点数据的符号性 = 有符号")
    elif _same(_v, "Unsigned"):
        parts.append("定点数据的符号性 = 无符号")
    else:
        parts.append("定点数据的符号性 = " + _one(_v))
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
    # 定标：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("定标的方法 整数 = " + _one(_v))

