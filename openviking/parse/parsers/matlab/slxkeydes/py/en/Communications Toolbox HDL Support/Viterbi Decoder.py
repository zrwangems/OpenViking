# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox HDL Support/Error Detection and Correction/Convolutional/Viterbi_Decoder.md
"""块描述：Viterbi Decoder（Communications Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Viterbi Decoder"
TITLE = "Viterbi Decoder"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Error Detection and Correction/Convolutional/Viterbi_Decoder.md",
    "Communications Toolbox/Error Detection and Correction/Convolutional/Viterbi_Decoder.md",
    "Wireless HDL Toolbox/Error Detection and Correction/Viterbi_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decode convolutionally encoded data using Viterbi algorithm"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Viterbi Decoder block decodes convolutionally encoded input symbols to produce binary output symbols by using the Viterbi algorithm. A trellis structure specifies the convolutional encoding scheme."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Convolutionally encoded codeword column vector"),
    ("Era", "input", "Erasure bits in codeword binary-valued vector"),
    ("Rst", "input", "Option to reset state of decoder registers scalar"),
    ("Out", "output", "Output message binary column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Trellis structure", "Trellis structure", "Trellis description of convolutional code poly2trellis(7,[171 133])", "value", None),
    ("numInputSymbols", "numInputSymbols", "Number of symbols input to encoder 2 K", "value", None),
    ("numOutputSymbols", "numOutputSymbols", "Number of symbols output from encoder 2 N", "value", None),
    ("numStates", "numStates", "Number of states in encoder power of 2", "value", None),
    ("nextStates", "nextStates", "Next states matrix of integers", "value", None),
    ("outputs", "outputs", "Outputs matrix of octal numbers", "value", None),
    ("Punctured code", "Punctured code", "Option to enable specification of code puncturing", "toggle", "off"),
    ("Puncture vector", "Puncture vector", "Puncture pattern vector", "value", "[1; 1; 0; 1; 0; 1]"),
    ("Enable erasures input port", "Enable erasures input port", "Option to enable erasures input port", "toggle", "off"),
    ("Decision type", "Decision type", "Decoder decision type", "choice", "Unquantized"),
    ("Number of soft decision bits", "Number of soft decision bits", "Soft input word length", "value", "4"),
    ("Error if quantized input values are out of range", "Error if quantized input values are out of range", "Option to error if quantized input values are out of range", "toggle", "off"),
    ("Traceback depth", "Traceback depth", "Traceback depth", "value", "34"),
    ("Operation mode", "Operation mode", "Termination method of encoded frame", "choice", "Continuous"),
    ("Enable reset input port", "Enable reset input port", "Option to add reset input port", "toggle", "off"),
    ("Delay reset action to next time step", "Delay reset action to next time step", "Option to delay reset action until next time step", "toggle", "off"),
    ("State metric word length", "State metric word length", "State metric word length", "value", "16"),
    ("Output data type", "Output data type", "Output data type", "value", "Inherit via internal rule"),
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
    if _v not in (None, ''):
        parts.append("Trellis description of convolutional code poly2trellis(7,[171 133]) = " + _one(_v))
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
    # Punctured code：开关量，if/else 分支
    _v = _get(values, "Punctured code")
    if _v is None:
        parts.append("Option to enable specification of code puncturing = off")
    elif _on(_v):
        parts.append("Option to enable specification of code puncturing = on")
    else:
        parts.append("Option to enable specification of code puncturing = off")
    # Puncture vector：要填值或数据，取实例值或占位符
    _v = _get(values, "Puncture vector")
    if _v in (None, ''):
        parts.append("Puncture pattern vector = [1; 1; 0; 1; 0; 1]")
    else:
        parts.append("Puncture pattern vector = " + _one(_v))
    # Enable erasures input port：开关量，if/else 分支
    _v = _get(values, "Enable erasures input port")
    if _v is None:
        parts.append("Option to enable erasures input port = off")
    elif _on(_v):
        parts.append("Option to enable erasures input port = on")
    else:
        parts.append("Option to enable erasures input port = off")
    # Decision type：选择量，按文档取值分支
    _v = _get(values, "Decision type")
    if _v is None:
        parts.append("Decoder decision type = Unquantized")
    elif _same(_v, "Unquantized"):
        parts.append("Decoder decision type = Unquantized")
    elif _same(_v, "Hard decision"):
        parts.append("Decoder decision type = Hard decision")
    elif _same(_v, "Soft decision"):
        parts.append("Decoder decision type = Soft decision")
    else:
        parts.append("Decoder decision type = " + _one(_v))
    # Number of soft decision bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of soft decision bits")
    if _v in (None, ''):
        parts.append("Soft input word length = 4")
    else:
        parts.append("Soft input word length = " + _one(_v))
    # Error if quantized input values are out of range：开关量，if/else 分支
    _v = _get(values, "Error if quantized input values are out of range")
    if _v is None:
        parts.append("Option to error if quantized input values are out of range = off")
    elif _on(_v):
        parts.append("Option to error if quantized input values are out of range = on")
    else:
        parts.append("Option to error if quantized input values are out of range = off")
    # Traceback depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Traceback depth")
    if _v in (None, ''):
        parts.append("Traceback depth = 34")
    else:
        parts.append("Traceback depth = " + _one(_v))
    # Operation mode：选择量，按文档取值分支
    _v = _get(values, "Operation mode")
    if _v is None:
        parts.append("Termination method of encoded frame = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Termination method of encoded frame = Continuous")
    elif _same(_v, "Truncated"):
        parts.append("Termination method of encoded frame = Truncated")
    elif _same(_v, "Terminated"):
        parts.append("Termination method of encoded frame = Terminated")
    else:
        parts.append("Termination method of encoded frame = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("Option to add reset input port = off")
    elif _on(_v):
        parts.append("Option to add reset input port = on")
    else:
        parts.append("Option to add reset input port = off")
    # Delay reset action to next time step：开关量，if/else 分支
    _v = _get(values, "Delay reset action to next time step")
    if _v is None:
        parts.append("Option to delay reset action until next time step = off")
    elif _on(_v):
        parts.append("Option to delay reset action until next time step = on")
    else:
        parts.append("Option to delay reset action until next time step = off")
    # State metric word length：要填值或数据，取实例值或占位符
    _v = _get(values, "State metric word length")
    if _v in (None, ''):
        parts.append("State metric word length = 16")
    else:
        parts.append("State metric word length = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit via internal rule")
    else:
        parts.append("Output data type = " + _one(_v))

