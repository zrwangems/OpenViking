# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Math Operations/Find_Nonzero_Elements.md
"""块描述：Find（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Find"
TITLE = "Find Nonzero Elements"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Math Operations/Find_Nonzero_Elements.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "查找数组中的非零元素"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Find Nonzero Elements 模块找到输入信号的所有非零元素，并返回这些元素的线性索引。如果输入是多维信号，则 Find Nonzero Elements 模块还可以返回非零输入元素的下标。在这两种情况下，您都可以显示具有非零输入值的输出端口。 Find Nonzero Elements 模块输出一个可变大小信号。任何可变大小信号的采样时间必须是离散的。如果模型尚未使用定步长求解器，则可能需要在“配置参数”对话框中选择定步长求解器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵 | N 维数组"),
    ("Port_1", "output", "非零元素的索引 可变大小信号"),
    ("Port_2", "output", "非零元素的值 可变大小信号"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Index output format", "索引输出格式", "非零元素索引的格式", "choice", "Linear indices"),
    ("Number of input dimensions", "输入维数", "输入信号的维数", "value", "1"),
    ("Index mode", "索引模式", "指定从 0 或 1 开始的索引 从 0", "choice", "Zero-based"),
    ("Show output port for nonzero input values", "显示非零输入值的输出端口", "为非零值启用输出端口", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Output data type", "输出数据类型", "输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Mode", "模式", "选择数据类型模式", "choice", "Inherit"),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Signedness", "符号性", "指定有符号或无符号", "choice", "Signed"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Scaling", "定标", "定点数据的定标方法 Integer", "value", None),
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
    # 索引输出格式：选择量，按文档取值分支
    _v = _get(values, "Index output format")
    if _v is None:
        parts.append("非零元素索引的格式 = 线性索引")
    elif _same(_v, "Linear indices"):
        parts.append("非零元素索引的格式 = 线性索引")
    elif _same(_v, "Subscripts"):
        parts.append("非零元素索引的格式 = 下标")
    else:
        parts.append("非零元素索引的格式 = " + _one(_v))
    # 输入维数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input dimensions")
    if _v in (None, ''):
        parts.append("输入信号的维数 = 1")
    else:
        parts.append("输入信号的维数 = " + _one(_v))
    # 索引模式：选择量，按文档取值分支
    _v = _get(values, "Index mode")
    if _v is None:
        parts.append("指定从 0 或 1 开始的索引 从 0 = 开始")
    elif _same(_v, "Zero-based"):
        parts.append("指定从 0 或 1 开始的索引 从 0 = 开始")
    elif _same(_v, "One-based"):
        parts.append("指定从 0 或 1 开始的索引 从 0 = 从 1 开始")
    else:
        parts.append("指定从 0 或 1 开始的索引 从 0 = " + _one(_v))
    # 显示非零输入值的输出端口：开关量，if/else 分支
    _v = _get(values, "Show output port for nonzero input values")
    if _v is None:
        parts.append("为非零值启用输出端口 = 关")
    elif _on(_v):
        parts.append("为非零值启用输出端口 = 开")
    else:
        parts.append("为非零值启用输出端口 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("输出数据类型 = " + _one(_v))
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
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
    # 定标：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("定点数据的定标方法 Integer = " + _one(_v))

