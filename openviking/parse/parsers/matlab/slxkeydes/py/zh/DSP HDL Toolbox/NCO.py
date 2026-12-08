# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Signal Operations/NCO.md
"""块描述：NCO（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NCO"
TITLE = "NCO"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Signal Operations/NCO.md",
    "DSP HDL Toolbox/Sources/NCO.md",
    "DSP System Toolbox/Signal Operations/NCO.md",
    "DSP System Toolbox/Sources/NCO.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成实数或复数正弦信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "NCO 模块生成实数或复数正弦信号，同时提供硬件友好的控制信号。 数控振荡器 (NCO) 累加相位增量，并将累加器的量化输出用作包含正弦波值的查找表的索引。定点累加器和量化器数据类型的回绕提供正弦波的周期性，而量化可减小给定频率分辨率所需的表大小。 有关如何使用 NCO 模块生成正弦波的示例，请参阅 Generate Sine Wave。有关配置和实现的详细信息，请参阅 Algorithms 部分。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("inc", "input", "相位增量 scalar integer"),
    ("offset", "input", "相位偏移 scalar integer"),
    ("dither", "input", "抖动 integer | column vector of integers"),
    ("valid", "input", "启用 NCO 操作的控制信号 scalar"),
    ("reset accum", "input", "重置累加器 scalar"),
    ("sin, cos, exp", "output", "生成的波形 scalar | column vector"),
    ("phase", "output", "NCO 的当前相位 scalar | column vector"),
    ("valid", "output", "指示输出数据的有效性 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Phase increment source", "Phase increment source", "相位增量的来源", "choice", "Input port"),
    ("Phase increment", "Phase increment", "生成波形的相位增量", "value", "100"),
    ("Phase offset source", "Phase offset source", "相位偏移的来源", "choice", "Input port"),
    ("Phase offset", "Phase offset", "生成波形的相位偏移", "value", "0"),
    ("Dither source", "Dither source", "抖动位数的来源", "choice", "Property"),
    ("Number of dither bits", "Number of dither bits", "用于表示抖动的位数", "value", "4"),
    ("Samples per frame", "Samples per frame", "基于帧的输入和输出的向量大小", "value", "1"),
    ("Enable look up table compression method", "Enable look up table compression method", "压缩查找表", "toggle", "off"),
    ("Enable accumulator reset input port", "Enable accumulator reset input port", "启用复位控制信号", "toggle", "off"),
    ("Type of output signal", "Type of output signal", "输出波形格式", "choice", "Sine"),
    ("Enable phase port", "Enable phase port", "输出当前相位", "toggle", "off"),
    ("Rounding Mode", "Rounding Mode", "定点运算的舍入模式 Floor", "value", None),
    ("Overflow mode", "Overflow mode", "定点运算的溢出模式 Wrap", "value", None),
    ("Accumulator Data Type", "Accumulator Data Type", "累加器数据类型 Binary point scaling", "value", None),
    ("Accumulator Signed", "Accumulator Signed", "累加器数据格式为有符号或无符号 Signed", "value", None),
    ("Accumulator Word length", "Accumulator Word length", "累加器字长", "value", "16"),
    ("Accumulator Fraction length", "Accumulator Fraction length", "累加器小数长度", "value", "0"),
    ("Quantize phase", "Quantize phase", "量化累加相位", "toggle", "off"),
    ("Number of quantizer accumulator bits", "Number of quantizer accumulator bits", "量化器累加器位数", "value", "12"),
    ("Output Data Type", "Output Data Type", "输出数据类型", "choice", "Binary point scaling"),
    ("Output Signed", "Output Signed", "输出数据格式为有符号或无符号 Signed", "value", None),
    ("Output Word length", "Output Word length", "输出字长", "value", "16"),
    ("Output Fraction length", "Output Fraction length", "输出小数长度", "value", "14"),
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
    # Phase increment source：选择量，按文档取值分支
    _v = _get(values, "Phase increment source")
    if _v is None:
        parts.append("相位增量的来源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("相位增量的来源 = Input port")
    elif _same(_v, "Property"):
        parts.append("相位增量的来源 = Property")
    else:
        parts.append("相位增量的来源 = " + _one(_v))
    # Phase increment：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase increment")
    if _v in (None, ''):
        parts.append("生成波形的相位增量 = 100")
    else:
        parts.append("生成波形的相位增量 = " + _one(_v))
    # Phase offset source：选择量，按文档取值分支
    _v = _get(values, "Phase offset source")
    if _v is None:
        parts.append("相位偏移的来源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("相位偏移的来源 = Input port")
    elif _same(_v, "Property"):
        parts.append("相位偏移的来源 = Property")
    else:
        parts.append("相位偏移的来源 = " + _one(_v))
    # Phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset")
    if _v in (None, ''):
        parts.append("生成波形的相位偏移 = 0")
    else:
        parts.append("生成波形的相位偏移 = " + _one(_v))
    # Dither source：选择量，按文档取值分支
    _v = _get(values, "Dither source")
    if _v is None:
        parts.append("抖动位数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("抖动位数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("抖动位数的来源 = Input port")
    elif _same(_v, "None"):
        parts.append("抖动位数的来源 = None")
    else:
        parts.append("抖动位数的来源 = " + _one(_v))
    # Number of dither bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of dither bits")
    if _v in (None, ''):
        parts.append("用于表示抖动的位数 = 4")
    else:
        parts.append("用于表示抖动的位数 = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("基于帧的输入和输出的向量大小 = 1")
    else:
        parts.append("基于帧的输入和输出的向量大小 = " + _one(_v))
    # Enable look up table compression method：开关量，if/else 分支
    _v = _get(values, "Enable look up table compression method")
    if _v is None:
        parts.append("压缩查找表 = 关")
    elif _on(_v):
        parts.append("压缩查找表 = 开")
    else:
        parts.append("压缩查找表 = 关")
    # Enable accumulator reset input port：开关量，if/else 分支
    _v = _get(values, "Enable accumulator reset input port")
    if _v is None:
        parts.append("启用复位控制信号 = 关")
    elif _on(_v):
        parts.append("启用复位控制信号 = 开")
    else:
        parts.append("启用复位控制信号 = 关")
    # Type of output signal：选择量，按文档取值分支
    _v = _get(values, "Type of output signal")
    if _v is None:
        parts.append("输出波形格式 = Sine")
    elif _same(_v, "Sine"):
        parts.append("输出波形格式 = Sine")
    elif _same(_v, "Cosine"):
        parts.append("输出波形格式 = Cosine")
    elif _same(_v, "Complex exponential"):
        parts.append("输出波形格式 = Complex exponential")
    elif _same(_v, "Sine and cosine"):
        parts.append("输出波形格式 = Sine and cosine")
    else:
        parts.append("输出波形格式 = " + _one(_v))
    # Enable phase port：开关量，if/else 分支
    _v = _get(values, "Enable phase port")
    if _v is None:
        parts.append("输出当前相位 = 关")
    elif _on(_v):
        parts.append("输出当前相位 = 开")
    else:
        parts.append("输出当前相位 = 关")
    # Rounding Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding Mode")
    if _v not in (None, ''):
        parts.append("定点运算的舍入模式 Floor = " + _one(_v))
    # Overflow mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Overflow mode")
    if _v not in (None, ''):
        parts.append("定点运算的溢出模式 Wrap = " + _one(_v))
    # Accumulator Data Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Data Type")
    if _v not in (None, ''):
        parts.append("累加器数据类型 Binary point scaling = " + _one(_v))
    # Accumulator Signed：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Signed")
    if _v not in (None, ''):
        parts.append("累加器数据格式为有符号或无符号 Signed = " + _one(_v))
    # Accumulator Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Word length")
    if _v in (None, ''):
        parts.append("累加器字长 = 16")
    else:
        parts.append("累加器字长 = " + _one(_v))
    # Accumulator Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Fraction length")
    if _v in (None, ''):
        parts.append("累加器小数长度 = 0")
    else:
        parts.append("累加器小数长度 = " + _one(_v))
    # Quantize phase：开关量，if/else 分支
    _v = _get(values, "Quantize phase")
    if _v is None:
        parts.append("量化累加相位 = 关")
    elif _on(_v):
        parts.append("量化累加相位 = 开")
    else:
        parts.append("量化累加相位 = 关")
    # Number of quantizer accumulator bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of quantizer accumulator bits")
    if _v in (None, ''):
        parts.append("量化器累加器位数 = 12")
    else:
        parts.append("量化器累加器位数 = " + _one(_v))
    # Output Data Type：选择量，按文档取值分支
    _v = _get(values, "Output Data Type")
    if _v is None:
        parts.append("输出数据类型 = Binary point scaling")
    elif _same(_v, "Binary point scaling"):
        parts.append("输出数据类型 = Binary point scaling")
    elif _same(_v, "double"):
        parts.append("输出数据类型 = double")
    elif _same(_v, "single"):
        parts.append("输出数据类型 = single")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Output Signed：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Signed")
    if _v not in (None, ''):
        parts.append("输出数据格式为有符号或无符号 Signed = " + _one(_v))
    # Output Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Word length")
    if _v in (None, ''):
        parts.append("输出字长 = 16")
    else:
        parts.append("输出字长 = " + _one(_v))
    # Output Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Fraction length")
    if _v in (None, ''):
        parts.append("输出小数长度 = 14")
    else:
        parts.append("输出小数长度 = " + _one(_v))

