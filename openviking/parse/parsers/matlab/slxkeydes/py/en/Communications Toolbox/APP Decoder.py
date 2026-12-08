# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Error Detection and Correction/Convolutional/APP_Decoder.md
"""块描述：APP Decoder（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "APP Decoder"
TITLE = "APP Decoder"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Error Detection and Correction/Convolutional/APP_Decoder.md",
    "Wireless HDL Toolbox/Error Detection and Correction/APP_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decode input signal using parallel concatenated decoding scheme"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Turbo Decoder block decodes the input signal using a parallel concatenated decoding scheme."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Parallel concatenated codeword column vector"),
    ("IntrInd", "input", "Interleaver indices column vector of integers"),
    ("InInd", "input", "Input indices column vector of integers"),
    ("Out", "output", "Decoded message binary column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Trellis structure", "Trellis structure", "Trellis description of constituent convolutional code", "value", "poly2trellis(4,[13 15],13)"),
    ("numInputSymbols", "numInputSymbols", "Number of symbols input to encoder 2 K", "value", None),
    ("numOutputSymbols", "numOutputSymbols", "Number of symbols output from encoder 2 N", "value", None),
    ("numStates", "numStates", "Number of states in encoder power of 2", "value", None),
    ("nextStates", "nextStates", "Next states matrix of integers", "value", None),
    ("outputs", "outputs", "Outputs matrix of octal numbers", "value", None),
    ("Source of interleaver indices", "Source of interleaver indices", "Source of interleaver indices", "choice", "Property"),
    ("Interleaver indices", "Interleaver indices", "Interleaver indices", "value", "(64:-1:1).'"),
    ("Source of input indices", "Source of input indices", "Source of input indices", "choice", "Auto"),
    ("Input indices", "Input indices", "Input indices", "value", "getTurboIOIndices(64,2,3)"),
    ("Decoding algorithm", "Decoding algorithm", "Decoding algorithm True", "choice", "APP"),
    ("Number of scaling bits", "Number of scaling bits", "Number of scaling bits", "value", "3"),
    ("Number of decoding iterations", "Number of decoding iterations", "Number of decoding iterations", "value", "6"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Trellis structure：要填值或数据，取实例值或占位符
    _v = _get(values, "Trellis structure")
    if _v in (None, ''):
        parts.append("Trellis description of constituent convolutional code = poly2trellis(4,[13 15],13)")
    else:
        parts.append("Trellis description of constituent convolutional code = " + _one(_v))
    # numInputSymbols：要填值或数据，取实例值或占位符
    _v = _get(values, "numInputSymbols")
    if _v not in (None, ''):
        parts.append("Number of symbols input to encoder 2 K = " + _one(_v))
    # numOutputSymbols：要填值或数据，取实例值或占位符
    _v = _get(values, "numOutputSymbols")
    if _v not in (None, ''):
        parts.append("Number of symbols output from encoder 2 N = " + _one(_v))
    # numStates：要填值或数据，取实例值或占位符
    _v = _get(values, "numStates")
    if _v not in (None, ''):
        parts.append("Number of states in encoder power of 2 = " + _one(_v))
    # nextStates：要填值或数据，取实例值或占位符
    _v = _get(values, "nextStates")
    if _v not in (None, ''):
        parts.append("Next states matrix of integers = " + _one(_v))
    # outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "outputs")
    if _v not in (None, ''):
        parts.append("Outputs matrix of octal numbers = " + _one(_v))
    # Source of interleaver indices：选择量，按文档取值分支
    _v = _get(values, "Source of interleaver indices")
    if _v is None:
        parts.append("Source of interleaver indices = Property")
    elif _same(_v, "Property"):
        parts.append("Source of interleaver indices = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of interleaver indices = Input port")
    else:
        parts.append("Source of interleaver indices = " + _one(_v))
    # Interleaver indices：要填值或数据，取实例值或占位符
    _v = _get(values, "Interleaver indices")
    if _v in (None, ''):
        parts.append("Interleaver indices = (64:-1:1).'")
    else:
        parts.append("Interleaver indices = " + _one(_v))
    # Source of input indices：选择量，按文档取值分支
    _v = _get(values, "Source of input indices")
    if _v is None:
        parts.append("Source of input indices = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of input indices = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of input indices = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of input indices = Input port")
    else:
        parts.append("Source of input indices = " + _one(_v))
    # Input indices：要填值或数据，取实例值或占位符
    _v = _get(values, "Input indices")
    if _v in (None, ''):
        parts.append("Input indices = getTurboIOIndices(64,2,3)")
    else:
        parts.append("Input indices = " + _one(_v))
    # Decoding algorithm：选择量，按文档取值分支
    _v = _get(values, "Decoding algorithm")
    if _v is None:
        parts.append("Decoding algorithm True = APP")
    elif _same(_v, "APP"):
        parts.append("Decoding algorithm True = APP")
    elif _same(_v, "Max*"):
        parts.append("Decoding algorithm True = Max*")
    elif _same(_v, "Max"):
        parts.append("Decoding algorithm True = Max")
    else:
        parts.append("Decoding algorithm True = " + _one(_v))
    # Number of scaling bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of scaling bits")
    if _v in (None, ''):
        parts.append("Number of scaling bits = 3")
    else:
        parts.append("Number of scaling bits = " + _one(_v))
    # Number of decoding iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of decoding iterations")
    if _v in (None, ''):
        parts.append("Number of decoding iterations = 6")
    else:
        parts.append("Number of decoding iterations = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

