# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Suspension/Twist_Beam_Suspension_K_and_C.md
"""块描述：Vehicle suspension（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle suspension"
TITLE = "Twist-Beam Suspension - K and C"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Suspension/Twist_Beam_Suspension_K_and_C.md",
    "Vehicle Dynamics Blockset/Suspension/Independent_Suspension_K_and_C.md",
    "Vehicle Dynamics Blockset/Suspension/Independent_Suspension_Double_Wishbone.md",
    "Vehicle Dynamics Blockset/Suspension/Independent_Suspension_MacPherson.md",
    "Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension.md",
    "Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Coil_Spring.md",
    "Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Leaf_Spring.md",
    "Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Mapped.md",
    "Vehicle Dynamics Blockset/Suspension/Independent_Suspension_Mapped.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Twist-beam kinematics and compliance test suspension"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "In the Vehicle Dynamics Blockset™ library, there are two types of suspension blocks that implement the kinematics and compliance (K and C) test suspension characteristics measured from simulated or actual laboratory suspension tests."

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
    ("Phi", "input", "Vehicle pitch angle scalar"),
    ("TrckWdth", "input", "Track width array"),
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
    ("Steered axle enable by axle, StrgEnByAxl", "Steered axle enable by axle, StrgEnByAxl", "Boolean vector to enable axle steering", "value", "[1 0]"),
    ("Anti-sway axle enable by axle, AntiSwayEnByAxl", "Anti-sway axle enable by axle, AntiSwayEnByAxl", "Boolean vector to enable axle anti-sway", "value", "[0 0]"),
    ("Suspension type", "Suspension type", "Type of suspension", "choice", "Independent front and rear"),
    ("Drivetrain type", "Drivetrain type", "Type of drivetrain", "choice", "FWD"),
    ("+ Steer angle", "+ Steer angle", "Positive steer angle", "choice", "Right"),
    ("+ Fx used in compliance tests", "+ Fx used in compliance tests", "Positive longitudinal force", "choice", "Front"),
    ("+ Fy used in compliance tests", "+ Fy used in compliance tests", "Positive lateral force", "choice", "Right"),
    ("+ Suspension Jounce", "+ Suspension Jounce", "Positive suspension jounce", "choice", "Up"),
    ("+ WhlMz used in compliance tests", "+ WhlMz used in compliance tests", "Positive yaw moment", "choice", "Counter-clockwise"),
    ("Shock type", "Shock type", "Type of shock force", "choice", "Table-based"),
    ("Shock force vs shock compression rate, ShckFrcVsCompRate", "Shock force vs shock compression rate, ShckFrcVsCompRate", "Table struct('FL',[-100. -5000;0 0;100. 5000],'FR',[-100. -5000;0 0;100. 5000],'RL',[-100. -5000;0 0;100. 5000],'RR',[-100. -5000;0 0;100. 5000])", "value", None),
    ("Motion ratios by axle, MotRatios", "Motion ratios by axle, MotRatios", "Table struct('FL',[-0.1 -0.1;0 0;0.1 0.1],'FR',[-0.1 -0.1;0 0;0.1 0.1],'RL',[-0.1 -0.1;0 0;0.1 0.1],'RR',[-0.1 -0.1;0 0;0.1 0.1])", "value", None),
    ("Bump steer, BumpSteer", "Bump steer, BumpSteer", "Table struct('FL',[-0.1 1.1459;0 0;0.1 -1.1459],'FR',[-0.1 1.1459;0 0;0.1 -1.1459],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.;0 0;0.1 0.])", "value", None),
    ("Bump camber, BumpCamber", "Bump camber, BumpCamber", "Table struct('FL',[-0.1 1.7189;0 0;0.1 -1.7189],'FR',[-0.1 1.7189;0 0;0.1 -1.7189],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.;0 0;0.1 0.])", "value", None),
    ("Bump caster, BumpCaster", "Bump caster, BumpCaster", "Table struct('FL',[-0.1 1.1459;0 0;0.1 -1.1459],'FR',[-0.1 1.1459;0 0;0.1 -1.1459],'RL',[-0.1 -11.4592;0 0;0.1 11.4592],'RR',[-0.1 -11.4592;0 0;0.1 11.4592])", "value", None),
    ("Lateral wheel center displacement, LatWhlCtrDisp", "Lateral wheel center displacement, LatWhlCtrDisp", "Table struct('FL',[-0.1 0.02;0 0;0.1 -0.02],'FR',[-0.1 0.02;0 0;0.1 -0.02],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.;0 0;0.1 0.])", "value", None),
    ("Longitudinal wheel center displacement, LngWhlCtrDisp", "Longitudinal wheel center displacement, LngWhlCtrDisp", "Table struct('FL',[-0.1 -0.002;0 0;0.1 0.002],'FR',[-0.1 -0.002;0 0;0.1 0.002],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.02;0 0;0.1 0.01])", "value", None),
    ("Normal wheel rates, NrmlWhlRates", "Normal wheel rates, NrmlWhlRates", "Table struct('FL',[-100. -5000;0 0;100. 5000],'FR',[-100. -5000;0 0;100. 5000],'RL',[-100. -5000;0 0;100", "value", "5000],'RR',[-100. -5000;0 0;100. 5000])"),
    ("Normal wheel force offsets, NrmlWhlFrcOff", "Normal wheel force offsets, NrmlWhlFrcOff", "Force offset [0 0 0 0]", "value", None),
    ("Roll steer, RollSteer", "Roll steer, RollSteer", "Table struct('RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.])", "value", None),
    ("Roll camber, RollCamber", "Roll camber, RollCamber", "Table struct('RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.])", "value", None),
    ("Roll caster, RollCaster", "Roll caster, RollCaster", "Table struct('RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.])", "value", None),
    ("Front suspension roll stiffness with anti-roll bar, RollStiffArbFrnt", "Front suspension roll stiffness with anti-roll bar, RollStiffArbFrnt", "Anti-sway bar enabled", "value", "800"),
    ("Front suspension roll stiffness without anti-roll bar, RollStiffNoArbFrnt", "Front suspension roll stiffness without anti-roll bar, RollStiffNoArbFrnt", "Anti-sway bar not enabled", "value", "0"),
    ("Rear suspension roll stiffness without twist-beam, RollStiffNoTwstRear", "Rear suspension roll stiffness without twist-beam, RollStiffNoTwstRear", "Anti-sway bar not enabled", "value", "0"),
    ("Camber vs steer angle, CambVsSteerAng", "Camber vs steer angle, CambVsSteerAng", "Table struct('FL',[-10. -1.;0 0;10. 1.],'FR',[-10. 1.;0 0;10. -1.],'RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.])", "value", None),
    ("Caster vs steer angle, CastVsSteerAng", "Caster vs steer angle, CastVsSteerAng", "Table struct('FL',[-10. -1.;0 0;10. 1.],'FR',[-10. 1.;0 0;10. -1.],'RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.])", "value", None),
    ("Longitudinal steer compliance, LngSteerCompl", "Longitudinal steer compliance, LngSteerCompl", "Table struct('NegFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]),'PosFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]))", "value", None),
    ("Longitudinal camber compliance, LngCambCompl", "Longitudinal camber compliance, LngCambCompl", "Table struct('NegFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]),'PosFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]))", "value", None),
    ("Longitudinal caster compliance, LngCastCompl", "Longitudinal caster compliance, LngCastCompl", "Table struct('NegFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]),'PosFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]))", "value", None),
    ("Longitudinal wheel center compliance, LngWhlCtrCompl", "Longitudinal wheel center compliance, LngWhlCtrCompl", "Table struct('NegFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.]),'PosFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.]))", "value", None),
    ("Lateral wheel center compliance, LatWhlCtrComplLng", "Lateral wheel center compliance, LatWhlCtrComplLng", "Table struct('NegFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.]),'PosFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.]))", "value", None),
    ("Lateral steer compliance, LatSteerCompl", "Lateral steer compliance, LatSteerCompl", "Table struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.])", "value", None),
    ("Lateral camber compliance, LatCambCompl", "Lateral camber compliance, LatCambCompl", "Table struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.])", "value", None),
    ("Lateral wheel center compliance from lateral sources, LatWhlCtrComplLat", "Lateral wheel center compliance from lateral sources, LatWhlCtrComplLat", "Table struct('FL',[-2. -5.;0 0;2. 5.],'FR',[-2. 5.;0 0;2. -5.],'RL',[-2. -5.;0 0;2. 5.],'RR',[-2. 5.;0 0;2. -5.])", "value", None),
    ("Aligning torque steer compliance, AlgnTrqSteerCompl", "Aligning torque steer compliance, AlgnTrqSteerCompl", "Table struct('FL',[-0.2 -1.;0 0;0.2 1.],'FR',[-0.2 1.;0 0;0.2 -1.],'RL',[-0.2 -1.;0 0;0.2 1.],'RR',[-0.2 1.;0 0;0.2 -1.])", "value", None),
    ("Aligning torque camber compliance, AlgnTrqCambCompl", "Aligning torque camber compliance, AlgnTrqCambCompl", "Table struct('FL',[-0.2 -1.;0 0;0.2 1.],'FR',[-0.2 1.;0 0;0.2 -1.],'RL',[-0.2 -1.;0 0;0.2 1.],'RR',[-0.2 1.;0 0;0.2 -1.])", "value", None),
    ("Vertical load transfer, VrtLdTrnsfr", "Vertical load transfer, VrtLdTrnsfr", "Table struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.])", "value", None),
    ("Toe, StatToe", "Toe, StatToe", "Wheel toe angle", "value", "[0 0 0 0]"),
    ("Camber, StatCamber", "Camber, StatCamber", "Wheel camber angle", "value", "[0 0 0 0]"),
    ("Caster, StatCaster", "Caster, StatCaster", "Wheel caster angle", "value", "[0 0 0 0]"),
    ("Static loaded radius of wheels, StatLdWhlR", "Static loaded radius of wheels, StatLdWhlR", "Wheel radius", "value", "[0.3 0.3 0.3 0.3]"),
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
    # Steered axle enable by axle, StrgEnByAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Steered axle enable by axle, StrgEnByAxl")
    if _v in (None, ''):
        parts.append("Boolean vector to enable axle steering = [1 0]")
    else:
        parts.append("Boolean vector to enable axle steering = " + _one(_v))
    # Anti-sway axle enable by axle, AntiSwayEnByAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Anti-sway axle enable by axle, AntiSwayEnByAxl")
    if _v in (None, ''):
        parts.append("Boolean vector to enable axle anti-sway = [0 0]")
    else:
        parts.append("Boolean vector to enable axle anti-sway = " + _one(_v))
    # Suspension type：选择量，按文档取值分支
    _v = _get(values, "Suspension type")
    if _v is None:
        parts.append("Type of suspension = Independent front and rear")
    elif _same(_v, "Independent front and rear"):
        parts.append("Type of suspension = Independent front and rear")
    elif _same(_v, "Independent front and twist beam rear"):
        parts.append("Type of suspension = Independent front and twist beam rear")
    else:
        parts.append("Type of suspension = " + _one(_v))
    # Drivetrain type：选择量，按文档取值分支
    _v = _get(values, "Drivetrain type")
    if _v is None:
        parts.append("Type of drivetrain = FWD")
    elif _same(_v, "FWD"):
        parts.append("Type of drivetrain = FWD")
    elif _same(_v, "RWD"):
        parts.append("Type of drivetrain = RWD")
    elif _same(_v, "AWD"):
        parts.append("Type of drivetrain = AWD")
    else:
        parts.append("Type of drivetrain = " + _one(_v))
    # + Steer angle：选择量，按文档取值分支
    _v = _get(values, "+ Steer angle")
    if _v is None:
        parts.append("Positive steer angle = Right")
    elif _same(_v, "Right"):
        parts.append("Positive steer angle = Right")
    elif _same(_v, "Left"):
        parts.append("Positive steer angle = Left")
    else:
        parts.append("Positive steer angle = " + _one(_v))
    # + Fx used in compliance tests：选择量，按文档取值分支
    _v = _get(values, "+ Fx used in compliance tests")
    if _v is None:
        parts.append("Positive longitudinal force = Front")
    elif _same(_v, "Front"):
        parts.append("Positive longitudinal force = Front")
    elif _same(_v, "Rear"):
        parts.append("Positive longitudinal force = Rear")
    else:
        parts.append("Positive longitudinal force = " + _one(_v))
    # + Fy used in compliance tests：选择量，按文档取值分支
    _v = _get(values, "+ Fy used in compliance tests")
    if _v is None:
        parts.append("Positive lateral force = Right")
    elif _same(_v, "Right"):
        parts.append("Positive lateral force = Right")
    elif _same(_v, "Left"):
        parts.append("Positive lateral force = Left")
    else:
        parts.append("Positive lateral force = " + _one(_v))
    # + Suspension Jounce：选择量，按文档取值分支
    _v = _get(values, "+ Suspension Jounce")
    if _v is None:
        parts.append("Positive suspension jounce = Up")
    elif _same(_v, "Up"):
        parts.append("Positive suspension jounce = Up")
    elif _same(_v, "Down"):
        parts.append("Positive suspension jounce = Down")
    else:
        parts.append("Positive suspension jounce = " + _one(_v))
    # + WhlMz used in compliance tests：选择量，按文档取值分支
    _v = _get(values, "+ WhlMz used in compliance tests")
    if _v is None:
        parts.append("Positive yaw moment = Counter-clockwise")
    elif _same(_v, "Counter-clockwise"):
        parts.append("Positive yaw moment = Counter-clockwise")
    elif _same(_v, "Clockwise"):
        parts.append("Positive yaw moment = Clockwise")
    else:
        parts.append("Positive yaw moment = " + _one(_v))
    # Shock type：选择量，按文档取值分支
    _v = _get(values, "Shock type")
    if _v is None:
        parts.append("Type of shock force = Table-based")
    elif _same(_v, "Table-based"):
        parts.append("Type of shock force = Table-based")
    elif _same(_v, "Table-based individual"):
        parts.append("Type of shock force = Table-based individual")
    elif _same(_v, "Constant"):
        parts.append("Type of shock force = Constant")
    else:
        parts.append("Type of shock force = " + _one(_v))
    # Shock force vs shock compression rate, ShckFrcVsCompRate：要填值或数据，取实例值或占位符
    _v = _get(values, "Shock force vs shock compression rate, ShckFrcVsCompRate")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-100. -5000;0 0;100. 5000],'FR',[-100. -5000;0 0;100. 5000],'RL',[-100. -5000;0 0;100. 5000],'RR',[-100. -5000;0 0;100. 5000]) = " + _one(_v))
    # Motion ratios by axle, MotRatios：要填值或数据，取实例值或占位符
    _v = _get(values, "Motion ratios by axle, MotRatios")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.1 -0.1;0 0;0.1 0.1],'FR',[-0.1 -0.1;0 0;0.1 0.1],'RL',[-0.1 -0.1;0 0;0.1 0.1],'RR',[-0.1 -0.1;0 0;0.1 0.1]) = " + _one(_v))
    # Bump steer, BumpSteer：要填值或数据，取实例值或占位符
    _v = _get(values, "Bump steer, BumpSteer")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.1 1.1459;0 0;0.1 -1.1459],'FR',[-0.1 1.1459;0 0;0.1 -1.1459],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.;0 0;0.1 0.]) = " + _one(_v))
    # Bump camber, BumpCamber：要填值或数据，取实例值或占位符
    _v = _get(values, "Bump camber, BumpCamber")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.1 1.7189;0 0;0.1 -1.7189],'FR',[-0.1 1.7189;0 0;0.1 -1.7189],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.;0 0;0.1 0.]) = " + _one(_v))
    # Bump caster, BumpCaster：要填值或数据，取实例值或占位符
    _v = _get(values, "Bump caster, BumpCaster")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.1 1.1459;0 0;0.1 -1.1459],'FR',[-0.1 1.1459;0 0;0.1 -1.1459],'RL',[-0.1 -11.4592;0 0;0.1 11.4592],'RR',[-0.1 -11.4592;0 0;0.1 11.4592]) = " + _one(_v))
    # Lateral wheel center displacement, LatWhlCtrDisp：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral wheel center displacement, LatWhlCtrDisp")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.1 0.02;0 0;0.1 -0.02],'FR',[-0.1 0.02;0 0;0.1 -0.02],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.;0 0;0.1 0.]) = " + _one(_v))
    # Longitudinal wheel center displacement, LngWhlCtrDisp：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal wheel center displacement, LngWhlCtrDisp")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.1 -0.002;0 0;0.1 0.002],'FR',[-0.1 -0.002;0 0;0.1 0.002],'RL',[-0.1 0.;0 0;0.1 0.],'RR',[-0.1 0.02;0 0;0.1 0.01]) = " + _one(_v))
    # Normal wheel rates, NrmlWhlRates：要填值或数据，取实例值或占位符
    _v = _get(values, "Normal wheel rates, NrmlWhlRates")
    if _v in (None, ''):
        parts.append("Table struct('FL',[-100. -5000;0 0;100. 5000],'FR',[-100. -5000;0 0;100. 5000],'RL',[-100. -5000;0 0;100 = 5000],'RR',[-100. -5000;0 0;100. 5000])")
    else:
        parts.append("Table struct('FL',[-100. -5000;0 0;100. 5000],'FR',[-100. -5000;0 0;100. 5000],'RL',[-100. -5000;0 0;100 = " + _one(_v))
    # Normal wheel force offsets, NrmlWhlFrcOff：要填值或数据，取实例值或占位符
    _v = _get(values, "Normal wheel force offsets, NrmlWhlFrcOff")
    if _v not in (None, ''):
        parts.append("Force offset [0 0 0 0] = " + _one(_v))
    # Roll steer, RollSteer：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll steer, RollSteer")
    if _v not in (None, ''):
        parts.append("Table struct('RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.]) = " + _one(_v))
    # Roll camber, RollCamber：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll camber, RollCamber")
    if _v not in (None, ''):
        parts.append("Table struct('RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.]) = " + _one(_v))
    # Roll caster, RollCaster：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll caster, RollCaster")
    if _v not in (None, ''):
        parts.append("Table struct('RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.]) = " + _one(_v))
    # Front suspension roll stiffness with anti-roll bar, RollStiffArbFrnt：要填值或数据，取实例值或占位符
    _v = _get(values, "Front suspension roll stiffness with anti-roll bar, RollStiffArbFrnt")
    if _v in (None, ''):
        parts.append("Anti-sway bar enabled = 800")
    else:
        parts.append("Anti-sway bar enabled = " + _one(_v))
    # Front suspension roll stiffness without anti-roll bar, RollStiffNoArbFrnt：要填值或数据，取实例值或占位符
    _v = _get(values, "Front suspension roll stiffness without anti-roll bar, RollStiffNoArbFrnt")
    if _v in (None, ''):
        parts.append("Anti-sway bar not enabled = 0")
    else:
        parts.append("Anti-sway bar not enabled = " + _one(_v))
    # Rear suspension roll stiffness without twist-beam, RollStiffNoTwstRear：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear suspension roll stiffness without twist-beam, RollStiffNoTwstRear")
    if _v in (None, ''):
        parts.append("Anti-sway bar not enabled = 0")
    else:
        parts.append("Anti-sway bar not enabled = " + _one(_v))
    # Camber vs steer angle, CambVsSteerAng：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber vs steer angle, CambVsSteerAng")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-10. -1.;0 0;10. 1.],'FR',[-10. 1.;0 0;10. -1.],'RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.]) = " + _one(_v))
    # Caster vs steer angle, CastVsSteerAng：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster vs steer angle, CastVsSteerAng")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-10. -1.;0 0;10. 1.],'FR',[-10. 1.;0 0;10. -1.],'RL',[-10. -1.;0 0;10. 1.],'RR',[-10. 1.;0 0;10. -1.]) = " + _one(_v))
    # Longitudinal steer compliance, LngSteerCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal steer compliance, LngSteerCompl")
    if _v not in (None, ''):
        parts.append("Table struct('NegFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]),'PosFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.])) = " + _one(_v))
    # Longitudinal camber compliance, LngCambCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal camber compliance, LngCambCompl")
    if _v not in (None, ''):
        parts.append("Table struct('NegFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]),'PosFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.])) = " + _one(_v))
    # Longitudinal caster compliance, LngCastCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal caster compliance, LngCastCompl")
    if _v not in (None, ''):
        parts.append("Table struct('NegFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]),'PosFx',struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.])) = " + _one(_v))
    # Longitudinal wheel center compliance, LngWhlCtrCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal wheel center compliance, LngWhlCtrCompl")
    if _v not in (None, ''):
        parts.append("Table struct('NegFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.]),'PosFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.])) = " + _one(_v))
    # Lateral wheel center compliance, LatWhlCtrComplLng：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral wheel center compliance, LatWhlCtrComplLng")
    if _v not in (None, ''):
        parts.append("Table struct('NegFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.]),'PosFx',struct('FL',[-2. -10.;0 0;2. 10.],'FR',[-2. 10.;0 0;2. -10.],'RL',[-2. -10.;0 0;2. 10.],'RR',[-2. 10.;0 0;2. -10.])) = " + _one(_v))
    # Lateral steer compliance, LatSteerCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral steer compliance, LatSteerCompl")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]) = " + _one(_v))
    # Lateral camber compliance, LatCambCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral camber compliance, LatCambCompl")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]) = " + _one(_v))
    # Lateral wheel center compliance from lateral sources, LatWhlCtrComplLat：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral wheel center compliance from lateral sources, LatWhlCtrComplLat")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-2. -5.;0 0;2. 5.],'FR',[-2. 5.;0 0;2. -5.],'RL',[-2. -5.;0 0;2. 5.],'RR',[-2. 5.;0 0;2. -5.]) = " + _one(_v))
    # Aligning torque steer compliance, AlgnTrqSteerCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Aligning torque steer compliance, AlgnTrqSteerCompl")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.2 -1.;0 0;0.2 1.],'FR',[-0.2 1.;0 0;0.2 -1.],'RL',[-0.2 -1.;0 0;0.2 1.],'RR',[-0.2 1.;0 0;0.2 -1.]) = " + _one(_v))
    # Aligning torque camber compliance, AlgnTrqCambCompl：要填值或数据，取实例值或占位符
    _v = _get(values, "Aligning torque camber compliance, AlgnTrqCambCompl")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-0.2 -1.;0 0;0.2 1.],'FR',[-0.2 1.;0 0;0.2 -1.],'RL',[-0.2 -1.;0 0;0.2 1.],'RR',[-0.2 1.;0 0;0.2 -1.]) = " + _one(_v))
    # Vertical load transfer, VrtLdTrnsfr：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical load transfer, VrtLdTrnsfr")
    if _v not in (None, ''):
        parts.append("Table struct('FL',[-2. -1.;0 0;2. 1.],'FR',[-2. 1.;0 0;2. -1.],'RL',[-2. -1.;0 0;2. 1.],'RR',[-2. 1.;0 0;2. -1.]) = " + _one(_v))
    # Toe, StatToe：要填值或数据，取实例值或占位符
    _v = _get(values, "Toe, StatToe")
    if _v in (None, ''):
        parts.append("Wheel toe angle = [0 0 0 0]")
    else:
        parts.append("Wheel toe angle = " + _one(_v))
    # Camber, StatCamber：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber, StatCamber")
    if _v in (None, ''):
        parts.append("Wheel camber angle = [0 0 0 0]")
    else:
        parts.append("Wheel camber angle = " + _one(_v))
    # Caster, StatCaster：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster, StatCaster")
    if _v in (None, ''):
        parts.append("Wheel caster angle = [0 0 0 0]")
    else:
        parts.append("Wheel caster angle = " + _one(_v))
    # Static loaded radius of wheels, StatLdWhlR：要填值或数据，取实例值或占位符
    _v = _get(values, "Static loaded radius of wheels, StatLdWhlR")
    if _v in (None, ''):
        parts.append("Wheel radius = [0.3 0.3 0.3 0.3]")
    else:
        parts.append("Wheel radius = " + _one(_v))

