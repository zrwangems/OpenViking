# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Control System Toolbox/Sparse_Second_Order.md
"""块描述：Sparse Second Order（Control System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sparse Second Order"
TITLE = "Sparse Second Order"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Control System Toolbox/Sparse_Second_Order.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Represent sparse second-order models in Simulink"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sparse Second Order block lets you represent second-order sparse state-space models, in Simulink®."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "Input signal scalar | vector"),
    ("Output 1", "output", "Output vector scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("M (mass)", "M (mass)", "Mass matrix", "value", "1"),
    ("C (damping)", "C (damping)", "Damping matrix", "value", "0"),
    ("K (stiffness)", "K (stiffness)", "Stiffness matrix", "value", "1"),
    ("B", "B", "Input-to-state matrix", "value", "1"),
    ("F", "F", "Displacement-to-output matrix", "value", "1"),
    ("G", "G", "Velocity-to-output matrix", "value", "0"),
    ("D", "D", "Input-to-output matrix", "value", "0"),
    ("Initial position q(0)", "Initial position q(0)", "Initial values for displacement vector", "value", "0"),
    ("Initial velocity q'(0)", "Initial velocity q'(0)", "Initial values for velocity vector", "value", "0"),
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
    # M (mass)：要填值或数据，取实例值或占位符
    _v = _get(values, "M (mass)")
    if _v in (None, ''):
        parts.append("Mass matrix = 1")
    else:
        parts.append("Mass matrix = " + _one(_v))
    # C (damping)：要填值或数据，取实例值或占位符
    _v = _get(values, "C (damping)")
    if _v in (None, ''):
        parts.append("Damping matrix = 0")
    else:
        parts.append("Damping matrix = " + _one(_v))
    # K (stiffness)：要填值或数据，取实例值或占位符
    _v = _get(values, "K (stiffness)")
    if _v in (None, ''):
        parts.append("Stiffness matrix = 1")
    else:
        parts.append("Stiffness matrix = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v in (None, ''):
        parts.append("Input-to-state matrix = 1")
    else:
        parts.append("Input-to-state matrix = " + _one(_v))
    # F：要填值或数据，取实例值或占位符
    _v = _get(values, "F")
    if _v in (None, ''):
        parts.append("Displacement-to-output matrix = 1")
    else:
        parts.append("Displacement-to-output matrix = " + _one(_v))
    # G：要填值或数据，取实例值或占位符
    _v = _get(values, "G")
    if _v in (None, ''):
        parts.append("Velocity-to-output matrix = 0")
    else:
        parts.append("Velocity-to-output matrix = " + _one(_v))
    # D：要填值或数据，取实例值或占位符
    _v = _get(values, "D")
    if _v in (None, ''):
        parts.append("Input-to-output matrix = 0")
    else:
        parts.append("Input-to-output matrix = " + _one(_v))
    # Initial position q(0)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position q(0)")
    if _v in (None, ''):
        parts.append("Initial values for displacement vector = 0")
    else:
        parts.append("Initial values for displacement vector = " + _one(_v))
    # Initial velocity q'(0)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity q'(0)")
    if _v in (None, ''):
        parts.append("Initial values for velocity vector = 0")
    else:
        parts.append("Initial values for velocity vector = " + _one(_v))

