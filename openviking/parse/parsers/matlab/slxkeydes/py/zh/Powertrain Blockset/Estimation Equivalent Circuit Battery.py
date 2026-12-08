# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Energy Storage and Auxiliary Drive/Network Battery/Estimation_Equivalent_Circuit_Battery.md
"""块描述：Estimation Equivalent Circuit Battery（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Estimation Equivalent Circuit Battery"
TITLE = "Estimation Equivalent Circuit Battery"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Energy Storage and Auxiliary Drive/Network Battery/Estimation_Equivalent_Circuit_Battery.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用查找表确定总电压的电阻-电容 (RC) 电路电池"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Estimation Equivalent Circuit Battery 模块实现一个电阻-电容 (RC) 电路电池模型，该模型使用参数查找表确定电池网络的总电压。这些表是荷电状态 (SOC) 的函数。请考虑将该模块用于估算电池电压和 SOC，而不是用于系统级模型。 为获取 SOC，该模块对充电和放电电流进行积分。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BattCurr", "", "电池网络电流 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("BattVolt", "output", "电池输出电压 scalar"),
    ("BattSoc", "output", "电池 SOC scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of series RC pairs", "Number of series RC pairs", "RC 对", "choice", "1"),
    ("Open circuit voltage Em table data, Em", "Open circuit voltage Em table data, Em", "电压表", "value", "[3.8 3.8 3.8 3.8 3.8 3.8]"),
    ("Series resistance table data, R0", "Series resistance table data, R0", "电阻", "value", "[0.01 0.01 0.01 0.01 0.01 0.01]"),
    ("State of charge breakpoints, SOC_BP", "State of charge breakpoints, SOC_BP", "SOC 断点", "value", "[0.2.4.6.8 1]"),
    ("Battery capacity, BattCap", "Battery capacity, BattCap", "容量", "value", "27.6250"),
    ("Initial battery capacity, BattCapInit", "Initial battery capacity, BattCapInit", "容量", "value", "27.6250"),
    ("Initial capacitor voltage, InitialCapVoltage", "Initial capacitor voltage, InitialCapVoltage", "电压", "value", "0"),
    ("Network resistance table data, R n", "Network resistance table data, R n", "查找表", "value", "[0.005 0.005 0.005 0.005 0.005 0.005]"),
    ("Network capacitance table data, C n", "Network capacitance table data, C n", "查找表", "value", "[10000 10000 10000 10000 10000 10000]"),
    ("Upper Integrator Voltage Limit, Vu", "Upper Integrator Voltage Limit, Vu", "Maximum", "value", "Inf"),
    ("Lower Integrator Voltage Limit, Vl", "Lower Integrator Voltage Limit, Vl", "Minimum", "value", "Inf"),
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
    # Number of series RC pairs：选择量，按文档取值分支
    _v = _get(values, "Number of series RC pairs")
    if _v is None:
        parts.append("RC 对 = 1")
    elif _same(_v, "1"):
        parts.append("RC 对 = 1")
    elif _same(_v, "2"):
        parts.append("RC 对 = 2")
    elif _same(_v, "3"):
        parts.append("RC 对 = 3")
    elif _same(_v, "4"):
        parts.append("RC 对 = 4")
    elif _same(_v, "5"):
        parts.append("RC 对 = 5")
    else:
        parts.append("RC 对 = " + _one(_v))
    # Open circuit voltage Em table data, Em：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage Em table data, Em")
    if _v in (None, ''):
        parts.append("电压表 = [3.8 3.8 3.8 3.8 3.8 3.8]")
    else:
        parts.append("电压表 = " + _one(_v))
    # Series resistance table data, R0：要填值或数据，取实例值或占位符
    _v = _get(values, "Series resistance table data, R0")
    if _v in (None, ''):
        parts.append("电阻 = [0.01 0.01 0.01 0.01 0.01 0.01]")
    else:
        parts.append("电阻 = " + _one(_v))
    # State of charge breakpoints, SOC_BP：要填值或数据，取实例值或占位符
    _v = _get(values, "State of charge breakpoints, SOC_BP")
    if _v in (None, ''):
        parts.append("SOC 断点 = [0.2.4.6.8 1]")
    else:
        parts.append("SOC 断点 = " + _one(_v))
    # Battery capacity, BattCap：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery capacity, BattCap")
    if _v in (None, ''):
        parts.append("容量 = 27.6250")
    else:
        parts.append("容量 = " + _one(_v))
    # Initial battery capacity, BattCapInit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial battery capacity, BattCapInit")
    if _v in (None, ''):
        parts.append("容量 = 27.6250")
    else:
        parts.append("容量 = " + _one(_v))
    # Initial capacitor voltage, InitialCapVoltage：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial capacitor voltage, InitialCapVoltage")
    if _v in (None, ''):
        parts.append("电压 = 0")
    else:
        parts.append("电压 = " + _one(_v))
    # Network resistance table data, R n：要填值或数据，取实例值或占位符
    _v = _get(values, "Network resistance table data, R n")
    if _v in (None, ''):
        parts.append("查找表 = [0.005 0.005 0.005 0.005 0.005 0.005]")
    else:
        parts.append("查找表 = " + _one(_v))
    # Network capacitance table data, C n：要填值或数据，取实例值或占位符
    _v = _get(values, "Network capacitance table data, C n")
    if _v in (None, ''):
        parts.append("查找表 = [10000 10000 10000 10000 10000 10000]")
    else:
        parts.append("查找表 = " + _one(_v))
    # Upper Integrator Voltage Limit, Vu：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper Integrator Voltage Limit, Vu")
    if _v in (None, ''):
        parts.append("Maximum = Inf")
    else:
        parts.append("Maximum = " + _one(_v))
    # Lower Integrator Voltage Limit, Vl：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower Integrator Voltage Limit, Vl")
    if _v in (None, ''):
        parts.append("Minimum = Inf")
    else:
        parts.append("Minimum = " + _one(_v))

