# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Utility Blocks/EVM_Measurement.md
"""块描述：EVM Measurement（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EVM Measurement"
TITLE = "EVM Measurement"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Utility Blocks/EVM_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure error vector magnitude (EVM)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The EVM Measurement block measures the root mean squared (RMS) EVM, maximum EVM, and percentile EVM of a received signal. EVM is an indication of modulator or demodulator performance. This icon shows the block with all ports enabled."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ref", "input", "Reference signal array"),
    ("Rcv", "input", "Received signal array"),
    ("RMS", "output", "Percentage RMS EVM scalar"),
    ("max", "output", "Maximum percentage EVM scalar"),
    ("X%", "output", "Value below which X % of EVM measurements fall scalar in the range [0, 100]"),
    ("nSym", "output", "Number of symbols positive integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Normalize RMS error vector by", "Normalize RMS error vector by", "Normalization method", "choice", "Average reference signal power"),
    ("Average constellation power", "Average constellation power", "Average constellation power", "value", "1"),
    ("Peak constellation power", "Peak constellation power", "Peak constellation power", "value", "1"),
    ("Reference signal", "Reference signal", "Reference signal source", "choice", "Input port"),
    ("Reference constellation", "Reference constellation", "Reference constellation", "value", "constellation(pskmod((0:3)',4,pi/4,\"bin\"))"),
    ("Measurement interval", "Measurement interval", "Measurement interval source", "choice", "Input length"),
    ("Custom measurement interval", "Custom measurement interval", "Custom measurement interval", "value", "100"),
    ("Averaging dimensions", "Averaging dimensions", "Averaging dimensions", "value", "1"),
    ("Output maximum EVM", "Output maximum EVM", "Option to add max port to output maximum EVM measurements", "toggle", "Off"),
    ("Output X-percentile EVM", "Output X-percentile EVM", "Option to add X% port to output X -percentile EVM measurements", "toggle", "Off"),
    ("X-percentile value (%)", "X-percentile value (%)", "Value below which X % of", "value", "EVM measurements fall 95"),
    ("Output the number of symbols processed", "Output the number of symbols processed", "Option to add nSym port to output number of symbols", "toggle", "Off"),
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
    # Normalize RMS error vector by：选择量，按文档取值分支
    _v = _get(values, "Normalize RMS error vector by")
    if _v is None:
        parts.append("Normalization method = Average reference signal power")
    elif _same(_v, "Average reference signal power"):
        parts.append("Normalization method = Average reference signal power")
    elif _same(_v, "Average constellation power"):
        parts.append("Normalization method = Average constellation power")
    elif _same(_v, "Peak constellation power"):
        parts.append("Normalization method = Peak constellation power")
    else:
        parts.append("Normalization method = " + _one(_v))
    # Average constellation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Average constellation power")
    if _v in (None, ''):
        parts.append("Average constellation power = 1")
    else:
        parts.append("Average constellation power = " + _one(_v))
    # Peak constellation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak constellation power")
    if _v in (None, ''):
        parts.append("Peak constellation power = 1")
    else:
        parts.append("Peak constellation power = " + _one(_v))
    # Reference signal：选择量，按文档取值分支
    _v = _get(values, "Reference signal")
    if _v is None:
        parts.append("Reference signal source = Input port")
    elif _same(_v, "Input port"):
        parts.append("Reference signal source = Input port")
    elif _same(_v, "Estimated from reference constellation"):
        parts.append("Reference signal source = Estimated from reference constellation")
    else:
        parts.append("Reference signal source = " + _one(_v))
    # Reference constellation：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference constellation")
    if _v in (None, ''):
        parts.append("Reference constellation = constellation(pskmod((0:3)',4,pi/4,\"bin\"))")
    else:
        parts.append("Reference constellation = " + _one(_v))
    # Measurement interval：选择量，按文档取值分支
    _v = _get(values, "Measurement interval")
    if _v is None:
        parts.append("Measurement interval source = Input length")
    elif _same(_v, "Input length"):
        parts.append("Measurement interval source = Input length")
    elif _same(_v, "Entire history"):
        parts.append("Measurement interval source = Entire history")
    elif _same(_v, "Custom"):
        parts.append("Measurement interval source = Custom")
    elif _same(_v, "Custom with periodic reset"):
        parts.append("Measurement interval source = Custom with periodic reset")
    else:
        parts.append("Measurement interval source = " + _one(_v))
    # Custom measurement interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom measurement interval")
    if _v in (None, ''):
        parts.append("Custom measurement interval = 100")
    else:
        parts.append("Custom measurement interval = " + _one(_v))
    # Averaging dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Averaging dimensions")
    if _v in (None, ''):
        parts.append("Averaging dimensions = 1")
    else:
        parts.append("Averaging dimensions = " + _one(_v))
    # Output maximum EVM：开关量，if/else 分支
    _v = _get(values, "Output maximum EVM")
    if _v is None:
        parts.append("Option to add max port to output maximum EVM measurements = off")
    elif _on(_v):
        parts.append("Option to add max port to output maximum EVM measurements = on")
    else:
        parts.append("Option to add max port to output maximum EVM measurements = off")
    # Output X-percentile EVM：开关量，if/else 分支
    _v = _get(values, "Output X-percentile EVM")
    if _v is None:
        parts.append("Option to add X% port to output X -percentile EVM measurements = off")
    elif _on(_v):
        parts.append("Option to add X% port to output X -percentile EVM measurements = on")
    else:
        parts.append("Option to add X% port to output X -percentile EVM measurements = off")
    # X-percentile value (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "X-percentile value (%)")
    if _v in (None, ''):
        parts.append("Value below which X % of = EVM measurements fall 95")
    else:
        parts.append("Value below which X % of = " + _one(_v))
    # Output the number of symbols processed：开关量，if/else 分支
    _v = _get(values, "Output the number of symbols processed")
    if _v is None:
        parts.append("Option to add nSym port to output number of symbols = off")
    elif _on(_v):
        parts.append("Option to add nSym port to output number of symbols = on")
    else:
        parts.append("Option to add nSym port to output number of symbols = off")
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

