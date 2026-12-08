# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Wireless HDL Toolbox/Error Detection and Correction/DVB_S2_LDPC_Decoder.md
"""块描述：DVB-S2 LDPC Decoder（Wireless HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DVB-S2 LDPC Decoder"
TITLE = "DVB-S2 LDPC Decoder"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Error Detection and Correction/DVB_S2_LDPC_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decode LDPC code according to DVB-S2 standard"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The DVB-S2 LDPC Decoder block implements a low-density parity-check (LDPC) decoder using layered belief propagation with min-sum approximation and normalized min-sum approximation algorithms for decoding LDPC codes according to the Digital…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "LLR values scalar | column vector (since R2025a)"),
    ("ctrl", "input", "Control signals accompanying sample stream samplecontrol bus"),
    ("frameType", "input", "Type of FEC frame scalar"),
    ("codeRateIdx", "input", "Code rate index integer"),
    ("iter", "input", "Number of iterations scalar"),
    ("scalingFactorIdx", "input", "Scaling factor index scalar"),
    ("data", "output", "Decoded bits scalar | column vector (since R2025a)"),
    ("ctrl", "output", "Control signals accompanying sample stream samplecontrol bus"),
    ("nextFrame", "output", "Block ready indicator scalar"),
    ("parityCheck", "output", "Parity check status indicator scalar"),
    ("actIter", "output", "Actual number of iterations scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("FEC frame source", "FEC frame source", "Source for FEC frame", "choice", "Input port"),
    ("FEC frame type", "FEC frame type", "FEC frame type", "choice", "Normal"),
    ("Parallelism level", "Parallelism level", "Parallelism level", "choice", "45"),
    ("Code rate source", "Code rate source", "Source for code rate", "choice", "Property"),
    ("Code rate", "Code rate", "Code rate", "value", "1/4"),
    ("Algorithm", "Algorithm", "LDPC decoding algorithm", "choice", "Min-sum"),
    ("Source for scaling factor", "Source for scaling factor", "Source for scaling factor", "choice", "Property"),
    ("Scaling factor", "Scaling factor", "Scaling factor for normalized min-sum decoding", "value", "0.75"),
    ("Decoding termination criteria", "Decoding termination criteria", "Termination criteria", "choice", "Max"),
    ("Source for number of iterations", "Source for number of iterations", "Source selection for number of iterations", "choice", "Property"),
    ("Number of iterations", "Number of iterations", "Number of decoding iterations", "value", "8"),
    ("Maximum number of iterations", "Maximum number of iterations", "Maximum number of decoding iterations", "value", "8"),
    ("Enable parity check output port", "Enable parity check output port", "Parity check status", "toggle", "off"),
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
    # FEC frame source：选择量，按文档取值分支
    _v = _get(values, "FEC frame source")
    if _v is None:
        parts.append("Source for FEC frame = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source for FEC frame = Input port")
    elif _same(_v, "Property"):
        parts.append("Source for FEC frame = Property")
    else:
        parts.append("Source for FEC frame = " + _one(_v))
    # FEC frame type：选择量，按文档取值分支
    _v = _get(values, "FEC frame type")
    if _v is None:
        parts.append("FEC frame type = Normal")
    elif _same(_v, "Normal"):
        parts.append("FEC frame type = Normal")
    elif _same(_v, "Short"):
        parts.append("FEC frame type = Short")
    else:
        parts.append("FEC frame type = " + _one(_v))
    # Parallelism level：选择量，按文档取值分支
    _v = _get(values, "Parallelism level")
    if _v is None:
        parts.append("Parallelism level = 45")
    elif _same(_v, "45"):
        parts.append("Parallelism level = 45")
    elif _same(_v, "180"):
        parts.append("Parallelism level = 180")
    else:
        parts.append("Parallelism level = " + _one(_v))
    # Code rate source：选择量，按文档取值分支
    _v = _get(values, "Code rate source")
    if _v is None:
        parts.append("Source for code rate = Property")
    elif _same(_v, "Property"):
        parts.append("Source for code rate = Property")
    elif _same(_v, "Input port"):
        parts.append("Source for code rate = Input port")
    else:
        parts.append("Source for code rate = " + _one(_v))
    # Code rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Code rate")
    if _v in (None, ''):
        parts.append("Code rate = 1/4")
    else:
        parts.append("Code rate = " + _one(_v))
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("LDPC decoding algorithm = Min-sum")
    elif _same(_v, "Min-sum"):
        parts.append("LDPC decoding algorithm = Min-sum")
    elif _same(_v, "Normalized min-sum"):
        parts.append("LDPC decoding algorithm = Normalized min-sum")
    else:
        parts.append("LDPC decoding algorithm = " + _one(_v))
    # Source for scaling factor：选择量，按文档取值分支
    _v = _get(values, "Source for scaling factor")
    if _v is None:
        parts.append("Source for scaling factor = Property")
    elif _same(_v, "Property"):
        parts.append("Source for scaling factor = Property")
    elif _same(_v, "Input port"):
        parts.append("Source for scaling factor = Input port")
    else:
        parts.append("Source for scaling factor = " + _one(_v))
    # Scaling factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling factor")
    if _v in (None, ''):
        parts.append("Scaling factor for normalized min-sum decoding = 0.75")
    else:
        parts.append("Scaling factor for normalized min-sum decoding = " + _one(_v))
    # Decoding termination criteria：选择量，按文档取值分支
    _v = _get(values, "Decoding termination criteria")
    if _v is None:
        parts.append("Termination criteria = Max")
    elif _same(_v, "Max"):
        parts.append("Termination criteria = Max")
    elif _same(_v, "Early"):
        parts.append("Termination criteria = Early")
    else:
        parts.append("Termination criteria = " + _one(_v))
    # Source for number of iterations：选择量，按文档取值分支
    _v = _get(values, "Source for number of iterations")
    if _v is None:
        parts.append("Source selection for number of iterations = Property")
    elif _same(_v, "Property"):
        parts.append("Source selection for number of iterations = Property")
    elif _same(_v, "Input port"):
        parts.append("Source selection for number of iterations = Input port")
    else:
        parts.append("Source selection for number of iterations = " + _one(_v))
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("Number of decoding iterations = 8")
    else:
        parts.append("Number of decoding iterations = " + _one(_v))
    # Maximum number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of iterations")
    if _v in (None, ''):
        parts.append("Maximum number of decoding iterations = 8")
    else:
        parts.append("Maximum number of decoding iterations = " + _one(_v))
    # Enable parity check output port：开关量，if/else 分支
    _v = _get(values, "Enable parity check output port")
    if _v is None:
        parts.append("Parity check status = off")
    elif _on(_v):
        parts.append("Parity check status = on")
    else:
        parts.append("Parity check status = off")

