# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Model Verification/Check_Static_Range.md
"""块描述：Checks_SRange（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Checks_SRange"
TITLE = "Check Static Range"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Model Verification/Check_Static_Range.md",
    "HDL Coder/Model Verification/Check_Static_Range.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Check that signal falls inside fixed range of amplitudes"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Check Static Range block checks that each element of the input signal falls inside the same range of amplitudes at each time step. The Upper bound and Lower bound parameters define the upper and lower bounds of the range."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal checked against range scalar | vector | matrix"),
    ("Port_1", "output", "Assertion output signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Upper bound", "Upper bound", "Upper bound compared to input signal", "value", None),
    ("Inclusive upper bound", "Inclusive upper bound", "Include the upper bound in range", "toggle", "on"),
    ("Lower bound", "Lower bound", "Lower bound compared to input signal", "value", None),
    ("Inclusive lower bound", "Inclusive lower bound", "Include the lower bound in range", "toggle", "on"),
    ("Enable assertion", "Enable assertion", "Enable or disable check", "toggle", "on"),
    ("Simulation callback when assertion fails (optional)", "Simulation callback when assertion fails (optional)", "Expression to evaluate when assertion fails", "value", "\"\""),
    ("Stop simulation when assertion fails", "Stop simulation when assertion fails", "Whether to stop simulation when check fails", "toggle", "on"),
    ("Output assertion signal", "Output assertion signal", "Create output signal", "toggle", "off"),
    ("Select icon type", "Select icon type", "Select icon type", "choice", "graphic"),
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
    # Upper bound：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper bound")
    if _v not in (None, ''):
        parts.append("Upper bound compared to input signal = " + _one(_v))
    # Inclusive upper bound：开关量，if/else 分支
    _v = _get(values, "Inclusive upper bound")
    if _v is None:
        parts.append("Include the upper bound in range = on")
    elif _on(_v):
        parts.append("Include the upper bound in range = on")
    else:
        parts.append("Include the upper bound in range = off")
    # Lower bound：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower bound")
    if _v not in (None, ''):
        parts.append("Lower bound compared to input signal = " + _one(_v))
    # Inclusive lower bound：开关量，if/else 分支
    _v = _get(values, "Inclusive lower bound")
    if _v is None:
        parts.append("Include the lower bound in range = on")
    elif _on(_v):
        parts.append("Include the lower bound in range = on")
    else:
        parts.append("Include the lower bound in range = off")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("Enable or disable check = on")
    elif _on(_v):
        parts.append("Enable or disable check = on")
    else:
        parts.append("Enable or disable check = off")
    # Simulation callback when assertion fails (optional)：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation callback when assertion fails (optional)")
    if _v in (None, ''):
        parts.append("Expression to evaluate when assertion fails = \"\"")
    else:
        parts.append("Expression to evaluate when assertion fails = " + _one(_v))
    # Stop simulation when assertion fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when assertion fails")
    if _v is None:
        parts.append("Whether to stop simulation when check fails = on")
    elif _on(_v):
        parts.append("Whether to stop simulation when check fails = on")
    else:
        parts.append("Whether to stop simulation when check fails = off")
    # Output assertion signal：开关量，if/else 分支
    _v = _get(values, "Output assertion signal")
    if _v is None:
        parts.append("Create output signal = off")
    elif _on(_v):
        parts.append("Create output signal = on")
    else:
        parts.append("Create output signal = off")
    # Select icon type：选择量，按文档取值分支
    _v = _get(values, "Select icon type")
    if _v is None:
        parts.append("Select icon type = graphic")
    elif _same(_v, "graphic"):
        parts.append("Select icon type = graphic")
    elif _same(_v, "text"):
        parts.append("Select icon type = text")
    else:
        parts.append("Select icon type = " + _one(_v))

