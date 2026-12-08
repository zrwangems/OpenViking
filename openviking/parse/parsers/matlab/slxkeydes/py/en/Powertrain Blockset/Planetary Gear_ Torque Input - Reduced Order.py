# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Drivetrain/Couplings/Planetary_Gear.md
"""块描述：Planetary Gear: Torque Input - Reduced Order（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Planetary Gear: Torque Input - Reduced Order"
TITLE = "Planetary Gear"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Couplings/Planetary_Gear.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Ideal planetary gear with sun, ring, and carrier"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Planetary Gear block implements an ideal planetary gear coupling consisting of a rigidly coupled sun, ring, and carrier gears. The block calculates the dynamic response to the sun, carrier, and ring input torques."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SunTrq", "input", "Sun gear applied torque scalar"),
    ("CarrTrq", "input", "Carrier gear applied torque scalar"),
    ("RingTrq", "input", "Ring gear applied torque scalar"),
    ("C", "input", "Carrier gear angular speed and torque two-way connector port"),
    ("Info", "output", "Bus signal bus"),
    ("SunSpd", "output", "Sun gear angular speed scalar"),
    ("CarrSpd", "output", "Carrier gear angular speed scalar"),
    ("RingSpd", "output", "Ring gear angular speed scalar"),
    ("S", "output", "Sun gear angular speed and torque two-way connector port"),
    ("R", "output", "Ring gear angular speed and torque two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port Configuration", "Port Configuration", "Specify configuration", "choice", "Simulink"),
    ("Sun to planet ratio, Nsp", "Sun to planet ratio, Nsp", "Ratio", "value", "30/23"),
    ("Sun to ring ratio, Nsr", "Sun to ring ratio, Nsr", "Ratio", "value", "30/78"),
    ("Sun inertia, Js", "Sun inertia, Js", "Inertia", "value", ".003"),
    ("Planet inertia, Jp", "Planet inertia, Jp", "Inertia", "value", ".001"),
    ("Ring inertia, Jr", "Ring inertia, Jr", "Inertia", "value", ".01"),
    ("Carrier inertia, Jc", "Carrier inertia, Jc", "Inertia", "value", ".002"),
    ("Sun viscous damping, bs", "Sun viscous damping, bs", "Damping", "value", ".001"),
    ("Ring viscous damping, br", "Ring viscous damping, br", "Damping", "value", ".001"),
    ("Planet viscous damping, bp", "Planet viscous damping, bp", "Damping", "value", ".001"),
    ("Carrier viscous damping, bc", "Carrier viscous damping, bc", "Damping", "value", ".001"),
    ("Initial sun velocity, ws_o", "Initial sun velocity, ws_o", "Angular speed", "value", "0"),
    ("Initial carrier velocity, wc_o", "Initial carrier velocity, wc_o", "Angular speed", "value", "0"),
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
    # Port Configuration：选择量，按文档取值分支
    _v = _get(values, "Port Configuration")
    if _v is None:
        parts.append("Specify configuration = Simulink")
    elif _same(_v, "Simulink"):
        parts.append("Specify configuration = Simulink")
    elif _same(_v, "Two-way connection"):
        parts.append("Specify configuration = Two-way connection")
    else:
        parts.append("Specify configuration = " + _one(_v))
    # Sun to planet ratio, Nsp：要填值或数据，取实例值或占位符
    _v = _get(values, "Sun to planet ratio, Nsp")
    if _v in (None, ''):
        parts.append("Ratio = 30/23")
    else:
        parts.append("Ratio = " + _one(_v))
    # Sun to ring ratio, Nsr：要填值或数据，取实例值或占位符
    _v = _get(values, "Sun to ring ratio, Nsr")
    if _v in (None, ''):
        parts.append("Ratio = 30/78")
    else:
        parts.append("Ratio = " + _one(_v))
    # Sun inertia, Js：要填值或数据，取实例值或占位符
    _v = _get(values, "Sun inertia, Js")
    if _v in (None, ''):
        parts.append("Inertia = .003")
    else:
        parts.append("Inertia = " + _one(_v))
    # Planet inertia, Jp：要填值或数据，取实例值或占位符
    _v = _get(values, "Planet inertia, Jp")
    if _v in (None, ''):
        parts.append("Inertia = .001")
    else:
        parts.append("Inertia = " + _one(_v))
    # Ring inertia, Jr：要填值或数据，取实例值或占位符
    _v = _get(values, "Ring inertia, Jr")
    if _v in (None, ''):
        parts.append("Inertia = .01")
    else:
        parts.append("Inertia = " + _one(_v))
    # Carrier inertia, Jc：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier inertia, Jc")
    if _v in (None, ''):
        parts.append("Inertia = .002")
    else:
        parts.append("Inertia = " + _one(_v))
    # Sun viscous damping, bs：要填值或数据，取实例值或占位符
    _v = _get(values, "Sun viscous damping, bs")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Ring viscous damping, br：要填值或数据，取实例值或占位符
    _v = _get(values, "Ring viscous damping, br")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Planet viscous damping, bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Planet viscous damping, bp")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Carrier viscous damping, bc：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier viscous damping, bc")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Initial sun velocity, ws_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial sun velocity, ws_o")
    if _v in (None, ''):
        parts.append("Angular speed = 0")
    else:
        parts.append("Angular speed = " + _one(_v))
    # Initial carrier velocity, wc_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial carrier velocity, wc_o")
    if _v in (None, ''):
        parts.append("Angular speed = 0")
    else:
        parts.append("Angular speed = " + _one(_v))

