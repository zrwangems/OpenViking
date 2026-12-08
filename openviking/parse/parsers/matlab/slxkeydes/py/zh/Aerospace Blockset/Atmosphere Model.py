# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Environment/Atmosphere/COESA_Atmosphere_Model.md
"""块描述：Atmosphere Model（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Atmosphere Model"
TITLE = "COESA Atmosphere Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Atmosphere/COESA_Atmosphere_Model.md",
    "Aerospace Blockset/Environment/Atmosphere/Non_Standard_Day_210C.md",
    "Aerospace Blockset/Environment/Atmosphere/Non_Standard_Day_310.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现 1976 COESA 低层大气"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "COESA Atmosphere Model 模块实现 1976 年标准大气扩展委员会 (COESA) 美国标准低层大气的数学表示，为输入位势高度提供绝对温度、压力、密度和声速值。 COESA Atmosphere Model、Non-Standard Day 210C 和 Non-Standard Day 310 模块是相同的模块。当配置为 COESA Atmosphere Model 时，该模块实现 COESA 数学表示。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "位势高度 scalar | array"),
    ("Port_1", "output", "温度 scalar | array"),
    ("Port_2", "output", "声速 scalar | array"),
    ("Port_3", "output", "空气压力 scalar | array"),
    ("Port_4", "output", "空气密度 scalar | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输入和输出单位 Metric", "choice", "(MKS)"),
    ("Specification", "Specification", "大气模型类型 1976 COESA-extended U.S. Standard", "choice", "Atmosphere"),
    ("Atmospheric model type", "Atmospheric model type", "模型类型", "choice", "Profile"),
    ("Extreme parameter", "Extreme parameter", "模型类型", "choice", "High temperature"),
    ("Frequency of occurrence", "Frequency of occurrence", "模型类型", "choice", "1%"),
    ("Altitude of extreme value", "Altitude of extreme value", "几何高度 5 km", "choice", "(16404 ft)"),
    ("Action for out-of-range input", "Action for out-of-range input", "超出范围时的模块行为", "choice", "None"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("输入和输出单位 Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("输入和输出单位 Metric = English (Velocity in kts)")
    else:
        parts.append("输入和输出单位 Metric = " + _one(_v))
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("大气模型类型 1976 COESA-extended U.S. Standard = Atmosphere")
    elif _same(_v, "Atmosphere"):
        parts.append("大气模型类型 1976 COESA-extended U.S. Standard = Atmosphere")
    elif _same(_v, "MIL-HDBK-310"):
        parts.append("大气模型类型 1976 COESA-extended U.S. Standard = MIL-HDBK-310")
    elif _same(_v, "MIL-STD-210C"):
        parts.append("大气模型类型 1976 COESA-extended U.S. Standard = MIL-STD-210C")
    else:
        parts.append("大气模型类型 1976 COESA-extended U.S. Standard = " + _one(_v))
    # Atmospheric model type：选择量，按文档取值分支
    _v = _get(values, "Atmospheric model type")
    if _v is None:
        parts.append("模型类型 = Profile")
    elif _same(_v, "Profile"):
        parts.append("模型类型 = Profile")
    elif _same(_v, "Envelope"):
        parts.append("模型类型 = Envelope")
    else:
        parts.append("模型类型 = " + _one(_v))
    # Extreme parameter：选择量，按文档取值分支
    _v = _get(values, "Extreme parameter")
    if _v is None:
        parts.append("模型类型 = High temperature")
    elif _same(_v, "High temperature"):
        parts.append("模型类型 = High temperature")
    elif _same(_v, "Low temperature"):
        parts.append("模型类型 = Low temperature")
    elif _same(_v, "High density"):
        parts.append("模型类型 = High density")
    elif _same(_v, "Low density"):
        parts.append("模型类型 = Low density")
    elif _same(_v, "High pressure"):
        parts.append("模型类型 = High pressure")
    elif _same(_v, "Low pressure"):
        parts.append("模型类型 = Low pressure")
    else:
        parts.append("模型类型 = " + _one(_v))
    # Frequency of occurrence：选择量，按文档取值分支
    _v = _get(values, "Frequency of occurrence")
    if _v is None:
        parts.append("模型类型 = 1%")
    elif _same(_v, "1%"):
        parts.append("模型类型 = 1%")
    elif _same(_v, "Extreme values"):
        parts.append("模型类型 = Extreme values")
    elif _same(_v, "5%"):
        parts.append("模型类型 = 5%")
    elif _same(_v, "10%"):
        parts.append("模型类型 = 10%")
    elif _same(_v, "20%"):
        parts.append("模型类型 = 20%")
    else:
        parts.append("模型类型 = " + _one(_v))
    # Altitude of extreme value：选择量，按文档取值分支
    _v = _get(values, "Altitude of extreme value")
    if _v is None:
        parts.append("几何高度 5 km = (16404 ft)")
    elif _same(_v, "(16404 ft)"):
        parts.append("几何高度 5 km = (16404 ft)")
    elif _same(_v, "10 km (32808 ft)"):
        parts.append("几何高度 5 km = 10 km (32808 ft)")
    elif _same(_v, "20 km (65617 ft)"):
        parts.append("几何高度 5 km = 20 km (65617 ft)")
    elif _same(_v, "30 km (98425 ft)"):
        parts.append("几何高度 5 km = 30 km (98425 ft)")
    elif _same(_v, "40 km (131234 ft)"):
        parts.append("几何高度 5 km = 40 km (131234 ft)")
    else:
        parts.append("几何高度 5 km = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("超出范围时的模块行为 = None")
    elif _same(_v, "None"):
        parts.append("超出范围时的模块行为 = None")
    elif _same(_v, "Warning"):
        parts.append("超出范围时的模块行为 = Warning")
    elif _same(_v, "Error"):
        parts.append("超出范围时的模块行为 = Error")
    else:
        parts.append("超出范围时的模块行为 = " + _one(_v))

