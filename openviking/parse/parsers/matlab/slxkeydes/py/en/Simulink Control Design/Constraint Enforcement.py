# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Constraint Control/Constraint_Enforcement.md
"""块描述：Constraint Enforcement（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Constraint Enforcement"
TITLE = "Constraint Enforcement"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Constraint Control/Constraint_Enforcement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Modify control actions to satisfy constraints and action bounds"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Constraint Enforcement block computes the modified control actions that are closest to specified control actions subject to constraints and action bounds."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u0", "input", "Control actions scalar | vector"),
    ("fx", "input", "Constraint function offset coefficient scalar | vector"),
    ("gx", "input", "Constraint function linear coefficient scalar | vector | matrix"),
    ("c", "input", "Constraint bounds scalar | vector"),
    ("umax", "input", "Action signal upper bounds scalar | vector"),
    ("umin", "input", "Action signal lower bounds scalar | vector"),
    ("u*", "output", "Modified control action scalar | vector"),
    ("exitflag", "output", "Optimization status 1 | 2 | 3 | 4 | 0 | negative integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of constraints", "Number of constraints", "Number of constraints", "value", "1"),
    ("Number of actions", "Number of actions", "Number of actions", "value", "1"),
    ("Constraint bound", "Constraint bound", "Constraint bounds", "value", "0"),
    ("Use external source", "Use external source", "Add external constraint bound input port", "toggle", "off"),
    ("Use external source for upper bound", "Use external source for upper bound", "Add upper action bound input port", "toggle", "off"),
    ("Use external source for lower bound", "Use external source for lower bound", "Add lower action bound input port", "toggle", "off"),
    ("Sample time", "Sample time", "Optimization sample time", "value", "0.1"),
    ("Maximum iterations", "Maximum iterations", "Maximum optimization iterations", "value", "200"),
    ("Constraint tolerance", "Constraint tolerance", "Tolerance for constraint violations", "value", "1e-6"),
    ("Optimization status", "Optimization status", "Add exit flag output port", "toggle", "off"),
    ("Ignore constraints when QP is infeasible", "Ignore constraints when QP is infeasible", "Disable constraints when optimization is infeasible", "toggle", "off"),
    ("Ignore action bounds when QP is infeasible", "Ignore action bounds when QP is infeasible", "Disable action bounds when optimization is infeasible", "toggle", "off"),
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
    # Number of constraints：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of constraints")
    if _v in (None, ''):
        parts.append("Number of constraints = 1")
    else:
        parts.append("Number of constraints = " + _one(_v))
    # Number of actions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of actions")
    if _v in (None, ''):
        parts.append("Number of actions = 1")
    else:
        parts.append("Number of actions = " + _one(_v))
    # Constraint bound：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint bound")
    if _v in (None, ''):
        parts.append("Constraint bounds = 0")
    else:
        parts.append("Constraint bounds = " + _one(_v))
    # Use external source：开关量，if/else 分支
    _v = _get(values, "Use external source")
    if _v is None:
        parts.append("Add external constraint bound input port = off")
    elif _on(_v):
        parts.append("Add external constraint bound input port = on")
    else:
        parts.append("Add external constraint bound input port = off")
    # Use external source for upper bound：开关量，if/else 分支
    _v = _get(values, "Use external source for upper bound")
    if _v is None:
        parts.append("Add upper action bound input port = off")
    elif _on(_v):
        parts.append("Add upper action bound input port = on")
    else:
        parts.append("Add upper action bound input port = off")
    # Use external source for lower bound：开关量，if/else 分支
    _v = _get(values, "Use external source for lower bound")
    if _v is None:
        parts.append("Add lower action bound input port = off")
    elif _on(_v):
        parts.append("Add lower action bound input port = on")
    else:
        parts.append("Add lower action bound input port = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Optimization sample time = 0.1")
    else:
        parts.append("Optimization sample time = " + _one(_v))
    # Maximum iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iterations")
    if _v in (None, ''):
        parts.append("Maximum optimization iterations = 200")
    else:
        parts.append("Maximum optimization iterations = " + _one(_v))
    # Constraint tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint tolerance")
    if _v in (None, ''):
        parts.append("Tolerance for constraint violations = 1e-6")
    else:
        parts.append("Tolerance for constraint violations = " + _one(_v))
    # Optimization status：开关量，if/else 分支
    _v = _get(values, "Optimization status")
    if _v is None:
        parts.append("Add exit flag output port = off")
    elif _on(_v):
        parts.append("Add exit flag output port = on")
    else:
        parts.append("Add exit flag output port = off")
    # Ignore constraints when QP is infeasible：开关量，if/else 分支
    _v = _get(values, "Ignore constraints when QP is infeasible")
    if _v is None:
        parts.append("Disable constraints when optimization is infeasible = off")
    elif _on(_v):
        parts.append("Disable constraints when optimization is infeasible = on")
    else:
        parts.append("Disable constraints when optimization is infeasible = off")
    # Ignore action bounds when QP is infeasible：开关量，if/else 分支
    _v = _get(values, "Ignore action bounds when QP is infeasible")
    if _v is None:
        parts.append("Disable action bounds when optimization is infeasible = off")
    elif _on(_v):
        parts.append("Disable action bounds when optimization is infeasible = on")
    else:
        parts.append("Disable action bounds when optimization is infeasible = off")

