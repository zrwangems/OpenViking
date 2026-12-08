# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Gravity/WGS84_Gravity_Model.md
"""块描述：GravityWGS84（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "GravityWGS84"
TITLE = "WGS84 Gravity Model"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Gravity/WGS84_Gravity_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement 1984 World Geodetic System (WGS84) representation of Earth's gravity"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The WGS84 Gravity Model block implements the mathematical representation of the geocentric equipotential ellipsoid of the World Geodetic System (WGS84). The block output is the Earth gravity at a specific location."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("μ l h", "input", "Position in geodetic latitude, longitude, and altitude three-element vector | M -by-3 array"),
    ("JD", "input", "Julian date scalar | value greater than 2451545"),
    ("Output 1", "output", "Gravity three-element vector | M -by-3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type of gravity model", "Type of gravity model", "Gravity model method WGS84 Taylor", "choice", "Series"),
    ("Units", "Units", "Units Metric", "choice", "(MKS)"),
    ("Exclude Earth's atmosphere", "Exclude Earth's atmosphere", "Earth atmosphere", "toggle", "on"),
    ("Precessing reference frame", "Precessing reference frame", "Precessing reference frame", "toggle", "on"),
    ("Input Julian date", "Input Julian date", "Julian date", "toggle", "off"),
    ("Month", "Month", "Month", "value", "January"),
    ("Day", "Day", "Day", "choice", "10"),
    ("Year", "Year", "Year", "choice", "2004"),
    ("No centrifugal effects", "No centrifugal effects", "Centrifugal effects", "toggle", "on"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "Warning"),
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
    # Type of gravity model：选择量，按文档取值分支
    _v = _get(values, "Type of gravity model")
    if _v is None:
        parts.append("Gravity model method WGS84 Taylor = Series")
    elif _same(_v, "Series"):
        parts.append("Gravity model method WGS84 Taylor = Series")
    elif _same(_v, "WGS84 Close Approximation"):
        parts.append("Gravity model method WGS84 Taylor = WGS84 Close Approximation")
    elif _same(_v, "WGS84 Exact"):
        parts.append("Gravity model method WGS84 Taylor = WGS84 Exact")
    else:
        parts.append("Gravity model method WGS84 Taylor = " + _one(_v))
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "English"):
        parts.append("Units Metric = English")
    else:
        parts.append("Units Metric = " + _one(_v))
    # Exclude Earth's atmosphere：开关量，if/else 分支
    _v = _get(values, "Exclude Earth's atmosphere")
    if _v is None:
        parts.append("Earth atmosphere = on")
    elif _on(_v):
        parts.append("Earth atmosphere = on")
    else:
        parts.append("Earth atmosphere = off")
    # Precessing reference frame：开关量，if/else 分支
    _v = _get(values, "Precessing reference frame")
    if _v is None:
        parts.append("Precessing reference frame = on")
    elif _on(_v):
        parts.append("Precessing reference frame = on")
    else:
        parts.append("Precessing reference frame = off")
    # Input Julian date：开关量，if/else 分支
    _v = _get(values, "Input Julian date")
    if _v is None:
        parts.append("Julian date = off")
    elif _on(_v):
        parts.append("Julian date = on")
    else:
        parts.append("Julian date = off")
    # Month：要填值或数据，取实例值或占位符
    _v = _get(values, "Month")
    if _v in (None, ''):
        parts.append("Month = January")
    else:
        parts.append("Month = " + _one(_v))
    # Day：选择量，按文档取值分支
    _v = _get(values, "Day")
    if _v is None:
        parts.append("Day = 10")
    elif _same(_v, "10"):
        parts.append("Day = 10")
    elif _same(_v, "1 to 31"):
        parts.append("Day = 1 to 31")
    else:
        parts.append("Day = " + _one(_v))
    # Year：选择量，按文档取值分支
    _v = _get(values, "Year")
    if _v is None:
        parts.append("Year = 2004")
    elif _same(_v, "2004"):
        parts.append("Year = 2004")
    elif _same(_v, "any year"):
        parts.append("Year = any year")
    else:
        parts.append("Year = " + _one(_v))
    # No centrifugal effects：开关量，if/else 分支
    _v = _get(values, "No centrifugal effects")
    if _v is None:
        parts.append("Centrifugal effects = on")
    elif _on(_v):
        parts.append("Centrifugal effects = on")
    else:
        parts.append("Centrifugal effects = off")
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Error"):
        parts.append("Out-of-range block behavior = Error")
    elif _same(_v, "None"):
        parts.append("Out-of-range block behavior = None")
    else:
        parts.append("Out-of-range block behavior = " + _one(_v))

