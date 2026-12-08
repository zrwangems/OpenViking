# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Flight Simulator Interfaces/Pack_net_fdm_Packet_for_FlightGear.md
"""块描述：FlightGearPackNetFdm（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FlightGearPackNetFdm"
TITLE = "Pack net_fdm Packet for FlightGear"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Flight Simulator Interfaces/Pack_net_fdm_Packet_for_FlightGear.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate net_fdm packet for FlightGear"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Pack net\\_fdm Packet for FlightGear block creates, from separate inputs, a FlightGear net_fdm data packet compatible with a particular version of FlightGear flight simulator."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("l", "input", "Longitude scalar"),
    ("μ", "input", "Latitude scalar"),
    ("h", "input", "Altitude scalar"),
    ("ϕ", "input", "Roll scalar"),
    ("θ", "input", "Pitch scalar"),
    ("ψ", "input", "Yaw scalar"),
    ("α", "input", "Angle of attack scalar"),
    ("β", "input", "Sideslip angle scalar"),
    ("dφ/dt", "input", "Roll rate scalar"),
    ("dθ/dt", "input", "Pitch rate scalar"),
    ("dψ/dt", "input", "Yaw rate scalar"),
    ("V cas", "input", "Calibrated airspeed scalar"),
    ("climb_rate", "input", "Rate of climb scalar"),
    ("v north", "input", "North velocity in body frame scalar"),
    ("v east", "input", "East velocity in body frame scalar"),
    ("v down", "input", "Down velocity scalar"),
    ("v wind body north", "input", "North velocity in body frame relative to local airmass scalar"),
    ("v wind body east", "input", "East velocity in body frame relative to local airmass scalar"),
    ("v wind body down", "input", "Down velocity in body frame relative to airmass scalar"),
    ("A X pilot", "input", "X acceleration in body frame scalar"),
    ("A Y pilot", "input", "Y acceleration in body frame scalar"),
    ("A Z pilot", "input", "Z acceleration in body frame scalar"),
    ("stall_warning", "input", "Amount of stall scalar"),
    ("slip_degree", "input", "Slip ball deflection scalar"),
    ("elevator", "input", "Normalized elevator position scalar"),
    ("elevator_trim_tab", "input", "Normalized elevator trim tab position scalar"),
    ("left_flap", "input", "Normalized left flap position scalar"),
    ("right_flap", "input", "Normalized right flap position scalar"),
    ("left_aileron", "input", "Normalized left aileron position scalar"),
    ("right_aileron", "input", "Normalized right aileron position scalar"),
    ("rudder", "input", "Normalized rudder position scalar"),
    ("nose_wheel", "input", "Normalized nose wheel position scalar"),
    ("speedbrake", "input", "Normalized speedbrake position scalar"),
    ("spoilers", "input", "Normalized spoilers position scalar"),
    ("num_engines", "input", "Number of engines scalar"),
    ("eng_state", "input", "Engine state vector"),
    ("rpm", "input", "Engine RPM vector"),
    ("fuel_flow", "input", "Fuel flow vector"),
    ("fuel_px", "input", "Fuel pressure vector"),
    ("egt", "input", "Exhaust gas temperature vector"),
    ("cht", "input", "Cylinder head temperature scalar"),
    ("mp_osi", "input", "Manifold pressure vector"),
    ("tit", "input", "Turbine inlet temperature vector"),
    ("oil_temp", "input", "Oil temperature vector"),
    ("oil_px", "input", "Oil pressure vector"),
    ("num_tanks", "input", "Number of fuel tanks scalar"),
    ("fuel_quantity", "input", "Fuel quantity per tank vector"),
    ("num_wheels", "input", "Number of wheels scalar"),
    ("wow", "input", "Weight on wheels switch vector"),
    ("gear_pos", "input", "Landing gear normalized position vector"),
    ("gear_steer", "input", "Landing gear normalized steering vector"),
    ("gear_compression", "input", "Landing gear normalized compression vector"),
    ("agl", "input", "Altitude above ground level scalar"),
    ("cur_time", "input", "Current UNIX ® time scalar"),
    ("warp", "input", "Offset in seconds to UNIX time scalar"),
    ("visibility", "input", "Visibility scalar"),
    ("net_fdm", "output", "Packet generated for FlightGear array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show position/altitude inputs", "Show position/altitude inputs", "Position and altitude inputs", "toggle", "on"),
    ("Show velocity/acceleration inputs", "Show velocity/acceleration inputs", "Velocity and acceleration inputs", "toggle", "off"),
    ("Show control surface position inputs", "Show control surface position inputs", "Control surface position inputs", "toggle", "off"),
    ("Show engine/fuel inputs", "Show engine/fuel inputs", "Engine and fuel inputs", "toggle", "off"),
    ("Show landing gear inputs", "Show landing gear inputs", "Landing gear inputs", "toggle", "off"),
    ("Show environment inputs", "Show environment inputs", "Environment inputs", "toggle", "off"),
    ("Sample time", "Sample time", "Sample time", "value", "1/30"),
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
    # Show position/altitude inputs：开关量，if/else 分支
    _v = _get(values, "Show position/altitude inputs")
    if _v is None:
        parts.append("Position and altitude inputs = on")
    elif _on(_v):
        parts.append("Position and altitude inputs = on")
    else:
        parts.append("Position and altitude inputs = off")
    # Show velocity/acceleration inputs：开关量，if/else 分支
    _v = _get(values, "Show velocity/acceleration inputs")
    if _v is None:
        parts.append("Velocity and acceleration inputs = off")
    elif _on(_v):
        parts.append("Velocity and acceleration inputs = on")
    else:
        parts.append("Velocity and acceleration inputs = off")
    # Show control surface position inputs：开关量，if/else 分支
    _v = _get(values, "Show control surface position inputs")
    if _v is None:
        parts.append("Control surface position inputs = off")
    elif _on(_v):
        parts.append("Control surface position inputs = on")
    else:
        parts.append("Control surface position inputs = off")
    # Show engine/fuel inputs：开关量，if/else 分支
    _v = _get(values, "Show engine/fuel inputs")
    if _v is None:
        parts.append("Engine and fuel inputs = off")
    elif _on(_v):
        parts.append("Engine and fuel inputs = on")
    else:
        parts.append("Engine and fuel inputs = off")
    # Show landing gear inputs：开关量，if/else 分支
    _v = _get(values, "Show landing gear inputs")
    if _v is None:
        parts.append("Landing gear inputs = off")
    elif _on(_v):
        parts.append("Landing gear inputs = on")
    else:
        parts.append("Landing gear inputs = off")
    # Show environment inputs：开关量，if/else 分支
    _v = _get(values, "Show environment inputs")
    if _v is None:
        parts.append("Environment inputs = off")
    elif _on(_v):
        parts.append("Environment inputs = on")
    else:
        parts.append("Environment inputs = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = 1/30")
    else:
        parts.append("Sample time = " + _one(_v))

