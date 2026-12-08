# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Flight Simulator Interfaces/Unpack_net_ctrl_Packet_from_FlightGear.md
"""块描述：FlightGearUnpackNetCtrl（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FlightGearUnpackNetCtrl"
TITLE = "Unpack net_ctrl Packet from FlightGear"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Flight Simulator Interfaces/Unpack_net_ctrl_Packet_from_FlightGear.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Unpack net_ctrl variable packet received from FlightGear"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Unpack net\\_ctrl Packet from FlightGear block unpacks net_ctrl variable packets received from FlightGear via the Receive net\\_ctrl Packet from FlightGear block, and makes them available for the Simulink® environment."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("net_ctrl", "input", "FlightGear packet to be unpacked array"),
    ("wind_speed_kt", "output", "Wind speed scalar"),
    ("wind_dir_deg", "output", "Wind direction scalar"),
    ("turbulence_norm", "output", "Turbulence norm scalar"),
    ("temp_c", "output", "Ambient temperature scalar"),
    ("press_inhg", "output", "Ambient pressure scalar"),
    ("hground", "output", "Ground elevation scalar"),
    ("magvar", "output", "Local magnetic variation scalar"),
    ("icing", "output", "Icing status scalar"),
    ("aileron", "output", "Normalized aileron position 1 | scalar"),
    ("elevator", "output", "Normalized elevator position 1 | scalar"),
    ("rudder", "output", "Normalized rudder position 1 | scalar"),
    ("aileron_trim", "output", "Normalized aileron trim position scalar"),
    ("elevator_trim", "output", "Normalized elevator trim position 1 | scalar"),
    ("rudder_trim", "output", "Normalized rudder trim position 1 | scalar"),
    ("flaps", "output", "Normalized flaps position 1 | scalar"),
    ("spoilers", "output", "Normalized spoilers position 1 | scalar"),
    ("speedbrake", "output", "Normalized speedbrake position 1 | scalar"),
    ("flaps_power", "output", "Power for flaps 1 | scalar"),
    ("flap_motor_ok", "output", "Flap motor powered scalar"),
    ("num_engines", "output", "Number of valid engines scalar"),
    ("master_bat", "output", "Master battery switch vector"),
    ("master_alt", "output", "Master alternator switch vector"),
    ("magnetos", "output", "Magnetos switch scalar"),
    ("starter_power", "output", "Power to start motor 1 | vector"),
    ("throttle", "output", "Normalized throttle position 1 | vector"),
    ("mixture", "output", "Normalized mixture lever position 1 | vector"),
    ("condition", "output", "Normalized condition 1 | vector"),
    ("fuel_pump_power", "output", "Normalized speedbrake position 1 | scalar"),
    ("prop_advance", "output", "Propeller advance 1 | vector"),
    ("feed_tank_to", "output", "Feed tank to switch vector"),
    ("reverse", "output", "Reverse switch vector"),
    ("engine_ok", "output", "Engine status indicator vector"),
    ("mag_left_ok", "output", "Left magneto status indicator vector"),
    ("mag_right_ok", "output", "Right magneto status indicator vector"),
    ("spark_plugs_ok", "output", "Normalized speedbrake position vector"),
    ("oil_press_status", "output", "Oil pressure status indicator 0 | 1 | 2 | scalar"),
    ("fuel_pump_ok", "output", "Fuel management status indicator vector"),
    ("num_tanks", "output", "Number of valid tanks scalar"),
    ("fuel_selector", "output", "Fuel selector scalar"),
    ("xfer_pump", "output", "Specify transfer vector"),
    ("cross_feed", "output", "Cross feed valve scalar"),
    ("brake_left", "output", "Left brake pedal position pilot scalar"),
    ("brake_right", "output", "Right brake pedal position pilot scalar"),
    ("copilot_brake_left", "output", "Left brake pedal position pilot scalar"),
    ("copilot_brake_right", "output", "Right brake pedal position pilot scalar"),
    ("brake_parking", "output", "Brake parking position scalar"),
    ("gear_handle", "output", "Gear handle position scalar"),
    ("master_avionics", "output", "Master avionics switch scalar"),
    ("comm_1", "output", "Comm 1 frequency scalar"),
    ("comm_2", "output", "Comm 2 frequency scalar"),
    ("nav_1", "output", "Nav 1 frequency scalar"),
    ("nav_2", "output", "Nav 2 frequency scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show control surface position outputs", "Show control surface position outputs", "Control surface position outputs", "toggle", "off"),
    ("Show engine/fuel outputs", "Show engine/fuel outputs", "Engine/fuel outputs", "toggle", "off"),
    ("Show landing gear outputs", "Show landing gear outputs", "Landing gear outputs", "toggle", "off"),
    ("Show avionic outputs", "Show avionic outputs", "Avionic outputs", "toggle", "off"),
    ("Show environment outputs", "Show environment outputs", "Environment outputs", "toggle", "on"),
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
    # Show control surface position outputs：开关量，if/else 分支
    _v = _get(values, "Show control surface position outputs")
    if _v is None:
        parts.append("Control surface position outputs = off")
    elif _on(_v):
        parts.append("Control surface position outputs = on")
    else:
        parts.append("Control surface position outputs = off")
    # Show engine/fuel outputs：开关量，if/else 分支
    _v = _get(values, "Show engine/fuel outputs")
    if _v is None:
        parts.append("Engine/fuel outputs = off")
    elif _on(_v):
        parts.append("Engine/fuel outputs = on")
    else:
        parts.append("Engine/fuel outputs = off")
    # Show landing gear outputs：开关量，if/else 分支
    _v = _get(values, "Show landing gear outputs")
    if _v is None:
        parts.append("Landing gear outputs = off")
    elif _on(_v):
        parts.append("Landing gear outputs = on")
    else:
        parts.append("Landing gear outputs = off")
    # Show avionic outputs：开关量，if/else 分支
    _v = _get(values, "Show avionic outputs")
    if _v is None:
        parts.append("Avionic outputs = off")
    elif _on(_v):
        parts.append("Avionic outputs = on")
    else:
        parts.append("Avionic outputs = off")
    # Show environment outputs：开关量，if/else 分支
    _v = _get(values, "Show environment outputs")
    if _v is None:
        parts.append("Environment outputs = on")
    elif _on(_v):
        parts.append("Environment outputs = on")
    else:
        parts.append("Environment outputs = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = 1/30")
    else:
        parts.append("Sample time = " + _one(_v))

