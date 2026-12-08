# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/User-Defined Functions/C_Function.md
"""块描述：CFunction（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CFunction"
TITLE = "C Function"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/User-Defined Functions/C_Function.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Integrate and call external C/C++ code from a Simulink model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The C Function block integrates and calls external C/C++ code from a Simulink® model. Use this block to define external code and customize the integration of your code by preprocessing or postprocessing the data."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input port scalar | vector | matrix"),
    ("Port_1", "output", "Output port scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Configure custom code settings", "Configure custom code settings", "Option to specify custom code location button", "action", None),
    ("Port and Parameter Symbols", "Port and Parameter Symbols", "Symbols and symbol properties table", "value", None),
    ("Sample time", "Sample time", "Sample period", "value", "-1"),
    ("Block specified custom code supports multiple instances", "Block specified custom code supports multiple instances", "Option to specify the same custom code locally in multiple C Function blocks", "toggle", "off"),
    ("Output", "Output", "Output code no default", "value", None),
    ("Start", "Start", "Initialization code no default", "value", None),
    ("Initialize Conditions", "Initialize Conditions", "Reinitialization code no default", "value", None),
    ("Terminate", "Terminate", "Termination code no default", "value", None),
    ("Headers", "Headers", "Locally specify header files for custom code no default", "value", None),
    ("Sources", "Sources", "Locally specify source files for the custom code no default", "value", None),
    ("Libraries", "Libraries", "Locally specify a list of static or shared libraries no default", "value", None),
    ("Search Directories", "Search Directories", "Locally specify directories containing header and source files for custom code no default", "value", None),
    ("Defines", "Defines", "Locally specify preprocessor macro definition to be added to the compiler command line no default", "value", None),
    ("Compiler Flags", "Compiler Flags", "Locally specify additional flags to be added to the compiler command line no default", "value", None),
    ("Linker Flags", "Linker Flags", "Locally specify additional flags to be added to the linker command line no default", "value", None),
    ("Use same code as simulation", "Use same code as simulation", "Option to use same or different codes for simulation and code generation", "toggle", "on"),
    ("Generate code as - is (optimizations off)", "Generate code as - is (optimizations off)", "Option to allow parsing for code generation code", "toggle", "on"),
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
    # Configure custom code settings：按钮型，只有帮助说明
    parts.append("Option to specify custom code location")
    # Port and Parameter Symbols：要填值或数据，取实例值或占位符
    _v = _get(values, "Port and Parameter Symbols")
    if _v not in (None, ''):
        parts.append("Symbols and symbol properties table = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample period = -1")
    else:
        parts.append("Sample period = " + _one(_v))
    # Block specified custom code supports multiple instances：开关量，if/else 分支
    _v = _get(values, "Block specified custom code supports multiple instances")
    if _v is None:
        parts.append("Option to specify the same custom code locally in multiple C Function blocks = off")
    elif _on(_v):
        parts.append("Option to specify the same custom code locally in multiple C Function blocks = on")
    else:
        parts.append("Option to specify the same custom code locally in multiple C Function blocks = off")
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v not in (None, ''):
        parts.append("Output code no default = " + _one(_v))
    # Start：要填值或数据，取实例值或占位符
    _v = _get(values, "Start")
    if _v not in (None, ''):
        parts.append("Initialization code no default = " + _one(_v))
    # Initialize Conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialize Conditions")
    if _v not in (None, ''):
        parts.append("Reinitialization code no default = " + _one(_v))
    # Terminate：要填值或数据，取实例值或占位符
    _v = _get(values, "Terminate")
    if _v not in (None, ''):
        parts.append("Termination code no default = " + _one(_v))
    # Headers：要填值或数据，取实例值或占位符
    _v = _get(values, "Headers")
    if _v not in (None, ''):
        parts.append("Locally specify header files for custom code no default = " + _one(_v))
    # Sources：要填值或数据，取实例值或占位符
    _v = _get(values, "Sources")
    if _v not in (None, ''):
        parts.append("Locally specify source files for the custom code no default = " + _one(_v))
    # Libraries：要填值或数据，取实例值或占位符
    _v = _get(values, "Libraries")
    if _v not in (None, ''):
        parts.append("Locally specify a list of static or shared libraries no default = " + _one(_v))
    # Search Directories：要填值或数据，取实例值或占位符
    _v = _get(values, "Search Directories")
    if _v not in (None, ''):
        parts.append("Locally specify directories containing header and source files for custom code no default = " + _one(_v))
    # Defines：要填值或数据，取实例值或占位符
    _v = _get(values, "Defines")
    if _v not in (None, ''):
        parts.append("Locally specify preprocessor macro definition to be added to the compiler command line no default = " + _one(_v))
    # Compiler Flags：要填值或数据，取实例值或占位符
    _v = _get(values, "Compiler Flags")
    if _v not in (None, ''):
        parts.append("Locally specify additional flags to be added to the compiler command line no default = " + _one(_v))
    # Linker Flags：要填值或数据，取实例值或占位符
    _v = _get(values, "Linker Flags")
    if _v not in (None, ''):
        parts.append("Locally specify additional flags to be added to the linker command line no default = " + _one(_v))
    # Use same code as simulation：开关量，if/else 分支
    _v = _get(values, "Use same code as simulation")
    if _v is None:
        parts.append("Option to use same or different codes for simulation and code generation = on")
    elif _on(_v):
        parts.append("Option to use same or different codes for simulation and code generation = on")
    else:
        parts.append("Option to use same or different codes for simulation and code generation = off")
    # Generate code as - is (optimizations off)：开关量，if/else 分支
    _v = _get(values, "Generate code as - is (optimizations off)")
    if _v is None:
        parts.append("Option to allow parsing for code generation code = on")
    elif _on(_v):
        parts.append("Option to allow parsing for code generation code = on")
    else:
        parts.append("Option to allow parsing for code generation code = off")

