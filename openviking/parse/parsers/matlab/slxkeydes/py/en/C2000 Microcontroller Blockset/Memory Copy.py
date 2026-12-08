# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Memory Operations/Memory_Copy.md
"""块描述：Memory Copy（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Copy"
TITLE = "Memory Copy"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Memory Operations/Memory_Copy.md",
    "Motor Control Blockset/Signal Management/Memory_Copy.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Copy data from and to memory section"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Generated code for the Memory Copy block copies data from and to processor memory as configured by block parameters."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("src", "input", "Input data for copy operation scalar | vector"),
    ("&src", "input", "Address of input data for copy operation scalar | vector"),
    ("src ofs", "input", "Offset for data read during copy operation scalar | vector"),
    ("&dst", "input", "Address of output data for copy operation scalar | vector"),
    ("dst ofs", "input", "Offset for data written during copy operation scalar | vector"),
    ("dst", "output", "Output data for copy operation scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Copy from", "Copy from", "Input source for copy operation", "choice", "Input port"),
    ("Specify address source", "Specify address source", "Source of memory address for input data", "choice", "Specify via dialog"),
    ("Address", "Address", "Memory address of source data", "value", "hex2dec('00001000')"),
    ("Source code symbol", "Source code symbol", "Symbol in source code symbol table", "value", "myVariableSrc"),
    ("Data type", "Data type", "Data type of data being copied", "value", "uint8"),
    ("Data length", "Data length", "Number of data elements to copy", "value", "1"),
    ("Use offset when reading", "Use offset when reading", "Use offset when reading input", "toggle", "off"),
    ("Specify offset source", "Specify offset source", "Source of input offset", "choice", "Specify via dialog"),
    ("Offset", "Offset", "Number of values to skip before copying first value to destination", "value", "0"),
    ("Stride", "Stride", "Spacing for reading input", "value", "1"),
    ("Copy to", "Copy to", "Type of output destination for copy operation", "choice", "Output port"),
    ("Use offset when writing", "Use offset when writing", "Use offset when writing output", "toggle", "off"),
    ("Sample time", "Sample time", "Rate of memory copy", "value", "inf"),
    ("Set memory value at initialization", "Set memory value at initialization", "Set memory address during initialization", "toggle", "off"),
    ("Specify initialization value source", "Specify initialization value source", "Source of initialization value", "choice", "Specify constant value"),
    ("Initialization value (constant)", "Initialization value (constant)", "Constant initialization value", "value", "1"),
    ("Initialization value (source code symbol)", "Initialization value (source code symbol)", "Symbol in source code symbol table", "value", "myInitValueVariable"),
    ("Apply initialization value as mask", "Apply initialization value as mask", "Apply initialization value as mask", "toggle", "off"),
    ("Bitwise operator", "Bitwise operator", "Type of bitwise operation bitwise", "choice", "AND"),
    ("Set memory value at termination", "Set memory value at termination", "Copy memory during program termination", "toggle", "off"),
    ("Termination value", "Termination value", "Termination value", "value", "1"),
    ("Set memory value only at initialization/termination", "Set memory value only at initialization/termination", "Copy memory value during program initialization and termination only", "toggle", "off"),
    ("Insert custom code before memory write", "Insert custom code before memory write", "Insert custom code before memory write", "toggle", "off"),
    ("Insert custom code after memory write", "Insert custom code after memory write", "Custom code after memory write flag", "toggle", "off"),
    ("Custom code", "Custom code", "/ Custom Code Before Write/ or / Custom Code After", "value", "Write/"),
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
    # Copy from：选择量，按文档取值分支
    _v = _get(values, "Copy from")
    if _v is None:
        parts.append("Input source for copy operation = Input port")
    elif _same(_v, "Input port"):
        parts.append("Input source for copy operation = Input port")
    elif _same(_v, "Specified address"):
        parts.append("Input source for copy operation = Specified address")
    elif _same(_v, "Specified source code symbol"):
        parts.append("Input source for copy operation = Specified source code symbol")
    else:
        parts.append("Input source for copy operation = " + _one(_v))
    # Specify address source：选择量，按文档取值分支
    _v = _get(values, "Specify address source")
    if _v is None:
        parts.append("Source of memory address for input data = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of memory address for input data = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of memory address for input data = Input port")
    else:
        parts.append("Source of memory address for input data = " + _one(_v))
    # Address：要填值或数据，取实例值或占位符
    _v = _get(values, "Address")
    if _v in (None, ''):
        parts.append("Memory address of source data = hex2dec('00001000')")
    else:
        parts.append("Memory address of source data = " + _one(_v))
    # Source code symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Source code symbol")
    if _v in (None, ''):
        parts.append("Symbol in source code symbol table = myVariableSrc")
    else:
        parts.append("Symbol in source code symbol table = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Data type of data being copied = uint8")
    else:
        parts.append("Data type of data being copied = " + _one(_v))
    # Data length：要填值或数据，取实例值或占位符
    _v = _get(values, "Data length")
    if _v in (None, ''):
        parts.append("Number of data elements to copy = 1")
    else:
        parts.append("Number of data elements to copy = " + _one(_v))
    # Use offset when reading：开关量，if/else 分支
    _v = _get(values, "Use offset when reading")
    if _v is None:
        parts.append("Use offset when reading input = off")
    elif _on(_v):
        parts.append("Use offset when reading input = on")
    else:
        parts.append("Use offset when reading input = off")
    # Specify offset source：选择量，按文档取值分支
    _v = _get(values, "Specify offset source")
    if _v is None:
        parts.append("Source of input offset = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of input offset = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of input offset = Input port")
    else:
        parts.append("Source of input offset = " + _one(_v))
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("Number of values to skip before copying first value to destination = 0")
    else:
        parts.append("Number of values to skip before copying first value to destination = " + _one(_v))
    # Stride：要填值或数据，取实例值或占位符
    _v = _get(values, "Stride")
    if _v in (None, ''):
        parts.append("Spacing for reading input = 1")
    else:
        parts.append("Spacing for reading input = " + _one(_v))
    # Copy to：选择量，按文档取值分支
    _v = _get(values, "Copy to")
    if _v is None:
        parts.append("Type of output destination for copy operation = Output port")
    elif _same(_v, "Output port"):
        parts.append("Type of output destination for copy operation = Output port")
    elif _same(_v, "Specified address"):
        parts.append("Type of output destination for copy operation = Specified address")
    elif _same(_v, "Specified destination code symbol"):
        parts.append("Type of output destination for copy operation = Specified destination code symbol")
    else:
        parts.append("Type of output destination for copy operation = " + _one(_v))
    # Use offset when writing：开关量，if/else 分支
    _v = _get(values, "Use offset when writing")
    if _v is None:
        parts.append("Use offset when writing output = off")
    elif _on(_v):
        parts.append("Use offset when writing output = on")
    else:
        parts.append("Use offset when writing output = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Rate of memory copy = inf")
    else:
        parts.append("Rate of memory copy = " + _one(_v))
    # Set memory value at initialization：开关量，if/else 分支
    _v = _get(values, "Set memory value at initialization")
    if _v is None:
        parts.append("Set memory address during initialization = off")
    elif _on(_v):
        parts.append("Set memory address during initialization = on")
    else:
        parts.append("Set memory address during initialization = off")
    # Specify initialization value source：选择量，按文档取值分支
    _v = _get(values, "Specify initialization value source")
    if _v is None:
        parts.append("Source of initialization value = Specify constant value")
    elif _same(_v, "Specify constant value"):
        parts.append("Source of initialization value = Specify constant value")
    elif _same(_v, "Specify source code symbol"):
        parts.append("Source of initialization value = Specify source code symbol")
    else:
        parts.append("Source of initialization value = " + _one(_v))
    # Initialization value (constant)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization value (constant)")
    if _v in (None, ''):
        parts.append("Constant initialization value = 1")
    else:
        parts.append("Constant initialization value = " + _one(_v))
    # Initialization value (source code symbol)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization value (source code symbol)")
    if _v in (None, ''):
        parts.append("Symbol in source code symbol table = myInitValueVariable")
    else:
        parts.append("Symbol in source code symbol table = " + _one(_v))
    # Apply initialization value as mask：开关量，if/else 分支
    _v = _get(values, "Apply initialization value as mask")
    if _v is None:
        parts.append("Apply initialization value as mask = off")
    elif _on(_v):
        parts.append("Apply initialization value as mask = on")
    else:
        parts.append("Apply initialization value as mask = off")
    # Bitwise operator：选择量，按文档取值分支
    _v = _get(values, "Bitwise operator")
    if _v is None:
        parts.append("Type of bitwise operation bitwise = AND")
    elif _same(_v, "AND"):
        parts.append("Type of bitwise operation bitwise = AND")
    elif _same(_v, "bitwise OR"):
        parts.append("Type of bitwise operation bitwise = bitwise OR")
    elif _same(_v, "bitwise exclusive OR"):
        parts.append("Type of bitwise operation bitwise = bitwise exclusive OR")
    elif _same(_v, "left shift"):
        parts.append("Type of bitwise operation bitwise = left shift")
    elif _same(_v, "right shift"):
        parts.append("Type of bitwise operation bitwise = right shift")
    else:
        parts.append("Type of bitwise operation bitwise = " + _one(_v))
    # Set memory value at termination：开关量，if/else 分支
    _v = _get(values, "Set memory value at termination")
    if _v is None:
        parts.append("Copy memory during program termination = off")
    elif _on(_v):
        parts.append("Copy memory during program termination = on")
    else:
        parts.append("Copy memory during program termination = off")
    # Termination value：要填值或数据，取实例值或占位符
    _v = _get(values, "Termination value")
    if _v in (None, ''):
        parts.append("Termination value = 1")
    else:
        parts.append("Termination value = " + _one(_v))
    # Set memory value only at initialization/termination：开关量，if/else 分支
    _v = _get(values, "Set memory value only at initialization/termination")
    if _v is None:
        parts.append("Copy memory value during program initialization and termination only = off")
    elif _on(_v):
        parts.append("Copy memory value during program initialization and termination only = on")
    else:
        parts.append("Copy memory value during program initialization and termination only = off")
    # Insert custom code before memory write：开关量，if/else 分支
    _v = _get(values, "Insert custom code before memory write")
    if _v is None:
        parts.append("Insert custom code before memory write = off")
    elif _on(_v):
        parts.append("Insert custom code before memory write = on")
    else:
        parts.append("Insert custom code before memory write = off")
    # Insert custom code after memory write：开关量，if/else 分支
    _v = _get(values, "Insert custom code after memory write")
    if _v is None:
        parts.append("Custom code after memory write flag = off")
    elif _on(_v):
        parts.append("Custom code after memory write flag = on")
    else:
        parts.append("Custom code after memory write flag = off")
    # Custom code：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom code")
    if _v in (None, ''):
        parts.append("/ Custom Code Before Write/ or / Custom Code After = Write/")
    else:
        parts.append("/ Custom Code Before Write/ or / Custom Code After = " + _one(_v))

