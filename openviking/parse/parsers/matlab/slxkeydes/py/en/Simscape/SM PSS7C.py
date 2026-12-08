# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_PSS7C.md
"""块描述：SM PSS7C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM PSS7C"
TITLE = "SM PSS7C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_PSS7C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time single input PSS7C power system stabilizer"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM PSS7C block implements a double-input PSS7C power system stabilizer (PSS) that maintains rotor angle stability in a synchronous machine (SM) in conformance with IEEE 421.5-2016[[1]](smpss7c.html#mw_e0992552-776f-472f-8984-5a2ffa62ed6…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_SI1", "input", "Speed, frequency, or power scalar"),
    ("V_SI2", "input", "Electrical power scalar"),
    ("V_ST", "output", "Stabilization speed, frequency, or power scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Power system stabilizer main gain, K_S1 (pu)", "Power system stabilizer main gain, K_S1 (pu)", "Power system stabilizer forward path gain", "value", "50"),
    ("Power system stabilizer gain, K_S2 (pu)", "Power system stabilizer gain, K_S2 (pu)", "Power system stabilizer transducer gain", "value", "0.7052"),
    ("Power system stabilizer gain, K_S3 (pu)", "Power system stabilizer gain, K_S3 (pu)", "Power system stabilizer gain", "value", "1"),
    ("PSS transducer time constant, T_6 (s)", "PSS transducer time constant, T_6 (s)", "Transducer time constant 6", "value", "0"),
    ("PSS transducer time constant, T_7 (s)", "PSS transducer time constant, T_7 (s)", "Transducer time constant 7", "value", "10"),
    ("PSS washout time constant, T_w1 (s)", "PSS washout time constant, T_w1 (s)", "Washout time constant 1", "value", "10"),
    ("PSS washout time constant, T_w2 (s)", "PSS washout time constant, T_w2 (s)", "Washout time constant 2", "value", "10"),
    ("PSS washout time constant, T_w3 (s)", "PSS washout time constant, T_w3 (s)", "Washout time constant 3", "value", "10"),
    ("PSS washout time constant, T_w4 (s)", "PSS washout time constant, T_w4 (s)", "Washout time constant 4", "value", "0"),
    ("PSS transducer time constant, T_8 (s)", "PSS transducer time constant, T_8 (s)", "Transducer time constant 8", "value", "0.5"),
    ("PSS washout time constant, T_9 (s)", "PSS washout time constant, T_9 (s)", "Washout time constant 9", "value", "0.1"),
    ("Denominator exponent for ramp-track filter, M", "Denominator exponent for ramp-track filter, M", "Exponent of denominator of the ramp-track filter", "value", "5"),
    ("Overall exponent for ramp-track filter, N", "Overall exponent for ramp-track filter, N", "Overall exponent of ramp-track filter", "value", "1"),
    ("PSS canonical gain 0, K_0 (pu)", "PSS canonical gain 0, K_0 (pu)", "Power system stabilizer canonical gain 0", "value", "0.399"),
    ("PSS canonical gain 1, K_1 (pu)", "PSS canonical gain 1, K_1 (pu)", "Power system stabilizer canonical gain 1", "value", "1.8462"),
    ("PSS canonical gain 2, K_2 (pu)", "PSS canonical gain 2, K_2 (pu)", "Power system stabilizer canonical gain 2", "value", "0.4231"),
    ("PSS canonical gain 3, K_3 (pu)", "PSS canonical gain 3, K_3 (pu)", "Power system stabilizer canonical gain 3", "value", "0.2104"),
    ("PSS canonical gain 4, K_4 (pu)", "PSS canonical gain 4, K_4 (pu)", "Power system stabilizer canonical gain 4", "value", "0"),
    ("PSS third block gain, K_i3 (pu)", "PSS third block gain, K_i3 (pu)", "Power system stabilizer third block gain", "value", "1"),
    ("PSS fourth block gain, K_i4 (pu)", "PSS fourth block gain, K_i4 (pu)", "Power system stabilizer fourth block gain", "value", "0"),
    ("PSS time constant (first block), T_i1 (s)", "PSS time constant (first block), T_i1 (s)", "Power system stabilizer time constant for the first block", "value", "0.03"),
    ("PSS time constant (second block), T_i2 (s)", "PSS time constant (second block), T_i2 (s)", "Power system stabilizer time constant for the second block", "value", "0.0293"),
    ("PSS time constant (third block), T_i3 (s)", "PSS time constant (third block), T_i3 (s)", "Power system stabilizer time constant for the third block", "value", "0.2804"),
    ("PSS time constant (fourth block), T_i4 (s)", "PSS time constant (fourth block), T_i4 (s)", "Power system stabilizer time constant for the fourth block", "value", "1"),
    ("Maximum PSS output, V_STmax (pu)", "Maximum PSS output, V_STmax (pu)", "Maximum stabilization", "value", "0.05"),
    ("Minimum PSS output, V_STmin (pu)", "Minimum PSS output, V_STmin (pu)", "Minimum stabilization", "value", "-0.05"),
    ("Input signal #1 maximum limit, V_S1max (pu)", "Input signal #1 maximum limit, V_S1max (pu)", "Maximum limit for the first input", "value", "2"),
    ("Input signal #1 minimum limit, V_S1min (pu)", "Input signal #1 minimum limit, V_S1min (pu)", "Minimum limit for the first input", "value", "-2"),
    ("Input signal #2 maximum limit, V_S2max (pu)", "Input signal #2 maximum limit, V_S2max (pu)", "Maximum limit for the second input", "value", "2"),
    ("Input signal #2 minimum limit, V_S2min (pu)", "Input signal #2 minimum limit, V_S2min (pu)", "Minimum limit for the second input", "value", "-2"),
    ("Generator MW threshold for PSS activation, P_PSSon (pu)", "Generator MW threshold for PSS activation, P_PSSon (pu)", "Generator threshold for power system stabilizer activation", "value", "0"),
    ("Generator MW threshold for PSS de-activation, P_PSSoff (pu)", "Generator MW threshold for PSS de-activation, P_PSSoff (pu)", "Generator threshold for power system stabilizer deactivation", "value", "0"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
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
    # Power system stabilizer main gain, K_S1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power system stabilizer main gain, K_S1 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer forward path gain = 50")
    else:
        parts.append("Power system stabilizer forward path gain = " + _one(_v))
    # Power system stabilizer gain, K_S2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power system stabilizer gain, K_S2 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer transducer gain = 0.7052")
    else:
        parts.append("Power system stabilizer transducer gain = " + _one(_v))
    # Power system stabilizer gain, K_S3 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power system stabilizer gain, K_S3 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer gain = 1")
    else:
        parts.append("Power system stabilizer gain = " + _one(_v))
    # PSS transducer time constant, T_6 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS transducer time constant, T_6 (s)")
    if _v in (None, ''):
        parts.append("Transducer time constant 6 = 0")
    else:
        parts.append("Transducer time constant 6 = " + _one(_v))
    # PSS transducer time constant, T_7 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS transducer time constant, T_7 (s)")
    if _v in (None, ''):
        parts.append("Transducer time constant 7 = 10")
    else:
        parts.append("Transducer time constant 7 = " + _one(_v))
    # PSS washout time constant, T_w1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS washout time constant, T_w1 (s)")
    if _v in (None, ''):
        parts.append("Washout time constant 1 = 10")
    else:
        parts.append("Washout time constant 1 = " + _one(_v))
    # PSS washout time constant, T_w2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS washout time constant, T_w2 (s)")
    if _v in (None, ''):
        parts.append("Washout time constant 2 = 10")
    else:
        parts.append("Washout time constant 2 = " + _one(_v))
    # PSS washout time constant, T_w3 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS washout time constant, T_w3 (s)")
    if _v in (None, ''):
        parts.append("Washout time constant 3 = 10")
    else:
        parts.append("Washout time constant 3 = " + _one(_v))
    # PSS washout time constant, T_w4 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS washout time constant, T_w4 (s)")
    if _v in (None, ''):
        parts.append("Washout time constant 4 = 0")
    else:
        parts.append("Washout time constant 4 = " + _one(_v))
    # PSS transducer time constant, T_8 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS transducer time constant, T_8 (s)")
    if _v in (None, ''):
        parts.append("Transducer time constant 8 = 0.5")
    else:
        parts.append("Transducer time constant 8 = " + _one(_v))
    # PSS washout time constant, T_9 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS washout time constant, T_9 (s)")
    if _v in (None, ''):
        parts.append("Washout time constant 9 = 0.1")
    else:
        parts.append("Washout time constant 9 = " + _one(_v))
    # Denominator exponent for ramp-track filter, M：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator exponent for ramp-track filter, M")
    if _v in (None, ''):
        parts.append("Exponent of denominator of the ramp-track filter = 5")
    else:
        parts.append("Exponent of denominator of the ramp-track filter = " + _one(_v))
    # Overall exponent for ramp-track filter, N：要填值或数据，取实例值或占位符
    _v = _get(values, "Overall exponent for ramp-track filter, N")
    if _v in (None, ''):
        parts.append("Overall exponent of ramp-track filter = 1")
    else:
        parts.append("Overall exponent of ramp-track filter = " + _one(_v))
    # PSS canonical gain 0, K_0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS canonical gain 0, K_0 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer canonical gain 0 = 0.399")
    else:
        parts.append("Power system stabilizer canonical gain 0 = " + _one(_v))
    # PSS canonical gain 1, K_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS canonical gain 1, K_1 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer canonical gain 1 = 1.8462")
    else:
        parts.append("Power system stabilizer canonical gain 1 = " + _one(_v))
    # PSS canonical gain 2, K_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS canonical gain 2, K_2 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer canonical gain 2 = 0.4231")
    else:
        parts.append("Power system stabilizer canonical gain 2 = " + _one(_v))
    # PSS canonical gain 3, K_3 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS canonical gain 3, K_3 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer canonical gain 3 = 0.2104")
    else:
        parts.append("Power system stabilizer canonical gain 3 = " + _one(_v))
    # PSS canonical gain 4, K_4 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS canonical gain 4, K_4 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer canonical gain 4 = 0")
    else:
        parts.append("Power system stabilizer canonical gain 4 = " + _one(_v))
    # PSS third block gain, K_i3 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS third block gain, K_i3 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer third block gain = 1")
    else:
        parts.append("Power system stabilizer third block gain = " + _one(_v))
    # PSS fourth block gain, K_i4 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS fourth block gain, K_i4 (pu)")
    if _v in (None, ''):
        parts.append("Power system stabilizer fourth block gain = 0")
    else:
        parts.append("Power system stabilizer fourth block gain = " + _one(_v))
    # PSS time constant (first block), T_i1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS time constant (first block), T_i1 (s)")
    if _v in (None, ''):
        parts.append("Power system stabilizer time constant for the first block = 0.03")
    else:
        parts.append("Power system stabilizer time constant for the first block = " + _one(_v))
    # PSS time constant (second block), T_i2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS time constant (second block), T_i2 (s)")
    if _v in (None, ''):
        parts.append("Power system stabilizer time constant for the second block = 0.0293")
    else:
        parts.append("Power system stabilizer time constant for the second block = " + _one(_v))
    # PSS time constant (third block), T_i3 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS time constant (third block), T_i3 (s)")
    if _v in (None, ''):
        parts.append("Power system stabilizer time constant for the third block = 0.2804")
    else:
        parts.append("Power system stabilizer time constant for the third block = " + _one(_v))
    # PSS time constant (fourth block), T_i4 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS time constant (fourth block), T_i4 (s)")
    if _v in (None, ''):
        parts.append("Power system stabilizer time constant for the fourth block = 1")
    else:
        parts.append("Power system stabilizer time constant for the fourth block = " + _one(_v))
    # Maximum PSS output, V_STmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum PSS output, V_STmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum stabilization = 0.05")
    else:
        parts.append("Maximum stabilization = " + _one(_v))
    # Minimum PSS output, V_STmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum PSS output, V_STmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum stabilization = -0.05")
    else:
        parts.append("Minimum stabilization = " + _one(_v))
    # Input signal #1 maximum limit, V_S1max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input signal #1 maximum limit, V_S1max (pu)")
    if _v in (None, ''):
        parts.append("Maximum limit for the first input = 2")
    else:
        parts.append("Maximum limit for the first input = " + _one(_v))
    # Input signal #1 minimum limit, V_S1min (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input signal #1 minimum limit, V_S1min (pu)")
    if _v in (None, ''):
        parts.append("Minimum limit for the first input = -2")
    else:
        parts.append("Minimum limit for the first input = " + _one(_v))
    # Input signal #2 maximum limit, V_S2max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input signal #2 maximum limit, V_S2max (pu)")
    if _v in (None, ''):
        parts.append("Maximum limit for the second input = 2")
    else:
        parts.append("Maximum limit for the second input = " + _one(_v))
    # Input signal #2 minimum limit, V_S2min (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input signal #2 minimum limit, V_S2min (pu)")
    if _v in (None, ''):
        parts.append("Minimum limit for the second input = -2")
    else:
        parts.append("Minimum limit for the second input = " + _one(_v))
    # Generator MW threshold for PSS activation, P_PSSon (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Generator MW threshold for PSS activation, P_PSSon (pu)")
    if _v in (None, ''):
        parts.append("Generator threshold for power system stabilizer activation = 0")
    else:
        parts.append("Generator threshold for power system stabilizer activation = " + _one(_v))
    # Generator MW threshold for PSS de-activation, P_PSSoff (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Generator MW threshold for PSS de-activation, P_PSSoff (pu)")
    if _v in (None, ''):
        parts.append("Generator threshold for power system stabilizer deactivation = 0")
    else:
        parts.append("Generator threshold for power system stabilizer deactivation = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))

