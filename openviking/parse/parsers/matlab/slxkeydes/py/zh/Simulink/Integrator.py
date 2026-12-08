# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Integrator.md
"""块描述：Integrator（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Integrator"
TITLE = "Integrator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Integrator.md",
    "Simulink/Continuous/Integrator.md",
    "Simulink/Continuous/Integrator_Limited.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对信号求积分"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Integrator 模块求输入信号关于时间的积分，并将结果作为输出信号。 Simulink® 将 Integrator 模块作为具有一种状态的动态系统进行处理。模块动态由以下方程指定： （x˙(t)=u(t)y(t)=x(t) x(t0)=x0 ，其中： u 是模块输入、y 是模块输出、x 是模块状态、x0 是 x 的初始条件。 虽然这些方程定义了连续时间下的准确关系，但 Simulink 使用数值逼近方法以有限精度来进行计算。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "要积分的信号 标量 | 向量 | 矩阵"),
    ("External Reset", "input", "将状态重置为初始条件的信号 标量 | 向量 | 矩阵"),
    ("x 0", "input", "初始条件 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "对信号求积分 标量 | 向量 | 矩阵"),
    ("Port_2", "output", "输出饱和信号 标量 | 向量 | 矩阵"),
    ("Port_3", "output", "模块状态 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("过零检测",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("External reset", "外部重置", "将状态重置为其初始条件", "choice", "none"),
    ("Initial condition source", "初始条件来源", "使用外部信号设置初始条件的选项", "choice", "internal"),
    ("Initial condition", "初始条件", "初始状态", "value", "0"),
    ("Limit output", "限制输出", "将模块输出值限制在指定范围内 off （", "choice", "(default for Integrator )"),
    ("Upper saturation limit", "饱和上限", "指定积分的上限", "value", "inf"),
    ("Lower saturation limit", "饱和下限", "指定积分的下限", "value", "-inf"),
    ("Wrap state", "绕回状态", "启用状态绕回", "toggle", "off"),
    ("Wrapped state upper value", "绕回状态上限值", "指定绕回状态的上限值", "value", "pi"),
    ("Wrapped state lower value", "绕回状态下限值", "指定绕回状态的下限值", "value", "-pi"),
    ("Show saturation port", "显示饱和端口", "启用饱和输出端口", "toggle", "off"),
    ("Show state port", "显示状态端口", "启用状态输出端口", "toggle", "off"),
    ("Absolute tolerance", "绝对容差", "模块状态的绝对容差", "value", "auto"),
    ("Ignore limit and reset when linearizing", "线性化时忽略限制和重置", "线性化期间使用模块默认重置和限制行为的选项", "toggle", "off"),
    ("Enable zero-crossing detection", "启用过零检测", "启用过零检测", "toggle", "on"),
    ("State Name (e.g., 'position')", "状态名称(例如，'position')", "为每个状态指定唯一名称", "value", "' '"),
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
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("将状态重置为其初始条件 = 无")
    elif _same(_v, "none"):
        parts.append("将状态重置为其初始条件 = 无")
    elif _same(_v, "rising"):
        parts.append("将状态重置为其初始条件 = 上升沿")
    elif _same(_v, "falling"):
        parts.append("将状态重置为其初始条件 = 下降沿")
    elif _same(_v, "either"):
        parts.append("将状态重置为其初始条件 = 任一沿")
    elif _same(_v, "level"):
        parts.append("将状态重置为其初始条件 = 电平")
    elif _same(_v, "level hold"):
        parts.append("将状态重置为其初始条件 = 电平保持")
    else:
        parts.append("将状态重置为其初始条件 = " + _one(_v))
    # 初始条件来源：选择量，按文档取值分支
    _v = _get(values, "Initial condition source")
    if _v is None:
        parts.append("使用外部信号设置初始条件的选项 = 内部")
    elif _same(_v, "internal"):
        parts.append("使用外部信号设置初始条件的选项 = 内部")
    elif _same(_v, "external"):
        parts.append("使用外部信号设置初始条件的选项 = 外部")
    else:
        parts.append("使用外部信号设置初始条件的选项 = " + _one(_v))
    # 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v in (None, ''):
        parts.append("初始状态 = 0")
    else:
        parts.append("初始状态 = " + _one(_v))
    # 限制输出：选择量，按文档取值分支
    _v = _get(values, "Limit output")
    if _v is None:
        parts.append("将模块输出值限制在指定范围内 off （ = Integrator 的默认值）")
    elif _same(_v, "(default for Integrator )"):
        parts.append("将模块输出值限制在指定范围内 off （ = Integrator 的默认值）")
    elif _same(_v, "on (default for Integrator Limited )"):
        parts.append("将模块输出值限制在指定范围内 off （ = on （ Integrator Limited 的默认值）")
    else:
        parts.append("将模块输出值限制在指定范围内 off （ = " + _one(_v))
    # 饱和上限：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper saturation limit")
    if _v in (None, ''):
        parts.append("指定积分的上限 = inf")
    else:
        parts.append("指定积分的上限 = " + _one(_v))
    # 饱和下限：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower saturation limit")
    if _v in (None, ''):
        parts.append("指定积分的下限 = -inf")
    else:
        parts.append("指定积分的下限 = " + _one(_v))
    # 绕回状态：开关量，if/else 分支
    _v = _get(values, "Wrap state")
    if _v is None:
        parts.append("启用状态绕回 = 关")
    elif _on(_v):
        parts.append("启用状态绕回 = 开")
    else:
        parts.append("启用状态绕回 = 关")
    # 绕回状态上限值：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped state upper value")
    if _v in (None, ''):
        parts.append("指定绕回状态的上限值 = pi")
    else:
        parts.append("指定绕回状态的上限值 = " + _one(_v))
    # 绕回状态下限值：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped state lower value")
    if _v in (None, ''):
        parts.append("指定绕回状态的下限值 = -pi")
    else:
        parts.append("指定绕回状态的下限值 = " + _one(_v))
    # 显示饱和端口：开关量，if/else 分支
    _v = _get(values, "Show saturation port")
    if _v is None:
        parts.append("启用饱和输出端口 = 关")
    elif _on(_v):
        parts.append("启用饱和输出端口 = 开")
    else:
        parts.append("启用饱和输出端口 = 关")
    # 显示状态端口：开关量，if/else 分支
    _v = _get(values, "Show state port")
    if _v is None:
        parts.append("启用状态输出端口 = 关")
    elif _on(_v):
        parts.append("启用状态输出端口 = 开")
    else:
        parts.append("启用状态输出端口 = 关")
    # 绝对容差：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance")
    if _v in (None, ''):
        parts.append("模块状态的绝对容差 = auto")
    else:
        parts.append("模块状态的绝对容差 = " + _one(_v))
    # 线性化时忽略限制和重置：开关量，if/else 分支
    _v = _get(values, "Ignore limit and reset when linearizing")
    if _v is None:
        parts.append("线性化期间使用模块默认重置和限制行为的选项 = 关")
    elif _on(_v):
        parts.append("线性化期间使用模块默认重置和限制行为的选项 = 开")
    else:
        parts.append("线性化期间使用模块默认重置和限制行为的选项 = 关")
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 开")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # 状态名称(例如，'position')：要填值或数据，取实例值或占位符
    _v = _get(values, "State Name (e.g., 'position')")
    if _v in (None, ''):
        parts.append("为每个状态指定唯一名称 = ' '")
    else:
        parts.append("为每个状态指定唯一名称 = " + _one(_v))

