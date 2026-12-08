# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Animation/Flight Simulator Interfaces/Pack_net_fdm_Packet_for_FlightGear.md
"""块描述：FlightGearPackNetFdm（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FlightGearPackNetFdm"
TITLE = "Pack net_fdm Packet for FlightGear"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Flight Simulator Interfaces/Pack_net_fdm_Packet_for_FlightGear.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为 FlightGear 生成 net_fdm 数据包"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Pack net\\_fdm Packet for FlightGear 模块根据各单独输入创建与特定版本的 FlightGear 飞行模拟器兼容的 FlightGear net_fdm 数据包。此模块接受 FlightGear net_fdm 数据包支持的所有信号。这些信号分为六组： 位置/姿态输入、速度/加速度输入、操纵面位置输入、发动机/燃油输入、起落架输入、环境输入。 要启用或禁用这些组的输入，请选择关联的模块参数。模块输入端口将根据所请求的信号组而变化。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("l", "input", "经度 scalar"),
    ("μ", "input", "纬度 scalar"),
    ("h", "input", "高度 scalar"),
    ("ϕ", "input", "滚转 scalar"),
    ("θ", "input", "俯仰 scalar"),
    ("ψ", "input", "偏航 scalar"),
    ("α", "input", "迎角 scalar"),
    ("β", "input", "侧滑角 scalar"),
    ("dφ/dt", "input", "滚转角速率 scalar"),
    ("dθ/dt", "input", "俯仰角速率 scalar"),
    ("dψ/dt", "input", "偏航角速率 scalar"),
    ("V cas", "input", "校准空速 scalar"),
    ("climb_rate", "input", "爬升率 scalar"),
    ("v north", "input", "机体坐标系中的北向速度 scalar"),
    ("v east", "input", "机体坐标系中的东向速度 scalar"),
    ("v down", "input", "向下速度 scalar"),
    ("v wind body north", "input", "相对于当地气团的机体坐标系中的北向速度 scalar"),
    ("v wind body east", "input", "相对于局部空气团的机体坐标系东向速度 scalar"),
    ("v wind body down", "input", "相对于空气团的机体坐标系下向速度 scalar"),
    ("A X pilot", "input", "机体坐标系 X 加速度 scalar"),
    ("A Y pilot", "input", "机体坐标系 Y 加速度 scalar"),
    ("A Z pilot", "input", "机体坐标系 Z 加速度 scalar"),
    ("stall_warning", "input", "失速量 scalar"),
    ("slip_degree", "input", "侧滑球偏转 scalar"),
    ("elevator", "input", "归一化升降舵位置 scalar"),
    ("elevator_trim_tab", "input", "归一化升降舵配平片位置 scalar"),
    ("left_flap", "input", "归一化左襟翼位置 scalar"),
    ("right_flap", "input", "归一化右襟翼位置 scalar"),
    ("left_aileron", "input", "归一化左副翼位置 scalar"),
    ("right_aileron", "input", "归一化右副翼位置 scalar"),
    ("rudder", "input", "归一化方向舵位置 scalar"),
    ("nose_wheel", "input", "归一化前轮位置 scalar"),
    ("speedbrake", "input", "归一化减速板位置 scalar"),
    ("spoilers", "input", "归一化扰流板位置 scalar"),
    ("num_engines", "input", "发动机数量 scalar"),
    ("eng_state", "input", "发动机状态 vector"),
    ("rpm", "input", "发动机 RPM vector"),
    ("fuel_flow", "input", "燃油流量 vector"),
    ("fuel_px", "input", "燃油压力 vector"),
    ("egt", "input", "排气温度 vector"),
    ("cht", "input", "气缸盖温度 scalar"),
    ("mp_osi", "input", "歧管压力 vector"),
    ("tit", "input", "涡轮进口温度 vector"),
    ("oil_temp", "input", "油温 vector"),
    ("oil_px", "input", "油压 vector"),
    ("num_tanks", "input", "燃油箱数量 scalar"),
    ("fuel_quantity", "input", "每个燃油箱的燃油量 vector"),
    ("num_wheels", "input", "机轮数量 scalar"),
    ("wow", "input", "轮载开关 vector"),
    ("gear_pos", "input", "起落架归一化位置 vector"),
    ("gear_steer", "input", "起落架归一化转向 vector"),
    ("gear_compression", "input", "起落架归一化压缩量 vector"),
    ("agl", "input", "离地高度 scalar"),
    ("cur_time", "input", "当前 UNIX® 时间 scalar"),
    ("warp", "input", "相对于 UNIX 时间的偏移量（秒） scalar"),
    ("visibility", "input", "能见度 scalar"),
    ("net_fdm", "output", "为 FlightGear 生成的数据包 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show position/altitude inputs", "Show position/altitude inputs", "位置和高度输入", "toggle", "on"),
    ("Show velocity/acceleration inputs", "Show velocity/acceleration inputs", "速度和加速度输入", "toggle", "off"),
    ("Show control surface position inputs", "Show control surface position inputs", "操纵面位置输入", "toggle", "off"),
    ("Show engine/fuel inputs", "Show engine/fuel inputs", "发动机和燃油输入", "toggle", "off"),
    ("Show landing gear inputs", "Show landing gear inputs", "起落架输入", "toggle", "off"),
    ("Show environment inputs", "Show environment inputs", "环境输入", "toggle", "off"),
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
    # Show position/altitude inputs：开关量，if/else 分支
    _v = _get(values, "Show position/altitude inputs")
    if _v is None:
        parts.append("位置和高度输入 = 开")
    elif _on(_v):
        parts.append("位置和高度输入 = 开")
    else:
        parts.append("位置和高度输入 = 关")
    # Show velocity/acceleration inputs：开关量，if/else 分支
    _v = _get(values, "Show velocity/acceleration inputs")
    if _v is None:
        parts.append("速度和加速度输入 = 关")
    elif _on(_v):
        parts.append("速度和加速度输入 = 开")
    else:
        parts.append("速度和加速度输入 = 关")
    # Show control surface position inputs：开关量，if/else 分支
    _v = _get(values, "Show control surface position inputs")
    if _v is None:
        parts.append("操纵面位置输入 = 关")
    elif _on(_v):
        parts.append("操纵面位置输入 = 开")
    else:
        parts.append("操纵面位置输入 = 关")
    # Show engine/fuel inputs：开关量，if/else 分支
    _v = _get(values, "Show engine/fuel inputs")
    if _v is None:
        parts.append("发动机和燃油输入 = 关")
    elif _on(_v):
        parts.append("发动机和燃油输入 = 开")
    else:
        parts.append("发动机和燃油输入 = 关")
    # Show landing gear inputs：开关量，if/else 分支
    _v = _get(values, "Show landing gear inputs")
    if _v is None:
        parts.append("起落架输入 = 关")
    elif _on(_v):
        parts.append("起落架输入 = 开")
    else:
        parts.append("起落架输入 = 关")
    # Show environment inputs：开关量，if/else 分支
    _v = _get(values, "Show environment inputs")
    if _v is None:
        parts.append("环境输入 = 关")
    elif _on(_v):
        parts.append("环境输入 = 开")
    else:
        parts.append("环境输入 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = 1/30")
    else:
        parts.append("采样时间 = " + _one(_v))

