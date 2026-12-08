# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/GNC/Control/b_3D_Self_Conditioned_A_v_B_v_C_v_D_v.md
"""块描述：StateSpaceSelfCond-3D（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "StateSpaceSelfCond-3D"
TITLE = "3D Self-Conditioned [A(v),B(v),C(v),D(v)]"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/GNC/Control/b_3D_Self_Conditioned_A_v_B_v_C_v_D_v.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现取决于两个调度参数的自条件形式增益调度状态空间控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "3D Self-Conditioned [A(v),B(v),C(v),D(v)] 模块实现算法中定义的增益调度状态空间控制器。 如果模块的调度参数输入超出范围，则会被裁剪。状态空间矩阵不会在范围外进行插值。 此模块的输出是执行器需求，您可以将其输入到执行器模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("y", "input", "飞行器测量值 vector"),
    ("v1", "input", "第一个调度变量 vector"),
    ("v2", "input", "第二个调度变量 vector"),
    ("v3", "input", "第三个调度变量 vector"),
    ("u_meas", "input", "测得的执行机构位置 vector"),
    ("Port_1", "output", "作动器需求 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("A-matrix(v1,v2,v3)", "A-matrix(v1,v2,v3)", "状态空间实现的 A 矩阵", "value", "A"),
    ("B-matrix(v1,v2,v3)", "B-matrix(v1,v2,v3)", "状态空间实现的 B 矩阵", "value", "B"),
    ("C-matrix(v1,v2,v3)", "C-matrix(v1,v2,v3)", "状态空间实现的 C 矩阵", "value", "C"),
    ("D-matrix(v1,v2,v3)", "D-matrix(v1,v2,v3)", "状态空间实现的 D 矩阵", "value", "D"),
    ("First scheduling variable (v1) breakpoints", "First scheduling variable (v1) breakpoints", "第一个调度变量的断点", "value", "v1_vec"),
    ("Second scheduling variable (v2) breakpoints", "Second scheduling variable (v2) breakpoints", "第二个调度变量的断点", "value", "v2_vec"),
    ("Third scheduling variable (v3) breakpoints", "Third scheduling variable (v3) breakpoints", "第三个调度变量的断点", "value", "v3_vec"),
    ("Initial state, x_initial", "Initial state, x_initial", "初始状态", "value", "0"),
    ("Poles of A(v)-H(v)*C(v)", "Poles of A(v)-H(v)*C(v)", "期望极点", "value", "[-5 -2]"),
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
    # A-matrix(v1,v2,v3)：要填值或数据，取实例值或占位符
    _v = _get(values, "A-matrix(v1,v2,v3)")
    if _v in (None, ''):
        parts.append("状态空间实现的 A 矩阵 = A")
    else:
        parts.append("状态空间实现的 A 矩阵 = " + _one(_v))
    # B-matrix(v1,v2,v3)：要填值或数据，取实例值或占位符
    _v = _get(values, "B-matrix(v1,v2,v3)")
    if _v in (None, ''):
        parts.append("状态空间实现的 B 矩阵 = B")
    else:
        parts.append("状态空间实现的 B 矩阵 = " + _one(_v))
    # C-matrix(v1,v2,v3)：要填值或数据，取实例值或占位符
    _v = _get(values, "C-matrix(v1,v2,v3)")
    if _v in (None, ''):
        parts.append("状态空间实现的 C 矩阵 = C")
    else:
        parts.append("状态空间实现的 C 矩阵 = " + _one(_v))
    # D-matrix(v1,v2,v3)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-matrix(v1,v2,v3)")
    if _v in (None, ''):
        parts.append("状态空间实现的 D 矩阵 = D")
    else:
        parts.append("状态空间实现的 D 矩阵 = " + _one(_v))
    # First scheduling variable (v1) breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "First scheduling variable (v1) breakpoints")
    if _v in (None, ''):
        parts.append("第一个调度变量的断点 = v1_vec")
    else:
        parts.append("第一个调度变量的断点 = " + _one(_v))
    # Second scheduling variable (v2) breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Second scheduling variable (v2) breakpoints")
    if _v in (None, ''):
        parts.append("第二个调度变量的断点 = v2_vec")
    else:
        parts.append("第二个调度变量的断点 = " + _one(_v))
    # Third scheduling variable (v3) breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Third scheduling variable (v3) breakpoints")
    if _v in (None, ''):
        parts.append("第三个调度变量的断点 = v3_vec")
    else:
        parts.append("第三个调度变量的断点 = " + _one(_v))
    # Initial state, x_initial：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state, x_initial")
    if _v in (None, ''):
        parts.append("初始状态 = 0")
    else:
        parts.append("初始状态 = " + _one(_v))
    # Poles of A(v)-H(v)*C(v)：要填值或数据，取实例值或占位符
    _v = _get(values, "Poles of A(v)-H(v)*C(v)")
    if _v in (None, ''):
        parts.append("期望极点 = [-5 -2]")
    else:
        parts.append("期望极点 = " + _one(_v))

