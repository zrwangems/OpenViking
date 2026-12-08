# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox HDL Support/Filtering/FIR_Decimation.md
"""块描述：FIR Decimation（DSP System Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FIR Decimation"
TITLE = "FIR Decimation"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Filtering/FIR_Decimation.md",
    "DSP System Toolbox/Filtering/Multirate Filters/FIR_Decimation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Perform polyphase FIR decimation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The FIR Decimation block performs an efficient polyphase decimation using an integer downsampling factor M along the first dimension."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Data input vector | matrix"),
    ("Num", "input", "Numerator coefficients vector"),
    ("Out", "output", "Decimator output vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "FIR filter coefficient source", "choice", "Auto"),
    ("FIR filter coefficients", "FIR filter coefficients", "Lowpass", "value", "FIR filter coefficients designMultirateFIR(1,2)"),
    ("Decimation factor", "Decimation factor", "Decimation factor", "value", "2"),
    ("Filter structure", "Filter structure", "FIR filter structure", "choice", "Direct form"),
    ("Filter object", "Filter object", "Filter object dsp.FIRDecimator", "value", None),
    ("Input processing", "Input processing", "Method to process input signals Columns as channels", "choice", "(frame based)"),
    ("Rate options", "Rate options", "Method by which block decimates input", "choice", "Enforce single-rate processing"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "toggle", "off"),
    ("Output buffer initial conditions", "Output buffer initial conditions", "Initial conditions", "value", "0"),
    ("View Filter Response", "View Filter Response", "View filter response button", "action", None),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Saturate on integer overflow", "toggle", "off"),
    ("Coefficients Data Type", "Coefficients Data Type", "Coefficients data type", "choice", "Inherit: Same word length as input"),
    ("Coefficients Minimum", "Coefficients Minimum", "Minimum value of filter coefficients", "value", "[]"),
    ("Coefficients Maximum", "Coefficients Maximum", "Maximum value of filter coefficients", "value", "[]"),
    ("Product output Data Type", "Product output Data Type", "Product output data type", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator Data Type", "Accumulator Data Type", "Accumulator data type", "choice", "Inherit: Inherit via internal rule"),
    ("Output Data Type", "Output Data Type", "Output data type", "choice", "Inherit: Same as accumulator"),
    ("Output Minimum", "Output Minimum", "Minimum value of block output", "value", "[]"),
    ("Output Maximum", "Output Maximum", "Maximum value of block output", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("FIR filter coefficient source = Auto")
    elif _same(_v, "Auto"):
        parts.append("FIR filter coefficient source = Auto")
    elif _same(_v, "Dialog parameters"):
        parts.append("FIR filter coefficient source = Dialog parameters")
    elif _same(_v, "Input port"):
        parts.append("FIR filter coefficient source = Input port")
    elif _same(_v, "Filter object"):
        parts.append("FIR filter coefficient source = Filter object")
    else:
        parts.append("FIR filter coefficient source = " + _one(_v))
    # FIR filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "FIR filter coefficients")
    if _v in (None, ''):
        parts.append("Lowpass = FIR filter coefficients designMultirateFIR(1,2)")
    else:
        parts.append("Lowpass = " + _one(_v))
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("Decimation factor = 2")
    else:
        parts.append("Decimation factor = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("FIR filter structure = Direct form")
    elif _same(_v, "Direct form"):
        parts.append("FIR filter structure = Direct form")
    elif _same(_v, "Direct form transposed"):
        parts.append("FIR filter structure = Direct form transposed")
    else:
        parts.append("FIR filter structure = " + _one(_v))
    # Filter object：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter object")
    if _v not in (None, ''):
        parts.append("Filter object dsp.FIRDecimator = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Method to process input signals Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Method to process input signals Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Method to process input signals Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Method to process input signals Columns as channels = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("Method by which block decimates input = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("Method by which block decimates input = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("Method by which block decimates input = Allow multirate processing")
    else:
        parts.append("Method by which block decimates input = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    elif _on(_v):
        parts.append("Allow arbitrary frame length for fixed-size input signals = on")
    else:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    # Output buffer initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Output buffer initial conditions")
    if _v in (None, ''):
        parts.append("Initial conditions = 0")
    else:
        parts.append("Initial conditions = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View filter response")
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode = Floor")
    else:
        parts.append("Rounding mode = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Saturate on integer overflow = off")
    elif _on(_v):
        parts.append("Saturate on integer overflow = on")
    else:
        parts.append("Saturate on integer overflow = off")
    # Coefficients Data Type：选择量，按文档取值分支
    _v = _get(values, "Coefficients Data Type")
    if _v is None:
        parts.append("Coefficients data type = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("Coefficients data type = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Coefficients data type = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Coefficients data type = fixdt(1,16,0)")
    else:
        parts.append("Coefficients data type = " + _one(_v))
    # Coefficients Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of filter coefficients = []")
    else:
        parts.append("Minimum value of filter coefficients = " + _one(_v))
    # Coefficients Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of filter coefficients = []")
    else:
        parts.append("Maximum value of filter coefficients = " + _one(_v))
    # Product output Data Type：选择量，按文档取值分支
    _v = _get(values, "Product output Data Type")
    if _v is None:
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Product output data type = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Product output data type = fixdt(1,16,0)")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Accumulator Data Type：选择量，按文档取值分支
    _v = _get(values, "Accumulator Data Type")
    if _v is None:
        parts.append("Accumulator data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Accumulator data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Accumulator data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Accumulator data type = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Accumulator data type = fixdt(1,16,0)")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # Output Data Type：选择量，按文档取值分支
    _v = _get(values, "Output Data Type")
    if _v is None:
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Output data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Output data type = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Output data type = fixdt(1,16,0)")
    else:
        parts.append("Output data type = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of block output = []")
    else:
        parts.append("Minimum value of block output = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of block output = []")
    else:
        parts.append("Maximum value of block output = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

