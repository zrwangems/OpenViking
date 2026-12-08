# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Discrete/Memory.md
"""块描述：Memory（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory"
TITLE = "Memory"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Discrete/Memory.md",
    "HDL Coder/Discrete/Memory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "输出上一个时间步的输入"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Memory 模块将其输入保持并延迟一个主积分时间步。当放置于迭代子系统中时，该模块将其输入保持并延迟一个迭代。此模块接受连续和离散信号。此模块接受一个输入并生成一个输出。每个信号可以是标量、向量、矩阵或 N 维数组。如果输入为非标量，该模块会将输入的所有元素保持并延迟相同的时间步。 使用初始条件参数指定第一个时间步的模块输出。仔细选择此参数可以最大程度地减少不需要的输出行为。但是，您不能指定采样时间。此模块的采样时间取决于所用求解器的类型，您也可以指定继承采样时间。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵 | N 维数组"),
    ("Port_1", "output", "延迟了一个主积分时间步的输入 标量 | 向量 | 矩阵 | N 维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial condition", "初始条件", "初始条件", "value", "0"),
    ("Inherit sample time", "继承采样时间", "继承采样时间", "toggle", "off"),
    ("Direct feedthrough of input during linearization", "线性化期间直接馈通输入", "在线性化和配平期间直接将输入作为输出", "toggle", "off"),
    ("Treat as a unit delay when linearizing with discrete sample time", "针对离散采样时间信号进行线性化时视为单位延迟", "对于离散输入，线性化为单位延迟", "toggle", "off"),
    ("State name", "状态名称", "模块状态的唯一名称", "choice", "''"),
    ("State name must resolve to Simulink signal object", "状态名称必须解析为 Simulink 信号对象", "要求将状态名称解析为信号对象", "toggle", "off"),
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
    # 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v in (None, ''):
        parts.append("初始条件 = 0")
    else:
        parts.append("初始条件 = " + _one(_v))
    # 继承采样时间：开关量，if/else 分支
    _v = _get(values, "Inherit sample time")
    if _v is None:
        parts.append("继承采样时间 = 关")
    elif _on(_v):
        parts.append("继承采样时间 = 开")
    else:
        parts.append("继承采样时间 = 关")
    # 线性化期间直接馈通输入：开关量，if/else 分支
    _v = _get(values, "Direct feedthrough of input during linearization")
    if _v is None:
        parts.append("在线性化和配平期间直接将输入作为输出 = 关")
    elif _on(_v):
        parts.append("在线性化和配平期间直接将输入作为输出 = 开")
    else:
        parts.append("在线性化和配平期间直接将输入作为输出 = 关")
    # 针对离散采样时间信号进行线性化时视为单位延迟：开关量，if/else 分支
    _v = _get(values, "Treat as a unit delay when linearizing with discrete sample time")
    if _v is None:
        parts.append("对于离散输入，线性化为单位延迟 = 关")
    elif _on(_v):
        parts.append("对于离散输入，线性化为单位延迟 = 开")
    else:
        parts.append("对于离散输入，线性化为单位延迟 = 关")
    # 状态名称：选择量，按文档取值分支
    _v = _get(values, "State name")
    if _v is None:
        parts.append("模块状态的唯一名称 = ''")
    elif _same(_v, "''"):
        parts.append("模块状态的唯一名称 = ''")
    elif _same(_v, "alphanumeric string"):
        parts.append("模块状态的唯一名称 = 字母数字字符串")
    else:
        parts.append("模块状态的唯一名称 = " + _one(_v))
    # 状态名称必须解析为 Simulink 信号对象：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("要求将状态名称解析为信号对象 = 关")
    elif _on(_v):
        parts.append("要求将状态名称解析为信号对象 = 开")
    else:
        parts.append("要求将状态名称解析为信号对象 = 关")

