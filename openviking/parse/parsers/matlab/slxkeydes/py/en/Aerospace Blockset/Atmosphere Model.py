# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Atmosphere/COESA_Atmosphere_Model.md
"""块描述：Atmosphere Model（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Atmosphere Model"
TITLE = "COESA Atmosphere Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Atmosphere/COESA_Atmosphere_Model.md",
    "Aerospace Blockset/Environment/Atmosphere/Non_Standard_Day_210C.md",
    "Aerospace Blockset/Environment/Atmosphere/Non_Standard_Day_310.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement 1976 COESA lower atmosphere"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The COESA Atmosphere Model block implements the mathematical representation of the 1976 Committee on Extension to the Standard Atmosphere (COESA) United States standard lower atmospheric values for absolute temperature, pressure, density, a…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Geopotential height scalar | array"),
    ("Port_1", "output", "Temperature scalar | array"),
    ("Port_2", "output", "Speed of sound scalar | array"),
    ("Port_3", "output", "Air pressure scalar | array"),
    ("Port_4", "output", "Air density scalar | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Input and output units Metric", "choice", "(MKS)"),
    ("Specification", "Specification", "Atmosphere model type 1976 COESA-extended U.S. Standard", "choice", "Atmosphere"),
    ("Atmospheric model type", "Atmospheric model type", "Model type", "choice", "Profile"),
    ("Extreme parameter", "Extreme parameter", "Model type", "choice", "High temperature"),
    ("Frequency of occurrence", "Frequency of occurrence", "Model type", "choice", "1%"),
    ("Altitude of extreme value", "Altitude of extreme value", "Geometric altitude 5 km", "choice", "(16404 ft)"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "None"),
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
        parts.append("Input and output units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Input and output units Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("Input and output units Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("Input and output units Metric = English (Velocity in kts)")
    else:
        parts.append("Input and output units Metric = " + _one(_v))
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("Atmosphere model type 1976 COESA-extended U.S. Standard = Atmosphere")
    elif _same(_v, "Atmosphere"):
        parts.append("Atmosphere model type 1976 COESA-extended U.S. Standard = Atmosphere")
    elif _same(_v, "MIL-HDBK-310"):
        parts.append("Atmosphere model type 1976 COESA-extended U.S. Standard = MIL-HDBK-310")
    elif _same(_v, "MIL-STD-210C"):
        parts.append("Atmosphere model type 1976 COESA-extended U.S. Standard = MIL-STD-210C")
    else:
        parts.append("Atmosphere model type 1976 COESA-extended U.S. Standard = " + _one(_v))
    # Atmospheric model type：选择量，按文档取值分支
    _v = _get(values, "Atmospheric model type")
    if _v is None:
        parts.append("Model type = Profile")
    elif _same(_v, "Profile"):
        parts.append("Model type = Profile")
    elif _same(_v, "Envelope"):
        parts.append("Model type = Envelope")
    else:
        parts.append("Model type = " + _one(_v))
    # Extreme parameter：选择量，按文档取值分支
    _v = _get(values, "Extreme parameter")
    if _v is None:
        parts.append("Model type = High temperature")
    elif _same(_v, "High temperature"):
        parts.append("Model type = High temperature")
    elif _same(_v, "Low temperature"):
        parts.append("Model type = Low temperature")
    elif _same(_v, "High density"):
        parts.append("Model type = High density")
    elif _same(_v, "Low density"):
        parts.append("Model type = Low density")
    elif _same(_v, "High pressure"):
        parts.append("Model type = High pressure")
    elif _same(_v, "Low pressure"):
        parts.append("Model type = Low pressure")
    else:
        parts.append("Model type = " + _one(_v))
    # Frequency of occurrence：选择量，按文档取值分支
    _v = _get(values, "Frequency of occurrence")
    if _v is None:
        parts.append("Model type = 1%")
    elif _same(_v, "1%"):
        parts.append("Model type = 1%")
    elif _same(_v, "Extreme values"):
        parts.append("Model type = Extreme values")
    elif _same(_v, "5%"):
        parts.append("Model type = 5%")
    elif _same(_v, "10%"):
        parts.append("Model type = 10%")
    elif _same(_v, "20%"):
        parts.append("Model type = 20%")
    else:
        parts.append("Model type = " + _one(_v))
    # Altitude of extreme value：选择量，按文档取值分支
    _v = _get(values, "Altitude of extreme value")
    if _v is None:
        parts.append("Geometric altitude 5 km = (16404 ft)")
    elif _same(_v, "(16404 ft)"):
        parts.append("Geometric altitude 5 km = (16404 ft)")
    elif _same(_v, "10 km (32808 ft)"):
        parts.append("Geometric altitude 5 km = 10 km (32808 ft)")
    elif _same(_v, "20 km (65617 ft)"):
        parts.append("Geometric altitude 5 km = 20 km (65617 ft)")
    elif _same(_v, "30 km (98425 ft)"):
        parts.append("Geometric altitude 5 km = 30 km (98425 ft)")
    elif _same(_v, "40 km (131234 ft)"):
        parts.append("Geometric altitude 5 km = 40 km (131234 ft)")
    else:
        parts.append("Geometric altitude 5 km = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "None"):
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Error"):
        parts.append("Out-of-range block behavior = Error")
    else:
        parts.append("Out-of-range block behavior = " + _one(_v))

