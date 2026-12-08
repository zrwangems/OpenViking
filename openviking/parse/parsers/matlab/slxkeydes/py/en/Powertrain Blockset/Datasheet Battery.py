# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Energy Storage and Auxiliary Drive/Datasheet Battery/Datasheet_Battery.md
"""块描述：Datasheet Battery（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Datasheet Battery"
TITLE = "Datasheet Battery"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Energy Storage and Auxiliary Drive/Datasheet Battery/Datasheet_Battery.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Lithium-ion, lithium-polymer, or lead-acid battery"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Datasheet Battery block implements a lithium-ion, lithium-polymer, or lead-acid battery that you can parameterize using manufacturer data."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("CapInit", "unknown", "Battery capacity scalar"),
    ("BattCurr", "unknown", "Battery load current scalar"),
    ("BattTemp", "unknown", "Battery temperature scalar"),
    ("Info", "output", "Bus signal bus"),
    ("BattVolt", "output", "Battery output voltage scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial battery capacity", "Initial battery capacity", "Input or parameter", "choice", "Parameter"),
    ("Output battery voltage", "Output battery voltage", "Unfiltered or Filter", "choice", "Unfiltered"),
    ("Rated capacity at nominal temperature, BattChargeMax", "Rated capacity at nominal temperature, BattChargeMax", "Constant", "value", "100"),
    ("Open circuit voltage table data, Em", "Open circuit voltage table data, Em", "1-D lookup table 1 -by- P matrix", "value", None),
    ("State of charge breakpoints for open circuit voltage, SOCEmBp", "State of charge breakpoints for open circuit voltage, SOCEmBp", "Breakpoints 1 -by- P matrix", "value", None),
    ("Internal resistance table data, RInt", "Internal resistance table data, RInt", "2-D lookup table N -by- M matrix", "value", None),
    ("Battery temperature breakpoints, BattTempBp", "Battery temperature breakpoints, BattTempBp", "Breakpoints", "value", "[243.1 253.1 263.1 273.1 283.1 298.1 313.1]"),
    ("State of charge breakpoints for internal resistance, SOCRintBp", "State of charge breakpoints for internal resistance, SOCRintBp", "Breakpoints", "value", "[0 0.2 0.4 0.6 0.8 1]"),
    ("Number of cells in series, Ns", "Number of cells in series, Ns", "Integer", "value", "1"),
    ("Number of cells in parallel, Np", "Number of cells in parallel, Np", "Integer", "value", "1"),
    ("Initial battery capacity, BattCapInit", "Initial battery capacity, BattCapInit", "Capacity", "value", "100"),
    ("Output battery voltage time constant, Tc", "Output battery voltage time constant, Tc", "Filter time constant", "value", "1/1000"),
    ("Output battery voltage initial value, Vinit", "Output battery voltage initial value, Vinit", "Filter initial voltage", "value", "4.221"),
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
    # Initial battery capacity：选择量，按文档取值分支
    _v = _get(values, "Initial battery capacity")
    if _v is None:
        parts.append("Input or parameter = Parameter")
    elif _same(_v, "Parameter"):
        parts.append("Input or parameter = Parameter")
    elif _same(_v, "External Input"):
        parts.append("Input or parameter = External Input")
    else:
        parts.append("Input or parameter = " + _one(_v))
    # Output battery voltage：选择量，按文档取值分支
    _v = _get(values, "Output battery voltage")
    if _v is None:
        parts.append("Unfiltered or Filter = Unfiltered")
    elif _same(_v, "Unfiltered"):
        parts.append("Unfiltered or Filter = Unfiltered")
    elif _same(_v, "Filtered"):
        parts.append("Unfiltered or Filter = Filtered")
    else:
        parts.append("Unfiltered or Filter = " + _one(_v))
    # Rated capacity at nominal temperature, BattChargeMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated capacity at nominal temperature, BattChargeMax")
    if _v in (None, ''):
        parts.append("Constant = 100")
    else:
        parts.append("Constant = " + _one(_v))
    # Open circuit voltage table data, Em：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage table data, Em")
    if _v not in (None, ''):
        parts.append("1-D lookup table 1 -by- P matrix = " + _one(_v))
    # State of charge breakpoints for open circuit voltage, SOCEmBp：要填值或数据，取实例值或占位符
    _v = _get(values, "State of charge breakpoints for open circuit voltage, SOCEmBp")
    if _v not in (None, ''):
        parts.append("Breakpoints 1 -by- P matrix = " + _one(_v))
    # Internal resistance table data, RInt：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal resistance table data, RInt")
    if _v not in (None, ''):
        parts.append("2-D lookup table N -by- M matrix = " + _one(_v))
    # Battery temperature breakpoints, BattTempBp：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery temperature breakpoints, BattTempBp")
    if _v in (None, ''):
        parts.append("Breakpoints = [243.1 253.1 263.1 273.1 283.1 298.1 313.1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # State of charge breakpoints for internal resistance, SOCRintBp：要填值或数据，取实例值或占位符
    _v = _get(values, "State of charge breakpoints for internal resistance, SOCRintBp")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 0.2 0.4 0.6 0.8 1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Number of cells in series, Ns：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cells in series, Ns")
    if _v in (None, ''):
        parts.append("Integer = 1")
    else:
        parts.append("Integer = " + _one(_v))
    # Number of cells in parallel, Np：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cells in parallel, Np")
    if _v in (None, ''):
        parts.append("Integer = 1")
    else:
        parts.append("Integer = " + _one(_v))
    # Initial battery capacity, BattCapInit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial battery capacity, BattCapInit")
    if _v in (None, ''):
        parts.append("Capacity = 100")
    else:
        parts.append("Capacity = " + _one(_v))
    # Output battery voltage time constant, Tc：要填值或数据，取实例值或占位符
    _v = _get(values, "Output battery voltage time constant, Tc")
    if _v in (None, ''):
        parts.append("Filter time constant = 1/1000")
    else:
        parts.append("Filter time constant = " + _one(_v))
    # Output battery voltage initial value, Vinit：要填值或数据，取实例值或占位符
    _v = _get(values, "Output battery voltage initial value, Vinit")
    if _v in (None, ''):
        parts.append("Filter initial voltage = 4.221")
    else:
        parts.append("Filter initial voltage = " + _one(_v))

