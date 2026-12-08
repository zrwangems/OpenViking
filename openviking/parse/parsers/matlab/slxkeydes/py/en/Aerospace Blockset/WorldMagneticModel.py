# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Gravity/World_Magnetic_Model.md
"""块描述：WorldMagneticModel（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "WorldMagneticModel"
TITLE = "World Magnetic Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Gravity/World_Magnetic_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Calculate Earth's magnetic field at specific location and time using World Magnetic Model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The World Magnetic Model block implements the mathematical representation of the National Geospatial Intelligence Agency (NGA) World Magnetic Model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("h", "input", "Ellipsoidal height scalar"),
    ("μ (deg)", "input", "Latitude scalar"),
    ("l (deg)", "input", "Longitude scalar"),
    ("Decimal Year", "input", "Desired year scalar"),
    ("Magnetic Field (nT)", "output", "Magnetic field vector"),
    ("Horizontal Intensity (nT)", "output", "Horizontal intensity scalar"),
    ("Declination (deg)", "output", "Declination scalar"),
    ("Inclination (deg)", "output", "Inclination scalar"),
    ("Total Intensity (nT)", "output", "Total intensity scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("WMM coefficients", "WMM coefficients", "World Magnetic Model coefficient file WMM2025", "value", "(2025-2030)"),
    ("Custom.COF file", "Custom.COF file", "Custom World Magnetic Model coefficient file", "choice", "'WMM2025COF'"),
    ("Units", "Units", "Input and output units Metric", "choice", "(MKS)"),
    ("Input decimal year", "Input decimal year", "Input decimal year", "toggle", "on"),
    ("Month", "Month", "Input month", "value", "January"),
    ("Day", "Day", "Input day", "choice", "1"),
    ("Year", "Year", "Input year", "choice", "2025"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range action", "choice", "Error"),
    ("Output horizontal intensity", "Output horizontal intensity", "Output horizontal intensity", "toggle", "on"),
    ("Output declination", "Output declination", "Output declination", "toggle", "on"),
    ("Output inclination", "Output inclination", "Output inclination", "toggle", "on"),
    ("Output total intensity", "Output total intensity", "Output total intensity", "toggle", "on"),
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
    # WMM coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "WMM coefficients")
    if _v in (None, ''):
        parts.append("World Magnetic Model coefficient file WMM2025 = (2025-2030)")
    else:
        parts.append("World Magnetic Model coefficient file WMM2025 = " + _one(_v))
    # Custom.COF file：选择量，按文档取值分支
    _v = _get(values, "Custom.COF file")
    if _v is None:
        parts.append("Custom World Magnetic Model coefficient file = 'WMM2025COF'")
    elif _same(_v, "'WMM2025COF'"):
        parts.append("Custom World Magnetic Model coefficient file = 'WMM2025COF'")
    elif _same(_v, "any coefficient file name"):
        parts.append("Custom World Magnetic Model coefficient file = any coefficient file name")
    else:
        parts.append("Custom World Magnetic Model coefficient file = " + _one(_v))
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
    # Input decimal year：开关量，if/else 分支
    _v = _get(values, "Input decimal year")
    if _v is None:
        parts.append("Input decimal year = on")
    elif _on(_v):
        parts.append("Input decimal year = on")
    else:
        parts.append("Input decimal year = off")
    # Month：要填值或数据，取实例值或占位符
    _v = _get(values, "Month")
    if _v in (None, ''):
        parts.append("Input month = January")
    else:
        parts.append("Input month = " + _one(_v))
    # Day：选择量，按文档取值分支
    _v = _get(values, "Day")
    if _v is None:
        parts.append("Input day = 1")
    elif _same(_v, "1"):
        parts.append("Input day = 1")
    elif _same(_v, "1 to 31"):
        parts.append("Input day = 1 to 31")
    else:
        parts.append("Input day = " + _one(_v))
    # Year：选择量，按文档取值分支
    _v = _get(values, "Year")
    if _v is None:
        parts.append("Input year = 2025")
    elif _same(_v, "2025"):
        parts.append("Input year = 2025")
    elif _same(_v, "any year"):
        parts.append("Input year = any year")
    else:
        parts.append("Input year = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range action = Error")
    elif _same(_v, "Error"):
        parts.append("Out-of-range action = Error")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range action = Warning")
    elif _same(_v, "None"):
        parts.append("Out-of-range action = None")
    else:
        parts.append("Out-of-range action = " + _one(_v))
    # Output horizontal intensity：开关量，if/else 分支
    _v = _get(values, "Output horizontal intensity")
    if _v is None:
        parts.append("Output horizontal intensity = on")
    elif _on(_v):
        parts.append("Output horizontal intensity = on")
    else:
        parts.append("Output horizontal intensity = off")
    # Output declination：开关量，if/else 分支
    _v = _get(values, "Output declination")
    if _v is None:
        parts.append("Output declination = on")
    elif _on(_v):
        parts.append("Output declination = on")
    else:
        parts.append("Output declination = off")
    # Output inclination：开关量，if/else 分支
    _v = _get(values, "Output inclination")
    if _v is None:
        parts.append("Output inclination = on")
    elif _on(_v):
        parts.append("Output inclination = on")
    else:
        parts.append("Output inclination = off")
    # Output total intensity：开关量，if/else 分支
    _v = _get(values, "Output total intensity")
    if _v is None:
        parts.append("Output total intensity = on")
    elif _on(_v):
        parts.append("Output total intensity = on")
    else:
        parts.append("Output total intensity = off")

