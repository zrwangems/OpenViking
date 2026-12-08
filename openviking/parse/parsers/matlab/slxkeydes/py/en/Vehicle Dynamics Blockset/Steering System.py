# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Steering/Steering_System.md
"""块描述：Steering System（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Steering System"
TITLE = "Steering System"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Steering/Steering_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Steering system for Ackermann and rack-and-pinion steering mechanisms"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Steering System block implements dynamic steering to calculate the wheel steer angles for rack-and-pinion mechanisms with friction[[4]](steeringsystem.html#mw_acc90bdc-8296-424a-88bd-3f793b0fc0bf), compliance, and Ackermann steering fea…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VehSpd", "input", "Vehicle speed scalar"),
    ("CstrAng", "input", "Wheel caster angle 1-by-2 vector"),
    ("WhlAngFdk", "input", "Wheel steer angle feedback 1-by-2 vector"),
    ("AngIn", "input", "Steering wheel angle input scalar"),
    ("TrqIn", "input", "Steering torque input scalar"),
    ("PwrAstTrq", "input", "Power assist torque scalar"),
    ("PctAck", "input", "Percent Ackermann value scalar"),
    ("TireFdk", "input", "Tire forces and moments feedback 1-by-12 vector"),
    ("LftKpM", "input", "Left kingpin moment scalar"),
    ("RghtKpM", "input", "Right kingpin moment scalar"),
    ("Info", "output", "Vehicle dynamics information bus"),
    ("AngLft", "output", "Left wheel steer angle scalar"),
    ("AngRght", "output", "Right wheel steer angle scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "Steering type Rack and pinion", "value", None),
    ("Intermediate shaft type", "Intermediate shaft type", "Intermediate shaft type Single", "choice", "Cardan joint"),
    ("Power assist", "Power assist", "Option to model power assist", "toggle", "on"),
    ("Ackerman steering", "Ackerman steering", "Option to use Ackermann steering", "toggle", "on"),
    ("Kingpin moment", "Kingpin moment", "Left and right kingpin moments", "toggle", "off"),
    ("Steered axle", "Steered axle", "Location of steering system", "choice", "Front"),
    ("Steering inputs", "Steering inputs", "Steering wheel angle or torque", "choice", "Angle"),
    ("Track width, TrckWdth", "Track width, TrckWdth", "Track width", "value", "1"),
    ("Steering angle input range, StrRng", "Steering angle input range, StrRng", "Steering wheel range", "value", "1.25*pi"),
    ("Steering angle input deadband width, DbWdth", "Steering angle input deadband width, DbWdth", "Steering angle input deadband width", "value", "0"),
    ("Steering wheel inertia, StrWhlInert", "Steering wheel inertia, StrWhlInert", "Steering wheel inertia", "value", "0.1"),
    ("Steering shaft inertia, StrColInert", "Steering shaft inertia, StrColInert", "Inertia of steering shaft", "value", "0.01"),
    ("Kingpin offset, KngpnOfst", "Kingpin offset, KngpnOfst", "Kingpin offset", "value", "0.075"),
    ("Kingpin inclination angle, Lambda", "Kingpin inclination angle, Lambda", "Kingpin inclination angle", "value", "0.2094"),
    ("Hub lead, HbLead", "Hub lead, HbLead", "Hub lead", "value", "4.00E-05"),
    ("Static loaded radius, StcLdRadius", "Static loaded radius, StcLdRadius", "Static loaded radius", "value", "0.4"),
    ("Overall steering ratio, OvrlStrRatio", "Overall steering ratio, OvrlStrRatio", "Overall steering ratio", "value", "17.42"),
    ("Steering angle breakpoints, StrgAngBpts", "Steering angle breakpoints, StrgAngBpts", "Steering wheel angle breakpoints", "value", "[-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]"),
    ("CstrAng", "CstrAng", "Caster angle", "value", "0"),
    ("Rack gain parameterized by", "Rack gain parameterized by", "Rack gain parameterization", "choice", "Constant"),
    ("Rack gain, RckGn", "Rack gain, RckGn", "Rack gain", "value", "0.062"),
    ("Rack gain table, RckGnTbl", "Rack gain table, RckGnTbl", "Rack gain table", "value", "ones(1,11)*0.0057*2*pi"),
    ("Steering arm length, StrgArmLngth", "Steering arm length, StrgArmLngth", "Steering arm length", "value", "0.1"),
    ("Rack casing length, RckCsLngth", "Rack casing length, RckCsLngth", "Rack length", "value", "0.5"),
    ("Tie rod length, TieRodLngth", "Tie rod length, TieRodLngth", "Tie rod length", "value", "0.248"),
    ("Distance between axis and rack, Dst", "Distance between axis and rack, Dst", "Distance between axle and rack", "value", "0.2"),
    ("Efficiency of gears, Epsilon", "Efficiency of gears, Epsilon", "Efficiency of gears", "value", "0.9"),
    ("Pinion inertia, PnInert", "Pinion inertia, PnInert", "Pinion inertia", "value", "0.1"),
    ("Spatial angle for the single Cardan joint, SptlAng", "Spatial angle for the single Cardan joint, SptlAng", "Spatial angle for the single", "value", "Cardan joint 2.6178"),
    ("Spatial angle for the upper Cardan joint, Alpha_b", "Spatial angle for the upper Cardan joint, Alpha_b", "Spatial angle for upper", "value", "Cardan joint 2.6178"),
    ("Spatial angle for the lower Cardan joint, Alpha_c", "Spatial angle for the lower Cardan joint, Alpha_c", "Spatial angle for lower", "value", "Cardan joint 2.7051"),
    ("Edge view angle between the planes of the two joints, Sigma_bc", "Edge view angle between the planes of the two joints, Sigma_bc", "Edge view angle between planes of the two joints", "value", "0.2618"),
    ("Phase angle, Gamma", "Phase angle, Gamma", "Phase angle", "value", "0.2618"),
    ("Steering wheel torque breakpoints, TrqBpts", "Steering wheel torque breakpoints, TrqBpts", "Steering wheel torque breakpoints", "value", "[-100 0 100]"),
    ("Vehicle speed breakpoints, VehSpdBpts", "Vehicle speed breakpoints, VehSpdBpts", "Vehicle speed breakpoints", "value", "[0 20]"),
    ("Assisting torque table, TrqTbl", "Assisting torque table, TrqTbl", "Torque assist table", "value", "[0 -100;0 0;0 100]"),
    ("Assisting torque limit, TrqLmt", "Assisting torque limit, TrqLmt", "Torque assist limit", "value", "100"),
    ("Assisting power limit, PwrLmt", "Assisting power limit, PwrLmt", "Assist power limit", "value", "1000"),
    ("Assisting torque efficiency, Eta", "Assisting torque efficiency, Eta", "Torque assist efficiency", "value", "1"),
    ("Cutoff frequency, CutOmege [rad/s]", "Cutoff frequency, CutOmege [rad/s]", "Cutoff frequency", "value", "200"),
    ("Percent Ackerman parameterized by", "Percent Ackerman parameterized by", "Ackermann parameterization", "choice", "Constant"),
    ("Percent Ackerman, PctAck", "Percent Ackerman, PctAck", "Percent", "value", "Ackermann 100"),
    ("Percent Ackerman table, PctAckTbl", "Percent Ackerman table, PctAckTbl", "Percent", "value", "Ackermann table ones(1,11)*100"),
    ("Sealing stiffness, SlgStf", "Sealing stiffness, SlgStf", "Sealing stiffness", "value", "1.5e4"),
    ("Upper boundary friction, UpprFric", "Upper boundary friction, UpprFric", "Upper boundary friction", "value", "1"),
    ("Pressure change due to friction boundary increase, PrsFric", "Pressure change due to friction boundary increase, PrsFric", "Pressure change due to friction boundary increase", "value", "1e-5"),
    ("Maxwell element stiffness, MaxStf", "Maxwell element stiffness, MaxStf", "Maxwell element stiffness", "value", "10000"),
    ("Maxwell element upper boundary friction, MaxUpprFric", "Maxwell element upper boundary friction, MaxUpprFric", "Maxwell element upper boundary friction", "value", "0.2"),
    ("Maxwell linear damping coefficient, MaxDamp", "Maxwell linear damping coefficient, MaxDamp", "Maxwell linear damping coefficient", "value", "1"),
    ("Torsion bar stiffness coefficient, TorStf", "Torsion bar stiffness coefficient, TorStf", "Torsional stiffness of steering shaft", "value", "30"),
    ("Torsion bar damping coefficient, TorDamp", "Torsion bar damping coefficient, TorDamp", "Torsional viscous damping in steering shaft", "value", "1"),
    ("Integral anti-windup gain, A []", "Integral anti-windup gain, A []", "Integral anti-windup gain", "value", "0"),
    ("Derivative gain, D []", "Derivative gain, D []", "Derivative gain", "value", "0.1"),
    ("Integral gain, I []", "Integral gain, I []", "Integral gain", "value", "5"),
    ("Steering torque output saturation lower limit, OutSatLowLmt [Nm]", "Steering torque output saturation lower limit, OutSatLowLmt [Nm]", "Output saturation lower limit", "value", "-500"),
    ("Steering torque output saturation upper limit, OutSatUpLmt [Nm]", "Steering torque output saturation upper limit, OutSatUpLmt [Nm]", "Steering torque output saturation upper limit", "value", "500"),
    ("Proportional gain, P []", "Proportional gain, P []", "Proportional gain", "value", "150"),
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
    # Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Type")
    if _v not in (None, ''):
        parts.append("Steering type Rack and pinion = " + _one(_v))
    # Intermediate shaft type：选择量，按文档取值分支
    _v = _get(values, "Intermediate shaft type")
    if _v is None:
        parts.append("Intermediate shaft type Single = Cardan joint")
    elif _same(_v, "Cardan joint"):
        parts.append("Intermediate shaft type Single = Cardan joint")
    elif _same(_v, "Double Cardan joints"):
        parts.append("Intermediate shaft type Single = Double Cardan joints")
    else:
        parts.append("Intermediate shaft type Single = " + _one(_v))
    # Power assist：开关量，if/else 分支
    _v = _get(values, "Power assist")
    if _v is None:
        parts.append("Option to model power assist = on")
    elif _on(_v):
        parts.append("Option to model power assist = on")
    else:
        parts.append("Option to model power assist = off")
    # Ackerman steering：开关量，if/else 分支
    _v = _get(values, "Ackerman steering")
    if _v is None:
        parts.append("Option to use Ackermann steering = on")
    elif _on(_v):
        parts.append("Option to use Ackermann steering = on")
    else:
        parts.append("Option to use Ackermann steering = off")
    # Kingpin moment：开关量，if/else 分支
    _v = _get(values, "Kingpin moment")
    if _v is None:
        parts.append("Left and right kingpin moments = off")
    elif _on(_v):
        parts.append("Left and right kingpin moments = on")
    else:
        parts.append("Left and right kingpin moments = off")
    # Steered axle：选择量，按文档取值分支
    _v = _get(values, "Steered axle")
    if _v is None:
        parts.append("Location of steering system = Front")
    elif _same(_v, "Front"):
        parts.append("Location of steering system = Front")
    elif _same(_v, "Rear"):
        parts.append("Location of steering system = Rear")
    else:
        parts.append("Location of steering system = " + _one(_v))
    # Steering inputs：选择量，按文档取值分支
    _v = _get(values, "Steering inputs")
    if _v is None:
        parts.append("Steering wheel angle or torque = Angle")
    elif _same(_v, "Angle"):
        parts.append("Steering wheel angle or torque = Angle")
    elif _same(_v, "Torque"):
        parts.append("Steering wheel angle or torque = Torque")
    else:
        parts.append("Steering wheel angle or torque = " + _one(_v))
    # Track width, TrckWdth：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width, TrckWdth")
    if _v in (None, ''):
        parts.append("Track width = 1")
    else:
        parts.append("Track width = " + _one(_v))
    # Steering angle input range, StrRng：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle input range, StrRng")
    if _v in (None, ''):
        parts.append("Steering wheel range = 1.25*pi")
    else:
        parts.append("Steering wheel range = " + _one(_v))
    # Steering angle input deadband width, DbWdth：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle input deadband width, DbWdth")
    if _v in (None, ''):
        parts.append("Steering angle input deadband width = 0")
    else:
        parts.append("Steering angle input deadband width = " + _one(_v))
    # Steering wheel inertia, StrWhlInert：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering wheel inertia, StrWhlInert")
    if _v in (None, ''):
        parts.append("Steering wheel inertia = 0.1")
    else:
        parts.append("Steering wheel inertia = " + _one(_v))
    # Steering shaft inertia, StrColInert：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering shaft inertia, StrColInert")
    if _v in (None, ''):
        parts.append("Inertia of steering shaft = 0.01")
    else:
        parts.append("Inertia of steering shaft = " + _one(_v))
    # Kingpin offset, KngpnOfst：要填值或数据，取实例值或占位符
    _v = _get(values, "Kingpin offset, KngpnOfst")
    if _v in (None, ''):
        parts.append("Kingpin offset = 0.075")
    else:
        parts.append("Kingpin offset = " + _one(_v))
    # Kingpin inclination angle, Lambda：要填值或数据，取实例值或占位符
    _v = _get(values, "Kingpin inclination angle, Lambda")
    if _v in (None, ''):
        parts.append("Kingpin inclination angle = 0.2094")
    else:
        parts.append("Kingpin inclination angle = " + _one(_v))
    # Hub lead, HbLead：要填值或数据，取实例值或占位符
    _v = _get(values, "Hub lead, HbLead")
    if _v in (None, ''):
        parts.append("Hub lead = 4.00E-05")
    else:
        parts.append("Hub lead = " + _one(_v))
    # Static loaded radius, StcLdRadius：要填值或数据，取实例值或占位符
    _v = _get(values, "Static loaded radius, StcLdRadius")
    if _v in (None, ''):
        parts.append("Static loaded radius = 0.4")
    else:
        parts.append("Static loaded radius = " + _one(_v))
    # Overall steering ratio, OvrlStrRatio：要填值或数据，取实例值或占位符
    _v = _get(values, "Overall steering ratio, OvrlStrRatio")
    if _v in (None, ''):
        parts.append("Overall steering ratio = 17.42")
    else:
        parts.append("Overall steering ratio = " + _one(_v))
    # Steering angle breakpoints, StrgAngBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, StrgAngBpts")
    if _v in (None, ''):
        parts.append("Steering wheel angle breakpoints = [-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]")
    else:
        parts.append("Steering wheel angle breakpoints = " + _one(_v))
    # CstrAng：要填值或数据，取实例值或占位符
    _v = _get(values, "CstrAng")
    if _v in (None, ''):
        parts.append("Caster angle = 0")
    else:
        parts.append("Caster angle = " + _one(_v))
    # Rack gain parameterized by：选择量，按文档取值分支
    _v = _get(values, "Rack gain parameterized by")
    if _v is None:
        parts.append("Rack gain parameterization = Constant")
    elif _same(_v, "Constant"):
        parts.append("Rack gain parameterization = Constant")
    elif _same(_v, "Lookup table"):
        parts.append("Rack gain parameterization = Lookup table")
    else:
        parts.append("Rack gain parameterization = " + _one(_v))
    # Rack gain, RckGn：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack gain, RckGn")
    if _v in (None, ''):
        parts.append("Rack gain = 0.062")
    else:
        parts.append("Rack gain = " + _one(_v))
    # Rack gain table, RckGnTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack gain table, RckGnTbl")
    if _v in (None, ''):
        parts.append("Rack gain table = ones(1,11)*0.0057*2*pi")
    else:
        parts.append("Rack gain table = " + _one(_v))
    # Steering arm length, StrgArmLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering arm length, StrgArmLngth")
    if _v in (None, ''):
        parts.append("Steering arm length = 0.1")
    else:
        parts.append("Steering arm length = " + _one(_v))
    # Rack casing length, RckCsLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack casing length, RckCsLngth")
    if _v in (None, ''):
        parts.append("Rack length = 0.5")
    else:
        parts.append("Rack length = " + _one(_v))
    # Tie rod length, TieRodLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Tie rod length, TieRodLngth")
    if _v in (None, ''):
        parts.append("Tie rod length = 0.248")
    else:
        parts.append("Tie rod length = " + _one(_v))
    # Distance between axis and rack, Dst：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance between axis and rack, Dst")
    if _v in (None, ''):
        parts.append("Distance between axle and rack = 0.2")
    else:
        parts.append("Distance between axle and rack = " + _one(_v))
    # Efficiency of gears, Epsilon：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency of gears, Epsilon")
    if _v in (None, ''):
        parts.append("Efficiency of gears = 0.9")
    else:
        parts.append("Efficiency of gears = " + _one(_v))
    # Pinion inertia, PnInert：要填值或数据，取实例值或占位符
    _v = _get(values, "Pinion inertia, PnInert")
    if _v in (None, ''):
        parts.append("Pinion inertia = 0.1")
    else:
        parts.append("Pinion inertia = " + _one(_v))
    # Spatial angle for the single Cardan joint, SptlAng：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial angle for the single Cardan joint, SptlAng")
    if _v in (None, ''):
        parts.append("Spatial angle for the single = Cardan joint 2.6178")
    else:
        parts.append("Spatial angle for the single = " + _one(_v))
    # Spatial angle for the upper Cardan joint, Alpha_b：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial angle for the upper Cardan joint, Alpha_b")
    if _v in (None, ''):
        parts.append("Spatial angle for upper = Cardan joint 2.6178")
    else:
        parts.append("Spatial angle for upper = " + _one(_v))
    # Spatial angle for the lower Cardan joint, Alpha_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial angle for the lower Cardan joint, Alpha_c")
    if _v in (None, ''):
        parts.append("Spatial angle for lower = Cardan joint 2.7051")
    else:
        parts.append("Spatial angle for lower = " + _one(_v))
    # Edge view angle between the planes of the two joints, Sigma_bc：要填值或数据，取实例值或占位符
    _v = _get(values, "Edge view angle between the planes of the two joints, Sigma_bc")
    if _v in (None, ''):
        parts.append("Edge view angle between planes of the two joints = 0.2618")
    else:
        parts.append("Edge view angle between planes of the two joints = " + _one(_v))
    # Phase angle, Gamma：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase angle, Gamma")
    if _v in (None, ''):
        parts.append("Phase angle = 0.2618")
    else:
        parts.append("Phase angle = " + _one(_v))
    # Steering wheel torque breakpoints, TrqBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering wheel torque breakpoints, TrqBpts")
    if _v in (None, ''):
        parts.append("Steering wheel torque breakpoints = [-100 0 100]")
    else:
        parts.append("Steering wheel torque breakpoints = " + _one(_v))
    # Vehicle speed breakpoints, VehSpdBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle speed breakpoints, VehSpdBpts")
    if _v in (None, ''):
        parts.append("Vehicle speed breakpoints = [0 20]")
    else:
        parts.append("Vehicle speed breakpoints = " + _one(_v))
    # Assisting torque table, TrqTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting torque table, TrqTbl")
    if _v in (None, ''):
        parts.append("Torque assist table = [0 -100;0 0;0 100]")
    else:
        parts.append("Torque assist table = " + _one(_v))
    # Assisting torque limit, TrqLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting torque limit, TrqLmt")
    if _v in (None, ''):
        parts.append("Torque assist limit = 100")
    else:
        parts.append("Torque assist limit = " + _one(_v))
    # Assisting power limit, PwrLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting power limit, PwrLmt")
    if _v in (None, ''):
        parts.append("Assist power limit = 1000")
    else:
        parts.append("Assist power limit = " + _one(_v))
    # Assisting torque efficiency, Eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting torque efficiency, Eta")
    if _v in (None, ''):
        parts.append("Torque assist efficiency = 1")
    else:
        parts.append("Torque assist efficiency = " + _one(_v))
    # Cutoff frequency, CutOmege [rad/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff frequency, CutOmege [rad/s]")
    if _v in (None, ''):
        parts.append("Cutoff frequency = 200")
    else:
        parts.append("Cutoff frequency = " + _one(_v))
    # Percent Ackerman parameterized by：选择量，按文档取值分支
    _v = _get(values, "Percent Ackerman parameterized by")
    if _v is None:
        parts.append("Ackermann parameterization = Constant")
    elif _same(_v, "Constant"):
        parts.append("Ackermann parameterization = Constant")
    elif _same(_v, "Lookup table"):
        parts.append("Ackermann parameterization = Lookup table")
    else:
        parts.append("Ackermann parameterization = " + _one(_v))
    # Percent Ackerman, PctAck：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman, PctAck")
    if _v in (None, ''):
        parts.append("Percent = Ackermann 100")
    else:
        parts.append("Percent = " + _one(_v))
    # Percent Ackerman table, PctAckTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman table, PctAckTbl")
    if _v in (None, ''):
        parts.append("Percent = Ackermann table ones(1,11)*100")
    else:
        parts.append("Percent = " + _one(_v))
    # Sealing stiffness, SlgStf：要填值或数据，取实例值或占位符
    _v = _get(values, "Sealing stiffness, SlgStf")
    if _v in (None, ''):
        parts.append("Sealing stiffness = 1.5e4")
    else:
        parts.append("Sealing stiffness = " + _one(_v))
    # Upper boundary friction, UpprFric：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper boundary friction, UpprFric")
    if _v in (None, ''):
        parts.append("Upper boundary friction = 1")
    else:
        parts.append("Upper boundary friction = " + _one(_v))
    # Pressure change due to friction boundary increase, PrsFric：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure change due to friction boundary increase, PrsFric")
    if _v in (None, ''):
        parts.append("Pressure change due to friction boundary increase = 1e-5")
    else:
        parts.append("Pressure change due to friction boundary increase = " + _one(_v))
    # Maxwell element stiffness, MaxStf：要填值或数据，取实例值或占位符
    _v = _get(values, "Maxwell element stiffness, MaxStf")
    if _v in (None, ''):
        parts.append("Maxwell element stiffness = 10000")
    else:
        parts.append("Maxwell element stiffness = " + _one(_v))
    # Maxwell element upper boundary friction, MaxUpprFric：要填值或数据，取实例值或占位符
    _v = _get(values, "Maxwell element upper boundary friction, MaxUpprFric")
    if _v in (None, ''):
        parts.append("Maxwell element upper boundary friction = 0.2")
    else:
        parts.append("Maxwell element upper boundary friction = " + _one(_v))
    # Maxwell linear damping coefficient, MaxDamp：要填值或数据，取实例值或占位符
    _v = _get(values, "Maxwell linear damping coefficient, MaxDamp")
    if _v in (None, ''):
        parts.append("Maxwell linear damping coefficient = 1")
    else:
        parts.append("Maxwell linear damping coefficient = " + _one(_v))
    # Torsion bar stiffness coefficient, TorStf：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsion bar stiffness coefficient, TorStf")
    if _v in (None, ''):
        parts.append("Torsional stiffness of steering shaft = 30")
    else:
        parts.append("Torsional stiffness of steering shaft = " + _one(_v))
    # Torsion bar damping coefficient, TorDamp：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsion bar damping coefficient, TorDamp")
    if _v in (None, ''):
        parts.append("Torsional viscous damping in steering shaft = 1")
    else:
        parts.append("Torsional viscous damping in steering shaft = " + _one(_v))
    # Integral anti-windup gain, A []：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral anti-windup gain, A []")
    if _v in (None, ''):
        parts.append("Integral anti-windup gain = 0")
    else:
        parts.append("Integral anti-windup gain = " + _one(_v))
    # Derivative gain, D []：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain, D []")
    if _v in (None, ''):
        parts.append("Derivative gain = 0.1")
    else:
        parts.append("Derivative gain = " + _one(_v))
    # Integral gain, I []：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, I []")
    if _v in (None, ''):
        parts.append("Integral gain = 5")
    else:
        parts.append("Integral gain = " + _one(_v))
    # Steering torque output saturation lower limit, OutSatLowLmt [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering torque output saturation lower limit, OutSatLowLmt [Nm]")
    if _v in (None, ''):
        parts.append("Output saturation lower limit = -500")
    else:
        parts.append("Output saturation lower limit = " + _one(_v))
    # Steering torque output saturation upper limit, OutSatUpLmt [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering torque output saturation upper limit, OutSatUpLmt [Nm]")
    if _v in (None, ''):
        parts.append("Steering torque output saturation upper limit = 500")
    else:
        parts.append("Steering torque output saturation upper limit = " + _one(_v))
    # Proportional gain, P []：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, P []")
    if _v in (None, ''):
        parts.append("Proportional gain = 150")
    else:
        parts.append("Proportional gain = " + _one(_v))

