# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Turbine-Governors/Governor_Type_1.md
"""块描述：Governor Type 1（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Governor Type 1"
TITLE = "Governor Type 1"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Turbine-Governors/Governor_Type_1.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "IEEE type 1 linearized speed-governing steam turbine model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Governor Type 1 block models a model IEEEG1 steam turbine-governor model IEEEG1. This block allows the modeling of cross-compound units and it has two sets of turbine fractions: LP Fraction, K\\_2, LP Fraction,。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("speed_pu", "input", "Turbine speed scalar"),
    ("Pref", "input", "Speed reference bias scalar"),
    ("Pmech(HP)", "output", "High-pressure mechanical power scalar"),
    ("Pmech(LP)", "output", "Low-pressure mechanical power scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Speed reference (pu)", "Speed reference (pu)", "Speed reference", "value", "1"),
    ("Initial torque (pu)", "Initial torque (pu)", "Initial torque", "value", "0.45"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Governor gain (1/droop), K (pu)", "Governor gain (1/droop), K (pu)", "Gain of governor", "value", "20"),
    ("Lag time constant, T_1 (s)", "Lag time constant, T_1 (s)", "Governor lag time constant", "value", "0.2"),
    ("Lead time constant, T_2 (s)", "Lead time constant, T_2 (s)", "Governor lead time constant", "value", "0"),
    ("Valve position time constant, T_3 (s)", "Valve position time constant, T_3 (s)", "Time constant of valve position", "value", "0.1"),
    ("Maximum valve opening rate, U_o (pu/s)", "Maximum valve opening rate, U_o (pu/s)", "Maximum opening rate of the valve", "value", "0.1"),
    ("Maximum valve closing rate, U_c (pu/s)", "Maximum valve closing rate, U_c (pu/s)", "Maximum closing rate of the valve", "value", "-0.1"),
    ("Maximum valve opening, on MW capability, P_max (pu)", "Maximum valve opening, on MW capability, P_max (pu)", "Maximum opening of the valve on", "value", "MW capability 0.98"),
    ("Minimum valve opening, on MW capability, P_min (pu)", "Minimum valve opening, on MW capability, P_min (pu)", "Minimum opening of the valve, on", "value", "MW capability 0"),
    ("Time constant for steam inlet, T_4 (s)", "Time constant for steam inlet, T_4 (s)", "Time constant of the inlet steam", "value", "0.25"),
    ("HP fraction, K_1", "HP fraction, K_1", "Fraction of high-pressure shaft power", "value", "0.22"),
    ("LP fraction, K2", "LP fraction, K2", "Fraction of low-pressure shaft power", "value", "0"),
    ("Time constant for second boiler pass, T_5 (s)", "Time constant for second boiler pass, T_5 (s)", "Time constant for second boiler pass", "value", "4"),
    ("HP fraction, K_3", "HP fraction, K_3", "Fraction of high-pressure shaft power", "value", "0.22"),
    ("LP fraction, K_4", "LP fraction, K_4", "Fraction of low-pressure shaft power", "value", "0"),
    ("Time constant for third boiler pass, T_6 (s)", "Time constant for third boiler pass, T_6 (s)", "Time constant for third boiler pass", "value", "4"),
    ("HP fraction, K_5", "HP fraction, K_5", "Fraction of high-pressure shaft power", "value", "0.3"),
    ("LP fraction, K_6", "LP fraction, K_6", "Fraction of low-pressure shaft power", "value", "0"),
    ("Time constant for fourth boiler pass, T_7 (s)", "Time constant for fourth boiler pass, T_7 (s)", "Time constant for fourth boiler pass", "value", "0.4"),
    ("HP fraction, K_7", "HP fraction, K_7", "Fraction of high-pressure shaft power", "value", "0.26"),
    ("LP fraction, K_8", "LP fraction, K_8", "Fraction of low-pressure shaft power", "value", "0"),
    ("Deadband", "Deadband", "Deadband width", "value", "0.02"),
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
    # Speed reference (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed reference (pu)")
    if _v in (None, ''):
        parts.append("Speed reference = 1")
    else:
        parts.append("Speed reference = " + _one(_v))
    # Initial torque (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial torque (pu)")
    if _v in (None, ''):
        parts.append("Initial torque = 0.45")
    else:
        parts.append("Initial torque = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Governor gain (1/droop), K (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Governor gain (1/droop), K (pu)")
    if _v in (None, ''):
        parts.append("Gain of governor = 20")
    else:
        parts.append("Gain of governor = " + _one(_v))
    # Lag time constant, T_1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lag time constant, T_1 (s)")
    if _v in (None, ''):
        parts.append("Governor lag time constant = 0.2")
    else:
        parts.append("Governor lag time constant = " + _one(_v))
    # Lead time constant, T_2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lead time constant, T_2 (s)")
    if _v in (None, ''):
        parts.append("Governor lead time constant = 0")
    else:
        parts.append("Governor lead time constant = " + _one(_v))
    # Valve position time constant, T_3 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Valve position time constant, T_3 (s)")
    if _v in (None, ''):
        parts.append("Time constant of valve position = 0.1")
    else:
        parts.append("Time constant of valve position = " + _one(_v))
    # Maximum valve opening rate, U_o (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum valve opening rate, U_o (pu/s)")
    if _v in (None, ''):
        parts.append("Maximum opening rate of the valve = 0.1")
    else:
        parts.append("Maximum opening rate of the valve = " + _one(_v))
    # Maximum valve closing rate, U_c (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum valve closing rate, U_c (pu/s)")
    if _v in (None, ''):
        parts.append("Maximum closing rate of the valve = -0.1")
    else:
        parts.append("Maximum closing rate of the valve = " + _one(_v))
    # Maximum valve opening, on MW capability, P_max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum valve opening, on MW capability, P_max (pu)")
    if _v in (None, ''):
        parts.append("Maximum opening of the valve on = MW capability 0.98")
    else:
        parts.append("Maximum opening of the valve on = " + _one(_v))
    # Minimum valve opening, on MW capability, P_min (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum valve opening, on MW capability, P_min (pu)")
    if _v in (None, ''):
        parts.append("Minimum opening of the valve, on = MW capability 0")
    else:
        parts.append("Minimum opening of the valve, on = " + _one(_v))
    # Time constant for steam inlet, T_4 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for steam inlet, T_4 (s)")
    if _v in (None, ''):
        parts.append("Time constant of the inlet steam = 0.25")
    else:
        parts.append("Time constant of the inlet steam = " + _one(_v))
    # HP fraction, K_1：要填值或数据，取实例值或占位符
    _v = _get(values, "HP fraction, K_1")
    if _v in (None, ''):
        parts.append("Fraction of high-pressure shaft power = 0.22")
    else:
        parts.append("Fraction of high-pressure shaft power = " + _one(_v))
    # LP fraction, K2：要填值或数据，取实例值或占位符
    _v = _get(values, "LP fraction, K2")
    if _v in (None, ''):
        parts.append("Fraction of low-pressure shaft power = 0")
    else:
        parts.append("Fraction of low-pressure shaft power = " + _one(_v))
    # Time constant for second boiler pass, T_5 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for second boiler pass, T_5 (s)")
    if _v in (None, ''):
        parts.append("Time constant for second boiler pass = 4")
    else:
        parts.append("Time constant for second boiler pass = " + _one(_v))
    # HP fraction, K_3：要填值或数据，取实例值或占位符
    _v = _get(values, "HP fraction, K_3")
    if _v in (None, ''):
        parts.append("Fraction of high-pressure shaft power = 0.22")
    else:
        parts.append("Fraction of high-pressure shaft power = " + _one(_v))
    # LP fraction, K_4：要填值或数据，取实例值或占位符
    _v = _get(values, "LP fraction, K_4")
    if _v in (None, ''):
        parts.append("Fraction of low-pressure shaft power = 0")
    else:
        parts.append("Fraction of low-pressure shaft power = " + _one(_v))
    # Time constant for third boiler pass, T_6 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for third boiler pass, T_6 (s)")
    if _v in (None, ''):
        parts.append("Time constant for third boiler pass = 4")
    else:
        parts.append("Time constant for third boiler pass = " + _one(_v))
    # HP fraction, K_5：要填值或数据，取实例值或占位符
    _v = _get(values, "HP fraction, K_5")
    if _v in (None, ''):
        parts.append("Fraction of high-pressure shaft power = 0.3")
    else:
        parts.append("Fraction of high-pressure shaft power = " + _one(_v))
    # LP fraction, K_6：要填值或数据，取实例值或占位符
    _v = _get(values, "LP fraction, K_6")
    if _v in (None, ''):
        parts.append("Fraction of low-pressure shaft power = 0")
    else:
        parts.append("Fraction of low-pressure shaft power = " + _one(_v))
    # Time constant for fourth boiler pass, T_7 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for fourth boiler pass, T_7 (s)")
    if _v in (None, ''):
        parts.append("Time constant for fourth boiler pass = 0.4")
    else:
        parts.append("Time constant for fourth boiler pass = " + _one(_v))
    # HP fraction, K_7：要填值或数据，取实例值或占位符
    _v = _get(values, "HP fraction, K_7")
    if _v in (None, ''):
        parts.append("Fraction of high-pressure shaft power = 0.26")
    else:
        parts.append("Fraction of high-pressure shaft power = " + _one(_v))
    # LP fraction, K_8：要填值或数据，取实例值或占位符
    _v = _get(values, "LP fraction, K_8")
    if _v in (None, ''):
        parts.append("Fraction of low-pressure shaft power = 0")
    else:
        parts.append("Fraction of low-pressure shaft power = " + _one(_v))
    # Deadband：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband")
    if _v in (None, ''):
        parts.append("Deadband width = 0.02")
    else:
        parts.append("Deadband width = " + _one(_v))

