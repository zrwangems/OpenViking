# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Energy Storage and Auxiliary Drive/Starter/Starter.md
"""块描述：Starter Motor（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Starter Motor"
TITLE = "Starter"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Energy Storage and Auxiliary Drive/Starter/Starter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Starter as a DC motor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Starter block implements a starter assembly as a separately excited DC motor, permanent magnet DC motor, or series connection DC motor. The motor operates as a torque source to an internal combustion engine."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("MtrSpd", "unknown", "Angular speed scalar"),
    ("StartVolt", "unknown", "Armature and field voltage scalar"),
    ("Info", "output", "Bus signal bus"),
    ("LdCurr", "output", "Starter motor load current scalar"),
    ("MtrTrq", "output", "Starter motor shaft torque scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor Type", "Motor Type", "Select motor type Separately Excited DC", "choice", "Motor"),
    ("Armature winding resistance, Ra", "Armature winding resistance, Ra", "Resistance", "value", "1"),
    ("Armature winding inductance, La", "Armature winding inductance, La", "Inductance", "value", ".1"),
    ("Field winding resistance, Rf", "Field winding resistance, Rf", "Resistance", "value", ".3"),
    ("Field winding inductance, Lf", "Field winding inductance, Lf", "Inductance", "value", ".2"),
    ("Mutual inductance, Laf", "Mutual inductance, Laf", "Inductance", "value", ".3"),
    ("Initial armature current and field current, Iaf", "Initial armature current and field current, Iaf", "Current", "value", "[0 0]"),
    ("Armature winding resistance, Rapm", "Armature winding resistance, Rapm", "Resistance", "value", ".5"),
    ("Armature winding inductance, Lapm", "Armature winding inductance, Lapm", "Inductance", "value", ".1"),
    ("Torque constant, Kt", "Torque constant, Kt", "Motor torque constant", "value", ".1"),
    ("Initial armature current, Ia", "Initial armature current, Ia", "Current", "value", ".1"),
    ("Total resistance, Rser", "Total resistance, Rser", "Resistance", "value", ".1"),
    ("Total inductance, Lser", "Total inductance, Lser", "Inductance", "value", ".1"),
    ("Initial current, Iafser", "Initial current, Iafser", "Current", "value", "0"),
    ("Mutual inductance, Lafser", "Mutual inductance, Lafser", "Inductance", "value", ".3"),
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
    # Motor Type：选择量，按文档取值分支
    _v = _get(values, "Motor Type")
    if _v is None:
        parts.append("Select motor type Separately Excited DC = Motor")
    elif _same(_v, "Motor"):
        parts.append("Select motor type Separately Excited DC = Motor")
    elif _same(_v, "Permanent Magnet Excited DC Motor"):
        parts.append("Select motor type Separately Excited DC = Permanent Magnet Excited DC Motor")
    elif _same(_v, "Series Connection DC Motor"):
        parts.append("Select motor type Separately Excited DC = Series Connection DC Motor")
    else:
        parts.append("Select motor type Separately Excited DC = " + _one(_v))
    # Armature winding resistance, Ra：要填值或数据，取实例值或占位符
    _v = _get(values, "Armature winding resistance, Ra")
    if _v in (None, ''):
        parts.append("Resistance = 1")
    else:
        parts.append("Resistance = " + _one(_v))
    # Armature winding inductance, La：要填值或数据，取实例值或占位符
    _v = _get(values, "Armature winding inductance, La")
    if _v in (None, ''):
        parts.append("Inductance = .1")
    else:
        parts.append("Inductance = " + _one(_v))
    # Field winding resistance, Rf：要填值或数据，取实例值或占位符
    _v = _get(values, "Field winding resistance, Rf")
    if _v in (None, ''):
        parts.append("Resistance = .3")
    else:
        parts.append("Resistance = " + _one(_v))
    # Field winding inductance, Lf：要填值或数据，取实例值或占位符
    _v = _get(values, "Field winding inductance, Lf")
    if _v in (None, ''):
        parts.append("Inductance = .2")
    else:
        parts.append("Inductance = " + _one(_v))
    # Mutual inductance, Laf：要填值或数据，取实例值或占位符
    _v = _get(values, "Mutual inductance, Laf")
    if _v in (None, ''):
        parts.append("Inductance = .3")
    else:
        parts.append("Inductance = " + _one(_v))
    # Initial armature current and field current, Iaf：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial armature current and field current, Iaf")
    if _v in (None, ''):
        parts.append("Current = [0 0]")
    else:
        parts.append("Current = " + _one(_v))
    # Armature winding resistance, Rapm：要填值或数据，取实例值或占位符
    _v = _get(values, "Armature winding resistance, Rapm")
    if _v in (None, ''):
        parts.append("Resistance = .5")
    else:
        parts.append("Resistance = " + _one(_v))
    # Armature winding inductance, Lapm：要填值或数据，取实例值或占位符
    _v = _get(values, "Armature winding inductance, Lapm")
    if _v in (None, ''):
        parts.append("Inductance = .1")
    else:
        parts.append("Inductance = " + _one(_v))
    # Torque constant, Kt：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque constant, Kt")
    if _v in (None, ''):
        parts.append("Motor torque constant = .1")
    else:
        parts.append("Motor torque constant = " + _one(_v))
    # Initial armature current, Ia：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial armature current, Ia")
    if _v in (None, ''):
        parts.append("Current = .1")
    else:
        parts.append("Current = " + _one(_v))
    # Total resistance, Rser：要填值或数据，取实例值或占位符
    _v = _get(values, "Total resistance, Rser")
    if _v in (None, ''):
        parts.append("Resistance = .1")
    else:
        parts.append("Resistance = " + _one(_v))
    # Total inductance, Lser：要填值或数据，取实例值或占位符
    _v = _get(values, "Total inductance, Lser")
    if _v in (None, ''):
        parts.append("Inductance = .1")
    else:
        parts.append("Inductance = " + _one(_v))
    # Initial current, Iafser：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial current, Iafser")
    if _v in (None, ''):
        parts.append("Current = 0")
    else:
        parts.append("Current = " + _one(_v))
    # Mutual inductance, Lafser：要填值或数据，取实例值或占位符
    _v = _get(values, "Mutual inductance, Lafser")
    if _v in (None, ''):
        parts.append("Inductance = .3")
    else:
        parts.append("Inductance = " + _one(_v))

