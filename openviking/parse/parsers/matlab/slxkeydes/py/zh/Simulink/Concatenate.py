# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Vector_Concatenate.md
"""块描述：Concatenate（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Concatenate"
TITLE = "Vector Concatenate"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Vector_Concatenate.md",
    "Simulink/Math Operations/Matrix_Concatenate.md",
    "Simulink/Math Operations/Vector_Concatenate.md",
    "Simulink/Matrix Operations/Matrix_Concatenate.md",
    "Simulink/Signal Routing/Vector_Concatenate.md",
    "HDL Coder/Math Operations/Matrix_Concatenate.md",
    "HDL Coder/Math Operations/Vector_Concatenate.md",
    "HDL Coder/Signal Routing/Vector_Concatenate.md",
    "DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Matrix Operations/Matrix_Concatenate.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "串联相同数据类型的输入向量以进行迭代处理"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Vector Concatenate 模块会串联输入信号以创建一个非标量信号，您可以使用子系统（例如，For Each、While Iterator 或 For Iterator 子系统）对其进行迭代处理。 您可以使用多个 Vector Concatenate 模块分多个阶段创建输出信号，但结果是平面结构，就像您只使用一个模块串联信号一样。 输出信号中信号的显示顺序与模块的输入信号相同。有关各种模块方向的端口顺序的描述，请参阅标识旋转或翻转模块上的端口位置。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "要串联的第一个输入 标量 | 向量 | 矩阵 | 数组"),
    ("Port_N", "input", "要串联的第 N 个输入 标量 | 向量 | 矩阵 | 数组"),
    ("Port_1", "output", "输入信号的串联 标量 | 向量 | 矩阵 | 数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of inputs", "输入数目", "输入端口数目", "value", "2"),
    ("Mode", "模式", "串联类型", "value", None),
    ("Concatenate dimension", "串联维度", "沿其串联输入数组的输出维度 整数标量", "value", None),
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
    # 输入数目：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("输入端口数目 = 2")
    else:
        parts.append("输入端口数目 = " + _one(_v))
    # 模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v not in (None, ''):
        parts.append("串联类型 = " + _one(_v))
    # 串联维度：要填值或数据，取实例值或占位符
    _v = _get(values, "Concatenate dimension")
    if _v not in (None, ''):
        parts.append("沿其串联输入数组的输出维度 整数标量 = " + _one(_v))

