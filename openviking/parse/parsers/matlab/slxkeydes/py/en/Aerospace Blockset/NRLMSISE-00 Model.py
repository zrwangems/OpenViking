# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Atmosphere/NRLMSISE_00_Atmosphere_Model.md
"""块描述：NRLMSISE-00 Model（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NRLMSISE-00 Model"
TITLE = "NRLMSISE-00 Atmosphere Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Atmosphere/NRLMSISE_00_Atmosphere_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement mathematical representation of 2001 United States Naval Research Laboratory Mass Spectrometer and Incoherent Scatter Radar Exosphere"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The NRLMSISE-00 Atmosphere Model block implements the mathematical representation of the 2001 United States Naval Research Laboratory Mass Spectrometer and Incoherent Scatter Radar Exosphere (NRLMSISE-00) of the MSIS® class model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Geodetic latitudes, longitude, and altitude three-element matrix"),
    ("Port_2", "input", "Years array"),
    ("Port_3", "input", "Days array"),
    ("Port_4", "input", "Seconds array"),
    ("Port_5", "input", "Local apparent solar time array"),
    ("Port_6", "input", "81-day average F10.7 flux 150 | array"),
    ("Port_7", "input", "Daily average F10.7 flux 150 | array"),
    ("Port_8", "input", "Magnetic index information N -by-7 array"),
    ("Port_9", "input", "Flags array of 23"),
    ("Port_1", "output", "Temperature N -by-2 array"),
    ("Port_2", "output", "Densities N -by-9 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Input and output units Metric", "choice", "(MKS)"),
    ("Input local apparent solar time", "Input local apparent solar time", "Apparent solar time", "toggle", "off"),
    ("Input flux and magnetic index information", "Input flux and magnetic index information", "Daily F10.7 flux for previous day and magnetic index information", "toggle", "off"),
    ("Source for flags", "Source for flags", "Variation flag source", "choice", "Internal"),
    ("Flags", "Flags", "Variation flags ones(1,23)", "value", None),
    ("Include anomalous oxygen number density in total mass density", "Include anomalous oxygen number density in total mass density", "Anomalous oxygen", "toggle", "off"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "None"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Input and output units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Input and output units Metric = (MKS)")
    elif _same(_v, "English"):
        parts.append("Input and output units Metric = English")
    else:
        parts.append("Input and output units Metric = " + _one(_v))
    # Input local apparent solar time：开关量，if/else 分支
    _v = _get(values, "Input local apparent solar time")
    if _v is None:
        parts.append("Apparent solar time = off")
    elif _on(_v):
        parts.append("Apparent solar time = on")
    else:
        parts.append("Apparent solar time = off")
    # Input flux and magnetic index information：开关量，if/else 分支
    _v = _get(values, "Input flux and magnetic index information")
    if _v is None:
        parts.append("Daily F10.7 flux for previous day and magnetic index information = off")
    elif _on(_v):
        parts.append("Daily F10.7 flux for previous day and magnetic index information = on")
    else:
        parts.append("Daily F10.7 flux for previous day and magnetic index information = off")
    # Source for flags：选择量，按文档取值分支
    _v = _get(values, "Source for flags")
    if _v is None:
        parts.append("Variation flag source = Internal")
    elif _same(_v, "Internal"):
        parts.append("Variation flag source = Internal")
    elif _same(_v, "External"):
        parts.append("Variation flag source = External")
    else:
        parts.append("Variation flag source = " + _one(_v))
    # Flags：要填值或数据，取实例值或占位符
    _v = _get(values, "Flags")
    if _v not in (None, ''):
        parts.append("Variation flags ones(1,23) = " + _one(_v))
    # Include anomalous oxygen number density in total mass density：开关量，if/else 分支
    _v = _get(values, "Include anomalous oxygen number density in total mass density")
    if _v is None:
        parts.append("Anomalous oxygen = off")
    elif _on(_v):
        parts.append("Anomalous oxygen = on")
    else:
        parts.append("Anomalous oxygen = off")
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "None"):
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Error"):
        parts.append("Out-of-range block behavior = Error")
    else:
        parts.append("Out-of-range block behavior = " + _one(_v))

