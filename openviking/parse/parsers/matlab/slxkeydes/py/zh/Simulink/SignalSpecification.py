# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Signal Attributes/Signal_Specification.md
"""块描述：SignalSpecification（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SignalSpecification"
TITLE = "Signal Specification"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Signal Attributes/Signal_Specification.md",
    "HDL Coder/Signal Attributes/Signal_Specification.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "指定信号所需的维度、采样时间、数据类型、数值类型和其他属性"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Signal Specification 模块允许您指定连接到其输入和输出端口上的信号的属性。如果指定的属性与其端口上连接的模块所指定的属性冲突，软件将在编译模型时显示错误消息。例如，在仿真开始时，如果不存在冲突，该软件将从已编译的模型中消除 Signal Specification 模块。换句话说，Signal Specification 模块是虚拟模块。它的存在只是为了指定信号的属性，在模型的仿真中不起任何作用。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵 | N 维数组"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵 | N 维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Minimum", "最小", "范围检查的最小值", "value", "[]"),
    ("Maximum", "最大", "范围检查的最大值", "value", "[]"),
    ("Data type", "数据类型", "输出数据类型", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型的选项", "toggle", "off"),
    ("Require nonvirtual bus", "需要非虚拟总线", "仅接受非虚拟总线信号", "toggle", "off"),
    ("Unit (e.g., m, m/s^2, N*m)", "单位(例如，m、m/s^2、N*m)", "模块的输入信号的物理单位", "choice", "inherit"),
    ("Dimensions (-1 for inherited)", "维度(-1 表示继承)", "输入和输出信号的维度", "choice", "-1"),
    ("Variable-size signal", "可变大小信号", "允许信号为可变大小、固定大小或两者皆可", "choice", "Inherit"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样时间间隔", "value", "-1"),
    ("Signal type", "信号类型", "信号的复/实性", "choice", "auto"),
    ("Mode", "模式", "数据类型模式", "value", "Inherit"),
    ("Signedness", "符号性", "有符号或无符号 有符号", "value", None),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Scaling", "定标", "定标定点数据的方法", "choice", "Best precision"),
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
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小值 = []")
    else:
        parts.append("范围检查的最小值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大值 = []")
    else:
        parts.append("范围检查的最大值 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: auto")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型的选项 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型的选项 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型的选项 = 关")
    # 需要非虚拟总线：开关量，if/else 分支
    _v = _get(values, "Require nonvirtual bus")
    if _v is None:
        parts.append("仅接受非虚拟总线信号 = 关")
    elif _on(_v):
        parts.append("仅接受非虚拟总线信号 = 开")
    else:
        parts.append("仅接受非虚拟总线信号 = 关")
    # 单位(例如，m、m/s^2、N*m)：选择量，按文档取值分支
    _v = _get(values, "Unit (e.g., m, m/s^2, N*m)")
    if _v is None:
        parts.append("模块的输入信号的物理单位 = inherit")
    elif _same(_v, "inherit"):
        parts.append("模块的输入信号的物理单位 = inherit")
    else:
        parts.append("模块的输入信号的物理单位 = " + _one(_v))
    # 维度(-1 表示继承)：选择量，按文档取值分支
    _v = _get(values, "Dimensions (-1 for inherited)")
    if _v is None:
        parts.append("输入和输出信号的维度 = -1")
    elif _same(_v, "-1"):
        parts.append("输入和输出信号的维度 = -1")
    elif _same(_v, "n"):
        parts.append("输入和输出信号的维度 = n")
    elif _same(_v, "[m n]"):
        parts.append("输入和输出信号的维度 = [m n]")
    else:
        parts.append("输入和输出信号的维度 = " + _one(_v))
    # 可变大小信号：选择量，按文档取值分支
    _v = _get(values, "Variable-size signal")
    if _v is None:
        parts.append("允许信号为可变大小、固定大小或两者皆可 = 继承")
    elif _same(_v, "Inherit"):
        parts.append("允许信号为可变大小、固定大小或两者皆可 = 继承")
    elif _same(_v, "No"):
        parts.append("允许信号为可变大小、固定大小或两者皆可 = 否")
    elif _same(_v, "Yes"):
        parts.append("允许信号为可变大小、固定大小或两者皆可 = 是")
    else:
        parts.append("允许信号为可变大小、固定大小或两者皆可 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样时间间隔 = -1")
    else:
        parts.append("采样时间间隔 = " + _one(_v))
    # 信号类型：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("信号的复/实性 = 自动")
    elif _same(_v, "auto"):
        parts.append("信号的复/实性 = 自动")
    elif _same(_v, "real"):
        parts.append("信号的复/实性 = 实数")
    elif _same(_v, "complex"):
        parts.append("信号的复/实性 = 复")
    else:
        parts.append("信号的复/实性 = " + _one(_v))
    # 模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("数据类型模式 = 继承")
    else:
        parts.append("数据类型模式 = " + _one(_v))
    # 符号性：要填值或数据，取实例值或占位符
    _v = _get(values, "Signedness")
    if _v not in (None, ''):
        parts.append("有符号或无符号 有符号 = " + _one(_v))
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
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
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

