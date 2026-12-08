# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Air_Spring.md
"""块描述：Vehicle air suspension（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle air suspension"
TITLE = "Solid Axle Suspension - Air Spring"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Suspension/Solid_Axle_Suspension_Air_Spring.md",
    "Vehicle Dynamics Blockset/Suspension/Independent_Suspension_Air_Spring.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "空气弹簧整体桥悬架"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Solid Axle Suspension - Air Spring 模块实现空气弹簧实心轴悬架，支持多个车轴以及每个车轴有多个车轮。 该模块将悬架的柔度、阻尼和几何效应建模为车轮位置和速度的函数，并使用各车轴特定的柔度和阻尼参数。利用车轮位置和速度，该模块计算车轮垂向位置以及作用在车辆和车轮上的悬架力。该模块使用 Z 向下坐标系（在 SAE J670 中定义）和实心轴坐标系。实心轴坐标系与 Z 向下车辆坐标系对齐，其中 x 轴沿车辆前进方向。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WhlPz", "input", "车轮 z 轴位移 array"),
    ("WhlRe", "input", "车轮有效半径 array"),
    ("WhlVz", "input", "车轮 z 轴速度 array"),
    ("WhlFx", "input", "车辆上的车轮纵向力 array"),
    ("WhlFy", "input", "车辆上的车轮侧向力 array"),
    ("WhlM", "input", "车轮上的悬架力矩 array"),
    ("VehP", "input", "车辆位移 array"),
    ("VehV", "input", "车辆速度 array"),
    ("StrgAng", "input", "转向角，可选 array"),
    ("Pressure", "input", "空气弹簧中的压力 array"),
    ("Info", "output", "总线信号 bus"),
    ("VehF", "output", "车辆上的悬架力 array"),
    ("VehM", "output", "车辆上的悬架力矩 array"),
    ("WhlF", "output", "车轮上的悬架力 array"),
    ("WhlV", "output", "车轮速度 array"),
    ("WhlAng", "output", "车轮外倾角、主销后倾角、前束角 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model type", "Model type", "空气悬架模型类型", "choice", "Physical"),
    ("Number of axles, NumAxl", "Number of axles, NumAxl", "车轴数", "value", "2"),
    ("Number of wheels by axle, NumWhlsByAxl", "Number of wheels by axle, NumWhlsByAxl", "每个车轴的车轮数", "value", "[2 2]"),
    ("Steered axle enable by axle, StrgEnByAxl", "Steered axle enable by axle, StrgEnByAxl", "用于启用车轴转向的布尔向量", "value", "[1 0]"),
    ("Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx", "Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx", "绕纵轴的主惯性矩", "value", "200"),
    ("Axle and wheels lumped mass, AxlM", "Axle and wheels lumped mass, AxlM", "车轴和车轮的集中质量", "value", "300"),
    ("Track hardpoint coordinates relative to axle center, TrackCoords", "Track hardpoint coordinates relative to axle center, TrackCoords", "轮距硬点坐标 [0 0 0 0;-1 1 -1 1;0 0 0 0]", "value", None),
    ("Suspension hardpoint coordinates relative to axle center, SuspCoords", "Suspension hardpoint coordinates relative to axle center, SuspCoords", "悬架硬点坐标 [0 0 0 0;-1 1 -1 1;0 0 0 0]", "value", None),
    ("Wheel and axle interface compliance constant, KzWhlAxl", "Wheel and axle interface compliance constant, KzWhlAxl", "车轮与车轴接口柔度常数 6437000", "value", None),
    ("Wheel and axle interface compliance preload, F0zWhlAxl", "Wheel and axle interface compliance preload, F0zWhlAxl", "车轮与车轴接口柔度预载荷 9810", "value", None),
    ("Wheel and axle interface damping constant, CzWhlAxl [Ns/m]", "Wheel and axle interface damping constant, CzWhlAxl [Ns/m]", "车轮与车轴接口阻尼常数 10000", "value", None),
    ("Air suspension spring preload, F0z", "Air suspension spring preload, F0z", "空气悬架弹簧预载荷", "value", "9810"),
    ("Air suspension shock damping constant, Cz", "Air suspension shock damping constant, Cz", "空气悬架减震器阻尼常数", "value", "10000"),
    ("Air spring effective area, EffctArea", "Air spring effective area, EffctArea", "空气弹簧有效面积", "value", "0.21993"),
    ("Air spring volume in design position, VolDgnPos", "Air spring volume in design position, VolDgnPos", "设计位置处的空气弹簧体积", "value", "0.08"),
    ("Air spring isentropic exponent, IstpExp", "Air spring isentropic exponent, IstpExp", "空气弹簧等熵指数", "value", "1.4"),
    ("Air spring outer diameter, OuterDiam", "Air spring outer diameter, OuterDiam", "空气弹簧外径", "value", "0.6199"),
    ("Air spring piston diameter, PistDiam", "Air spring piston diameter, PistDiam", "空气弹簧活塞直径", "value", "0.236"),
    ("Air suspension maximum height, Hmax", "Air suspension maximum height, Hmax", "空气悬架最大高度", "value", "0.5"),
    ("Toe angle at steering center, Toe", "Toe angle at steering center, Toe", "前束角", "value", "0.0349"),
    ("Roll steer vs suspension height slope, RollStrgSlp", "Roll steer vs suspension height slope, RollStrgSlp", "转向角悬架斜率", "value", "-0.2269"),
    ("Toe angle vs steering angle slope, ToeStrgSlp", "Toe angle vs steering angle slope, ToeStrgSlp", "前束角转向斜率", "value", "0.01"),
    ("Caster angle at steering center, Caster", "Caster angle at steering center, Caster", "转向中心处的后倾角", "value", "0.0698"),
    ("Caster angle vs suspension height slope, CasterHslp", "Caster angle vs suspension height slope, CasterHslp", "后倾角相对于悬架高度的斜率", "value", "-0.2269"),
    ("Caster angle vs steering angle slope, CasterStrgSlp", "Caster angle vs steering angle slope, CasterStrgSlp", "后倾角相对于转向角的斜率", "value", "0.01"),
    ("Camber angle at steering center, Camber", "Camber angle at steering center, Camber", "转向中心处的外倾角", "value", "0.0698"),
    ("Camber angle vs suspension height slope, CamberHslp", "Camber angle vs suspension height slope, CamberHslp", "外倾角相对于悬架高度的斜率", "value", "-0.2269"),
    ("Camber angle vs steering angle slope, CamberStrgSlp", "Camber angle vs steering angle slope, CamberStrgSlp", "外倾角相对于转向角的斜率", "value", "0.01"),
    ("Suspension height vs steering angle slope, StrgHgtSlp", "Suspension height vs steering angle slope, StrgHgtSlp", "悬架高度相对于转向角的斜率", "value", "0.1432"),
    ("Axle breakpoints, f_susp_axl_bp", "Axle breakpoints, f_susp_axl_bp", "断点", "value", "[1 2]"),
    ("Vertical axis suspension height breakpoints, f_susp_dz_bp", "Vertical axis suspension height breakpoints, f_susp_dz_bp", "断点 1 -by- M array", "value", None),
    ("Vertical axis air suspension pressure breakpoints, f_susp_press_bp", "Vertical axis air suspension pressure breakpoints, f_susp_press_bp", "垂直轴空气悬架压力断点", "value", "[0.50 7]"),
    ("Vertical air axis suspension force and moment responses, f_susp_fmz", "Vertical air axis suspension force and moment responses, f_susp_fmz", "输出数组", "value", "zeros(31,31,61,2,4)"),
    ("Air suspension shock damping constant, c_airSusp", "Air suspension shock damping constant, c_airSusp", "空气悬架减震器阻尼常数", "value", "6e6"),
    ("Suspension geometry responses, f_susp_geom", "Suspension geometry responses, f_susp_geom", "悬架几何响应", "value", "zeros(31,61,2,3)"),
    ("Steering angle breakpoints, f_susp_strgdelta_bp", "Steering angle breakpoints, f_susp_strgdelta_bp", "转向角度断点 1 -by- O array", "value", None),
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
        parts.append("空气悬架模型类型 = Physical")
    elif _same(_v, "Physical"):
        parts.append("空气悬架模型类型 = Physical")
    elif _same(_v, "Mapped"):
        parts.append("空气悬架模型类型 = Mapped")
    else:
        parts.append("空气悬架模型类型 = " + _one(_v))
    # Number of axles, NumAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of axles, NumAxl")
    if _v in (None, ''):
        parts.append("车轴数 = 2")
    else:
        parts.append("车轴数 = " + _one(_v))
    # Number of wheels by axle, NumWhlsByAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels by axle, NumWhlsByAxl")
    if _v in (None, ''):
        parts.append("每个车轴的车轮数 = [2 2]")
    else:
        parts.append("每个车轴的车轮数 = " + _one(_v))
    # Steered axle enable by axle, StrgEnByAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Steered axle enable by axle, StrgEnByAxl")
    if _v in (None, ''):
        parts.append("用于启用车轴转向的布尔向量 = [1 0]")
    else:
        parts.append("用于启用车轴转向的布尔向量 = " + _one(_v))
    # Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle and wheels lumped principal moment of inertia about longitudinal axis, AxlIxx")
    if _v in (None, ''):
        parts.append("绕纵轴的主惯性矩 = 200")
    else:
        parts.append("绕纵轴的主惯性矩 = " + _one(_v))
    # Axle and wheels lumped mass, AxlM：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle and wheels lumped mass, AxlM")
    if _v in (None, ''):
        parts.append("车轴和车轮的集中质量 = 300")
    else:
        parts.append("车轴和车轮的集中质量 = " + _one(_v))
    # Track hardpoint coordinates relative to axle center, TrackCoords：要填值或数据，取实例值或占位符
    _v = _get(values, "Track hardpoint coordinates relative to axle center, TrackCoords")
    if _v not in (None, ''):
        parts.append("轮距硬点坐标 [0 0 0 0;-1 1 -1 1;0 0 0 0] = " + _one(_v))
    # Suspension hardpoint coordinates relative to axle center, SuspCoords：要填值或数据，取实例值或占位符
    _v = _get(values, "Suspension hardpoint coordinates relative to axle center, SuspCoords")
    if _v not in (None, ''):
        parts.append("悬架硬点坐标 [0 0 0 0;-1 1 -1 1;0 0 0 0] = " + _one(_v))
    # Wheel and axle interface compliance constant, KzWhlAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and axle interface compliance constant, KzWhlAxl")
    if _v not in (None, ''):
        parts.append("车轮与车轴接口柔度常数 6437000 = " + _one(_v))
    # Wheel and axle interface compliance preload, F0zWhlAxl：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and axle interface compliance preload, F0zWhlAxl")
    if _v not in (None, ''):
        parts.append("车轮与车轴接口柔度预载荷 9810 = " + _one(_v))
    # Wheel and axle interface damping constant, CzWhlAxl [Ns/m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and axle interface damping constant, CzWhlAxl [Ns/m]")
    if _v not in (None, ''):
        parts.append("车轮与车轴接口阻尼常数 10000 = " + _one(_v))
    # Air suspension spring preload, F0z：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension spring preload, F0z")
    if _v in (None, ''):
        parts.append("空气悬架弹簧预载荷 = 9810")
    else:
        parts.append("空气悬架弹簧预载荷 = " + _one(_v))
    # Air suspension shock damping constant, Cz：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension shock damping constant, Cz")
    if _v in (None, ''):
        parts.append("空气悬架减震器阻尼常数 = 10000")
    else:
        parts.append("空气悬架减震器阻尼常数 = " + _one(_v))
    # Air spring effective area, EffctArea：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring effective area, EffctArea")
    if _v in (None, ''):
        parts.append("空气弹簧有效面积 = 0.21993")
    else:
        parts.append("空气弹簧有效面积 = " + _one(_v))
    # Air spring volume in design position, VolDgnPos：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring volume in design position, VolDgnPos")
    if _v in (None, ''):
        parts.append("设计位置处的空气弹簧体积 = 0.08")
    else:
        parts.append("设计位置处的空气弹簧体积 = " + _one(_v))
    # Air spring isentropic exponent, IstpExp：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring isentropic exponent, IstpExp")
    if _v in (None, ''):
        parts.append("空气弹簧等熵指数 = 1.4")
    else:
        parts.append("空气弹簧等熵指数 = " + _one(_v))
    # Air spring outer diameter, OuterDiam：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring outer diameter, OuterDiam")
    if _v in (None, ''):
        parts.append("空气弹簧外径 = 0.6199")
    else:
        parts.append("空气弹簧外径 = " + _one(_v))
    # Air spring piston diameter, PistDiam：要填值或数据，取实例值或占位符
    _v = _get(values, "Air spring piston diameter, PistDiam")
    if _v in (None, ''):
        parts.append("空气弹簧活塞直径 = 0.236")
    else:
        parts.append("空气弹簧活塞直径 = " + _one(_v))
    # Air suspension maximum height, Hmax：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension maximum height, Hmax")
    if _v in (None, ''):
        parts.append("空气悬架最大高度 = 0.5")
    else:
        parts.append("空气悬架最大高度 = " + _one(_v))
    # Toe angle at steering center, Toe：要填值或数据，取实例值或占位符
    _v = _get(values, "Toe angle at steering center, Toe")
    if _v in (None, ''):
        parts.append("前束角 = 0.0349")
    else:
        parts.append("前束角 = " + _one(_v))
    # Roll steer vs suspension height slope, RollStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll steer vs suspension height slope, RollStrgSlp")
    if _v in (None, ''):
        parts.append("转向角悬架斜率 = -0.2269")
    else:
        parts.append("转向角悬架斜率 = " + _one(_v))
    # Toe angle vs steering angle slope, ToeStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Toe angle vs steering angle slope, ToeStrgSlp")
    if _v in (None, ''):
        parts.append("前束角转向斜率 = 0.01")
    else:
        parts.append("前束角转向斜率 = " + _one(_v))
    # Caster angle at steering center, Caster：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster angle at steering center, Caster")
    if _v in (None, ''):
        parts.append("转向中心处的后倾角 = 0.0698")
    else:
        parts.append("转向中心处的后倾角 = " + _one(_v))
    # Caster angle vs suspension height slope, CasterHslp：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster angle vs suspension height slope, CasterHslp")
    if _v in (None, ''):
        parts.append("后倾角相对于悬架高度的斜率 = -0.2269")
    else:
        parts.append("后倾角相对于悬架高度的斜率 = " + _one(_v))
    # Caster angle vs steering angle slope, CasterStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Caster angle vs steering angle slope, CasterStrgSlp")
    if _v in (None, ''):
        parts.append("后倾角相对于转向角的斜率 = 0.01")
    else:
        parts.append("后倾角相对于转向角的斜率 = " + _one(_v))
    # Camber angle at steering center, Camber：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber angle at steering center, Camber")
    if _v in (None, ''):
        parts.append("转向中心处的外倾角 = 0.0698")
    else:
        parts.append("转向中心处的外倾角 = " + _one(_v))
    # Camber angle vs suspension height slope, CamberHslp：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber angle vs suspension height slope, CamberHslp")
    if _v in (None, ''):
        parts.append("外倾角相对于悬架高度的斜率 = -0.2269")
    else:
        parts.append("外倾角相对于悬架高度的斜率 = " + _one(_v))
    # Camber angle vs steering angle slope, CamberStrgSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber angle vs steering angle slope, CamberStrgSlp")
    if _v in (None, ''):
        parts.append("外倾角相对于转向角的斜率 = 0.01")
    else:
        parts.append("外倾角相对于转向角的斜率 = " + _one(_v))
    # Suspension height vs steering angle slope, StrgHgtSlp：要填值或数据，取实例值或占位符
    _v = _get(values, "Suspension height vs steering angle slope, StrgHgtSlp")
    if _v in (None, ''):
        parts.append("悬架高度相对于转向角的斜率 = 0.1432")
    else:
        parts.append("悬架高度相对于转向角的斜率 = " + _one(_v))
    # Axle breakpoints, f_susp_axl_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle breakpoints, f_susp_axl_bp")
    if _v in (None, ''):
        parts.append("断点 = [1 2]")
    else:
        parts.append("断点 = " + _one(_v))
    # Vertical axis suspension height breakpoints, f_susp_dz_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical axis suspension height breakpoints, f_susp_dz_bp")
    if _v not in (None, ''):
        parts.append("断点 1 -by- M array = " + _one(_v))
    # Vertical axis air suspension pressure breakpoints, f_susp_press_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical axis air suspension pressure breakpoints, f_susp_press_bp")
    if _v in (None, ''):
        parts.append("垂直轴空气悬架压力断点 = [0.50 7]")
    else:
        parts.append("垂直轴空气悬架压力断点 = " + _one(_v))
    # Vertical air axis suspension force and moment responses, f_susp_fmz：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical air axis suspension force and moment responses, f_susp_fmz")
    if _v in (None, ''):
        parts.append("输出数组 = zeros(31,31,61,2,4)")
    else:
        parts.append("输出数组 = " + _one(_v))
    # Air suspension shock damping constant, c_airSusp：要填值或数据，取实例值或占位符
    _v = _get(values, "Air suspension shock damping constant, c_airSusp")
    if _v in (None, ''):
        parts.append("空气悬架减震器阻尼常数 = 6e6")
    else:
        parts.append("空气悬架减震器阻尼常数 = " + _one(_v))
    # Suspension geometry responses, f_susp_geom：要填值或数据，取实例值或占位符
    _v = _get(values, "Suspension geometry responses, f_susp_geom")
    if _v in (None, ''):
        parts.append("悬架几何响应 = zeros(31,61,2,3)")
    else:
        parts.append("悬架几何响应 = " + _one(_v))
    # Steering angle breakpoints, f_susp_strgdelta_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, f_susp_strgdelta_bp")
    if _v not in (None, ''):
        parts.append("转向角度断点 1 -by- O array = " + _one(_v))

