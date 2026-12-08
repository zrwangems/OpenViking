# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Modulation/Digital Baseband Modulation/FSK/M_FSK_Modulator_Baseband.md
"""块描述：M-FSK Modulator Baseband（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "M-FSK Modulator Baseband"
TITLE = "M-FSK Modulator Baseband"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Modulation/Digital Baseband Modulation/FSK/M_FSK_Modulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Modulate using M-ary frequency shift keying method"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The M-FSK Modulator Baseband block modulates a signal using the M-ary frequency shift keying (M-FSK) method."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal scalar | row vector"),
    ("Out", "output", "M-FSK-modulated signal scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("M-ary number", "M-ary number", "Number of frequencies in modulated signal", "value", "8"),
    ("Input type", "Input type", "Integer or group of bits input indicator", "value", None),
    ("Symbol set ordering", "Symbol set ordering", "Symbol mapping", "choice", "Binary"),
    ("Frequency separation (Hz)", "Frequency separation (Hz)", "Frequency separation in", "value", "Hz 6"),
    ("Phase continuity", "Phase continuity", "Phase continuity", "choice", "Continuous"),
    ("Samples per symbol", "Samples per symbol", "Symbol sampling rate", "value", "17"),
    ("Rate options", "Rate options", "Block processing rate", "choice", "Enforce single-rate processing"),
    ("Output data type", "Output data type", "Output data type", "choice", "double"),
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
    # M-ary number：要填值或数据，取实例值或占位符
    _v = _get(values, "M-ary number")
    if _v in (None, ''):
        parts.append("Number of frequencies in modulated signal = 8")
    else:
        parts.append("Number of frequencies in modulated signal = " + _one(_v))
    # Input type：要填值或数据，取实例值或占位符
    _v = _get(values, "Input type")
    if _v not in (None, ''):
        parts.append("Integer or group of bits input indicator = " + _one(_v))
    # Symbol set ordering：选择量，按文档取值分支
    _v = _get(values, "Symbol set ordering")
    if _v is None:
        parts.append("Symbol mapping = Binary")
    elif _same(_v, "Binary"):
        parts.append("Symbol mapping = Binary")
    elif _same(_v, "Gray"):
        parts.append("Symbol mapping = Gray")
    else:
        parts.append("Symbol mapping = " + _one(_v))
    # Frequency separation (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency separation (Hz)")
    if _v in (None, ''):
        parts.append("Frequency separation in = Hz 6")
    else:
        parts.append("Frequency separation in = " + _one(_v))
    # Phase continuity：选择量，按文档取值分支
    _v = _get(values, "Phase continuity")
    if _v is None:
        parts.append("Phase continuity = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Phase continuity = Continuous")
    elif _same(_v, "Discontinuous"):
        parts.append("Phase continuity = Discontinuous")
    else:
        parts.append("Phase continuity = " + _one(_v))
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("Symbol sampling rate = 17")
    else:
        parts.append("Symbol sampling rate = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("Block processing rate = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("Block processing rate = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("Block processing rate = Allow multirate processing")
    else:
        parts.append("Block processing rate = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Output data type = double")
    elif _same(_v, "double"):
        parts.append("Output data type = double")
    elif _same(_v, "single"):
        parts.append("Output data type = single")
    else:
        parts.append("Output data type = " + _one(_v))

