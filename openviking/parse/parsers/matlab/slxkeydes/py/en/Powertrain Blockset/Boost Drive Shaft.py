# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Combustion Engine Components/Boost/Boost_Drive_Shaft.md
"""块描述：Boost Drive Shaft（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Boost Drive Shaft"
TITLE = "Boost Drive Shaft"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Boost/Boost_Drive_Shaft.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Boost drive shaft speed"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Boost Drive Shaft block uses the compressor, turbine, and external torques to calculate the drive shaft speed. Use the block to model turbochargers and superchargers in an engine model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Cmprs", "input", "Compressor torque two-way connector port"),
    ("Turb", "input", "Turbine torque two-way connector port"),
    ("ExtTrq", "input", "Externally applied torque scalar"),
    ("Info", "output", "Bus signal bus"),
    ("Cmprs", "output", "Compressor speed two-way connector port"),
    ("Turb", "output", "Turbine speed two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Configuration", "Configuration", "Specify configuration", "choice", "Turbocharger"),
    ("Additional torque input", "Additional torque input", "Specify external torque input", "choice", "External torque input"),
    ("Shaft inertia, J_shaft", "Shaft inertia, J_shaft", "Inertia", "value", "1.55e-5"),
    ("Initial shaft speed, w_0", "Initial shaft speed, w_0", "Speed", "value", "1000"),
    ("Min shaft speed, w_min", "Min shaft speed, w_min", "Speed", "value", "100"),
    ("Max shaft speed, w_max", "Max shaft speed, w_max", "Speed", "value", "20000"),
    ("Turbine mechanical efficiency, eta_mech", "Turbine mechanical efficiency, eta_mech", "Efficiency", "value", "0.95"),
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
    # Configuration：选择量，按文档取值分支
    _v = _get(values, "Configuration")
    if _v is None:
        parts.append("Specify configuration = Turbocharger")
    elif _same(_v, "Turbocharger"):
        parts.append("Specify configuration = Turbocharger")
    elif _same(_v, "Turbine only"):
        parts.append("Specify configuration = Turbine only")
    elif _same(_v, "Compressor only"):
        parts.append("Specify configuration = Compressor only")
    else:
        parts.append("Specify configuration = " + _one(_v))
    # Additional torque input：选择量，按文档取值分支
    _v = _get(values, "Additional torque input")
    if _v is None:
        parts.append("Specify external torque input = External torque input")
    elif _same(_v, "External torque input"):
        parts.append("Specify external torque input = External torque input")
    elif _same(_v, "No external torque"):
        parts.append("Specify external torque input = No external torque")
    else:
        parts.append("Specify external torque input = " + _one(_v))
    # Shaft inertia, J_shaft：要填值或数据，取实例值或占位符
    _v = _get(values, "Shaft inertia, J_shaft")
    if _v in (None, ''):
        parts.append("Inertia = 1.55e-5")
    else:
        parts.append("Inertia = " + _one(_v))
    # Initial shaft speed, w_0：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial shaft speed, w_0")
    if _v in (None, ''):
        parts.append("Speed = 1000")
    else:
        parts.append("Speed = " + _one(_v))
    # Min shaft speed, w_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Min shaft speed, w_min")
    if _v in (None, ''):
        parts.append("Speed = 100")
    else:
        parts.append("Speed = " + _one(_v))
    # Max shaft speed, w_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Max shaft speed, w_max")
    if _v in (None, ''):
        parts.append("Speed = 20000")
    else:
        parts.append("Speed = " + _one(_v))
    # Turbine mechanical efficiency, eta_mech：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbine mechanical efficiency, eta_mech")
    if _v in (None, ''):
        parts.append("Efficiency = 0.95")
    else:
        parts.append("Efficiency = " + _one(_v))

