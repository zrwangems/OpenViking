# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Celestial Phenomena/Solar_Flux_and_Geomagnetic_Index.md
"""块描述：FluxSolarAndGeomagnetic（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FluxSolarAndGeomagnetic"
TITLE = "Solar Flux and Geomagnetic Index"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Celestial Phenomena/Solar_Flux_and_Geomagnetic_Index.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Return solar flux and geomagnetic index"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Solar Flux and Geomagnetic Index block extracts the solar flux and geomagnetic index from the MAT file that is generated as aeroSpaceWeatherData.mat by the aeroReadSpaceWeatherData function."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Year", "input", "Year scalar"),
    ("DOY", "input", "Day of year scalar"),
    ("UTC (sec)", "input", "Coordinated Universal Time (UCT) scalar"),
    ("T JD", "input", "Coordinated Universal Time (UTC) scalar"),
    ("F107A", "output", "81-day average of F10.7 flux scalar"),
    ("F107", "output", "Daily F10.7 flux for previous day scalar"),
    ("aph", "output", "Magnetic index information 1-by-7 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Space weather data file", "Space weather data file", "MAT file of space weather data", "choice", "aeroSpaceWeatherData.mat"),
    ("Input time specification", "Input time specification", "Input time format", "choice", "Year, day, sec"),
    ("F10.7 extrapolation method", "F10.7 extrapolation method", "Extrapolation method for f107Average and f107Daily", "choice", "None - clip"),
    ("F10.7 extrapolation value", "F10.7 extrapolation value", "Extrapolation value to assign to f107Average and to calculate f107Daily", "value", "150.0"),
    ("Magnetic index extrapolation method", "Magnetic index extrapolation method", "Extrapolation method for magnetic index information", "choice", "None - clip"),
    ("Magnetic index extrapolation value", "Magnetic index extrapolation value", "Extrapolation value used to calculate magnetic index elements", "value", "4.0"),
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
    # Space weather data file：选择量，按文档取值分支
    _v = _get(values, "Space weather data file")
    if _v is None:
        parts.append("MAT file of space weather data = aeroSpaceWeatherData.mat")
    elif _same(_v, "aeroSpaceWeatherData.mat"):
        parts.append("MAT file of space weather data = aeroSpaceWeatherData.mat")
    elif _same(_v, "MAT file name"):
        parts.append("MAT file of space weather data = MAT file name")
    else:
        parts.append("MAT file of space weather data = " + _one(_v))
    # Input time specification：选择量，按文档取值分支
    _v = _get(values, "Input time specification")
    if _v is None:
        parts.append("Input time format = Year, day, sec")
    elif _same(_v, "Year, day, sec"):
        parts.append("Input time format = Year, day, sec")
    elif _same(_v, "Julian date"):
        parts.append("Input time format = Julian date")
    else:
        parts.append("Input time format = " + _one(_v))
    # F10.7 extrapolation method：选择量，按文档取值分支
    _v = _get(values, "F10.7 extrapolation method")
    if _v is None:
        parts.append("Extrapolation method for f107Average and f107Daily = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("Extrapolation method for f107Average and f107Daily = None - clip")
    elif _same(_v, "Constant"):
        parts.append("Extrapolation method for f107Average and f107Daily = Constant")
    elif _same(_v, "Least squares fit"):
        parts.append("Extrapolation method for f107Average and f107Daily = Least squares fit")
    else:
        parts.append("Extrapolation method for f107Average and f107Daily = " + _one(_v))
    # F10.7 extrapolation value：要填值或数据，取实例值或占位符
    _v = _get(values, "F10.7 extrapolation value")
    if _v in (None, ''):
        parts.append("Extrapolation value to assign to f107Average and to calculate f107Daily = 150.0")
    else:
        parts.append("Extrapolation value to assign to f107Average and to calculate f107Daily = " + _one(_v))
    # Magnetic index extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Magnetic index extrapolation method")
    if _v is None:
        parts.append("Extrapolation method for magnetic index information = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("Extrapolation method for magnetic index information = None - clip")
    elif _same(_v, "Constant"):
        parts.append("Extrapolation method for magnetic index information = Constant")
    elif _same(_v, "IGRF"):
        parts.append("Extrapolation method for magnetic index information = IGRF")
    else:
        parts.append("Extrapolation method for magnetic index information = " + _one(_v))
    # Magnetic index extrapolation value：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetic index extrapolation value")
    if _v in (None, ''):
        parts.append("Extrapolation value used to calculate magnetic index elements = 4.0")
    else:
        parts.append("Extrapolation value used to calculate magnetic index elements = " + _one(_v))

