# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Memory Operations/Memory_Copy.md
"""块描述：Memory Copy（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Copy"
TITLE = "Memory Copy"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Memory Operations/Memory_Copy.md",
    "Motor Control Blockset/Signal Management/Memory_Copy.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从内存段复制数据以及复制数据到内存段"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Memory Copy 模块的生成代码按照模块参数的配置，从处理器内存复制数据以及将数据复制到处理器内存。当您使用此模块将单个数据元素从源复制到目标时，该模块会使用源数据类型从源复制该元素，然后将该数据元素转换为指定的目标数据类型。 在模型中包含所需数量的 Memory Copy 模块实例，以操作目标处理器上的内存。该模块的每个实例处理作为输入提供给该模块的一个变量、一个地址或一组地址。 使用模块参数指定内存复制的源和目标。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("src", "input", "复制操作的输入数据 scalar | vector"),
    ("&src", "input", "复制操作输入数据的地址 scalar | vector"),
    ("src ofs", "input", "复制操作期间读取数据的偏移 scalar | vector"),
    ("&dst", "input", "复制操作输出数据的地址 scalar | vector"),
    ("dst ofs", "input", "复制操作期间写入数据的偏移量 scalar | vector"),
    ("dst", "output", "复制操作的输出数据 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Copy from", "Copy from", "复制操作的输入源", "choice", "Input port"),
    ("Specify address source", "Specify address source", "输入数据的内存地址来源", "choice", "Specify via dialog"),
    ("Address", "Address", "源数据的内存地址", "value", "hex2dec('00001000')"),
    ("Source code symbol", "Source code symbol", "源代码符号表中的符号", "value", "myVariableSrc"),
    ("Data type", "Data type", "要复制的数据的数据类型", "value", "uint8"),
    ("Data length", "Data length", "要复制的数据元素数", "value", "1"),
    ("Use offset when reading", "Use offset when reading", "读取输入时使用偏移量", "toggle", "off"),
    ("Specify offset source", "Specify offset source", "输入偏移量的来源", "choice", "Specify via dialog"),
    ("Offset", "Offset", "在将第一个值复制到目标之前要跳过的值数", "value", "0"),
    ("Stride", "Stride", "读取输入的间距", "value", "1"),
    ("Copy to", "Copy to", "复制操作的输出目标类型", "choice", "Output port"),
    ("Use offset when writing", "Use offset when writing", "写入输出时使用偏移量", "toggle", "off"),
    ("Sample time", "Sample time", "内存复制的速率", "value", "inf"),
    ("Set memory value at initialization", "Set memory value at initialization", "在初始化期间设置内存地址", "toggle", "off"),
    ("Specify initialization value source", "Specify initialization value source", "初始化值的来源", "choice", "Specify constant value"),
    ("Initialization value (constant)", "Initialization value (constant)", "常量初始化值", "value", "1"),
    ("Initialization value (source code symbol)", "Initialization value (source code symbol)", "源代码符号表中的符号", "value", "myInitValueVariable"),
    ("Apply initialization value as mask", "Apply initialization value as mask", "将初始化值用作掩码", "toggle", "off"),
    ("Bitwise operator", "Bitwise operator", "按位运算的类型 bitwise", "choice", "AND"),
    ("Set memory value at termination", "Set memory value at termination", "在程序终止期间复制内存", "toggle", "off"),
    ("Termination value", "Termination value", "终止值", "value", "1"),
    ("Set memory value only at initialization/termination", "Set memory value only at initialization/termination", "仅在程序初始化和终止期间复制内存值", "toggle", "off"),
    ("Insert custom code before memory write", "Insert custom code before memory write", "在内存写入前插入自定义代码", "toggle", "off"),
    ("Insert custom code after memory write", "Insert custom code after memory write", "内存写入后自定义代码标志", "toggle", "off"),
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
        parts.append("复制操作的输入源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("复制操作的输入源 = Input port")
    elif _same(_v, "Specified address"):
        parts.append("复制操作的输入源 = Specified address")
    elif _same(_v, "Specified source code symbol"):
        parts.append("复制操作的输入源 = Specified source code symbol")
    else:
        parts.append("复制操作的输入源 = " + _one(_v))
    # Specify address source：选择量，按文档取值分支
    _v = _get(values, "Specify address source")
    if _v is None:
        parts.append("输入数据的内存地址来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("输入数据的内存地址来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("输入数据的内存地址来源 = Input port")
    else:
        parts.append("输入数据的内存地址来源 = " + _one(_v))
    # Address：要填值或数据，取实例值或占位符
    _v = _get(values, "Address")
    if _v in (None, ''):
        parts.append("源数据的内存地址 = hex2dec('00001000')")
    else:
        parts.append("源数据的内存地址 = " + _one(_v))
    # Source code symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Source code symbol")
    if _v in (None, ''):
        parts.append("源代码符号表中的符号 = myVariableSrc")
    else:
        parts.append("源代码符号表中的符号 = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("要复制的数据的数据类型 = uint8")
    else:
        parts.append("要复制的数据的数据类型 = " + _one(_v))
    # Data length：要填值或数据，取实例值或占位符
    _v = _get(values, "Data length")
    if _v in (None, ''):
        parts.append("要复制的数据元素数 = 1")
    else:
        parts.append("要复制的数据元素数 = " + _one(_v))
    # Use offset when reading：开关量，if/else 分支
    _v = _get(values, "Use offset when reading")
    if _v is None:
        parts.append("读取输入时使用偏移量 = 关")
    elif _on(_v):
        parts.append("读取输入时使用偏移量 = 开")
    else:
        parts.append("读取输入时使用偏移量 = 关")
    # Specify offset source：选择量，按文档取值分支
    _v = _get(values, "Specify offset source")
    if _v is None:
        parts.append("输入偏移量的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("输入偏移量的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("输入偏移量的来源 = Input port")
    else:
        parts.append("输入偏移量的来源 = " + _one(_v))
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("在将第一个值复制到目标之前要跳过的值数 = 0")
    else:
        parts.append("在将第一个值复制到目标之前要跳过的值数 = " + _one(_v))
    # Stride：要填值或数据，取实例值或占位符
    _v = _get(values, "Stride")
    if _v in (None, ''):
        parts.append("读取输入的间距 = 1")
    else:
        parts.append("读取输入的间距 = " + _one(_v))
    # Copy to：选择量，按文档取值分支
    _v = _get(values, "Copy to")
    if _v is None:
        parts.append("复制操作的输出目标类型 = Output port")
    elif _same(_v, "Output port"):
        parts.append("复制操作的输出目标类型 = Output port")
    elif _same(_v, "Specified address"):
        parts.append("复制操作的输出目标类型 = Specified address")
    elif _same(_v, "Specified destination code symbol"):
        parts.append("复制操作的输出目标类型 = Specified destination code symbol")
    else:
        parts.append("复制操作的输出目标类型 = " + _one(_v))
    # Use offset when writing：开关量，if/else 分支
    _v = _get(values, "Use offset when writing")
    if _v is None:
        parts.append("写入输出时使用偏移量 = 关")
    elif _on(_v):
        parts.append("写入输出时使用偏移量 = 开")
    else:
        parts.append("写入输出时使用偏移量 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("内存复制的速率 = inf")
    else:
        parts.append("内存复制的速率 = " + _one(_v))
    # Set memory value at initialization：开关量，if/else 分支
    _v = _get(values, "Set memory value at initialization")
    if _v is None:
        parts.append("在初始化期间设置内存地址 = 关")
    elif _on(_v):
        parts.append("在初始化期间设置内存地址 = 开")
    else:
        parts.append("在初始化期间设置内存地址 = 关")
    # Specify initialization value source：选择量，按文档取值分支
    _v = _get(values, "Specify initialization value source")
    if _v is None:
        parts.append("初始化值的来源 = Specify constant value")
    elif _same(_v, "Specify constant value"):
        parts.append("初始化值的来源 = Specify constant value")
    elif _same(_v, "Specify source code symbol"):
        parts.append("初始化值的来源 = Specify source code symbol")
    else:
        parts.append("初始化值的来源 = " + _one(_v))
    # Initialization value (constant)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization value (constant)")
    if _v in (None, ''):
        parts.append("常量初始化值 = 1")
    else:
        parts.append("常量初始化值 = " + _one(_v))
    # Initialization value (source code symbol)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization value (source code symbol)")
    if _v in (None, ''):
        parts.append("源代码符号表中的符号 = myInitValueVariable")
    else:
        parts.append("源代码符号表中的符号 = " + _one(_v))
    # Apply initialization value as mask：开关量，if/else 分支
    _v = _get(values, "Apply initialization value as mask")
    if _v is None:
        parts.append("将初始化值用作掩码 = 关")
    elif _on(_v):
        parts.append("将初始化值用作掩码 = 开")
    else:
        parts.append("将初始化值用作掩码 = 关")
    # Bitwise operator：选择量，按文档取值分支
    _v = _get(values, "Bitwise operator")
    if _v is None:
        parts.append("按位运算的类型 bitwise = AND")
    elif _same(_v, "AND"):
        parts.append("按位运算的类型 bitwise = AND")
    elif _same(_v, "bitwise OR"):
        parts.append("按位运算的类型 bitwise = bitwise OR")
    elif _same(_v, "bitwise exclusive OR"):
        parts.append("按位运算的类型 bitwise = bitwise exclusive OR")
    elif _same(_v, "left shift"):
        parts.append("按位运算的类型 bitwise = left shift")
    elif _same(_v, "right shift"):
        parts.append("按位运算的类型 bitwise = right shift")
    else:
        parts.append("按位运算的类型 bitwise = " + _one(_v))
    # Set memory value at termination：开关量，if/else 分支
    _v = _get(values, "Set memory value at termination")
    if _v is None:
        parts.append("在程序终止期间复制内存 = 关")
    elif _on(_v):
        parts.append("在程序终止期间复制内存 = 开")
    else:
        parts.append("在程序终止期间复制内存 = 关")
    # Termination value：要填值或数据，取实例值或占位符
    _v = _get(values, "Termination value")
    if _v in (None, ''):
        parts.append("终止值 = 1")
    else:
        parts.append("终止值 = " + _one(_v))
    # Set memory value only at initialization/termination：开关量，if/else 分支
    _v = _get(values, "Set memory value only at initialization/termination")
    if _v is None:
        parts.append("仅在程序初始化和终止期间复制内存值 = 关")
    elif _on(_v):
        parts.append("仅在程序初始化和终止期间复制内存值 = 开")
    else:
        parts.append("仅在程序初始化和终止期间复制内存值 = 关")
    # Insert custom code before memory write：开关量，if/else 分支
    _v = _get(values, "Insert custom code before memory write")
    if _v is None:
        parts.append("在内存写入前插入自定义代码 = 关")
    elif _on(_v):
        parts.append("在内存写入前插入自定义代码 = 开")
    else:
        parts.append("在内存写入前插入自定义代码 = 关")
    # Insert custom code after memory write：开关量，if/else 分支
    _v = _get(values, "Insert custom code after memory write")
    if _v is None:
        parts.append("内存写入后自定义代码标志 = 关")
    elif _on(_v):
        parts.append("内存写入后自定义代码标志 = 开")
    else:
        parts.append("内存写入后自定义代码标志 = 关")
    # Custom code：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom code")
    if _v in (None, ''):
        parts.append("/ Custom Code Before Write/ or / Custom Code After = Write/")
    else:
        parts.append("/ Custom Code Before Write/ or / Custom Code After = " + _one(_v))

