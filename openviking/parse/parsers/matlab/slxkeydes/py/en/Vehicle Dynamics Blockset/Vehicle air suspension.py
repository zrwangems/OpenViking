# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Air_Spring.md
"""块描述：Vehicle air suspension（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle air suspension"
TITLE = "Solid Axle Suspension - Air Spring"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Air_Spring.md",
    "Vehicle Dynamics Blockset/Suspension/Independent_Suspension_Air_Spring.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Air spring solid axle suspension"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Solid Axle Suspension - Air Spring block implements an air spring solid axle suspension with multiple axles and multiple wheels per axle."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WhlPz", "input", "Wheel z -axis displacement array"),
    ("WhlRe", "input", "Wheel effective radius array"),
    ("WhlVz", "input", "Wheel z -axis velocity array"),
    ("WhlFx", "input", "Longitudinal wheel force on vehicle array"),
    ("WhlFy", "input", "Lateral wheel force on vehicle array"),
    ("WhlM", "input", "Suspension moment on wheel array"),
    ("VehP", "input", "Vehicle displacement array"),
    ("VehV", "input", "Vehicle velocity array"),
    ("StrgAng", "input", "Steering angle, optional array"),
    ("Pressure", "input", "Pressure in air spring array"),
    ("Info", "output", "Bus signal bus"),
    ("VehF", "output", "Suspension force on vehicle array"),
    ("VehM", "output", "Suspension moment on vehicle array"),
    ("WhlF", "output", "Suspension force on wheel array"),
    ("WhlV", "output", "Wheel velocity array"),
    ("WhlAng", "output", "Wheel camber, caster, toe angles array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model type", "Model type", "Air suspension model type", "choice", "Physical"),
    ("Number of axles, NumAxl", "Number of axles, NumAxl", "Number of axles", "value", "2"),
    ("Number of wheels by axle, NumWhlsByAxl", "Number of wheels by axle, NumWhlsByAxl", "Number of wheels per axle", "value", "[2 2]"),
    ("Steered axle enable by axle, StrgEnByAxl", "Steered axle enable by axle, StrgEnByAxl", "Boolean vector to enable axle steering", "value", "[1 0]"),
    ("Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx", "Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx", "Principal moment of inertia about longitudinal axis", "value", "200"),
    ("Axle and wheels lumped mass, AxlM", "Axle and wheels lumped mass, AxlM", "Axle and wheels lumped mass", "value", "300"),
    ("Track hardpoint coordinates relative to axle center, TrackCoords", "Track hardpoint coordinates relative to axle center, TrackCoords", "Track hardpoint coordinates [0 0 0 0;-1 1 -1 1;0 0 0 0]", "value", None),
    ("Suspension hardpoint coordinates relative to axle center, SuspCoords", "Suspension hardpoint coordinates relative to axle center, SuspCoords", "Suspension hardpoint coordinates [0 0 0 0;-1 1 -1 1;0 0 0 0]", "value", None),
    ("Wheel and axle interface compliance constant, KzWhlAxl", "Wheel and axle interface compliance constant, KzWhlAxl", "Wheel and axle interface compliance constant 6437000", "value", None),
    ("Wheel and axle interface compliance preload, F0zWhlAxl", "Wheel and axle interface compliance preload, F0zWhlAxl", "Wheel and axle interface compliance preload 9810", "value", None),
    ("Wheel and axle interface damping constant, CzWhlAxl [Ns/m]", "Wheel and axle interface damping constant, CzWhlAxl [Ns/m]", "Wheel and axle interface damping constant 10000", "value", None),
    ("Air suspension spring preload, F0z", "Air suspension spring preload, F0z", "Air suspension spring preload", "value", "9810"),
    ("Air suspension shock damping constant, Cz", "Air suspension shock damping constant, Cz", "Air suspension shock damping constant", "value", "10000"),
    ("Air spring effective area, EffctArea", "Air spring effective area, EffctArea", "Air spring effective area", "value", "0.21993"),
    ("Air spring volume in design position, VolDgnPos", "Air spring volume in design position, VolDgnPos", "Air spring volume in design position", "value", "0.08"),
    ("Air spring isentropic exponent, IstpExp", "Air spring isentropic exponent, IstpExp", "Air spring isentropic exponent", "value", "1.4"),
    ("Air spring outer diameter, OuterDiam", "Air spring outer diameter, OuterDiam", "Air spring outer diameter", "value", "0.6199"),
    ("Air spring piston diameter, PistDiam", "Air spring piston diameter, PistDiam", "Air spring piston diameter", "value", "0.236"),
    ("Air suspension maximum height, Hmax", "Air suspension maximum height, Hmax", "Air suspension maximum height", "value", "0.5"),
    ("Toe angle at steering center, Toe", "Toe angle at steering center, Toe", "Toe angle", "value", "0.0349"),
    ("Roll steer vs suspension height slope, RollStrgSlp", "Roll steer vs suspension height slope, RollStrgSlp", "Steer angle suspension slope", "value", "-0.2269"),
    ("Toe angle vs steering angle slope, ToeStrgSlp", "Toe angle vs steering angle slope, ToeStrgSlp", "Toe angle steering slope", "value", "0.01"),
    ("Caster angle at steering center, Caster", "Caster angle at steering center, Caster", "Caster angle at steering center", "value", "0.0698"),
    ("Caster angle vs suspension height slope, CasterHslp", "Caster angle vs suspension height slope, CasterHslp", "Caster angle versus suspension height slope", "value", "-0.2269"),
    ("Caster angle vs steering angle slope, CasterStrgSlp", "Caster angle vs steering angle slope, CasterStrgSlp", "Caster angle versus steering angle slope", "value", "0.01"),
    ("Camber angle at steering center, Camber", "Camber angle at steering center, Camber", "Camber angle at steering center", "value", "0.0698"),
    ("Camber angle vs suspension height slope, CamberHslp", "Camber angle vs suspension height slope, CamberHslp", "Camber angle versus suspension height slope", "value", "-0.2269"),
    ("Camber angle vs steering angle slope, CamberStrgSlp", "Camber angle vs steering angle slope, CamberStrgSlp", "Camber angle versus steering angle slope", "value", "0.01"),
    ("Suspension height vs steering angle slope, StrgHgtSlp", "Suspension height vs steering angle slope, StrgHgtSlp", "Suspension height versus steering angle slope", "value", "0.1432"),
    ("Axle breakpoints, f_susp_axl_bp", "Axle breakpoints, f_susp_axl_bp", "Breakpoints", "value", "[1 2]"),
    ("Vertical axis suspension height breakpoints, f_susp_dz_bp", "Vertical axis suspension height breakpoints, f_susp_dz_bp", "Breakpoints 1 -by- M array", "value", None),
    ("Vertical axis air suspension pressure breakpoints, f_susp_press_bp", "Vertical axis air suspension pressure breakpoints, f_susp_press_bp", "Vertical axis air suspension pressure breakpoints", "value", "[0.50 7]"),
    ("Vertical air axis suspension force and moment responses, f_susp_fmz", "Vertical air axis suspension force and moment responses, f_susp_fmz", "Output array", "value", "zeros(31,31,61,2,4)"),
    ("Air suspension shock damping constant, c_airSusp", "Air suspension shock damping constant, c_airSusp", "Air suspension shock damping constant", "value", "6e6"),
    ("Suspension geometry responses, f_susp_geom", "Suspension geometry responses, f_susp_geom", "Suspension geometry responses", "value", "zeros(31,61,2,3)"),
    ("Steering angle breakpoints, f_susp_strgdelta_bp", "Steering angle breakpoints, f_susp_strgdelta_bp", "Steering angle breakpoints 1 -by- O array", "value", None),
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
    # Model type：选择量，按文档取值分支
    _v = _get(values, "Model type")
    if _v is None:
        parts.append("Air suspension model type = Physical")
    elif _same(_v, "Physical"):
        parts.append("Air suspension model type = Physical")
    elif _same(_v, "Mapped"):
        parts.append("Air suspension model type = Mapped")
    else:
        parts.append("Air suspension model type = " + _one(_v))
    # Number of axles, NumAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of axles, NumAxl")
    if _v in (None, ''):
        parts.append("Number of axles = 2")
    else:
        parts.append("Number of axles = " + _one(_v))
    # Number of wheels by axle, NumWhlsByAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels by axle, NumWhlsByAxl")
    if _v in (None, ''):
        parts.append("Number of wheels per axle = [2 2]")
    else:
        parts.append("Number of wheels per axle = " + _one(_v))
    # Steered axle enable by axle, StrgEnByAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Steered axle enable by axle, StrgEnByAxl")
    if _v in (None, ''):
        parts.append("Boolean vector to enable axle steering = [1 0]")
    else:
        parts.append("Boolean vector to enable axle steering = " + _one(_v))
    # Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx")
    if _v in (None, ''):
        parts.append("Principal moment of inertia about longitudinal axis = 200")
    else:
        parts.append("Principal moment of inertia about longitudinal axis = " + _one(_v))
    # Axle and wheels lumped mass, AxlM：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle and wheels lumped mass, AxlM")
    if _v in (None, ''):
        parts.append("Axle and wheels lumped mass = 300")
    else:
        parts.append("Axle and wheels lumped mass = " + _one(_v))
    # Track hardpoint coordinates relative to axle center, TrackCoords：要填值或数据，取实例值或占位符
    _v = _get(values, "Track hardpoint coordinates relative to axle center, TrackCoords")
    if _v not in (None, ''):
        parts.append("Track hardpoint coordinates [0 0 0 0;-1 1 -1 1;0 0 0 0] = " + _one(_v))
    # Suspension hardpoint coordinates relative to axle center, SuspCoords：要填值或数据，取实例值或占位符
    _v = _get(values, "Suspension hardpoint coordinates relative to axle center, SuspCoords")
    if _v not in (None, ''):
        parts.append("Suspension hardpoint coordinates [0 0 0 0;-1 1 -1 1;0 0 0 0] = " + _one(_v))
    # Wheel and axle interface compliance constant, KzWhlAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and axle interface compliance constant, KzWhlAxl")
    if _v not in (None, ''):
        parts.append("Wheel and axle interface compliance constant 6437000 = " + _one(_v))
    # Wheel and axle interface compliance preload, F0zWhlAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and axle interface compliance preload, F0zWhlAxl")
    if _v not in (None, ''):
        parts.append("Wheel and axle interface compliance preload 9810 = " + _one(_v))
    # Wheel and axle interface damping constant, CzWhlAxl [Ns/m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and axle interface damping constant, CzWhlAxl [Ns/m]")
    if _v not in (None, ''):
        parts.append("Wheel and axle interface damping constant 10000 = " + _one(_v))
    # Air suspension spring preload, F0z：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension spring preload, F0z")
    if _v in (None, ''):
        parts.append("Air suspension spring preload = 9810")
    else:
        parts.append("Air suspension spring preload = " + _one(_v))
    # Air suspension shock damping constant, Cz：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension shock damping constant, Cz")
    if _v in (None, ''):
        parts.append("Air suspension shock damping constant = 10000")
    else:
        parts.append("Air suspension shock damping constant = " + _one(_v))
    # Air spring effective area, EffctArea：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring effective area, EffctArea")
    if _v in (None, ''):
        parts.append("Air spring effective area = 0.21993")
    else:
        parts.append("Air spring effective area = " + _one(_v))
    # Air spring volume in design position, VolDgnPos：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring volume in design position, VolDgnPos")
    if _v in (None, ''):
        parts.append("Air spring volume in design position = 0.08")
    else:
        parts.append("Air spring volume in design position = " + _one(_v))
    # Air spring isentropic exponent, IstpExp：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring isentropic exponent, IstpExp")
    if _v in (None, ''):
        parts.append("Air spring isentropic exponent = 1.4")
    else:
        parts.append("Air spring isentropic exponent = " + _one(_v))
    # Air spring outer diameter, OuterDiam：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring outer diameter, OuterDiam")
    if _v in (None, ''):
        parts.append("Air spring outer diameter = 0.6199")
    else:
        parts.append("Air spring outer diameter = " + _one(_v))
    # Air spring piston diameter, PistDiam：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring piston diameter, PistDiam")
    if _v in (None, ''):
        parts.append("Air spring piston diameter = 0.236")
    else:
        parts.append("Air spring piston diameter = " + _one(_v))
    # Air suspension maximum height, Hmax：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension maximum height, Hmax")
    if _v in (None, ''):
        parts.append("Air suspension maximum height = 0.5")
    else:
        parts.append("Air suspension maximum height = " + _one(_v))
    # Toe angle at steering center, Toe：要填值或数据，取实例值或占位符
    _v = _get(values, "Toe angle at steering center, Toe")
    if _v in (None, ''):
        parts.append("Toe angle = 0.0349")
    else:
        parts.append("Toe angle = " + _one(_v))
    # Roll steer vs suspension height slope, RollStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll steer vs suspension height slope, RollStrgSlp")
    if _v in (None, ''):
        parts.append("Steer angle suspension slope = -0.2269")
    else:
        parts.append("Steer angle suspension slope = " + _one(_v))
    # Toe angle vs steering angle slope, ToeStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Toe angle vs steering angle slope, ToeStrgSlp")
    if _v in (None, ''):
        parts.append("Toe angle steering slope = 0.01")
    else:
        parts.append("Toe angle steering slope = " + _one(_v))
    # Caster angle at steering center, Caster：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster angle at steering center, Caster")
    if _v in (None, ''):
        parts.append("Caster angle at steering center = 0.0698")
    else:
        parts.append("Caster angle at steering center = " + _one(_v))
    # Caster angle vs suspension height slope, CasterHslp：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster angle vs suspension height slope, CasterHslp")
    if _v in (None, ''):
        parts.append("Caster angle versus suspension height slope = -0.2269")
    else:
        parts.append("Caster angle versus suspension height slope = " + _one(_v))
    # Caster angle vs steering angle slope, CasterStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster angle vs steering angle slope, CasterStrgSlp")
    if _v in (None, ''):
        parts.append("Caster angle versus steering angle slope = 0.01")
    else:
        parts.append("Caster angle versus steering angle slope = " + _one(_v))
    # Camber angle at steering center, Camber：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber angle at steering center, Camber")
    if _v in (None, ''):
        parts.append("Camber angle at steering center = 0.0698")
    else:
        parts.append("Camber angle at steering center = " + _one(_v))
    # Camber angle vs suspension height slope, CamberHslp：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber angle vs suspension height slope, CamberHslp")
    if _v in (None, ''):
        parts.append("Camber angle versus suspension height slope = -0.2269")
    else:
        parts.append("Camber angle versus suspension height slope = " + _one(_v))
    # Camber angle vs steering angle slope, CamberStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber angle vs steering angle slope, CamberStrgSlp")
    if _v in (None, ''):
        parts.append("Camber angle versus steering angle slope = 0.01")
    else:
        parts.append("Camber angle versus steering angle slope = " + _one(_v))
    # Suspension height vs steering angle slope, StrgHgtSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Suspension height vs steering angle slope, StrgHgtSlp")
    if _v in (None, ''):
        parts.append("Suspension height versus steering angle slope = 0.1432")
    else:
        parts.append("Suspension height versus steering angle slope = " + _one(_v))
    # Axle breakpoints, f_susp_axl_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle breakpoints, f_susp_axl_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [1 2]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Vertical axis suspension height breakpoints, f_susp_dz_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical axis suspension height breakpoints, f_susp_dz_bp")
    if _v not in (None, ''):
        parts.append("Breakpoints 1 -by- M array = " + _one(_v))
    # Vertical axis air suspension pressure breakpoints, f_susp_press_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical axis air suspension pressure breakpoints, f_susp_press_bp")
    if _v in (None, ''):
        parts.append("Vertical axis air suspension pressure breakpoints = [0.50 7]")
    else:
        parts.append("Vertical axis air suspension pressure breakpoints = " + _one(_v))
    # Vertical air axis suspension force and moment responses, f_susp_fmz：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical air axis suspension force and moment responses, f_susp_fmz")
    if _v in (None, ''):
        parts.append("Output array = zeros(31,31,61,2,4)")
    else:
        parts.append("Output array = " + _one(_v))
    # Air suspension shock damping constant, c_airSusp：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension shock damping constant, c_airSusp")
    if _v in (None, ''):
        parts.append("Air suspension shock damping constant = 6e6")
    else:
        parts.append("Air suspension shock damping constant = " + _one(_v))
    # Suspension geometry responses, f_susp_geom：要填值或数据，取实例值或占位符
    _v = _get(values, "Suspension geometry responses, f_susp_geom")
    if _v in (None, ''):
        parts.append("Suspension geometry responses = zeros(31,61,2,3)")
    else:
        parts.append("Suspension geometry responses = " + _one(_v))
    # Steering angle breakpoints, f_susp_strgdelta_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, f_susp_strgdelta_bp")
    if _v not in (None, ''):
        parts.append("Steering angle breakpoints 1 -by- O array = " + _one(_v))

