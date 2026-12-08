# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Logical_Operator.md
"""块描述：Logic（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Logic"
TITLE = "Logical Operator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Logical_Operator.md",
    "Simulink/Logic and Bit Operations/Logical_Operator.md",
    "Simulink/Quick Insert/Logic and Bit Operations/AND.md",
    "Simulink/Quick Insert/Logic and Bit Operations/NAND.md",
    "Simulink/Quick Insert/Logic and Bit Operations/NOR.md",
    "Simulink/Quick Insert/Logic and Bit Operations/NOT.md",
    "Simulink/Quick Insert/Logic and Bit Operations/NXOR.md",
    "Simulink/Quick Insert/Logic and Bit Operations/OR.md",
    "Simulink/Quick Insert/Logic and Bit Operations/XOR.md",
    "HDL Coder/Commonly Used Blocks/Logical_Operator.md",
    "HDL Coder/Logic and Bit Operations/Logical_Operator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对输入执行指定的逻辑运算"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Logical Operator 模块对其输入执行指定的逻辑运算。输入值为非零值时为 true (1)，为零时则为 false (0)。 使用运算符参数列表选择连接输入的布尔运算。如果您选择矩形作为图标形状属性，所选运算符的名称将显示在模块图标上。如果您选择不同作为图标形状属性，则所选运算符的名称不会显示在模块图标上。下表显示了支持的运算： 如果选择不同作为图标形状，则模块的外观会指示其功能。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "第一个输入信号 标量 | 向量 | 矩阵"),
    ("Port_2", "input", "第二个输入信号 标量 | 向量 | 矩阵"),
    ("Port_N", "input", "第 N 个输入信号 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operator", "运算符", "逻辑运算符", "value", "AND"),
    ("Number of input ports", "输入端口数目", "输入数目", "value", "2"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Require all inputs and output to have the same data type", "要求所有输入和输出具有相同的数据类型", "要求所有端口具有相同的数据类型", "toggle", "off"),
    ("Output data type", "输出数据类型", "输出数据类型", "value", "boolean"),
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
    # 运算符：要填值或数据，取实例值或占位符
    _v = _get(values, "Operator")
    if _v in (None, ''):
        parts.append("逻辑运算符 = AND")
    else:
        parts.append("逻辑运算符 = " + _one(_v))
    # 输入端口数目：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input ports")
    if _v in (None, ''):
        parts.append("输入数目 = 2")
    else:
        parts.append("输入数目 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 要求所有输入和输出具有相同的数据类型：开关量，if/else 分支
    _v = _get(values, "Require all inputs and output to have the same data type")
    if _v is None:
        parts.append("要求所有端口具有相同的数据类型 = 关")
    elif _on(_v):
        parts.append("要求所有端口具有相同的数据类型 = 开")
    else:
        parts.append("要求所有端口具有相同的数据类型 = 关")
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = boolean")
    else:
        parts.append("输出数据类型 = " + _one(_v))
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

