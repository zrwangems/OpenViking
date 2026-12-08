# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Animation/Flight Simulator Interfaces/Unpack_net_ctrl_Packet_from_FlightGear.md
"""块描述：FlightGearUnpackNetCtrl（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FlightGearUnpackNetCtrl"
TITLE = "Unpack net_ctrl Packet from FlightGear"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Flight Simulator Interfaces/Unpack_net_ctrl_Packet_from_FlightGear.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "解包从 FlightGear 接收的 net_ctrl 可变数据包"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Unpack net\\_ctrl Packet from FlightGear 模块解包通过 Receive net\\_ctrl Packet from FlightGear 模块从 FlightGear 接收的 net_ctrl 可变数据包，并使这些数据包可用于 Simulink® 环境。 Aerospace Blockset™ 产品支持从 v2.6 开始的 FlightGear 版本。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("net_ctrl", "input", "要解包的 FlightGear 数据包 array"),
    ("wind_speed_kt", "output", "风速 scalar"),
    ("wind_dir_deg", "output", "风向 scalar"),
    ("turbulence_norm", "output", "湍流范数 scalar"),
    ("temp_c", "output", "环境温度 scalar"),
    ("press_inhg", "output", "环境压力 scalar"),
    ("hground", "output", "地面高程 scalar"),
    ("magvar", "output", "本地磁差 scalar"),
    ("icing", "output", "结冰状态 scalar"),
    ("aileron", "output", "归一化副翼位置 1 | scalar"),
    ("elevator", "output", "归一化升降舵位置 1 | scalar"),
    ("rudder", "output", "归一化方向舵位置 1 | scalar"),
    ("aileron_trim", "output", "归一化副翼配平位置 scalar"),
    ("elevator_trim", "output", "归一化升降舵配平位置 1 | scalar"),
    ("rudder_trim", "output", "归一化方向舵配平位置 1 | scalar"),
    ("flaps", "output", "归一化襟翼位置 1 | scalar"),
    ("spoilers", "output", "归一化扰流板位置 1 | scalar"),
    ("speedbrake", "output", "归一化减速板位置 1 | scalar"),
    ("flaps_power", "output", "襟翼电源 1 | scalar"),
    ("flap_motor_ok", "output", "襟翼电机已供电 scalar"),
    ("num_engines", "output", "有效发动机数量 scalar"),
    ("master_bat", "output", "主电池开关 vector"),
    ("master_alt", "output", "主交流发电机开关 vector"),
    ("magnetos", "output", "磁电机开关 scalar"),
    ("starter_power", "output", "启动电机电源 1 | vector"),
    ("throttle", "output", "归一化油门位置 1 | vector"),
    ("mixture", "output", "归一化混合杆位置 1 | vector"),
    ("condition", "output", "归一化条件 1 | vector"),
    ("fuel_pump_power", "output", "归一化减速板位置 1 | scalar"),
    ("prop_advance", "output", "螺旋桨前进 1 | vector"),
    ("feed_tank_to", "output", "供油油箱切换开关 vector"),
    ("reverse", "output", "反向开关 vector"),
    ("engine_ok", "output", "发动机状态指示器 vector"),
    ("mag_left_ok", "output", "左磁电机状态指示器 vector"),
    ("mag_right_ok", "output", "右磁电机状态指示器 vector"),
    ("spark_plugs_ok", "output", "归一化减速板位置 vector"),
    ("oil_press_status", "output", "机油压力状态指示器 0 | 1 | 2 | scalar"),
    ("fuel_pump_ok", "output", "燃油管理状态指示器 vector"),
    ("num_tanks", "output", "有效油箱数 scalar"),
    ("fuel_selector", "output", "燃油选择器 scalar"),
    ("xfer_pump", "output", "指定传输 vector"),
    ("cross_feed", "output", "交叉供油阀 scalar"),
    ("brake_left", "output", "左刹车踏板位置（飞行员） scalar"),
    ("brake_right", "output", "右刹车踏板位置（飞行员） scalar"),
    ("copilot_brake_left", "output", "左刹车踏板位置（飞行员） scalar"),
    ("copilot_brake_right", "output", "右刹车踏板位置（飞行员） scalar"),
    ("brake_parking", "output", "驻车刹车位置 scalar"),
    ("gear_handle", "output", "起落架手柄位置 scalar"),
    ("master_avionics", "output", "主航空电子设备开关 scalar"),
    ("comm_1", "output", "Comm 1 频率 scalar"),
    ("comm_2", "output", "Comm 2 频率 scalar"),
    ("nav_1", "output", "Nav 1 频率 scalar"),
    ("nav_2", "output", "Nav 2 频率 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show control surface position outputs", "Show control surface position outputs", "操纵面位置输出", "toggle", "off"),
    ("Show engine/fuel outputs", "Show engine/fuel outputs", "发动机/燃油输出", "toggle", "off"),
    ("Show landing gear outputs", "Show landing gear outputs", "起落架输出", "toggle", "off"),
    ("Show avionic outputs", "Show avionic outputs", "航空电子设备输出", "toggle", "off"),
    ("Show environment outputs", "Show environment outputs", "环境输出", "toggle", "on"),
    ("Sample time", "Sample time", "采样时间", "value", "1/30"),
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
        parts.append("操纵面位置输出 = 关")
    elif _on(_v):
        parts.append("操纵面位置输出 = 开")
    else:
        parts.append("操纵面位置输出 = 关")
    # Show engine/fuel outputs：开关量，if/else 分支
    _v = _get(values, "Show engine/fuel outputs")
    if _v is None:
        parts.append("发动机/燃油输出 = 关")
    elif _on(_v):
        parts.append("发动机/燃油输出 = 开")
    else:
        parts.append("发动机/燃油输出 = 关")
    # Show landing gear outputs：开关量，if/else 分支
    _v = _get(values, "Show landing gear outputs")
    if _v is None:
        parts.append("起落架输出 = 关")
    elif _on(_v):
        parts.append("起落架输出 = 开")
    else:
        parts.append("起落架输出 = 关")
    # Show avionic outputs：开关量，if/else 分支
    _v = _get(values, "Show avionic outputs")
    if _v is None:
        parts.append("航空电子设备输出 = 关")
    elif _on(_v):
        parts.append("航空电子设备输出 = 开")
    else:
        parts.append("航空电子设备输出 = 关")
    # Show environment outputs：开关量，if/else 分支
    _v = _get(values, "Show environment outputs")
    if _v is None:
        parts.append("环境输出 = 开")
    elif _on(_v):
        parts.append("环境输出 = 开")
    else:
        parts.append("环境输出 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = 1/30")
    else:
        parts.append("采样时间 = " + _one(_v))

