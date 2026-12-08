# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Environment/Celestial Phenomena/Solar_Flux_and_Geomagnetic_Index.md
"""块描述：FluxSolarAndGeomagnetic（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FluxSolarAndGeomagnetic"
TITLE = "Solar Flux and Geomagnetic Index"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Celestial Phenomena/Solar_Flux_and_Geomagnetic_Index.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "返回太阳通量和地磁指数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Solar Flux and Geomagnetic Index 模块从由 aeroReadSpaceWeatherData 函数生成的 aeroSpaceWeatherData.mat MAT 文件中提取太阳通量和地磁指数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Year", "input", "年份 scalar"),
    ("DOY", "input", "年积日 scalar"),
    ("UTC (sec)", "input", "协调世界时 (UCT) scalar"),
    ("T JD", "input", "协调世界时 (UTC) scalar"),
    ("F107A", "output", "F10.7 通量的 81 天平均值 scalar"),
    ("F107", "output", "前一天的每日 F10.7 通量 scalar"),
    ("aph", "output", "磁指数信息 1-by-7 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Space weather data file", "Space weather data file", "空间天气数据的", "choice", "aeroSpaceWeatherData.mat"),
    ("Input time specification", "Input time specification", "输入时间格式", "choice", "Year, day, sec"),
    ("F10.7 extrapolation method", "F10.7 extrapolation method", "f107Average 和 f107Daily 的外插方法", "choice", "None - clip"),
    ("F10.7 extrapolation value", "F10.7 extrapolation value", "要分配给 f107Average 并用于计算 f107Daily 的外插值", "value", "150.0"),
    ("Magnetic index extrapolation method", "Magnetic index extrapolation method", "地磁指数信息的外插方法", "choice", "None - clip"),
    ("Magnetic index extrapolation value", "Magnetic index extrapolation value", "用于计算地磁指数元素的外插值", "value", "4.0"),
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
        parts.append("空间天气数据的 = MAT 文件 aeroSpaceWeatherData.mat")
    elif _same(_v, "aeroSpaceWeatherData.mat"):
        parts.append("空间天气数据的 = MAT 文件 aeroSpaceWeatherData.mat")
    elif _same(_v, "MAT file name"):
        parts.append("空间天气数据的 = MAT file name")
    else:
        parts.append("空间天气数据的 = " + _one(_v))
    # Input time specification：选择量，按文档取值分支
    _v = _get(values, "Input time specification")
    if _v is None:
        parts.append("输入时间格式 = Year, day, sec")
    elif _same(_v, "Year, day, sec"):
        parts.append("输入时间格式 = Year, day, sec")
    elif _same(_v, "Julian date"):
        parts.append("输入时间格式 = Julian date")
    else:
        parts.append("输入时间格式 = " + _one(_v))
    # F10.7 extrapolation method：选择量，按文档取值分支
    _v = _get(values, "F10.7 extrapolation method")
    if _v is None:
        parts.append("f107Average 和 f107Daily 的外插方法 = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("f107Average 和 f107Daily 的外插方法 = None - clip")
    elif _same(_v, "Constant"):
        parts.append("f107Average 和 f107Daily 的外插方法 = Constant")
    elif _same(_v, "Least squares fit"):
        parts.append("f107Average 和 f107Daily 的外插方法 = Least squares fit")
    else:
        parts.append("f107Average 和 f107Daily 的外插方法 = " + _one(_v))
    # F10.7 extrapolation value：要填值或数据，取实例值或占位符
    _v = _get(values, "F10.7 extrapolation value")
    if _v in (None, ''):
        parts.append("要分配给 f107Average 并用于计算 f107Daily 的外插值 = 150.0")
    else:
        parts.append("要分配给 f107Average 并用于计算 f107Daily 的外插值 = " + _one(_v))
    # Magnetic index extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Magnetic index extrapolation method")
    if _v is None:
        parts.append("地磁指数信息的外插方法 = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("地磁指数信息的外插方法 = None - clip")
    elif _same(_v, "Constant"):
        parts.append("地磁指数信息的外插方法 = Constant")
    elif _same(_v, "IGRF"):
        parts.append("地磁指数信息的外插方法 = IGRF")
    else:
        parts.append("地磁指数信息的外插方法 = " + _one(_v))
    # Magnetic index extrapolation value：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetic index extrapolation value")
    if _v in (None, ''):
        parts.append("用于计算地磁指数元素的外插值 = 4.0")
    else:
        parts.append("用于计算地磁指数元素的外插值 = " + _one(_v))

