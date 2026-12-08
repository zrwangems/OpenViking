# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Data_Type_Conversion.md
"""块描述：DataTypeConversion（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DataTypeConversion"
TITLE = "Data Type Conversion"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Data_Type_Conversion.md",
    "Simulink/Signal Attributes/Data_Type_Conversion.md",
    "Simulink/Quick Insert/Signal Attributes/Cast.md",
    "Simulink/Quick Insert/Signal Attributes/Cast_To_Boolean.md",
    "Simulink/Quick Insert/Signal Attributes/Cast_To_Double.md",
    "Simulink/Quick Insert/Signal Attributes/Cast_To_Single.md",
    "HDL Coder/Commonly Used Blocks/Data_Type_Conversion.md",
    "HDL Coder/HDL Floating Point Operations/Data_Type_Conversion.md",
    "HDL Coder/Signal Attributes/Data_Type_Conversion.md",
    "DSP System Toolbox HDL Support/Signal Management/Data_Type_Conversion.md",
    "DSP System Toolbox/Signal Management/Signal Attributes/Data_Type_Conversion.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将输入信号转换为指定的数据类型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Data Type Conversion 模块可将任何 Simulink® 数据类型的输入信号转换为您指定的数据类型。 注意 要通过指定模块参数来控制输出数据类型，或者要从下游模块继承数据类型，请使用 Data Type Conversion 模块。要从模型中的不同信号继承数据类型，请使用 Data Type Conversion Inherited 模块。 在定点数据类型之间转换时，可以通过输入和输出具有相等的参数来控制模块的行为。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵 | N 维数组"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵 | N 维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output minimum", "输出最小值", "范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "输出最大值", "范围检查的最大输出值", "value", "[]"),
    ("Output data type", "输出数据类型", "输出数据类型", "value", "Inherit: Inherit via back propagation"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Input and output to have equal", "输入和输出具有相等的", "转换定点数据类型的约束", "value", "(RWV)"),
    ("Integer rounding mode", "整数舍入模式", "指定定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Mode", "模式", "选择数据类型模式", "choice", "Inherit"),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Signedness", "符号性", "指定有符号或无符号", "choice", "Signed"),
    ("Scaling", "定标", "定标定点数据的方法", "choice", "Best precision"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Fraction length", "小数长度", "指定定点数据类型的小数长度", "value", "0"),
    ("Slope", "斜率", "指定定点数据类型的斜率", "value", "2^0"),
    ("Bias", "偏置", "指定定点数据类型的偏置", "value", "0"),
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
        parts.append("输出数据类型 = 继承: 通过反向传播继承")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    elif _on(_v):
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 开")
    else:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    # 输入和输出具有相等的：要填值或数据，取实例值或占位符
    _v = _get(values, "Input and output to have equal")
    if _v in (None, ''):
        parts.append("转换定点数据类型的约束 = 真实值(RWV)")
    else:
        parts.append("转换定点数据类型的约束 = " + _one(_v))
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("指定定点运算的舍入模式 = 向下")
    else:
        parts.append("指定定点运算的舍入模式 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 模式：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("选择数据类型模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("选择数据类型模式 = Inherit")
    elif _same(_v, "Built in"):
        parts.append("选择数据类型模式 = Built in")
    elif _same(_v, "Fixed Point"):
        parts.append("选择数据类型模式 = Fixed Point")
    else:
        parts.append("选择数据类型模式 = " + _one(_v))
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
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Signed"):
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("指定有符号或无符号 = Unsigned")
    else:
        parts.append("指定有符号或无符号 = " + _one(_v))
    # 定标：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("定标定点数据的方法 = 最佳精度")
    elif _same(_v, "Best precision"):
        parts.append("定标定点数据的方法 = 最佳精度")
    elif _same(_v, "Binary point"):
        parts.append("定标定点数据的方法 = 二进制小数点")
    elif _same(_v, "Slope and bias"):
        parts.append("定标定点数据的方法 = 斜率和偏置")
    else:
        parts.append("定标定点数据的方法 = " + _one(_v))
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
    # 小数长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("指定定点数据类型的小数长度 = 0")
    else:
        parts.append("指定定点数据类型的小数长度 = " + _one(_v))
    # 斜率：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("指定定点数据类型的斜率 = 2^0")
    else:
        parts.append("指定定点数据类型的斜率 = " + _one(_v))
    # 偏置：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("指定定点数据类型的偏置 = 0")
    else:
        parts.append("指定定点数据类型的偏置 = " + _one(_v))

