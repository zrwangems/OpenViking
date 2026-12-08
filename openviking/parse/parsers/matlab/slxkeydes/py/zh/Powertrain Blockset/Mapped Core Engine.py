# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Combustion Engine Components/Core Engine/Mapped_Core_Engine.md
"""块描述：Mapped Core Engine（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Mapped Core Engine"
TITLE = "Mapped Core Engine"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Core Engine/Mapped_Core_Engine.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用查找表的稳态核心发动机模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Mapped Core Engine 模块使用功率、空气质量流量、燃料流量、排气温度、效率和排放性能查找表来实现稳态核心发动机模型。您可以将该模块用于： 硬件在环 (HIL) 发动机控制设计、车辆级燃油经济性和性能仿真。 该模块允许您为这些发动机特性指定查找表。查找表是发动机负荷 L 和发动机转速 N 的函数。如果您选择 Input engine temperature，则这些表也是发动机温度 T 的函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("<TrqCmd>", "input", "发动机负荷 TrqCmd"),
    ("<EngSpd>", "input", "发动机转速 EngSpd"),
    ("<EngTemp>", "input", "发动机温度 EngTemp"),
    ("<EngTrq>", "output", "功率 EngTrq"),
    ("<IntkAirMassFlw>", "output", "空气质量流量 IntkAirMassFlw"),
    ("<FuelMassFlw>", "output", "燃油流量 FuelMassFlw"),
    ("<ExhManGasTemp>", "output", "排气温度 ExhManGasTemp"),
    ("<Bsfc>", "output", "效率 Bsfc"),
    ("<EoHC>", "output", "碳氢化合物排放 EoHC"),
    ("<EoCO>", "output", "一氧化碳排放 EoCO"),
    ("<EoNOx>", "output", "一氧化氮和二氧化氮排放 EoNOx"),
    ("<EoCO2>", "output", "二氧化碳排放 EoCO2"),
    ("<EoPm>", "output", "颗粒物排放 EoPm"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Engine Type", "Engine Type", "发动机图像类型 Compression-ignition", "choice", "(CI)"),
    ("Load input port name", "Load input port name", "名称 TrqCmd", "value", None),
    ("Breakpoints for load input", "Breakpoints for load input", "断点 vector", "value", None),
    ("Speed input port name", "Speed input port name", "名称 EngSpd", "value", None),
    ("Breakpoints for speed input", "Breakpoints for speed input", "断点 vector", "value", None),
    ("Temperature input port name", "Temperature input port name", "名称 EngTemp", "value", None),
    ("Breakpoints for temperature input", "Breakpoints for temperature input", "断点", "value", "[233.15 273.15 373.15]"),
    ("Output Configuration", "Output Configuration", "创建输出端口", "toggle", "on"),
    ("Power output port name", "Power output port name", "功率 EngTrq", "value", None),
    ("Power table", "Power table", "功率 array", "value", None),
    ("Air output port name", "Air output port name", "空气 IntkAirMassFlw", "value", None),
    ("Air table", "Air table", "空气 array", "value", None),
    ("Fuel output port name", "Fuel output port name", "燃油 FuelMassFlw", "value", None),
    ("Fuel table", "Fuel table", "燃油 array", "value", None),
    ("Temperature output port name", "Temperature output port name", "温度 ExhManGasTemp", "value", None),
    ("Temperature table", "Temperature table", "温度 array", "value", None),
    ("Efficiency output port name", "Efficiency output port name", "效率 Bsfc", "value", None),
    ("Efficiency table", "Efficiency table", "效率 array", "value", None),
    ("HC output port name", "HC output port name", "碳氢化合物 EoHC", "value", None),
    ("HC table", "HC table", "碳氢化合物 array", "value", None),
    ("CO output port name", "CO output port name", "二氧化碳 EoCO", "value", None),
    ("CO table", "CO table", "二氧化碳 array", "value", None),
    ("NOx output port name", "NOx output port name", "一氧化氮 NO 和二氧化氮 NO 2 EoNOx", "value", None),
    ("NOx table", "NOx table", "一氧化氮 NO 和二氧化氮 NO 2 array", "value", None),
    ("CO2 output port name", "CO2 output port name", "二氧化碳 EoCO2", "value", None),
    ("CO2 table", "CO2 table", "二氧化碳 array", "value", None),
    ("PM output port name", "PM output port name", "颗粒物 EoPm", "value", None),
    ("PM table", "PM table", "颗粒物 array", "value", None),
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
    # Engine Type：选择量，按文档取值分支
    _v = _get(values, "Engine Type")
    if _v is None:
        parts.append("发动机图像类型 Compression-ignition = (CI)")
    elif _same(_v, "(CI)"):
        parts.append("发动机图像类型 Compression-ignition = (CI)")
    elif _same(_v, "Spark-ignition (SI)"):
        parts.append("发动机图像类型 Compression-ignition = Spark-ignition (SI)")
    else:
        parts.append("发动机图像类型 Compression-ignition = " + _one(_v))
    # Load input port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Load input port name")
    if _v not in (None, ''):
        parts.append("名称 TrqCmd = " + _one(_v))
    # Breakpoints for load input：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for load input")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Speed input port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed input port name")
    if _v not in (None, ''):
        parts.append("名称 EngSpd = " + _one(_v))
    # Breakpoints for speed input：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for speed input")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Temperature input port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature input port name")
    if _v not in (None, ''):
        parts.append("名称 EngTemp = " + _one(_v))
    # Breakpoints for temperature input：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for temperature input")
    if _v in (None, ''):
        parts.append("断点 = [233.15 273.15 373.15]")
    else:
        parts.append("断点 = " + _one(_v))
    # Output Configuration：开关量，if/else 分支
    _v = _get(values, "Output Configuration")
    if _v is None:
        parts.append("创建输出端口 = 开")
    elif _on(_v):
        parts.append("创建输出端口 = 开")
    else:
        parts.append("创建输出端口 = 关")
    # Power output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Power output port name")
    if _v not in (None, ''):
        parts.append("功率 EngTrq = " + _one(_v))
    # Power table：要填值或数据，取实例值或占位符
    _v = _get(values, "Power table")
    if _v not in (None, ''):
        parts.append("功率 array = " + _one(_v))
    # Air output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Air output port name")
    if _v not in (None, ''):
        parts.append("空气 IntkAirMassFlw = " + _one(_v))
    # Air table：要填值或数据，取实例值或占位符
    _v = _get(values, "Air table")
    if _v not in (None, ''):
        parts.append("空气 array = " + _one(_v))
    # Fuel output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel output port name")
    if _v not in (None, ''):
        parts.append("燃油 FuelMassFlw = " + _one(_v))
    # Fuel table：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel table")
    if _v not in (None, ''):
        parts.append("燃油 array = " + _one(_v))
    # Temperature output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature output port name")
    if _v not in (None, ''):
        parts.append("温度 ExhManGasTemp = " + _one(_v))
    # Temperature table：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature table")
    if _v not in (None, ''):
        parts.append("温度 array = " + _one(_v))
    # Efficiency output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency output port name")
    if _v not in (None, ''):
        parts.append("效率 Bsfc = " + _one(_v))
    # Efficiency table：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency table")
    if _v not in (None, ''):
        parts.append("效率 array = " + _one(_v))
    # HC output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "HC output port name")
    if _v not in (None, ''):
        parts.append("碳氢化合物 EoHC = " + _one(_v))
    # HC table：要填值或数据，取实例值或占位符
    _v = _get(values, "HC table")
    if _v not in (None, ''):
        parts.append("碳氢化合物 array = " + _one(_v))
    # CO output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "CO output port name")
    if _v not in (None, ''):
        parts.append("二氧化碳 EoCO = " + _one(_v))
    # CO table：要填值或数据，取实例值或占位符
    _v = _get(values, "CO table")
    if _v not in (None, ''):
        parts.append("二氧化碳 array = " + _one(_v))
    # NOx output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "NOx output port name")
    if _v not in (None, ''):
        parts.append("一氧化氮 NO 和二氧化氮 NO 2 EoNOx = " + _one(_v))
    # NOx table：要填值或数据，取实例值或占位符
    _v = _get(values, "NOx table")
    if _v not in (None, ''):
        parts.append("一氧化氮 NO 和二氧化氮 NO 2 array = " + _one(_v))
    # CO2 output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "CO2 output port name")
    if _v not in (None, ''):
        parts.append("二氧化碳 EoCO2 = " + _one(_v))
    # CO2 table：要填值或数据，取实例值或占位符
    _v = _get(values, "CO2 table")
    if _v not in (None, ''):
        parts.append("二氧化碳 array = " + _one(_v))
    # PM output port name：要填值或数据，取实例值或占位符
    _v = _get(values, "PM output port name")
    if _v not in (None, ''):
        parts.append("颗粒物 EoPm = " + _one(_v))
    # PM table：要填值或数据，取实例值或占位符
    _v = _get(values, "PM table")
    if _v not in (None, ''):
        parts.append("颗粒物 array = " + _one(_v))

