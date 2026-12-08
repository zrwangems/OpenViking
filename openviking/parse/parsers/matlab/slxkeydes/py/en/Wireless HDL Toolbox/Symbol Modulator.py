# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Wireless HDL Toolbox/Modulation/Symbol_Modulator.md
"""块描述：Symbol Modulator（Wireless HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Symbol Modulator"
TITLE = "Symbol Modulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/Symbol_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Modulate data bits to complex data symbols"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Symbol Modulator block modulates data bits to complex data symbols. The block accepts data bits, along with a control signal, and outputs a modulated complex symbol with a valid signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "Data bits scalar | column vector"),
    ("valid", "input", "Indicate valid input data scalar"),
    ("modArrIdx", "input", "Modulation array index integer"),
    ("load", "input", "Modulation control scalar"),
    ("reset", "input", "Clear internal states scalar"),
    ("data", "output", "Modulated complex data symbols complex scalar"),
    ("valid", "output", "Valid output data indication scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Modulation source", "Modulation source", "Source for modulation type", "choice", "Property"),
    ("Modulation", "Modulation", "Modulation type", "value", "BPSK"),
    ("Modulation array", "Modulation array", "Modulation array （\"BPSK\"", "choice", "\"QPSK\"）"),
    ("Constellation ordering type", "Constellation ordering type", "Type of constellation ordering", "choice", "Default"),
    ("Constellation mapping", "Constellation mapping", "Constellation mapping", "value", "[0 1]"),
    ("Constellation mapping array", "Constellation mapping array", "Constellation mapping array （[0", "value", "1],[0 1 3 2]）"),
    ("Phase offset (rad)", "Phase offset (rad)", "Phase offset", "value", "0"),
    ("Phase offset type", "Phase offset type", "Type of phase offset", "choice", "Default"),
    ("Phase offset array (rad)", "Phase offset array (rad)", "Phase offset array", "value", "[0 pi/4]"),
    ("Normalization method", "Normalization method", "Scale signal constellation", "choice", "Minimum distance between symbols"),
    ("Minimum distance", "Minimum distance", "Minimum distance between symbols", "value", "0.125"),
    ("Average power, referenced to 1 ohm (watts)", "Average power, referenced to 1 ohm (watts)", "Average power of the symbols in the constellation", "value", "1"),
    ("Enable reset input port", "Enable reset input port", "Reset input port", "toggle", "off"),
    ("Output data type", "Output data type", "Output data type selection", "choice", "Custom"),
    ("Word length", "Word length", "Output word length", "value", "16"),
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
    # Modulation source：选择量，按文档取值分支
    _v = _get(values, "Modulation source")
    if _v is None:
        parts.append("Source for modulation type = Property")
    elif _same(_v, "Property"):
        parts.append("Source for modulation type = Property")
    elif _same(_v, "Input port"):
        parts.append("Source for modulation type = Input port")
    else:
        parts.append("Source for modulation type = " + _one(_v))
    # Modulation：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation")
    if _v in (None, ''):
        parts.append("Modulation type = BPSK")
    else:
        parts.append("Modulation type = " + _one(_v))
    # Modulation array：选择量，按文档取值分支
    _v = _get(values, "Modulation array")
    if _v is None:
        parts.append("Modulation array （\"BPSK\" = \"QPSK\"）")
    elif _same(_v, "\"QPSK\"）"):
        parts.append("Modulation array （\"BPSK\" = \"QPSK\"）")
    elif _same(_v, "all the supported modulation types"):
        parts.append("Modulation array （\"BPSK\" = all the supported modulation types")
    else:
        parts.append("Modulation array （\"BPSK\" = " + _one(_v))
    # Constellation ordering type：选择量，按文档取值分支
    _v = _get(values, "Constellation ordering type")
    if _v is None:
        parts.append("Type of constellation ordering = Default")
    elif _same(_v, "Default"):
        parts.append("Type of constellation ordering = Default")
    elif _same(_v, "User-defined"):
        parts.append("Type of constellation ordering = User-defined")
    else:
        parts.append("Type of constellation ordering = " + _one(_v))
    # Constellation mapping：要填值或数据，取实例值或占位符
    _v = _get(values, "Constellation mapping")
    if _v in (None, ''):
        parts.append("Constellation mapping = [0 1]")
    else:
        parts.append("Constellation mapping = " + _one(_v))
    # Constellation mapping array：要填值或数据，取实例值或占位符
    _v = _get(values, "Constellation mapping array")
    if _v in (None, ''):
        parts.append("Constellation mapping array （[0 = 1],[0 1 3 2]）")
    else:
        parts.append("Constellation mapping array （[0 = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("Phase offset = 0")
    else:
        parts.append("Phase offset = " + _one(_v))
    # Phase offset type：选择量，按文档取值分支
    _v = _get(values, "Phase offset type")
    if _v is None:
        parts.append("Type of phase offset = Default")
    elif _same(_v, "Default"):
        parts.append("Type of phase offset = Default")
    elif _same(_v, "User-defined"):
        parts.append("Type of phase offset = User-defined")
    else:
        parts.append("Type of phase offset = " + _one(_v))
    # Phase offset array (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset array (rad)")
    if _v in (None, ''):
        parts.append("Phase offset array = [0 pi/4]")
    else:
        parts.append("Phase offset array = " + _one(_v))
    # Normalization method：选择量，按文档取值分支
    _v = _get(values, "Normalization method")
    if _v is None:
        parts.append("Scale signal constellation = Minimum distance between symbols")
    elif _same(_v, "Minimum distance between symbols"):
        parts.append("Scale signal constellation = Minimum distance between symbols")
    elif _same(_v, "Average power"):
        parts.append("Scale signal constellation = Average power")
    else:
        parts.append("Scale signal constellation = " + _one(_v))
    # Minimum distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum distance")
    if _v in (None, ''):
        parts.append("Minimum distance between symbols = 0.125")
    else:
        parts.append("Minimum distance between symbols = " + _one(_v))
    # Average power, referenced to 1 ohm (watts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Average power, referenced to 1 ohm (watts)")
    if _v in (None, ''):
        parts.append("Average power of the symbols in the constellation = 1")
    else:
        parts.append("Average power of the symbols in the constellation = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("Reset input port = off")
    elif _on(_v):
        parts.append("Reset input port = on")
    else:
        parts.append("Reset input port = off")
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Output data type selection = Custom")
    elif _same(_v, "Custom"):
        parts.append("Output data type selection = Custom")
    elif _same(_v, "double"):
        parts.append("Output data type selection = double")
    elif _same(_v, "single"):
        parts.append("Output data type selection = single")
    else:
        parts.append("Output data type selection = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Output word length = 16")
    else:
        parts.append("Output word length = " + _one(_v))

