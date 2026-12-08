# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Turbine-Governors/Governor_Type_3.md
"""块描述：Governor Type 3（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Governor Type 3"
TITLE = "Governor Type 3"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Turbine-Governors/Governor_Type_3.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "IEEE type 3 linearized speed-governing hydro turbine model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Governor Type 3 block models a model IEEEG3 hydro turbine-governor with penstock dynamics."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("speed_pu", "input", "Turbine speed scalar"),
    ("Pref", "input", "Speed reference bias scalar"),
    ("Pmech", "output", "Mechanical power scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Speed reference (pu)", "Speed reference (pu)", "Speed reference", "value", "1"),
    ("Initial torque (pu)", "Initial torque (pu)", "Initial torque", "value", "0.45"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Gate servomotor time constant, T_g (s)", "Gate servomotor time constant, T_g (s)", "Time constant for gate servomotor", "value", "0.52"),
    ("Pilot value time constant, T_p (s)", "Pilot value time constant, T_p (s)", "Time constant for pilot value", "value", "0.07"),
    ("Opening gate rate limit, U_o (pu/s)", "Opening gate rate limit, U_o (pu/s)", "Limit of opening gate rate", "value", "0.15"),
    ("Closing gate rate limit, U_c (pu/s)", "Closing gate rate limit, U_c (pu/s)", "Limit of closing gate rate", "value", "-0.15"),
    ("Maximum gate position, on MVA capability, P_max (pu)", "Maximum gate position, on MVA capability, P_max (pu)", "Maximum position of gate", "value", "0.75"),
    ("Minimum gate position, on MVA capability, P_min (pu)", "Minimum gate position, on MVA capability, P_min (pu)", "Minimum position of gate", "value", "0"),
    ("Permanent speed droop coefficient, R_perm (pu)", "Permanent speed droop coefficient, R_perm (pu)", "Permanent speed droop coefficient", "value", "0.05"),
    ("Transient speed droop coefficient, R_temp (pu)", "Transient speed droop coefficient, R_temp (pu)", "Transient speed droop coefficient", "value", "0.6"),
    ("Governor time constant, T_r (s)", "Governor time constant, T_r (s)", "Time constant of governor", "value", "25"),
    ("Water starting time constant, T_w (s)", "Water starting time constant, T_w (s)", "Water starting time constant", "value", "5"),
    ("Penstock coefficient, a_11", "Penstock coefficient, a_11", "Penstock dynamics coefficient", "value", "0.75"),
    ("Penstock coefficient, a_13", "Penstock coefficient, a_13", "Penstock dynamics coefficient", "value", "0.75"),
    ("Penstock coefficient, a_21", "Penstock coefficient, a_21", "Penstock dynamics coefficient", "value", "0.75"),
    ("Penstock coefficient, a_23", "Penstock coefficient, a_23", "Penstock dynamics coefficient", "value", "0.75"),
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
    # Speed reference (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed reference (pu)")
    if _v in (None, ''):
        parts.append("Speed reference = 1")
    else:
        parts.append("Speed reference = " + _one(_v))
    # Initial torque (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial torque (pu)")
    if _v in (None, ''):
        parts.append("Initial torque = 0.45")
    else:
        parts.append("Initial torque = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Gate servomotor time constant, T_g (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gate servomotor time constant, T_g (s)")
    if _v in (None, ''):
        parts.append("Time constant for gate servomotor = 0.52")
    else:
        parts.append("Time constant for gate servomotor = " + _one(_v))
    # Pilot value time constant, T_p (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pilot value time constant, T_p (s)")
    if _v in (None, ''):
        parts.append("Time constant for pilot value = 0.07")
    else:
        parts.append("Time constant for pilot value = " + _one(_v))
    # Opening gate rate limit, U_o (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Opening gate rate limit, U_o (pu/s)")
    if _v in (None, ''):
        parts.append("Limit of opening gate rate = 0.15")
    else:
        parts.append("Limit of opening gate rate = " + _one(_v))
    # Closing gate rate limit, U_c (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Closing gate rate limit, U_c (pu/s)")
    if _v in (None, ''):
        parts.append("Limit of closing gate rate = -0.15")
    else:
        parts.append("Limit of closing gate rate = " + _one(_v))
    # Maximum gate position, on MVA capability, P_max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum gate position, on MVA capability, P_max (pu)")
    if _v in (None, ''):
        parts.append("Maximum position of gate = 0.75")
    else:
        parts.append("Maximum position of gate = " + _one(_v))
    # Minimum gate position, on MVA capability, P_min (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum gate position, on MVA capability, P_min (pu)")
    if _v in (None, ''):
        parts.append("Minimum position of gate = 0")
    else:
        parts.append("Minimum position of gate = " + _one(_v))
    # Permanent speed droop coefficient, R_perm (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent speed droop coefficient, R_perm (pu)")
    if _v in (None, ''):
        parts.append("Permanent speed droop coefficient = 0.05")
    else:
        parts.append("Permanent speed droop coefficient = " + _one(_v))
    # Transient speed droop coefficient, R_temp (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Transient speed droop coefficient, R_temp (pu)")
    if _v in (None, ''):
        parts.append("Transient speed droop coefficient = 0.6")
    else:
        parts.append("Transient speed droop coefficient = " + _one(_v))
    # Governor time constant, T_r (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Governor time constant, T_r (s)")
    if _v in (None, ''):
        parts.append("Time constant of governor = 25")
    else:
        parts.append("Time constant of governor = " + _one(_v))
    # Water starting time constant, T_w (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Water starting time constant, T_w (s)")
    if _v in (None, ''):
        parts.append("Water starting time constant = 5")
    else:
        parts.append("Water starting time constant = " + _one(_v))
    # Penstock coefficient, a_11：要填值或数据，取实例值或占位符
    _v = _get(values, "Penstock coefficient, a_11")
    if _v in (None, ''):
        parts.append("Penstock dynamics coefficient = 0.75")
    else:
        parts.append("Penstock dynamics coefficient = " + _one(_v))
    # Penstock coefficient, a_13：要填值或数据，取实例值或占位符
    _v = _get(values, "Penstock coefficient, a_13")
    if _v in (None, ''):
        parts.append("Penstock dynamics coefficient = 0.75")
    else:
        parts.append("Penstock dynamics coefficient = " + _one(_v))
    # Penstock coefficient, a_21：要填值或数据，取实例值或占位符
    _v = _get(values, "Penstock coefficient, a_21")
    if _v in (None, ''):
        parts.append("Penstock dynamics coefficient = 0.75")
    else:
        parts.append("Penstock dynamics coefficient = " + _one(_v))
    # Penstock coefficient, a_23：要填值或数据，取实例值或占位符
    _v = _get(values, "Penstock coefficient, a_23")
    if _v in (None, ''):
        parts.append("Penstock dynamics coefficient = 0.75")
    else:
        parts.append("Penstock dynamics coefficient = " + _one(_v))

