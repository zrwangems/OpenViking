# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Battery/BMS/Current Management/Battery_Discharging_Current_Limit.md
"""块描述：Battery Discharging Current Limit（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Battery Discharging Current Limit"
TITLE = "Battery Discharging Current Limit"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Battery/BMS/Current Management/Battery_Discharging_Current_Limit.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Maximum battery discharging current"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Battery Discharging Current Limit block calculates the maximum discharging current of a battery. Limiting the charging and discharging currents is an important consideration when you model battery packs."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("CellVoltage", "input", "Cell voltages, V scalar | vector"),
    ("CellTemperature", "input", "Temperature of cells, K scalar | vector"),
    ("CurrentLimit", "output", "Charging current limit for battery pack scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify inputs as [Min,Max]", "Specify inputs as [Min,Max]", "Option to specify inputs as minimum and maximum values", "toggle", "off"),
    ("Cell undervoltage limit (V)", "Cell undervoltage limit (V)", "Undervoltage limit for cell", "value", "2.5"),
    ("Terminal resistance (ohm)", "Terminal resistance (ohm)", "Terminal resistance", "value", "0.0025"),
    ("Vector of temperatures, T", "Vector of temperatures, T", "Cell temperatures", "value", "[243.15, 258.15, 273.15, 288.15, 303.15, 318.15, 333.15]"),
    ("Current limit for coolest cell, iCool(T), (A)", "Current limit for coolest cell, iCool(T), (A)", "Current limit for coolest cell", "value", "[ 0, 0, 0, 0, 100, 100, 100]"),
    ("Current limit for hottest cell, iHot(T), (A)", "Current limit for hottest cell, iHot(T), (A)", "Current limit for hottest cell", "value", "[100, 100, 100, 100, 0, 0, 0]"),
    ("Algorithm data type", "Algorithm data type", "Option to choose data type for block algorithm", "choice", "Inherit: auto"),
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
    # Specify inputs as [Min,Max]：开关量，if/else 分支
    _v = _get(values, "Specify inputs as [Min,Max]")
    if _v is None:
        parts.append("Option to specify inputs as minimum and maximum values = off")
    elif _on(_v):
        parts.append("Option to specify inputs as minimum and maximum values = on")
    else:
        parts.append("Option to specify inputs as minimum and maximum values = off")
    # Cell undervoltage limit (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Cell undervoltage limit (V)")
    if _v in (None, ''):
        parts.append("Undervoltage limit for cell = 2.5")
    else:
        parts.append("Undervoltage limit for cell = " + _one(_v))
    # Terminal resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Terminal resistance (ohm)")
    if _v in (None, ''):
        parts.append("Terminal resistance = 0.0025")
    else:
        parts.append("Terminal resistance = " + _one(_v))
    # Vector of temperatures, T：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of temperatures, T")
    if _v in (None, ''):
        parts.append("Cell temperatures = [243.15, 258.15, 273.15, 288.15, 303.15, 318.15, 333.15]")
    else:
        parts.append("Cell temperatures = " + _one(_v))
    # Current limit for coolest cell, iCool(T), (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current limit for coolest cell, iCool(T), (A)")
    if _v in (None, ''):
        parts.append("Current limit for coolest cell = [ 0, 0, 0, 0, 100, 100, 100]")
    else:
        parts.append("Current limit for coolest cell = " + _one(_v))
    # Current limit for hottest cell, iHot(T), (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current limit for hottest cell, iHot(T), (A)")
    if _v in (None, ''):
        parts.append("Current limit for hottest cell = [100, 100, 100, 100, 0, 0, 0]")
    else:
        parts.append("Current limit for hottest cell = " + _one(_v))
    # Algorithm data type：选择量，按文档取值分支
    _v = _get(values, "Algorithm data type")
    if _v is None:
        parts.append("Option to choose data type for block algorithm = Inherit: auto")
    elif _same(_v, "Inherit: auto"):
        parts.append("Option to choose data type for block algorithm = Inherit: auto")
    elif _same(_v, "double"):
        parts.append("Option to choose data type for block algorithm = double")
    elif _same(_v, "single"):
        parts.append("Option to choose data type for block algorithm = single")
    else:
        parts.append("Option to choose data type for block algorithm = " + _one(_v))

