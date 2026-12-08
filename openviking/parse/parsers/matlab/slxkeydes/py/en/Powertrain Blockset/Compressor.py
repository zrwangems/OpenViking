# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Combustion Engine Components/Boost/Compressor.md
"""块描述：Compressor（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Compressor"
TITLE = "Compressor"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Boost/Compressor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compressor for boosted engines"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Compressor block simulates engine boost by using the drive shaft energy to increase the intake manifold pressure. The block is a component of supercharger and turbocharger models."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ds", "input", "Drive shaft speed two-way connector port"),
    ("A", "input", "Inlet pressure, temperature, enthalpy, mass fractions two-way connector port"),
    ("B", "input", "Outlet pressure, temperature, enthalpy, mass fractions two-way connector port"),
    ("Info", "output", "Bus signal bus"),
    ("Ds", "output", "Drive shaft torque two-way connector port"),
    ("A", "output", "Inlet mass flow rate, heat flow rate, temperature, mass fractions two-way connector port"),
    ("B", "output", "Outlet mass flow rate, heat flow rate, temperature, mass fractions two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Calibrate Performance Maps", "Calibrate Performance Maps", "Calibrate tables with measured data selection", "value", None),
    ("Corrected mass flow rate table, mdot_corr_tbl", "Corrected mass flow rate table, mdot_corr_tbl", "Lookup table array", "value", None),
    ("Efficiency table, eta_comp_tbl", "Efficiency table, eta_comp_tbl", "Lookup table array", "value", None),
    ("Corrected speed breakpoints, w_corr_bpts1", "Corrected speed breakpoints, w_corr_bpts1", "Breakpoints vector", "value", None),
    ("Pressure ratio breakpoints, Pr_bpts2", "Pressure ratio breakpoints, Pr_bpts2", "Breakpoints vector", "value", None),
    ("Reference temperature, T_ref", "Reference temperature, T_ref", "Reference", "value", "293.15"),
    ("Reference pressure, P_ref", "Reference pressure, P_ref", "Reference", "value", "101325"),
    ("Ideal gas constant, R", "Ideal gas constant, R", "Constant", "value", "287"),
    ("Specific heat at constant pressure, cp", "Specific heat at constant pressure, cp", "Specific heat", "value", "1005"),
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
    # Calibrate Performance Maps：要填值或数据，取实例值或占位符
    _v = _get(values, "Calibrate Performance Maps")
    if _v not in (None, ''):
        parts.append("Calibrate tables with measured data selection = " + _one(_v))
    # Corrected mass flow rate table, mdot_corr_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Corrected mass flow rate table, mdot_corr_tbl")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Efficiency table, eta_comp_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency table, eta_comp_tbl")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Corrected speed breakpoints, w_corr_bpts1：要填值或数据，取实例值或占位符
    _v = _get(values, "Corrected speed breakpoints, w_corr_bpts1")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Pressure ratio breakpoints, Pr_bpts2：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure ratio breakpoints, Pr_bpts2")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Reference temperature, T_ref：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference temperature, T_ref")
    if _v in (None, ''):
        parts.append("Reference = 293.15")
    else:
        parts.append("Reference = " + _one(_v))
    # Reference pressure, P_ref：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference pressure, P_ref")
    if _v in (None, ''):
        parts.append("Reference = 101325")
    else:
        parts.append("Reference = " + _one(_v))
    # Ideal gas constant, R：要填值或数据，取实例值或占位符
    _v = _get(values, "Ideal gas constant, R")
    if _v in (None, ''):
        parts.append("Constant = 287")
    else:
        parts.append("Constant = " + _one(_v))
    # Specific heat at constant pressure, cp：要填值或数据，取实例值或占位符
    _v = _get(values, "Specific heat at constant pressure, cp")
    if _v in (None, ''):
        parts.append("Specific heat = 1005")
    else:
        parts.append("Specific heat = " + _one(_v))

