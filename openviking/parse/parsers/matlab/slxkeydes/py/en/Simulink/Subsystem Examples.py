# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Ports & Subsystems/Subsystem_Examples.md
"""块描述：Subsystem Examples（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Subsystem Examples"
TITLE = "Subsystem Examples"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Ports & Subsystems/Subsystem_Examples.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Group blocks to create model hierarchy"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "A Subsystem block contains a subset of blocks within a model or system. The Subsystem block can represent a virtual subsystem or a nonvirtual subsystem. Virtual subsystems help visually organize a block。 diagram."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Signal input to subsystem scalar | vector | matrix | array | bus"),
    ("reinit", "input", "Control signal for subsystem reinitialize event scalar"),
    ("Out", "output", "Signal output from subsystem scalar | vector | matrix | array | bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Read/Write permissions", "Read/Write permissions", "Levels of access to contents of subsystem", "choice", "ReadWrite"),
    ("Name of error callback function", "Name of error callback function", "Name of function to be called if error occurs no default", "value", None),
    ("Permit hierarchical resolution", "Permit hierarchical resolution", "Resolution for workspace variable names", "choice", "All"),
    ("Treat as atomic unit", "Treat as atomic unit", "Option to execute subsystem as one unit", "toggle", "off"),
    ("Show subsystem reinitialize ports", "Show subsystem reinitialize ports", "Option to display reinitialize event ports", "toggle", "off"),
    ("Minimize algebraic loop occurrences", "Minimize algebraic loop occurrences", "Option to eliminate artificial algebraic loops", "toggle", "off"),
    ("Schedule as", "Schedule as", "Type of scheduling", "choice", "Sample time"),
    ("Partition name", "Partition name", "Name of partition no default", "value", None),
    ("Sample time", "Sample time", "Time interval", "choice", "-1"),
    ("Treat as grouped when propagating variant conditions", "Treat as grouped when propagating variant conditions", "Option to treat subsystem as unit when propagating variant conditions", "toggle", "on"),
    ("Function packaging", "Function packaging", "Code format", "choice", "Auto"),
    ("Function name options", "Function name options", "How to name generated function", "choice", "Auto"),
    ("Function name", "Function name", "Name of function for subsystem code no default", "value", None),
    ("File name options", "File name options", "How to name generated file", "choice", "Auto"),
    ("File name (no extension)", "File name (no extension)", "Name of generated file no default", "value", None),
    ("Function interface", "Function interface", "How to use arguments with generated function", "choice", "void_void"),
    ("Function with separate data", "Function with separate data", "Control code generation for subsystem", "toggle", "off"),
    ("Memory section for initialize/terminate functions", "Memory section for initialize/terminate functions", "How to apply memory sections", "choice", "Inherit from model"),
    ("Memory section for execution functions", "Memory section for execution functions", "How to apply memory sections", "choice", "Inherit from model"),
    ("Memory section for constants", "Memory section for constants", "How to apply memory sections", "choice", "Inherit from model"),
    ("Memory section for internal data", "Memory section for internal data", "How to apply memory sections", "choice", "Inherit from model"),
    ("Memory section for parameters", "Memory section for parameters", "How to apply memory sections", "choice", "Inherit from model"),
    ("Subsystem file name", "Subsystem file name", "Filename of referenced subsystem no default", "value", None),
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
    # Read/Write permissions：选择量，按文档取值分支
    _v = _get(values, "Read/Write permissions")
    if _v is None:
        parts.append("Levels of access to contents of subsystem = ReadWrite")
    elif _same(_v, "ReadWrite"):
        parts.append("Levels of access to contents of subsystem = ReadWrite")
    elif _same(_v, "ReadOnly"):
        parts.append("Levels of access to contents of subsystem = ReadOnly")
    elif _same(_v, "NoReadOrWrite"):
        parts.append("Levels of access to contents of subsystem = NoReadOrWrite")
    else:
        parts.append("Levels of access to contents of subsystem = " + _one(_v))
    # Name of error callback function：要填值或数据，取实例值或占位符
    _v = _get(values, "Name of error callback function")
    if _v not in (None, ''):
        parts.append("Name of function to be called if error occurs no default = " + _one(_v))
    # Permit hierarchical resolution：选择量，按文档取值分支
    _v = _get(values, "Permit hierarchical resolution")
    if _v is None:
        parts.append("Resolution for workspace variable names = All")
    elif _same(_v, "All"):
        parts.append("Resolution for workspace variable names = All")
    elif _same(_v, "ExplicitOnly"):
        parts.append("Resolution for workspace variable names = ExplicitOnly")
    elif _same(_v, "None"):
        parts.append("Resolution for workspace variable names = None")
    else:
        parts.append("Resolution for workspace variable names = " + _one(_v))
    # Treat as atomic unit：开关量，if/else 分支
    _v = _get(values, "Treat as atomic unit")
    if _v is None:
        parts.append("Option to execute subsystem as one unit = off")
    elif _on(_v):
        parts.append("Option to execute subsystem as one unit = on")
    else:
        parts.append("Option to execute subsystem as one unit = off")
    # Show subsystem reinitialize ports：开关量，if/else 分支
    _v = _get(values, "Show subsystem reinitialize ports")
    if _v is None:
        parts.append("Option to display reinitialize event ports = off")
    elif _on(_v):
        parts.append("Option to display reinitialize event ports = on")
    else:
        parts.append("Option to display reinitialize event ports = off")
    # Minimize algebraic loop occurrences：开关量，if/else 分支
    _v = _get(values, "Minimize algebraic loop occurrences")
    if _v is None:
        parts.append("Option to eliminate artificial algebraic loops = off")
    elif _on(_v):
        parts.append("Option to eliminate artificial algebraic loops = on")
    else:
        parts.append("Option to eliminate artificial algebraic loops = off")
    # Schedule as：选择量，按文档取值分支
    _v = _get(values, "Schedule as")
    if _v is None:
        parts.append("Type of scheduling = Sample time")
    elif _same(_v, "Sample time"):
        parts.append("Type of scheduling = Sample time")
    elif _same(_v, "Periodic partition"):
        parts.append("Type of scheduling = Periodic partition")
    elif _same(_v, "Aperiodic partition"):
        parts.append("Type of scheduling = Aperiodic partition")
    else:
        parts.append("Type of scheduling = " + _one(_v))
    # Partition name：要填值或数据，取实例值或占位符
    _v = _get(values, "Partition name")
    if _v not in (None, ''):
        parts.append("Name of partition no default = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("Time interval = -1")
    elif _same(_v, "-1"):
        parts.append("Time interval = -1")
    elif _same(_v, "[Ts 0]"):
        parts.append("Time interval = [Ts 0]")
    else:
        parts.append("Time interval = " + _one(_v))
    # Treat as grouped when propagating variant conditions：开关量，if/else 分支
    _v = _get(values, "Treat as grouped when propagating variant conditions")
    if _v is None:
        parts.append("Option to treat subsystem as unit when propagating variant conditions = on")
    elif _on(_v):
        parts.append("Option to treat subsystem as unit when propagating variant conditions = on")
    else:
        parts.append("Option to treat subsystem as unit when propagating variant conditions = off")
    # Function packaging：选择量，按文档取值分支
    _v = _get(values, "Function packaging")
    if _v is None:
        parts.append("Code format = Auto")
    elif _same(_v, "Auto"):
        parts.append("Code format = Auto")
    elif _same(_v, "Inline"):
        parts.append("Code format = Inline")
    elif _same(_v, "Nonreusable function"):
        parts.append("Code format = Nonreusable function")
    elif _same(_v, "Reusable function"):
        parts.append("Code format = Reusable function")
    else:
        parts.append("Code format = " + _one(_v))
    # Function name options：选择量，按文档取值分支
    _v = _get(values, "Function name options")
    if _v is None:
        parts.append("How to name generated function = Auto")
    elif _same(_v, "Auto"):
        parts.append("How to name generated function = Auto")
    elif _same(_v, "Use subsystem name"):
        parts.append("How to name generated function = Use subsystem name")
    elif _same(_v, "User specified"):
        parts.append("How to name generated function = User specified")
    else:
        parts.append("How to name generated function = " + _one(_v))
    # Function name：要填值或数据，取实例值或占位符
    _v = _get(values, "Function name")
    if _v not in (None, ''):
        parts.append("Name of function for subsystem code no default = " + _one(_v))
    # File name options：选择量，按文档取值分支
    _v = _get(values, "File name options")
    if _v is None:
        parts.append("How to name generated file = Auto")
    elif _same(_v, "Auto"):
        parts.append("How to name generated file = Auto")
    elif _same(_v, "Use subsystem name"):
        parts.append("How to name generated file = Use subsystem name")
    elif _same(_v, "Use function name"):
        parts.append("How to name generated file = Use function name")
    elif _same(_v, "User specified"):
        parts.append("How to name generated file = User specified")
    else:
        parts.append("How to name generated file = " + _one(_v))
    # File name (no extension)：要填值或数据，取实例值或占位符
    _v = _get(values, "File name (no extension)")
    if _v not in (None, ''):
        parts.append("Name of generated file no default = " + _one(_v))
    # Function interface：选择量，按文档取值分支
    _v = _get(values, "Function interface")
    if _v is None:
        parts.append("How to use arguments with generated function = void_void")
    elif _same(_v, "void_void"):
        parts.append("How to use arguments with generated function = void_void")
    elif _same(_v, "Allow arguments (Optimized)"):
        parts.append("How to use arguments with generated function = Allow arguments (Optimized)")
    elif _same(_v, "Allow arguments (Match graphical interface)"):
        parts.append("How to use arguments with generated function = Allow arguments (Match graphical interface)")
    else:
        parts.append("How to use arguments with generated function = " + _one(_v))
    # Function with separate data：开关量，if/else 分支
    _v = _get(values, "Function with separate data")
    if _v is None:
        parts.append("Control code generation for subsystem = off")
    elif _on(_v):
        parts.append("Control code generation for subsystem = on")
    else:
        parts.append("Control code generation for subsystem = off")
    # Memory section for initialize/terminate functions：选择量，按文档取值分支
    _v = _get(values, "Memory section for initialize/terminate functions")
    if _v is None:
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Inherit from model"):
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Default"):
        parts.append("How to apply memory sections = Default")
    elif _same(_v, "model memory section"):
        parts.append("How to apply memory sections = model memory section")
    else:
        parts.append("How to apply memory sections = " + _one(_v))
    # Memory section for execution functions：选择量，按文档取值分支
    _v = _get(values, "Memory section for execution functions")
    if _v is None:
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Inherit from model"):
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Default"):
        parts.append("How to apply memory sections = Default")
    elif _same(_v, "model memory section"):
        parts.append("How to apply memory sections = model memory section")
    else:
        parts.append("How to apply memory sections = " + _one(_v))
    # Memory section for constants：选择量，按文档取值分支
    _v = _get(values, "Memory section for constants")
    if _v is None:
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Inherit from model"):
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Default"):
        parts.append("How to apply memory sections = Default")
    elif _same(_v, "model memory section"):
        parts.append("How to apply memory sections = model memory section")
    else:
        parts.append("How to apply memory sections = " + _one(_v))
    # Memory section for internal data：选择量，按文档取值分支
    _v = _get(values, "Memory section for internal data")
    if _v is None:
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Inherit from model"):
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Default"):
        parts.append("How to apply memory sections = Default")
    elif _same(_v, "model memory section"):
        parts.append("How to apply memory sections = model memory section")
    else:
        parts.append("How to apply memory sections = " + _one(_v))
    # Memory section for parameters：选择量，按文档取值分支
    _v = _get(values, "Memory section for parameters")
    if _v is None:
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Inherit from model"):
        parts.append("How to apply memory sections = Inherit from model")
    elif _same(_v, "Default"):
        parts.append("How to apply memory sections = Default")
    elif _same(_v, "model memory section"):
        parts.append("How to apply memory sections = model memory section")
    else:
        parts.append("How to apply memory sections = " + _one(_v))
    # Subsystem file name：要填值或数据，取实例值或占位符
    _v = _get(values, "Subsystem file name")
    if _v not in (None, ''):
        parts.append("Filename of referenced subsystem no default = " + _one(_v))

