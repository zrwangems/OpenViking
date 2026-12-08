# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Satellite Communications Toolbox/Modulation/Digital Baseband Modulation/DVBS_APSK_Modulator_Baseband.md
"""块描述：satcomsimulink.internal.DVBSAPSKModulator（Satellite Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "satcomsimulink.internal.DVBSAPSKModulator"
TITLE = "DVBS-APSK Modulator Baseband"
TOOLBOX = "Satellite Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Satellite Communications Toolbox/Modulation/Digital Baseband Modulation/DVBS_APSK_Modulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "DVB-S2/S2X/SH standard-specific APSK modulation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The DVBS-APSK Modulator Baseband block modulates the input signal using Digital Video Broadcasting (DVB-S2/S2X/SH) standard-specific amplitude phase shift keying (APSK) modulation."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal scalar | vector | matrix"),
    ("Out", "output", "DVB-S2/S2X/SH standard-specific APSK modulated signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("DVB standard suffix", "DVB standard suffix", "Standard suffix", "choice", "S2"),
    ("Frame length", "Frame length", "Frame length", "choice", "Normal"),
    ("Modulation order", "Modulation order", "Modulation order", "choice", "16"),
    ("Code identifier", "Code identifier", "Code identifier", "value", "2/3"),
    ("Constellation scaling", "Constellation scaling", "Constellation scaling", "choice", "Outer radius as 1"),
    ("Input type", "Input type", "Input type", "value", None),
    ("Output data type", "Output data type", "Output data type", "choice", "double"),
    ("View Constellation", "View Constellation", "Plot reference constellation button", "action", None),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Code generation"),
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
    # DVB standard suffix：选择量，按文档取值分支
    _v = _get(values, "DVB standard suffix")
    if _v is None:
        parts.append("Standard suffix = S2")
    elif _same(_v, "S2"):
        parts.append("Standard suffix = S2")
    elif _same(_v, "S2X"):
        parts.append("Standard suffix = S2X")
    elif _same(_v, "SH"):
        parts.append("Standard suffix = SH")
    else:
        parts.append("Standard suffix = " + _one(_v))
    # Frame length：选择量，按文档取值分支
    _v = _get(values, "Frame length")
    if _v is None:
        parts.append("Frame length = Normal")
    elif _same(_v, "Normal"):
        parts.append("Frame length = Normal")
    elif _same(_v, "Short"):
        parts.append("Frame length = Short")
    else:
        parts.append("Frame length = " + _one(_v))
    # Modulation order：选择量，按文档取值分支
    _v = _get(values, "Modulation order")
    if _v is None:
        parts.append("Modulation order = 16")
    elif _same(_v, "16"):
        parts.append("Modulation order = 16")
    elif _same(_v, "8"):
        parts.append("Modulation order = 8")
    elif _same(_v, "32"):
        parts.append("Modulation order = 32")
    elif _same(_v, "64"):
        parts.append("Modulation order = 64")
    elif _same(_v, "256"):
        parts.append("Modulation order = 256")
    else:
        parts.append("Modulation order = " + _one(_v))
    # Code identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Code identifier")
    if _v in (None, ''):
        parts.append("Code identifier = 2/3")
    else:
        parts.append("Code identifier = " + _one(_v))
    # Constellation scaling：选择量，按文档取值分支
    _v = _get(values, "Constellation scaling")
    if _v is None:
        parts.append("Constellation scaling = Outer radius as 1")
    elif _same(_v, "Outer radius as 1"):
        parts.append("Constellation scaling = Outer radius as 1")
    elif _same(_v, "Unit average power"):
        parts.append("Constellation scaling = Unit average power")
    else:
        parts.append("Constellation scaling = " + _one(_v))
    # Input type：要填值或数据，取实例值或占位符
    _v = _get(values, "Input type")
    if _v not in (None, ''):
        parts.append("Input type = " + _one(_v))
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
    # View Constellation：按钮型，只有帮助说明
    parts.append("Plot reference constellation")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

