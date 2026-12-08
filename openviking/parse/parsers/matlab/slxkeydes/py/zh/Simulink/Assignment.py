# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Math Operations/Assignment.md
"""块描述：Assignment（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Assignment"
TITLE = "Assignment"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Math Operations/Assignment.md",
    "HDL Coder/Math Operations/Assignment.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为指定的信号元素赋值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Assignment 模块为指定的信号元素赋值。您可以通过在模块对话框中输入索引，或者通过将一个或多个外部索引源连接到模块，来指定要赋值的元素的索引。模块数据端口 U 处的信号指定要赋给 Y 的值。该模块将 Y 的指定元素替换为数据信号的元素。 基于您为输出维度的数量参数输入的值，将显示一个索引选项表。表中的每一行对应于输出维度的数量中的一个输出维度。对于每个维度，您可以定义要使用的信号元素。可将向量信号指定为一维信号，将矩阵信号指定为二维信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Y0", "input", "输出信号的初始值 标量 | 向量"),
    ("U", "input", "输入数据端口 标量 | 向量"),
    ("IndxN", "input", "第 N 个索引信号 标量 | 向量"),
    ("Y", "output", "具有已赋值的输出信号 标量 | 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of output dimensions", "输出维度的数量", "输出信号的维数", "value", "1"),
    ("Index mode", "索引模式", "索引模式 从 1", "choice", "One-based"),
    ("Index Option", "索引选项", "元素的索引方法", "value", "(dialog)"),
    ("Index", "索引", "元素的索引", "value", "1"),
    ("Output Size", "输出大小", "模块输出信号的宽度", "value", "1"),
    ("Initialize output (Y)", "初始化输出(Y)", "如何初始化输出信号 使用输入端口 <Y0>", "choice", "Initialize using input port <Y0>"),
    ("Action if any output element is not assigned", "未分配任何输出元素时的动作", "产生警告或错误的选项", "choice", "Warning"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Check for out-of-range index in accelerated simulation", "在加速仿真中检查超范围索引", "在加速和快速加速仿真模式下检查超范围索引值的选项", "toggle", "off"),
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
    # 输出维度的数量：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output dimensions")
    if _v in (None, ''):
        parts.append("输出信号的维数 = 1")
    else:
        parts.append("输出信号的维数 = " + _one(_v))
    # 索引模式：选择量，按文档取值分支
    _v = _get(values, "Index mode")
    if _v is None:
        parts.append("索引模式 从 1 = 开始")
    elif _same(_v, "One-based"):
        parts.append("索引模式 从 1 = 开始")
    elif _same(_v, "Zero-based"):
        parts.append("索引模式 从 1 = 从 0 开始")
    else:
        parts.append("索引模式 从 1 = " + _one(_v))
    # 索引选项：要填值或数据，取实例值或占位符
    _v = _get(values, "Index Option")
    if _v in (None, ''):
        parts.append("元素的索引方法 = 索引向量(对话框)")
    else:
        parts.append("元素的索引方法 = " + _one(_v))
    # 索引：要填值或数据，取实例值或占位符
    _v = _get(values, "Index")
    if _v in (None, ''):
        parts.append("元素的索引 = 1")
    else:
        parts.append("元素的索引 = " + _one(_v))
    # 输出大小：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Size")
    if _v in (None, ''):
        parts.append("模块输出信号的宽度 = 1")
    else:
        parts.append("模块输出信号的宽度 = " + _one(_v))
    # 初始化输出(Y)：选择量，按文档取值分支
    _v = _get(values, "Initialize output (Y)")
    if _v is None:
        parts.append("如何初始化输出信号 使用输入端口 <Y0> = 初始化")
    elif _same(_v, "Initialize using input port <Y0>"):
        parts.append("如何初始化输出信号 使用输入端口 <Y0> = 初始化")
    elif _same(_v, "Specify size for each dimension in the table"):
        parts.append("如何初始化输出信号 使用输入端口 <Y0> = 指定表中每个维度的大小")
    else:
        parts.append("如何初始化输出信号 使用输入端口 <Y0> = " + _one(_v))
    # 未分配任何输出元素时的动作：选择量，按文档取值分支
    _v = _get(values, "Action if any output element is not assigned")
    if _v is None:
        parts.append("产生警告或错误的选项 = 警告")
    elif _same(_v, "Warning"):
        parts.append("产生警告或错误的选项 = 警告")
    elif _same(_v, "Error"):
        parts.append("产生警告或错误的选项 = 错误")
    elif _same(_v, "None"):
        parts.append("产生警告或错误的选项 = 无")
    else:
        parts.append("产生警告或错误的选项 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 在加速仿真中检查超范围索引：开关量，if/else 分支
    _v = _get(values, "Check for out-of-range index in accelerated simulation")
    if _v is None:
        parts.append("在加速和快速加速仿真模式下检查超范围索引值的选项 = 关")
    elif _on(_v):
        parts.append("在加速和快速加速仿真模式下检查超范围索引值的选项 = 开")
    else:
        parts.append("在加速和快速加速仿真模式下检查超范围索引值的选项 = 关")

