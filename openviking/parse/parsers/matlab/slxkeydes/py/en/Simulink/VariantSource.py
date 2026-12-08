# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Signal Routing/Variant_Source.md
"""块描述：VariantSource（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VariantSource"
TITLE = "Variant Source"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Signal Routing/Variant_Source.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Route among multiple inputs using variants"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Variant Source block enables you to include multiple implementations of a component on the source of a signal in a single layer."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input port associated with first variant control scalar | vector | matrix"),
    ("Port_N", "input", "Input port associated with N th variant control scalar | vector | matrix"),
    ("Port_1", "output", "Output of active variant scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Variant control mode", "Variant control mode", "Variant control mode", "value", None),
    ("Variant activation time", "Variant activation time", "Time when software chooses active variant choice update", "choice", "diagram"),
    ("Port and associated conditions", "Port and associated conditions", "Table of variant choices, variant controls, and conditions empty table", "value", None),
    ("Port", "Port", "Number of connected input port no default", "value", None),
    ("Variant control label", "Variant control label", "Name of choice in label mode true or", "choice", "false"),
    ("Variant control switch", "Variant control switch", "Variant choices for simulation and code generation workflows", "choice", "(sim)"),
    ("Variant control expression", "Variant control expression", "Condition expression that determines the active choice true or", "value", "false"),
    ("Condition (read-only)", "Condition (read-only)", "Condition expression in Simulink.VariantExpression object Read-only: N/A", "value", None),
    ("Label mode active choice", "Label mode active choice", "Name of active choice in label mode true", "choice", "(Subsystem)"),
    ("Allow zero active variant controls", "Allow zero active variant controls", "Simulate model without active variant choice", "toggle", "off"),
    ("Output function call", "Output function call", "Receive and output function-call signals", "toggle", "off"),
    ("Show variant condition on block", "Show variant condition on block", "Annotate block ports", "toggle", "off"),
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
    # Variant control mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Variant control mode")
    if _v not in (None, ''):
        parts.append("Variant control mode = " + _one(_v))
    # Variant activation time：选择量，按文档取值分支
    _v = _get(values, "Variant activation time")
    if _v is None:
        parts.append("Time when software chooses active variant choice update = diagram")
    elif _same(_v, "diagram"):
        parts.append("Time when software chooses active variant choice update = diagram")
    elif _same(_v, "update diagram analyze all choices"):
        parts.append("Time when software chooses active variant choice update = update diagram analyze all choices")
    elif _same(_v, "code compile"):
        parts.append("Time when software chooses active variant choice update = code compile")
    elif _same(_v, "startup"):
        parts.append("Time when software chooses active variant choice update = startup")
    elif _same(_v, "inherit from Simulink.VariantControl"):
        parts.append("Time when software chooses active variant choice update = inherit from Simulink.VariantControl")
    else:
        parts.append("Time when software chooses active variant choice update = " + _one(_v))
    # Port and associated conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Port and associated conditions")
    if _v not in (None, ''):
        parts.append("Table of variant choices, variant controls, and conditions empty table = " + _one(_v))
    # Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Port")
    if _v not in (None, ''):
        parts.append("Number of connected input port no default = " + _one(_v))
    # Variant control label：选择量，按文档取值分支
    _v = _get(values, "Variant control label")
    if _v is None:
        parts.append("Name of choice in label mode true or = false")
    elif _same(_v, "false"):
        parts.append("Name of choice in label mode true or = false")
    elif _same(_v, "string"):
        parts.append("Name of choice in label mode true or = string")
    else:
        parts.append("Name of choice in label mode true or = " + _one(_v))
    # Variant control switch：选择量，按文档取值分支
    _v = _get(values, "Variant control switch")
    if _v is None:
        parts.append("Variant choices for simulation and code generation workflows = (sim)")
    elif _same(_v, "(sim)"):
        parts.append("Variant choices for simulation and code generation workflows = (sim)")
    elif _same(_v, "(codegen)"):
        parts.append("Variant choices for simulation and code generation workflows = (codegen)")
    else:
        parts.append("Variant choices for simulation and code generation workflows = " + _one(_v))
    # Variant control expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Variant control expression")
    if _v in (None, ''):
        parts.append("Condition expression that determines the active choice true or = false")
    else:
        parts.append("Condition expression that determines the active choice true or = " + _one(_v))
    # Condition (read-only)：要填值或数据，取实例值或占位符
    _v = _get(values, "Condition (read-only)")
    if _v not in (None, ''):
        parts.append("Condition expression in Simulink.VariantExpression object Read-only: N/A = " + _one(_v))
    # Label mode active choice：选择量，按文档取值分支
    _v = _get(values, "Label mode active choice")
    if _v is None:
        parts.append("Name of active choice in label mode true = (Subsystem)")
    elif _same(_v, "(Subsystem)"):
        parts.append("Name of active choice in label mode true = (Subsystem)")
    elif _same(_v, "false (Subsystem1)"):
        parts.append("Name of active choice in label mode true = false (Subsystem1)")
    else:
        parts.append("Name of active choice in label mode true = " + _one(_v))
    # Allow zero active variant controls：开关量，if/else 分支
    _v = _get(values, "Allow zero active variant controls")
    if _v is None:
        parts.append("Simulate model without active variant choice = off")
    elif _on(_v):
        parts.append("Simulate model without active variant choice = on")
    else:
        parts.append("Simulate model without active variant choice = off")
    # Output function call：开关量，if/else 分支
    _v = _get(values, "Output function call")
    if _v is None:
        parts.append("Receive and output function-call signals = off")
    elif _on(_v):
        parts.append("Receive and output function-call signals = on")
    else:
        parts.append("Receive and output function-call signals = off")
    # Show variant condition on block：开关量，if/else 分支
    _v = _get(values, "Show variant condition on block")
    if _v is None:
        parts.append("Annotate block ports = off")
    elif _on(_v):
        parts.append("Annotate block ports = on")
    else:
        parts.append("Annotate block ports = off")

