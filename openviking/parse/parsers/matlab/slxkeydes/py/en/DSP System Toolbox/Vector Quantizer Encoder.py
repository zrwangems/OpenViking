# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Quantizers/Vector_Quantizer_Encoder.md
"""块描述：Vector Quantizer Encoder（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vector Quantizer Encoder"
TITLE = "Vector Quantizer Encoder"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Quantizers/Vector_Quantizer_Encoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Index of nearest codeword based on Euclidean or weighted Euclidean distance measure"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Vector Quantizer Encoder block compares each input column vector to the codeword vectors in the codebook matrix. Each column of this codebook matrix is a codeword."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("U", "input", "Input data values vector | matrix"),
    ("C", "input", "Codebook values vector | matrix"),
    ("W", "input", "Weighting factor vector"),
    ("I", "output", "Index values scalar | row vector"),
    ("Q(U)", "output", "Output codeword vector | matrix"),
    ("D", "output", "Quantization error scalar | row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of codebook", "Source of codebook", "Source of codebook", "choice", "Specify via dialog"),
    ("Codebook", "Codebook", "Codebook values [1.5 13.3 136.4 6.8; 2.5 14.3 137.4 7.8; 3.5 15.3 138.4 8.8]", "value", None),
    ("Distortion measure", "Distortion measure", "Measure of distortion", "choice", "Squared error"),
    ("Source of weighting factor", "Source of weighting factor", "Source of weighting factor", "choice", "Specify via dialog"),
    ("Weighting factor", "Weighting factor", "Weighting factor", "value", "[1 1 1]"),
    ("Tie-breaking rule", "Tie-breaking rule", "Tie-breaking rule", "choice", "Choose the lower index"),
    ("Output codeword", "Output codeword", "Output codeword", "toggle", "off"),
    ("Output quantization error", "Output quantization error", "Output quantization error", "toggle", "off"),
    ("Index output data type", "Index output data type", "Index output data type", "value", "int32"),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Saturate on integer overflow", "toggle", "off"),
    ("Product output", "Product output", "Product output data type", "choice", "Same as input"),
    ("Word length", "Word length", "Product output word length", "value", "16"),
    ("Fraction length", "Fraction length", "Product output fraction length", "value", "15"),
    ("Accumulator", "Accumulator", "Accumulator data type", "choice", "Same as product output"),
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
    # Source of codebook：选择量，按文档取值分支
    _v = _get(values, "Source of codebook")
    if _v is None:
        parts.append("Source of codebook = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of codebook = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of codebook = Input port")
    else:
        parts.append("Source of codebook = " + _one(_v))
    # Codebook：要填值或数据，取实例值或占位符
    _v = _get(values, "Codebook")
    if _v not in (None, ''):
        parts.append("Codebook values [1.5 13.3 136.4 6.8; 2.5 14.3 137.4 7.8; 3.5 15.3 138.4 8.8] = " + _one(_v))
    # Distortion measure：选择量，按文档取值分支
    _v = _get(values, "Distortion measure")
    if _v is None:
        parts.append("Measure of distortion = Squared error")
    elif _same(_v, "Squared error"):
        parts.append("Measure of distortion = Squared error")
    elif _same(_v, "Weighted squared error"):
        parts.append("Measure of distortion = Weighted squared error")
    else:
        parts.append("Measure of distortion = " + _one(_v))
    # Source of weighting factor：选择量，按文档取值分支
    _v = _get(values, "Source of weighting factor")
    if _v is None:
        parts.append("Source of weighting factor = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of weighting factor = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of weighting factor = Input port")
    else:
        parts.append("Source of weighting factor = " + _one(_v))
    # Weighting factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Weighting factor")
    if _v in (None, ''):
        parts.append("Weighting factor = [1 1 1]")
    else:
        parts.append("Weighting factor = " + _one(_v))
    # Tie-breaking rule：选择量，按文档取值分支
    _v = _get(values, "Tie-breaking rule")
    if _v is None:
        parts.append("Tie-breaking rule = Choose the lower index")
    elif _same(_v, "Choose the lower index"):
        parts.append("Tie-breaking rule = Choose the lower index")
    elif _same(_v, "Choose the higher index"):
        parts.append("Tie-breaking rule = Choose the higher index")
    else:
        parts.append("Tie-breaking rule = " + _one(_v))
    # Output codeword：开关量，if/else 分支
    _v = _get(values, "Output codeword")
    if _v is None:
        parts.append("Output codeword = off")
    elif _on(_v):
        parts.append("Output codeword = on")
    else:
        parts.append("Output codeword = off")
    # Output quantization error：开关量，if/else 分支
    _v = _get(values, "Output quantization error")
    if _v is None:
        parts.append("Output quantization error = off")
    elif _on(_v):
        parts.append("Output quantization error = on")
    else:
        parts.append("Output quantization error = off")
    # Index output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Index output data type")
    if _v in (None, ''):
        parts.append("Index output data type = int32")
    else:
        parts.append("Index output data type = " + _one(_v))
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
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("Product output data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Product output data type = Binary point scaling")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Product output word length = 16")
    else:
        parts.append("Product output word length = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Product output fraction length = 15")
    else:
        parts.append("Product output fraction length = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator data type = Same as product output")
    elif _same(_v, "Same as product output"):
        parts.append("Accumulator data type = Same as product output")
    elif _same(_v, "Same as input"):
        parts.append("Accumulator data type = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("Accumulator data type = Binary point scaling")
    else:
        parts.append("Accumulator data type = " + _one(_v))

