# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Brakes/Disc_Brake.md
"""块描述：Rotational Brake（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Rotational Brake"
TITLE = "Disc Brake"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Brakes/Disc_Brake.md",
    "Vehicle Dynamics Blockset/Brakes/Drum_Brake.md",
    "Vehicle Dynamics Blockset/Brakes/External_Torque_Brake.md",
    "Vehicle Dynamics Blockset/Brakes/Mapped_Brake.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Rotational brake with disc, drum, mapped, or external torque modes"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Rotational Brake block implements a rotational frictional brake actuator. The brake implementation is similar to that of the Combined Slip Wheel 2DOF block."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BrkPrs", "input", "Brake pressure scalar | N -by- 1 vector"),
    ("Omega", "input", "Wheel angular velocity scalar | N -by- 1 vector"),
    ("BrkTrqMax", "input", "Maximum brake torque scalar | N -by- 1 vector"),
    ("AxlTrq", "input", "Axle torque scalar | N -by- 1 vector"),
    ("WhlTrq", "input", "Wheel torque scalar | N -by- 1 vector"),
    ("Info", "output", "Block data bus"),
    ("Omega", "output", "Wheel angular velocity scalar | N -by- 1 vector"),
    ("BrkTrqMax", "output", "Maximum brake torque scalar | N -by- 1 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Brake type", "Brake type", "Brake type", "choice", "Disc"),
    ("Rotation type", "Rotation type", "Rotation type", "choice", "Rotational inertia"),
    ("Output Info bus", "Output Info bus", "Option to output Info bus", "toggle", "off"),
    ("Wheel inertia, Iyy", "Wheel inertia, Iyy", "Wheel inertia", "value", None),
    ("Axle viscous damping coefficient, br", "Axle viscous damping coefficient, br", "Axle viscous damping coefficient", "value", None),
    ("Wheel initial angular velocity, omegao", "Wheel initial angular velocity, omegao", "Wheel initial angular velocity", "value", None),
    ("Static friction coefficient, mu_static", "Static friction coefficient, mu_static", "Static friction coefficient", "value", "0.3"),
    ("Kinetic friction coefficient, mu_kinetic", "Kinetic friction coefficient, mu_kinetic", "Kinetic friction", "value", "0.2"),
    ("Disc brake actuator bore, disc_abore", "Disc brake actuator bore, disc_abore", "Bore distance", "value", "0.05"),
    ("Brake pad mean radius, Rm", "Brake pad mean radius, Rm", "Radius", "value", "0.177"),
    ("Number of brake pads, num_pads", "Number of brake pads, num_pads", "Number of brake pads", "value", "2"),
    ("Drum brake actuator bore, drum_abore", "Drum brake actuator bore, drum_abore", "Bore distance", "value", "0.0508"),
    ("Shoe pin to drum center distance, drum_a", "Shoe pin to drum center distance, drum_a", "Shoe pin to drum center distance", "value", "0.123"),
    ("Shoe pin center to force application point distance, drum_c", "Shoe pin center to force application point distance, drum_c", "Shoe pin center to force application point distance", "value", "0.212"),
    ("Drum internal radius, drum_r", "Drum internal radius, drum_r", "Drum internal radius", "value", "0.15"),
    ("Shoe pin to pad start angle, drum_theta1", "Shoe pin to pad start angle, drum_theta1", "Shoe pin to pad start angle", "value", "0"),
    ("Shoe pin to pad end angle, drum_theta2", "Shoe pin to pad end angle, drum_theta2", "Shoe pin to pad end angle", "value", "126"),
    ("Brake actuator pressure breakpoints, brake_p_bpt", "Brake actuator pressure breakpoints, brake_p_bpt", "Brake actuator pressure breakpoints vector", "value", None),
    ("Wheel speed breakpoints, brake_n_bpt", "Wheel speed breakpoints, brake_n_bpt", "Wheel speed breakpoints vector", "value", None),
    ("Brake torque map, f_brake_t", "Brake torque map, f_brake_t", "Lookup table for brake torque array", "value", None),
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
    # Brake type：选择量，按文档取值分支
    _v = _get(values, "Brake type")
    if _v is None:
        parts.append("Brake type = Disc")
    elif _same(_v, "Disc"):
        parts.append("Brake type = Disc")
    elif _same(_v, "Drum"):
        parts.append("Brake type = Drum")
    elif _same(_v, "Mapped"):
        parts.append("Brake type = Mapped")
    elif _same(_v, "External torque"):
        parts.append("Brake type = External torque")
    else:
        parts.append("Brake type = " + _one(_v))
    # Rotation type：选择量，按文档取值分支
    _v = _get(values, "Rotation type")
    if _v is None:
        parts.append("Rotation type = Rotational inertia")
    elif _same(_v, "Rotational inertia"):
        parts.append("Rotation type = Rotational inertia")
    elif _same(_v, "No inertia"):
        parts.append("Rotation type = No inertia")
    else:
        parts.append("Rotation type = " + _one(_v))
    # Output Info bus：开关量，if/else 分支
    _v = _get(values, "Output Info bus")
    if _v is None:
        parts.append("Option to output Info bus = off")
    elif _on(_v):
        parts.append("Option to output Info bus = on")
    else:
        parts.append("Option to output Info bus = off")
    # Wheel inertia, Iyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel inertia, Iyy")
    if _v not in (None, ''):
        parts.append("Wheel inertia = " + _one(_v))
    # Axle viscous damping coefficient, br：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle viscous damping coefficient, br")
    if _v not in (None, ''):
        parts.append("Axle viscous damping coefficient = " + _one(_v))
    # Wheel initial angular velocity, omegao：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel initial angular velocity, omegao")
    if _v not in (None, ''):
        parts.append("Wheel initial angular velocity = " + _one(_v))
    # Static friction coefficient, mu_static：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mu_static")
    if _v in (None, ''):
        parts.append("Static friction coefficient = 0.3")
    else:
        parts.append("Static friction coefficient = " + _one(_v))
    # Kinetic friction coefficient, mu_kinetic：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, mu_kinetic")
    if _v in (None, ''):
        parts.append("Kinetic friction = 0.2")
    else:
        parts.append("Kinetic friction = " + _one(_v))
    # Disc brake actuator bore, disc_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Disc brake actuator bore, disc_abore")
    if _v in (None, ''):
        parts.append("Bore distance = 0.05")
    else:
        parts.append("Bore distance = " + _one(_v))
    # Brake pad mean radius, Rm：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake pad mean radius, Rm")
    if _v in (None, ''):
        parts.append("Radius = 0.177")
    else:
        parts.append("Radius = " + _one(_v))
    # Number of brake pads, num_pads：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of brake pads, num_pads")
    if _v in (None, ''):
        parts.append("Number of brake pads = 2")
    else:
        parts.append("Number of brake pads = " + _one(_v))
    # Drum brake actuator bore, drum_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum brake actuator bore, drum_abore")
    if _v in (None, ''):
        parts.append("Bore distance = 0.0508")
    else:
        parts.append("Bore distance = " + _one(_v))
    # Shoe pin to drum center distance, drum_a：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to drum center distance, drum_a")
    if _v in (None, ''):
        parts.append("Shoe pin to drum center distance = 0.123")
    else:
        parts.append("Shoe pin to drum center distance = " + _one(_v))
    # Shoe pin center to force application point distance, drum_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin center to force application point distance, drum_c")
    if _v in (None, ''):
        parts.append("Shoe pin center to force application point distance = 0.212")
    else:
        parts.append("Shoe pin center to force application point distance = " + _one(_v))
    # Drum internal radius, drum_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum internal radius, drum_r")
    if _v in (None, ''):
        parts.append("Drum internal radius = 0.15")
    else:
        parts.append("Drum internal radius = " + _one(_v))
    # Shoe pin to pad start angle, drum_theta1：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad start angle, drum_theta1")
    if _v in (None, ''):
        parts.append("Shoe pin to pad start angle = 0")
    else:
        parts.append("Shoe pin to pad start angle = " + _one(_v))
    # Shoe pin to pad end angle, drum_theta2：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad end angle, drum_theta2")
    if _v in (None, ''):
        parts.append("Shoe pin to pad end angle = 126")
    else:
        parts.append("Shoe pin to pad end angle = " + _one(_v))
    # Brake actuator pressure breakpoints, brake_p_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake actuator pressure breakpoints, brake_p_bpt")
    if _v not in (None, ''):
        parts.append("Brake actuator pressure breakpoints vector = " + _one(_v))
    # Wheel speed breakpoints, brake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel speed breakpoints, brake_n_bpt")
    if _v not in (None, ''):
        parts.append("Wheel speed breakpoints vector = " + _one(_v))
    # Brake torque map, f_brake_t：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_brake_t")
    if _v not in (None, ''):
        parts.append("Lookup table for brake torque array = " + _one(_v))

