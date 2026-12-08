# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox HDL Support/Modulation/AM/Rectangular_QAM_Demodulator_Baseband.md
"""块描述：Rectangular QAM Demodulator Baseband（Communications Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Rectangular QAM Demodulator Baseband"
TITLE = "Rectangular QAM Demodulator Baseband"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Modulation/AM/Rectangular_QAM_Demodulator_Baseband.md",
    "Communications Toolbox/Modulation/Digital Baseband Modulation/PAM_QAM/Rectangular_QAM_Demodulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Demodulate rectangular-QAM-modulated data"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Rectangular QAM Demodulator Baseband block demodulates a signal that was modulated using M-ary quadrature amplitude modulation with a constellation on a rectangular lattice."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "QAM-modulated signal scalar | vector"),
    ("Var", "input", "Noise Variance positive scalar | vector of positive values"),
    ("Out", "output", "Demodulated signal scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("M-ary number", "M-ary number", "Modulation order", "value", "16"),
    ("Output type", "Output type", "Output type", "value", None),
    ("Decision type", "Decision type", "Demodulation decision type", "choice", "Hard decision"),
    ("Noise variance source", "Noise variance source", "Noise variance source", "choice", "Dialog"),
    ("Noise variance", "Noise variance", "Noise", "value", "Variance 1"),
    ("Constellation ordering", "Constellation ordering", "Mapping order of symbols", "choice", "Binary"),
    ("Constellation mapping", "Constellation mapping", "User-defined constellation mapping", "value", "[0:15]"),
    ("Normalization method", "Normalization method", "Scaling method for constellation", "choice", "Min. distance between symbols"),
    ("Minimum distance", "Minimum distance", "Distance between two nearest constellation points", "value", "2"),
    ("Average power, referenced to 1 ohm (watts)", "Average power, referenced to 1 ohm (watts)", "Average power", "value", "1"),
    ("Peak power, referenced to 1 ohm (watts)", "Peak power, referenced to 1 ohm (watts)", "Maximum power", "value", "1"),
    ("Phase offset (rad)", "Phase offset (rad)", "Rotation of signal constellation", "value", "0"),
    ("Output data type", "Output data type", "Output data type", "value", "Inherit via internal rule"),
    ("Derotate factor", "Derotate factor", "Derotate factor data type", "choice", "Inherit: Same word length as input"),
    ("Denormalization factor", "Denormalization factor", "Denormalization factor data type", "choice", "Inherit: Same word length as input"),
    ("Product output", "Product output", "Product output data type", "choice", "Inherit: Inherit via internal rule"),
    ("Rounding mode", "Rounding mode", "Rounding mode for fixed-point operations", "choice", "Wrap"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Option to saturate on integer overflow", "toggle", "off"),
    ("Sum", "Sum", "Sum data type", "choice", "Inherit: Inherit via internal rule"),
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
        parts.append("Modulation order = 16")
    else:
        parts.append("Modulation order = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("Output type = " + _one(_v))
    # Decision type：选择量，按文档取值分支
    _v = _get(values, "Decision type")
    if _v is None:
        parts.append("Demodulation decision type = Hard decision")
    elif _same(_v, "Hard decision"):
        parts.append("Demodulation decision type = Hard decision")
    elif _same(_v, "Log-likelihood ratio"):
        parts.append("Demodulation decision type = Log-likelihood ratio")
    elif _same(_v, "Approximate log-likelihood ratio"):
        parts.append("Demodulation decision type = Approximate log-likelihood ratio")
    else:
        parts.append("Demodulation decision type = " + _one(_v))
    # Noise variance source：选择量，按文档取值分支
    _v = _get(values, "Noise variance source")
    if _v is None:
        parts.append("Noise variance source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Noise variance source = Dialog")
    elif _same(_v, "Port"):
        parts.append("Noise variance source = Port")
    else:
        parts.append("Noise variance source = " + _one(_v))
    # Noise variance：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise variance")
    if _v in (None, ''):
        parts.append("Noise = Variance 1")
    else:
        parts.append("Noise = " + _one(_v))
    # Constellation ordering：选择量，按文档取值分支
    _v = _get(values, "Constellation ordering")
    if _v is None:
        parts.append("Mapping order of symbols = Binary")
    elif _same(_v, "Binary"):
        parts.append("Mapping order of symbols = Binary")
    elif _same(_v, "Gray"):
        parts.append("Mapping order of symbols = Gray")
    elif _same(_v, "User-defined"):
        parts.append("Mapping order of symbols = User-defined")
    else:
        parts.append("Mapping order of symbols = " + _one(_v))
    # Constellation mapping：要填值或数据，取实例值或占位符
    _v = _get(values, "Constellation mapping")
    if _v in (None, ''):
        parts.append("User-defined constellation mapping = [0:15]")
    else:
        parts.append("User-defined constellation mapping = " + _one(_v))
    # Normalization method：选择量，按文档取值分支
    _v = _get(values, "Normalization method")
    if _v is None:
        parts.append("Scaling method for constellation = Min. distance between symbols")
    elif _same(_v, "Min. distance between symbols"):
        parts.append("Scaling method for constellation = Min. distance between symbols")
    elif _same(_v, "Average Power"):
        parts.append("Scaling method for constellation = Average Power")
    elif _same(_v, "Peak Power"):
        parts.append("Scaling method for constellation = Peak Power")
    else:
        parts.append("Scaling method for constellation = " + _one(_v))
    # Minimum distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum distance")
    if _v in (None, ''):
        parts.append("Distance between two nearest constellation points = 2")
    else:
        parts.append("Distance between two nearest constellation points = " + _one(_v))
    # Average power, referenced to 1 ohm (watts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Average power, referenced to 1 ohm (watts)")
    if _v in (None, ''):
        parts.append("Average power = 1")
    else:
        parts.append("Average power = " + _one(_v))
    # Peak power, referenced to 1 ohm (watts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak power, referenced to 1 ohm (watts)")
    if _v in (None, ''):
        parts.append("Maximum power = 1")
    else:
        parts.append("Maximum power = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("Rotation of signal constellation = 0")
    else:
        parts.append("Rotation of signal constellation = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit via internal rule")
    else:
        parts.append("Output data type = " + _one(_v))
    # Derotate factor：选择量，按文档取值分支
    _v = _get(values, "Derotate factor")
    if _v is None:
        parts.append("Derotate factor data type = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("Derotate factor data type = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Derotate factor data type = fixdt(1,16)")
    else:
        parts.append("Derotate factor data type = " + _one(_v))
    # Denormalization factor：选择量，按文档取值分支
    _v = _get(values, "Denormalization factor")
    if _v is None:
        parts.append("Denormalization factor data type = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("Denormalization factor data type = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Denormalization factor data type = fixdt(1,16)")
    else:
        parts.append("Denormalization factor data type = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Product output data type = fixdt(1,16)")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("Rounding mode for fixed-point operations = Wrap")
    elif _same(_v, "Wrap"):
        parts.append("Rounding mode for fixed-point operations = Wrap")
    elif _same(_v, "Saturate"):
        parts.append("Rounding mode for fixed-point operations = Saturate")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Option to saturate on integer overflow = off")
    elif _on(_v):
        parts.append("Option to saturate on integer overflow = on")
    else:
        parts.append("Option to saturate on integer overflow = off")
    # Sum：选择量，按文档取值分支
    _v = _get(values, "Sum")
    if _v is None:
        parts.append("Sum data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Sum data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Sum data type = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Sum data type = fixdt(1,16)")
    else:
        parts.append("Sum data type = " + _one(_v))

