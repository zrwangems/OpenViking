# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Energy Storage and Auxiliary Drive/Alternator/Reduced_Lundell_Alternator.md
"""块描述：Reduced Lundell Alternator（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Reduced Lundell Alternator"
TITLE = "Reduced Lundell Alternator"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Energy Storage and Auxiliary Drive/Alternator/Reduced_Lundell_Alternator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Reduced Lundell (claw-pole) alternator with an external voltage regulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Reduced Lundell Alternator block implements a reduced Lundell (claw-pole) alternator with an external voltage regulator. The back-electromotive force (EMF) voltage is proportional to the input velocity and field current."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("RefVolt", "unknown", "Alternator output voltage command scalar"),
    ("AltSpd", "unknown", "Angular speed scalar"),
    ("LdCurr", "unknown", "Alternator load current scalar"),
    ("Info", "output", "Bus signal bus"),
    ("AltVolt", "output", "Alternator output voltage scalar"),
    ("LdTrq", "output", "Motor shaft torque scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Voltage constant, Kv", "Voltage constant, Kv", "Constant", "value", ".1"),
    ("Field winding resistance, Rf", "Field winding resistance, Rf", "Resistance", "value", "0.2"),
    ("Field winding inductance, Lf", "Field winding inductance, Lf", "Inductance", "value", "0.002"),
    ("Stator winding resistance, Rs", "Stator winding resistance, Rs", "Resistance", "value", "0.01"),
    ("Diode voltage drop, Vd", "Diode voltage drop, Vd", "Voltage", "value", "0.7"),
    ("Regulator bandwidth, Fv", "Regulator bandwidth, Fv", "Bandwidth", "value", "2000"),
    ("Current filter bandwidth, Fc", "Current filter bandwidth, Fc", "Bandwidth", "value", "1000"),
    ("Field voltage max, Vfmax", "Field voltage max, Vfmax", "Maximum field voltage", "value", "100"),
    ("Field voltage min, Vfmin", "Field voltage min, Vfmin", "Minimum field voltage", "value", "-100"),
    ("Coulomb friction, Kc", "Coulomb friction, Kc", "Friction", "value", "0"),
    ("Viscous friction, Kb", "Viscous friction, Kb", "Friction", "value", "0"),
    ("Windage, Kw", "Windage, Kw", "Windage", "value", "0"),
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
    # Voltage constant, Kv：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage constant, Kv")
    if _v in (None, ''):
        parts.append("Constant = .1")
    else:
        parts.append("Constant = " + _one(_v))
    # Field winding resistance, Rf：要填值或数据，取实例值或占位符
    _v = _get(values, "Field winding resistance, Rf")
    if _v in (None, ''):
        parts.append("Resistance = 0.2")
    else:
        parts.append("Resistance = " + _one(_v))
    # Field winding inductance, Lf：要填值或数据，取实例值或占位符
    _v = _get(values, "Field winding inductance, Lf")
    if _v in (None, ''):
        parts.append("Inductance = 0.002")
    else:
        parts.append("Inductance = " + _one(_v))
    # Stator winding resistance, Rs：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator winding resistance, Rs")
    if _v in (None, ''):
        parts.append("Resistance = 0.01")
    else:
        parts.append("Resistance = " + _one(_v))
    # Diode voltage drop, Vd：要填值或数据，取实例值或占位符
    _v = _get(values, "Diode voltage drop, Vd")
    if _v in (None, ''):
        parts.append("Voltage = 0.7")
    else:
        parts.append("Voltage = " + _one(_v))
    # Regulator bandwidth, Fv：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator bandwidth, Fv")
    if _v in (None, ''):
        parts.append("Bandwidth = 2000")
    else:
        parts.append("Bandwidth = " + _one(_v))
    # Current filter bandwidth, Fc：要填值或数据，取实例值或占位符
    _v = _get(values, "Current filter bandwidth, Fc")
    if _v in (None, ''):
        parts.append("Bandwidth = 1000")
    else:
        parts.append("Bandwidth = " + _one(_v))
    # Field voltage max, Vfmax：要填值或数据，取实例值或占位符
    _v = _get(values, "Field voltage max, Vfmax")
    if _v in (None, ''):
        parts.append("Maximum field voltage = 100")
    else:
        parts.append("Maximum field voltage = " + _one(_v))
    # Field voltage min, Vfmin：要填值或数据，取实例值或占位符
    _v = _get(values, "Field voltage min, Vfmin")
    if _v in (None, ''):
        parts.append("Minimum field voltage = -100")
    else:
        parts.append("Minimum field voltage = " + _one(_v))
    # Coulomb friction, Kc：要填值或数据，取实例值或占位符
    _v = _get(values, "Coulomb friction, Kc")
    if _v in (None, ''):
        parts.append("Friction = 0")
    else:
        parts.append("Friction = " + _one(_v))
    # Viscous friction, Kb：要填值或数据，取实例值或占位符
    _v = _get(values, "Viscous friction, Kb")
    if _v in (None, ''):
        parts.append("Friction = 0")
    else:
        parts.append("Friction = " + _one(_v))
    # Windage, Kw：要填值或数据，取实例值或占位符
    _v = _get(values, "Windage, Kw")
    if _v in (None, ''):
        parts.append("Windage = 0")
    else:
        parts.append("Windage = " + _one(_v))

