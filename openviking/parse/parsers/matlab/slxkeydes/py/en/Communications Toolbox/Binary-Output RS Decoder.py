# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Error Detection and Correction/Block/Binary_Output_RS_Decoder.md
"""块描述：Binary-Output RS Decoder（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Binary-Output RS Decoder"
TITLE = "Binary-Output RS Decoder"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Error Detection and Correction/Block/Binary_Output_RS_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decode Reed-Solomon code to recover binary vector data"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Binary-Output RS Decoder block recovers a binary message vector from a binary Reed-Solomon codeword vector."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Reed-Solomon codeword binary column vector"),
    ("Era", "input", "Erasure vector binary column vector"),
    ("Out", "output", "Decoded message binary column vector"),
    ("Err", "output", "Decoding errors integer vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Codeword length N (symbols)", "Codeword length N (symbols)", "Codeword length", "value", "7"),
    ("Message length K (symbols)", "Message length K (symbols)", "Message word length", "value", "3"),
    ("Shortened message length S (symbols)", "Shortened message length S (symbols)", "Shortened message word length", "value", "3"),
    ("Generator polynomial", "Generator polynomial", "Generator polynomial rsgenpoly(7, 3, [], []", "value", "'double')"),
    ("Primitive polynomial", "Primitive polynomial", "Primitive polynomial", "value", "'X^3 + X + 1'"),
    ("Puncture vector", "Puncture vector", "Puncture vector", "value", "[ones(2,1); zeros(2,1)]"),
    ("Enable erasures input port", "Enable erasures input port", "Enable erasures input port", "toggle", "off"),
    ("Output number of corrected symbol errors", "Output number of corrected symbol errors", "Enable port to output number of corrected symbol errors", "toggle", "off"),
    ("Output data type", "Output data type", "Output type of the block", "choice", "Same as input"),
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
    # Codeword length N (symbols)：要填值或数据，取实例值或占位符
    _v = _get(values, "Codeword length N (symbols)")
    if _v in (None, ''):
        parts.append("Codeword length = 7")
    else:
        parts.append("Codeword length = " + _one(_v))
    # Message length K (symbols)：要填值或数据，取实例值或占位符
    _v = _get(values, "Message length K (symbols)")
    if _v in (None, ''):
        parts.append("Message word length = 3")
    else:
        parts.append("Message word length = " + _one(_v))
    # Shortened message length S (symbols)：要填值或数据，取实例值或占位符
    _v = _get(values, "Shortened message length S (symbols)")
    if _v in (None, ''):
        parts.append("Shortened message word length = 3")
    else:
        parts.append("Shortened message word length = " + _one(_v))
    # Generator polynomial：要填值或数据，取实例值或占位符
    _v = _get(values, "Generator polynomial")
    if _v in (None, ''):
        parts.append("Generator polynomial rsgenpoly(7, 3, [], [] = 'double')")
    else:
        parts.append("Generator polynomial rsgenpoly(7, 3, [], [] = " + _one(_v))
    # Primitive polynomial：要填值或数据，取实例值或占位符
    _v = _get(values, "Primitive polynomial")
    if _v in (None, ''):
        parts.append("Primitive polynomial = 'X^3 + X + 1'")
    else:
        parts.append("Primitive polynomial = " + _one(_v))
    # Puncture vector：要填值或数据，取实例值或占位符
    _v = _get(values, "Puncture vector")
    if _v in (None, ''):
        parts.append("Puncture vector = [ones(2,1); zeros(2,1)]")
    else:
        parts.append("Puncture vector = " + _one(_v))
    # Enable erasures input port：开关量，if/else 分支
    _v = _get(values, "Enable erasures input port")
    if _v is None:
        parts.append("Enable erasures input port = off")
    elif _on(_v):
        parts.append("Enable erasures input port = on")
    else:
        parts.append("Enable erasures input port = off")
    # Output number of corrected symbol errors：开关量，if/else 分支
    _v = _get(values, "Output number of corrected symbol errors")
    if _v is None:
        parts.append("Enable port to output number of corrected symbol errors = off")
    elif _on(_v):
        parts.append("Enable port to output number of corrected symbol errors = on")
    else:
        parts.append("Enable port to output number of corrected symbol errors = off")
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Output type of the block = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("Output type of the block = Same as input")
    elif _same(_v, "boolean"):
        parts.append("Output type of the block = boolean")
    elif _same(_v, "double"):
        parts.append("Output type of the block = double")
    else:
        parts.append("Output type of the block = " + _one(_v))

