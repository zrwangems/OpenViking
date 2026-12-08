# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox HDL Support/Error Detection and Correction/Convolutional/Convolutional_Encoder.md
"""块描述：Convolutional Encoder（Communications Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Convolutional Encoder"
TITLE = "Convolutional Encoder"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Error Detection and Correction/Convolutional/Convolutional_Encoder.md",
    "Communications Toolbox/Error Detection and Correction/Convolutional/Convolutional_Encoder.md",
    "Wireless HDL Toolbox/Error Detection and Correction/Convolutional_Encoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Encode binary data using convolutional encoding scheme"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Convolutional Encoder block encodes the input binary message by using the convolutional encoding scheme specified by a trellis structure. For more information, see Convolutional Coding."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input message binary column vector"),
    ("ISt", "input", "Initial state of encoder registers nonnegative integer"),
    ("Rst", "input", "Reset state of encoder registers scalar"),
    ("Out", "output", "Convolutionally encoded codeword binary column vector"),
    ("FSt", "output", "Final state of encoder registers nonnegative integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Trellis structure", "Trellis structure", "Trellis description of convolutional code poly2trellis(7, [171 133])", "value", None),
    ("numInputSymbols", "numInputSymbols", "Number of symbols input to encoder 2 K", "value", None),
    ("numOutputSymbols", "numOutputSymbols", "Number of symbols output from encoder 2 N", "value", None),
    ("numStates", "numStates", "Number of states in encoder power of 2", "value", None),
    ("nextStates", "nextStates", "Next states matrix of integers", "value", None),
    ("outputs", "outputs", "Outputs matrix of octal numbers", "value", None),
    ("Operation mode", "Operation mode", "Termination method of encoded frame", "choice", "Continuous"),
    ("Delay reset action to next time step", "Delay reset action to next time step", "Option to delay reset action until next time step", "toggle", "off"),
    ("Specify initial state via input port", "Specify initial state via input port", "Option to specify initial state via input port", "toggle", "off"),
    ("Output final state", "Output final state", "Option to output final register state", "toggle", "off"),
    ("Puncture code", "Puncture code", "Option to enable the code puncturing", "toggle", "off"),
    ("Puncture vector", "Puncture vector", "Puncture pattern", "value", "[1; 1; 0; 1; 0; 1]"),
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
        parts.append("Trellis description of convolutional code poly2trellis(7, [171 133]) = " + _one(_v))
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
    # Operation mode：选择量，按文档取值分支
    _v = _get(values, "Operation mode")
    if _v is None:
        parts.append("Termination method of encoded frame = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Termination method of encoded frame = Continuous")
    elif _same(_v, "Truncated (reset every frame)"):
        parts.append("Termination method of encoded frame = Truncated (reset every frame)")
    elif _same(_v, "Terminate trellis by appending bits"):
        parts.append("Termination method of encoded frame = Terminate trellis by appending bits")
    elif _same(_v, "Reset on nonzero input via port"):
        parts.append("Termination method of encoded frame = Reset on nonzero input via port")
    else:
        parts.append("Termination method of encoded frame = " + _one(_v))
    # Delay reset action to next time step：开关量，if/else 分支
    _v = _get(values, "Delay reset action to next time step")
    if _v is None:
        parts.append("Option to delay reset action until next time step = off")
    elif _on(_v):
        parts.append("Option to delay reset action until next time step = on")
    else:
        parts.append("Option to delay reset action until next time step = off")
    # Specify initial state via input port：开关量，if/else 分支
    _v = _get(values, "Specify initial state via input port")
    if _v is None:
        parts.append("Option to specify initial state via input port = off")
    elif _on(_v):
        parts.append("Option to specify initial state via input port = on")
    else:
        parts.append("Option to specify initial state via input port = off")
    # Output final state：开关量，if/else 分支
    _v = _get(values, "Output final state")
    if _v is None:
        parts.append("Option to output final register state = off")
    elif _on(_v):
        parts.append("Option to output final register state = on")
    else:
        parts.append("Option to output final register state = off")
    # Puncture code：开关量，if/else 分支
    _v = _get(values, "Puncture code")
    if _v is None:
        parts.append("Option to enable the code puncturing = off")
    elif _on(_v):
        parts.append("Option to enable the code puncturing = on")
    else:
        parts.append("Option to enable the code puncturing = off")
    # Puncture vector：要填值或数据，取实例值或占位符
    _v = _get(values, "Puncture vector")
    if _v in (None, ''):
        parts.append("Puncture pattern = [1; 1; 0; 1; 0; 1]")
    else:
        parts.append("Puncture pattern = " + _one(_v))

