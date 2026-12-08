# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Additional Math & Discrete/Additional Discrete/Fixed_Point_State_Space.md
"""块描述：Fixed-Point State-Space（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Fixed-Point State-Space"
TITLE = "Fixed-Point State-Space"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Additional Math & Discrete/Additional Discrete/Fixed_Point_State_Space.md",
    "HDL Coder/RCP and HIL/Fixed_Point_State_Space.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现离散时间状态空间"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Fixed-Point State-Space 模块实现由以下方程所描述的系统： y(n)=Cx(n)+Du(n) x(n+1)=Ax(n)+Bu(n) 其中 u 表示输入，x 表示状态，y 表示输出。这两个方程具有相同的数据类型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("State Matrix A", "状态矩阵 A", "状态矩阵", "value", "[2.6020 -2.2793 0.6708; 1 0 0; 0 1 0]"),
    ("Input Matrix B", "输入矩阵 B", "输入的列向量", "value", "[ 1; 0; 0]"),
    ("Output Matrix C", "输出矩阵 C", "输出的列向量", "value", "[0.0184 0.0024 0.0055]"),
    ("Direct Feedthrough Matrix D", "直接馈通矩阵 D", "直接馈通矩阵", "value", "[0.0033]"),
    ("Initial condition for state", "状态的初始条件", "初始状态向量", "value", "0.0"),
    ("Data type for internal calculations", "内部计算的数据类型", "内部计算的数据类型", "choice", "fixdt('double')"),
    ("Scaling for State Equation AX+BU", "状态方程 AX+BU 的定标", "状态方程的定标", "value", "2^0"),
    ("Scaling for Output Equation CX+DU", "输出方程 CX+DU 的定标", "输出方程的定标", "value", "2^0"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate to max or min when overflows occur", "发生溢出时饱和处理为最大值或最小值", "溢出操作的方法", "toggle", "off"),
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
    # 状态矩阵 A：要填值或数据，取实例值或占位符
    _v = _get(values, "State Matrix A")
    if _v in (None, ''):
        parts.append("状态矩阵 = [2.6020 -2.2793 0.6708; 1 0 0; 0 1 0]")
    else:
        parts.append("状态矩阵 = " + _one(_v))
    # 输入矩阵 B：要填值或数据，取实例值或占位符
    _v = _get(values, "Input Matrix B")
    if _v in (None, ''):
        parts.append("输入的列向量 = [ 1; 0; 0]")
    else:
        parts.append("输入的列向量 = " + _one(_v))
    # 输出矩阵 C：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Matrix C")
    if _v in (None, ''):
        parts.append("输出的列向量 = [0.0184 0.0024 0.0055]")
    else:
        parts.append("输出的列向量 = " + _one(_v))
    # 直接馈通矩阵 D：要填值或数据，取实例值或占位符
    _v = _get(values, "Direct Feedthrough Matrix D")
    if _v in (None, ''):
        parts.append("直接馈通矩阵 = [0.0033]")
    else:
        parts.append("直接馈通矩阵 = " + _one(_v))
    # 状态的初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition for state")
    if _v in (None, ''):
        parts.append("初始状态向量 = 0.0")
    else:
        parts.append("初始状态向量 = " + _one(_v))
    # 内部计算的数据类型：选择量，按文档取值分支
    _v = _get(values, "Data type for internal calculations")
    if _v is None:
        parts.append("内部计算的数据类型 = fixdt('double')")
    elif _same(_v, "fixdt('double')"):
        parts.append("内部计算的数据类型 = fixdt('double')")
    elif _same(_v, "data type string"):
        parts.append("内部计算的数据类型 = 数据类型字符串")
    else:
        parts.append("内部计算的数据类型 = " + _one(_v))
    # 状态方程 AX+BU 的定标：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling for State Equation AX+BU")
    if _v in (None, ''):
        parts.append("状态方程的定标 = 2^0")
    else:
        parts.append("状态方程的定标 = " + _one(_v))
    # 输出方程 CX+DU 的定标：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling for Output Equation CX+DU")
    if _v in (None, ''):
        parts.append("输出方程的定标 = 2^0")
    else:
        parts.append("输出方程的定标 = " + _one(_v))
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
    # 发生溢出时饱和处理为最大值或最小值：开关量，if/else 分支
    _v = _get(values, "Saturate to max or min when overflows occur")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")

