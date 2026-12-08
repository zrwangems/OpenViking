# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Wireless HDL Toolbox/Modulation/OFDM_Demodulator.md
"""块描述：OFDM Demodulator（Wireless HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OFDM Demodulator"
TITLE = "OFDM Demodulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/OFDM_Demodulator.md",
    "Communications Toolbox/Modulation/Digital Baseband Modulation/OFDM/OFDM_Demodulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Demodulate time-domain OFDM samples and return subcarriers for custom communication protocols"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The OFDM Demodulator block demodulates time-domain orthogonal frequency division multiplexing (OFDM) samples and outputs subcarriers based on the OFDM parameters."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "Input data scalar | column vector"),
    ("valid", "input", "Indicates valid input data scalar"),
    ("FFTLen", "input", "Length of FFT scalar"),
    ("CPLen", "input", "Length of cyclic prefix scalar"),
    ("numLgSc", "input", "Number of left guard carriers of OFDM symbol scalar"),
    ("numRgSc", "input", "Number of right guard carriers of OFDM symbol scalar"),
    ("CPFraction", "input", "CP Fraction real positive scalar"),
    ("reset", "input", "Clear internal states scalar"),
    ("data", "output", "Demodulated output data scalar | column vector"),
    ("valid", "output", "Indicates valid output data scalar"),
    ("ready", "output", "Indicates block is ready scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("OFDM parameters source", "OFDM parameters source", "Source of OFDM parameters", "choice", "Property"),
    ("Maximum FFT length", "Maximum FFT length", "Maximum length of", "choice", "FFT length 64"),
    ("FFT length", "FFT length", "Length of", "choice", "FFT 64"),
    ("Cyclic prefix length", "Cyclic prefix length", "Length of cyclic prefix", "value", "16"),
    ("Number of left guard subcarriers", "Number of left guard subcarriers", "Number of guard band subcarriers in left extreme of", "value", "OFDM symbol 6"),
    ("Number of right guard subcarriers", "Number of right guard subcarriers", "Number of guard band subcarriers in right extreme of", "value", "OFDM symbol 5"),
    ("Enable CP fraction", "Enable CP fraction", "CP fraction enabler", "toggle", "off"),
    ("CP fraction source", "CP fraction source", "CP fraction source type", "choice", "Property"),
    ("CP fraction", "CP fraction", "Percent of cyclic prefix to remove", "choice", "0.55"),
    ("Remove DC subcarrier", "Remove DC subcarrier", "Exclude or include DC subcarrier", "toggle", "on"),
    ("Enable reset input port", "Enable reset input port", "Reset signal", "toggle", "off"),
    ("Divide butterfly outputs by two", "Divide butterfly outputs by two", "Divide FFT butterfly outputs by two", "toggle", "off"),
    ("Rounding Method", "Rounding Method", "Rounding mode for internal fixed-point calculations", "choice", "Floor"),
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
    # OFDM parameters source：选择量，按文档取值分支
    _v = _get(values, "OFDM parameters source")
    if _v is None:
        parts.append("Source of OFDM parameters = Property")
    elif _same(_v, "Property"):
        parts.append("Source of OFDM parameters = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of OFDM parameters = Input port")
    else:
        parts.append("Source of OFDM parameters = " + _one(_v))
    # Maximum FFT length：选择量，按文档取值分支
    _v = _get(values, "Maximum FFT length")
    if _v is None:
        parts.append("Maximum length of = FFT length 64")
    elif _same(_v, "FFT length 64"):
        parts.append("Maximum length of = FFT length 64")
    elif _same(_v, "power of 2 in range from 8 to 65,536"):
        parts.append("Maximum length of = power of 2 in range from 8 to 65,536")
    else:
        parts.append("Maximum length of = " + _one(_v))
    # FFT length：选择量，按文档取值分支
    _v = _get(values, "FFT length")
    if _v is None:
        parts.append("Length of = FFT 64")
    elif _same(_v, "FFT 64"):
        parts.append("Length of = FFT 64")
    elif _same(_v, "power of 2 in range from 8 to 65,536"):
        parts.append("Length of = power of 2 in range from 8 to 65,536")
    else:
        parts.append("Length of = " + _one(_v))
    # Cyclic prefix length：要填值或数据，取实例值或占位符
    _v = _get(values, "Cyclic prefix length")
    if _v in (None, ''):
        parts.append("Length of cyclic prefix = 16")
    else:
        parts.append("Length of cyclic prefix = " + _one(_v))
    # Number of left guard subcarriers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of left guard subcarriers")
    if _v in (None, ''):
        parts.append("Number of guard band subcarriers in left extreme of = OFDM symbol 6")
    else:
        parts.append("Number of guard band subcarriers in left extreme of = " + _one(_v))
    # Number of right guard subcarriers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of right guard subcarriers")
    if _v in (None, ''):
        parts.append("Number of guard band subcarriers in right extreme of = OFDM symbol 5")
    else:
        parts.append("Number of guard band subcarriers in right extreme of = " + _one(_v))
    # Enable CP fraction：开关量，if/else 分支
    _v = _get(values, "Enable CP fraction")
    if _v is None:
        parts.append("CP fraction enabler = off")
    elif _on(_v):
        parts.append("CP fraction enabler = on")
    else:
        parts.append("CP fraction enabler = off")
    # CP fraction source：选择量，按文档取值分支
    _v = _get(values, "CP fraction source")
    if _v is None:
        parts.append("CP fraction source type = Property")
    elif _same(_v, "Property"):
        parts.append("CP fraction source type = Property")
    elif _same(_v, "Input port"):
        parts.append("CP fraction source type = Input port")
    else:
        parts.append("CP fraction source type = " + _one(_v))
    # CP fraction：选择量，按文档取值分支
    _v = _get(values, "CP fraction")
    if _v is None:
        parts.append("Percent of cyclic prefix to remove = 0.55")
    elif _same(_v, "0.55"):
        parts.append("Percent of cyclic prefix to remove = 0.55")
    elif _same(_v, "range from 0 to 1"):
        parts.append("Percent of cyclic prefix to remove = range from 0 to 1")
    else:
        parts.append("Percent of cyclic prefix to remove = " + _one(_v))
    # Remove DC subcarrier：开关量，if/else 分支
    _v = _get(values, "Remove DC subcarrier")
    if _v is None:
        parts.append("Exclude or include DC subcarrier = on")
    elif _on(_v):
        parts.append("Exclude or include DC subcarrier = on")
    else:
        parts.append("Exclude or include DC subcarrier = off")
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("Reset signal = off")
    elif _on(_v):
        parts.append("Reset signal = on")
    else:
        parts.append("Reset signal = off")
    # Divide butterfly outputs by two：开关量，if/else 分支
    _v = _get(values, "Divide butterfly outputs by two")
    if _v is None:
        parts.append("Divide FFT butterfly outputs by two = off")
    elif _on(_v):
        parts.append("Divide FFT butterfly outputs by two = on")
    else:
        parts.append("Divide FFT butterfly outputs by two = off")
    # Rounding Method：选择量，按文档取值分支
    _v = _get(values, "Rounding Method")
    if _v is None:
        parts.append("Rounding mode for internal fixed-point calculations = Floor")
    elif _same(_v, "Floor"):
        parts.append("Rounding mode for internal fixed-point calculations = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("Rounding mode for internal fixed-point calculations = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("Rounding mode for internal fixed-point calculations = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("Rounding mode for internal fixed-point calculations = Nearest")
    elif _same(_v, "Round"):
        parts.append("Rounding mode for internal fixed-point calculations = Round")
    elif _same(_v, "Zero"):
        parts.append("Rounding mode for internal fixed-point calculations = Zero")
    else:
        parts.append("Rounding mode for internal fixed-point calculations = " + _one(_v))

