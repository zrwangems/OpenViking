# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Steering/Steering_System.md
"""块描述：Steering System（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Steering System"
TITLE = "Steering System"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Steering/Steering_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于 Ackermann 和齿轮齿条式转向机构的转向系统"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Steering System 模块实现动态转向，用于计算具有摩擦[[4]](steeringsystem.html#mw_acc90bdc-8296-424a-88bd-3f793b0fc0bf)、柔度和阿克曼转向特性的齿轮齿条机构的车轮转向角。该模块使用方向盘输入角度或扭矩输入、车速、主销后倾角以及右轮和左轮反馈来计算车轮转向角。该模块使用车辆坐标系。 如果选择 Power assist 参数，可以指定一个扭矩助力查表，该表是车速和方向盘输入扭矩的函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VehSpd", "input", "车速 scalar"),
    ("CstrAng", "input", "车轮主销后倾角 1-by-2 vector"),
    ("WhlAngFdk", "input", "车轮转向角反馈 1-by-2 vector"),
    ("AngIn", "input", "转向盘角度输入 scalar"),
    ("TrqIn", "input", "转向扭矩输入 scalar"),
    ("PwrAstTrq", "input", "助力扭矩 scalar"),
    ("PctAck", "input", "阿克曼百分比值 scalar"),
    ("TireFdk", "input", "轮胎力和力矩反馈 1-by-12 vector"),
    ("LftKpM", "input", "左主销力矩 scalar"),
    ("RghtKpM", "input", "右主销力矩 scalar"),
    ("Info", "output", "车辆动力学信息 bus"),
    ("AngLft", "output", "左轮转向角 scalar"),
    ("AngRght", "output", "右轮转向角 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "转向类型 Rack and pinion", "value", None),
    ("Intermediate shaft type", "Intermediate shaft type", "中间轴类型 Single", "choice", "Cardan joint"),
    ("Power assist", "Power assist", "对助力建模的选项", "toggle", "on"),
    ("Ackerman steering", "Ackerman steering", "使用 Ackermann 转向的选项", "toggle", "on"),
    ("Kingpin moment", "Kingpin moment", "左、右主销力矩", "toggle", "off"),
    ("Steered axle", "Steered axle", "转向系统的位置", "choice", "Front"),
    ("Steering inputs", "Steering inputs", "方向盘转角或力矩", "choice", "Angle"),
    ("Track width, TrckWdth", "Track width, TrckWdth", "轮距", "value", "1"),
    ("Steering angle input range, StrRng", "Steering angle input range, StrRng", "方向盘范围", "value", "1.25*pi"),
    ("Steering angle input deadband width, DbWdth", "Steering angle input deadband width, DbWdth", "转角输入死区宽度", "value", "0"),
    ("Steering wheel inertia, StrWhlInert", "Steering wheel inertia, StrWhlInert", "方向盘转动惯量", "value", "0.1"),
    ("Steering shaft inertia, StrColInert", "Steering shaft inertia, StrColInert", "转向轴转动惯量", "value", "0.01"),
    ("Kingpin offset, KngpnOfst", "Kingpin offset, KngpnOfst", "主销偏移距", "value", "0.075"),
    ("Kingpin inclination angle, Lambda", "Kingpin inclination angle, Lambda", "主销内倾角", "value", "0.2094"),
    ("Hub lead, HbLead", "Hub lead, HbLead", "轮毂前置量", "value", "4.00E-05"),
    ("Static loaded radius, StcLdRadius", "Static loaded radius, StcLdRadius", "静态加载半径", "value", "0.4"),
    ("Overall steering ratio, OvrlStrRatio", "Overall steering ratio, OvrlStrRatio", "总转向比", "value", "17.42"),
    ("Steering angle breakpoints, StrgAngBpts", "Steering angle breakpoints, StrgAngBpts", "方向盘转角断点", "value", "[-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]"),
    ("CstrAng", "CstrAng", "后倾角", "value", "0"),
    ("Rack gain parameterized by", "Rack gain parameterized by", "齿条增益参数化", "choice", "Constant"),
    ("Rack gain, RckGn", "Rack gain, RckGn", "齿条增益", "value", "0.062"),
    ("Rack gain table, RckGnTbl", "Rack gain table, RckGnTbl", "齿条增益表", "value", "ones(1,11)*0.0057*2*pi"),
    ("Steering arm length, StrgArmLngth", "Steering arm length, StrgArmLngth", "转向臂长度", "value", "0.1"),
    ("Rack casing length, RckCsLngth", "Rack casing length, RckCsLngth", "齿条长度", "value", "0.5"),
    ("Tie rod length, TieRodLngth", "Tie rod length, TieRodLngth", "横拉杆长度", "value", "0.248"),
    ("Distance between axis and rack, Dst", "Distance between axis and rack, Dst", "车轴与齿条之间的距离", "value", "0.2"),
    ("Efficiency of gears, Epsilon", "Efficiency of gears, Epsilon", "齿轮效率", "value", "0.9"),
    ("Pinion inertia, PnInert", "Pinion inertia, PnInert", "小齿轮惯量", "value", "0.1"),
    ("Spatial angle for the single Cardan joint, SptlAng", "Spatial angle for the single Cardan joint, SptlAng", "单个万向节的空间角", "value", "Cardan joint 2.6178"),
    ("Spatial angle for the upper Cardan joint, Alpha_b", "Spatial angle for the upper Cardan joint, Alpha_b", "上万向节的空间角", "value", "Cardan joint 2.6178"),
    ("Spatial angle for the lower Cardan joint, Alpha_c", "Spatial angle for the lower Cardan joint, Alpha_c", "下万向节的空间角", "value", "Cardan joint 2.7051"),
    ("Edge view angle between the planes of the two joints, Sigma_bc", "Edge view angle between the planes of the two joints, Sigma_bc", "两个万向节平面之间的边缘视图角", "value", "0.2618"),
    ("Phase angle, Gamma", "Phase angle, Gamma", "相位角", "value", "0.2618"),
    ("Steering wheel torque breakpoints, TrqBpts", "Steering wheel torque breakpoints, TrqBpts", "方向盘扭矩断点", "value", "[-100 0 100]"),
    ("Vehicle speed breakpoints, VehSpdBpts", "Vehicle speed breakpoints, VehSpdBpts", "车速断点", "value", "[0 20]"),
    ("Assisting torque table, TrqTbl", "Assisting torque table, TrqTbl", "扭矩助力表", "value", "[0 -100;0 0;0 100]"),
    ("Assisting torque limit, TrqLmt", "Assisting torque limit, TrqLmt", "扭矩助力限值", "value", "100"),
    ("Assisting power limit, PwrLmt", "Assisting power limit, PwrLmt", "助力功率限值", "value", "1000"),
    ("Assisting torque efficiency, Eta", "Assisting torque efficiency, Eta", "扭矩助力效率", "value", "1"),
    ("Cutoff frequency, CutOmege [rad/s]", "Cutoff frequency, CutOmege [rad/s]", "截止频率", "value", "200"),
    ("Percent Ackerman parameterized by", "Percent Ackerman parameterized by", "Ackermann 参数化", "choice", "Constant"),
    ("Percent Ackerman, PctAck", "Percent Ackerman, PctAck", "Ackermann 百分比", "value", "Ackermann 100"),
    ("Percent Ackerman table, PctAckTbl", "Percent Ackerman table, PctAckTbl", "Ackermann 百分比表", "value", "Ackermann table ones(1,11)*100"),
    ("Sealing stiffness, SlgStf", "Sealing stiffness, SlgStf", "密封刚度", "value", "1.5e4"),
    ("Upper boundary friction, UpprFric", "Upper boundary friction, UpprFric", "上边界摩擦力", "value", "1"),
    ("Pressure change due to friction boundary increase, PrsFric", "Pressure change due to friction boundary increase, PrsFric", "因摩擦边界增大导致的压力变化", "value", "1e-5"),
    ("Maxwell element stiffness, MaxStf", "Maxwell element stiffness, MaxStf", "Maxwell 元件刚度", "value", "10000"),
    ("Maxwell element upper boundary friction, MaxUpprFric", "Maxwell element upper boundary friction, MaxUpprFric", "Maxwell 元件上边界摩擦力", "value", "0.2"),
    ("Maxwell linear damping coefficient, MaxDamp", "Maxwell linear damping coefficient, MaxDamp", "Maxwell 线性阻尼系数", "value", "1"),
    ("Torsion bar stiffness coefficient, TorStf", "Torsion bar stiffness coefficient, TorStf", "转向轴的扭转刚度", "value", "30"),
    ("Torsion bar damping coefficient, TorDamp", "Torsion bar damping coefficient, TorDamp", "转向轴中的扭转粘性阻尼", "value", "1"),
    ("Integral anti-windup gain, A []", "Integral anti-windup gain, A []", "积分抗饱和增益", "value", "0"),
    ("Derivative gain, D []", "Derivative gain, D []", "微分增益", "value", "0.1"),
    ("Integral gain, I []", "Integral gain, I []", "积分增益", "value", "5"),
    ("Steering torque output saturation lower limit, OutSatLowLmt [Nm]", "Steering torque output saturation lower limit, OutSatLowLmt [Nm]", "输出饱和下限", "value", "-500"),
    ("Steering torque output saturation upper limit, OutSatUpLmt [Nm]", "Steering torque output saturation upper limit, OutSatUpLmt [Nm]", "转向扭矩输出饱和上限", "value", "500"),
    ("Proportional gain, P []", "Proportional gain, P []", "比例增益", "value", "150"),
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
        parts.append("转向类型 Rack and pinion = " + _one(_v))
    # Intermediate shaft type：选择量，按文档取值分支
    _v = _get(values, "Intermediate shaft type")
    if _v is None:
        parts.append("中间轴类型 Single = Cardan joint")
    elif _same(_v, "Cardan joint"):
        parts.append("中间轴类型 Single = Cardan joint")
    elif _same(_v, "Double Cardan joints"):
        parts.append("中间轴类型 Single = Double Cardan joints")
    else:
        parts.append("中间轴类型 Single = " + _one(_v))
    # Power assist：开关量，if/else 分支
    _v = _get(values, "Power assist")
    if _v is None:
        parts.append("对助力建模的选项 = 开")
    elif _on(_v):
        parts.append("对助力建模的选项 = 开")
    else:
        parts.append("对助力建模的选项 = 关")
    # Ackerman steering：开关量，if/else 分支
    _v = _get(values, "Ackerman steering")
    if _v is None:
        parts.append("使用 Ackermann 转向的选项 = 开")
    elif _on(_v):
        parts.append("使用 Ackermann 转向的选项 = 开")
    else:
        parts.append("使用 Ackermann 转向的选项 = 关")
    # Kingpin moment：开关量，if/else 分支
    _v = _get(values, "Kingpin moment")
    if _v is None:
        parts.append("左、右主销力矩 = 关")
    elif _on(_v):
        parts.append("左、右主销力矩 = 开")
    else:
        parts.append("左、右主销力矩 = 关")
    # Steered axle：选择量，按文档取值分支
    _v = _get(values, "Steered axle")
    if _v is None:
        parts.append("转向系统的位置 = Front")
    elif _same(_v, "Front"):
        parts.append("转向系统的位置 = Front")
    elif _same(_v, "Rear"):
        parts.append("转向系统的位置 = Rear")
    else:
        parts.append("转向系统的位置 = " + _one(_v))
    # Steering inputs：选择量，按文档取值分支
    _v = _get(values, "Steering inputs")
    if _v is None:
        parts.append("方向盘转角或力矩 = Angle")
    elif _same(_v, "Angle"):
        parts.append("方向盘转角或力矩 = Angle")
    elif _same(_v, "Torque"):
        parts.append("方向盘转角或力矩 = Torque")
    else:
        parts.append("方向盘转角或力矩 = " + _one(_v))
    # Track width, TrckWdth：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width, TrckWdth")
    if _v in (None, ''):
        parts.append("轮距 = 1")
    else:
        parts.append("轮距 = " + _one(_v))
    # Steering angle input range, StrRng：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle input range, StrRng")
    if _v in (None, ''):
        parts.append("方向盘范围 = 1.25*pi")
    else:
        parts.append("方向盘范围 = " + _one(_v))
    # Steering angle input deadband width, DbWdth：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle input deadband width, DbWdth")
    if _v in (None, ''):
        parts.append("转角输入死区宽度 = 0")
    else:
        parts.append("转角输入死区宽度 = " + _one(_v))
    # Steering wheel inertia, StrWhlInert：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering wheel inertia, StrWhlInert")
    if _v in (None, ''):
        parts.append("方向盘转动惯量 = 0.1")
    else:
        parts.append("方向盘转动惯量 = " + _one(_v))
    # Steering shaft inertia, StrColInert：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering shaft inertia, StrColInert")
    if _v in (None, ''):
        parts.append("转向轴转动惯量 = 0.01")
    else:
        parts.append("转向轴转动惯量 = " + _one(_v))
    # Kingpin offset, KngpnOfst：要填值或数据，取实例值或占位符
    _v = _get(values, "Kingpin offset, KngpnOfst")
    if _v in (None, ''):
        parts.append("主销偏移距 = 0.075")
    else:
        parts.append("主销偏移距 = " + _one(_v))
    # Kingpin inclination angle, Lambda：要填值或数据，取实例值或占位符
    _v = _get(values, "Kingpin inclination angle, Lambda")
    if _v in (None, ''):
        parts.append("主销内倾角 = 0.2094")
    else:
        parts.append("主销内倾角 = " + _one(_v))
    # Hub lead, HbLead：要填值或数据，取实例值或占位符
    _v = _get(values, "Hub lead, HbLead")
    if _v in (None, ''):
        parts.append("轮毂前置量 = 4.00E-05")
    else:
        parts.append("轮毂前置量 = " + _one(_v))
    # Static loaded radius, StcLdRadius：要填值或数据，取实例值或占位符
    _v = _get(values, "Static loaded radius, StcLdRadius")
    if _v in (None, ''):
        parts.append("静态加载半径 = 0.4")
    else:
        parts.append("静态加载半径 = " + _one(_v))
    # Overall steering ratio, OvrlStrRatio：要填值或数据，取实例值或占位符
    _v = _get(values, "Overall steering ratio, OvrlStrRatio")
    if _v in (None, ''):
        parts.append("总转向比 = 17.42")
    else:
        parts.append("总转向比 = " + _one(_v))
    # Steering angle breakpoints, StrgAngBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, StrgAngBpts")
    if _v in (None, ''):
        parts.append("方向盘转角断点 = [-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]")
    else:
        parts.append("方向盘转角断点 = " + _one(_v))
    # CstrAng：要填值或数据，取实例值或占位符
    _v = _get(values, "CstrAng")
    if _v in (None, ''):
        parts.append("后倾角 = 0")
    else:
        parts.append("后倾角 = " + _one(_v))
    # Rack gain parameterized by：选择量，按文档取值分支
    _v = _get(values, "Rack gain parameterized by")
    if _v is None:
        parts.append("齿条增益参数化 = Constant")
    elif _same(_v, "Constant"):
        parts.append("齿条增益参数化 = Constant")
    elif _same(_v, "Lookup table"):
        parts.append("齿条增益参数化 = Lookup table")
    else:
        parts.append("齿条增益参数化 = " + _one(_v))
    # Rack gain, RckGn：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack gain, RckGn")
    if _v in (None, ''):
        parts.append("齿条增益 = 0.062")
    else:
        parts.append("齿条增益 = " + _one(_v))
    # Rack gain table, RckGnTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack gain table, RckGnTbl")
    if _v in (None, ''):
        parts.append("齿条增益表 = ones(1,11)*0.0057*2*pi")
    else:
        parts.append("齿条增益表 = " + _one(_v))
    # Steering arm length, StrgArmLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering arm length, StrgArmLngth")
    if _v in (None, ''):
        parts.append("转向臂长度 = 0.1")
    else:
        parts.append("转向臂长度 = " + _one(_v))
    # Rack casing length, RckCsLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack casing length, RckCsLngth")
    if _v in (None, ''):
        parts.append("齿条长度 = 0.5")
    else:
        parts.append("齿条长度 = " + _one(_v))
    # Tie rod length, TieRodLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Tie rod length, TieRodLngth")
    if _v in (None, ''):
        parts.append("横拉杆长度 = 0.248")
    else:
        parts.append("横拉杆长度 = " + _one(_v))
    # Distance between axis and rack, Dst：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance between axis and rack, Dst")
    if _v in (None, ''):
        parts.append("车轴与齿条之间的距离 = 0.2")
    else:
        parts.append("车轴与齿条之间的距离 = " + _one(_v))
    # Efficiency of gears, Epsilon：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency of gears, Epsilon")
    if _v in (None, ''):
        parts.append("齿轮效率 = 0.9")
    else:
        parts.append("齿轮效率 = " + _one(_v))
    # Pinion inertia, PnInert：要填值或数据，取实例值或占位符
    _v = _get(values, "Pinion inertia, PnInert")
    if _v in (None, ''):
        parts.append("小齿轮惯量 = 0.1")
    else:
        parts.append("小齿轮惯量 = " + _one(_v))
    # Spatial angle for the single Cardan joint, SptlAng：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial angle for the single Cardan joint, SptlAng")
    if _v in (None, ''):
        parts.append("单个万向节的空间角 = 2.6178")
    else:
        parts.append("单个万向节的空间角 = " + _one(_v))
    # Spatial angle for the upper Cardan joint, Alpha_b：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial angle for the upper Cardan joint, Alpha_b")
    if _v in (None, ''):
        parts.append("上万向节的空间角 = 2.6178")
    else:
        parts.append("上万向节的空间角 = " + _one(_v))
    # Spatial angle for the lower Cardan joint, Alpha_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial angle for the lower Cardan joint, Alpha_c")
    if _v in (None, ''):
        parts.append("下万向节的空间角 = 2.7051")
    else:
        parts.append("下万向节的空间角 = " + _one(_v))
    # Edge view angle between the planes of the two joints, Sigma_bc：要填值或数据，取实例值或占位符
    _v = _get(values, "Edge view angle between the planes of the two joints, Sigma_bc")
    if _v in (None, ''):
        parts.append("两个万向节平面之间的边缘视图角 = 0.2618")
    else:
        parts.append("两个万向节平面之间的边缘视图角 = " + _one(_v))
    # Phase angle, Gamma：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase angle, Gamma")
    if _v in (None, ''):
        parts.append("相位角 = 0.2618")
    else:
        parts.append("相位角 = " + _one(_v))
    # Steering wheel torque breakpoints, TrqBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering wheel torque breakpoints, TrqBpts")
    if _v in (None, ''):
        parts.append("方向盘扭矩断点 = [-100 0 100]")
    else:
        parts.append("方向盘扭矩断点 = " + _one(_v))
    # Vehicle speed breakpoints, VehSpdBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle speed breakpoints, VehSpdBpts")
    if _v in (None, ''):
        parts.append("车速断点 = [0 20]")
    else:
        parts.append("车速断点 = " + _one(_v))
    # Assisting torque table, TrqTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting torque table, TrqTbl")
    if _v in (None, ''):
        parts.append("扭矩助力表 = [0 -100;0 0;0 100]")
    else:
        parts.append("扭矩助力表 = " + _one(_v))
    # Assisting torque limit, TrqLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting torque limit, TrqLmt")
    if _v in (None, ''):
        parts.append("扭矩助力限值 = 100")
    else:
        parts.append("扭矩助力限值 = " + _one(_v))
    # Assisting power limit, PwrLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting power limit, PwrLmt")
    if _v in (None, ''):
        parts.append("助力功率限值 = 1000")
    else:
        parts.append("助力功率限值 = " + _one(_v))
    # Assisting torque efficiency, Eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Assisting torque efficiency, Eta")
    if _v in (None, ''):
        parts.append("扭矩助力效率 = 1")
    else:
        parts.append("扭矩助力效率 = " + _one(_v))
    # Cutoff frequency, CutOmege [rad/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff frequency, CutOmege [rad/s]")
    if _v in (None, ''):
        parts.append("截止频率 = 200")
    else:
        parts.append("截止频率 = " + _one(_v))
    # Percent Ackerman parameterized by：选择量，按文档取值分支
    _v = _get(values, "Percent Ackerman parameterized by")
    if _v is None:
        parts.append("Ackermann 参数化 = Constant")
    elif _same(_v, "Constant"):
        parts.append("Ackermann 参数化 = Constant")
    elif _same(_v, "Lookup table"):
        parts.append("Ackermann 参数化 = Lookup table")
    else:
        parts.append("Ackermann 参数化 = " + _one(_v))
    # Percent Ackerman, PctAck：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman, PctAck")
    if _v in (None, ''):
        parts.append("Ackermann 百分比 = 100")
    else:
        parts.append("Ackermann 百分比 = " + _one(_v))
    # Percent Ackerman table, PctAckTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman table, PctAckTbl")
    if _v in (None, ''):
        parts.append("Ackermann 百分比表 = ones(1,11)*100")
    else:
        parts.append("Ackermann 百分比表 = " + _one(_v))
    # Sealing stiffness, SlgStf：要填值或数据，取实例值或占位符
    _v = _get(values, "Sealing stiffness, SlgStf")
    if _v in (None, ''):
        parts.append("密封刚度 = 1.5e4")
    else:
        parts.append("密封刚度 = " + _one(_v))
    # Upper boundary friction, UpprFric：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper boundary friction, UpprFric")
    if _v in (None, ''):
        parts.append("上边界摩擦力 = 1")
    else:
        parts.append("上边界摩擦力 = " + _one(_v))
    # Pressure change due to friction boundary increase, PrsFric：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure change due to friction boundary increase, PrsFric")
    if _v in (None, ''):
        parts.append("因摩擦边界增大导致的压力变化 = 1e-5")
    else:
        parts.append("因摩擦边界增大导致的压力变化 = " + _one(_v))
    # Maxwell element stiffness, MaxStf：要填值或数据，取实例值或占位符
    _v = _get(values, "Maxwell element stiffness, MaxStf")
    if _v in (None, ''):
        parts.append("Maxwell 元件刚度 = 10000")
    else:
        parts.append("Maxwell 元件刚度 = " + _one(_v))
    # Maxwell element upper boundary friction, MaxUpprFric：要填值或数据，取实例值或占位符
    _v = _get(values, "Maxwell element upper boundary friction, MaxUpprFric")
    if _v in (None, ''):
        parts.append("Maxwell 元件上边界摩擦力 = 0.2")
    else:
        parts.append("Maxwell 元件上边界摩擦力 = " + _one(_v))
    # Maxwell linear damping coefficient, MaxDamp：要填值或数据，取实例值或占位符
    _v = _get(values, "Maxwell linear damping coefficient, MaxDamp")
    if _v in (None, ''):
        parts.append("Maxwell 线性阻尼系数 = 1")
    else:
        parts.append("Maxwell 线性阻尼系数 = " + _one(_v))
    # Torsion bar stiffness coefficient, TorStf：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsion bar stiffness coefficient, TorStf")
    if _v in (None, ''):
        parts.append("转向轴的扭转刚度 = 30")
    else:
        parts.append("转向轴的扭转刚度 = " + _one(_v))
    # Torsion bar damping coefficient, TorDamp：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsion bar damping coefficient, TorDamp")
    if _v in (None, ''):
        parts.append("转向轴中的扭转粘性阻尼 = 1")
    else:
        parts.append("转向轴中的扭转粘性阻尼 = " + _one(_v))
    # Integral anti-windup gain, A []：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral anti-windup gain, A []")
    if _v in (None, ''):
        parts.append("积分抗饱和增益 = 0")
    else:
        parts.append("积分抗饱和增益 = " + _one(_v))
    # Derivative gain, D []：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain, D []")
    if _v in (None, ''):
        parts.append("微分增益 = 0.1")
    else:
        parts.append("微分增益 = " + _one(_v))
    # Integral gain, I []：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, I []")
    if _v in (None, ''):
        parts.append("积分增益 = 5")
    else:
        parts.append("积分增益 = " + _one(_v))
    # Steering torque output saturation lower limit, OutSatLowLmt [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering torque output saturation lower limit, OutSatLowLmt [Nm]")
    if _v in (None, ''):
        parts.append("输出饱和下限 = -500")
    else:
        parts.append("输出饱和下限 = " + _one(_v))
    # Steering torque output saturation upper limit, OutSatUpLmt [Nm]：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering torque output saturation upper limit, OutSatUpLmt [Nm]")
    if _v in (None, ''):
        parts.append("转向扭矩输出饱和上限 = 500")
    else:
        parts.append("转向扭矩输出饱和上限 = " + _one(_v))
    # Proportional gain, P []：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, P []")
    if _v in (None, ''):
        parts.append("比例增益 = 150")
    else:
        parts.append("比例增益 = " + _one(_v))

