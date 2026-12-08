# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Transmission/Transmission Systems/Continuously_Variable_Transmission.md
"""块描述：Continuously Variable Transmission（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Continuously Variable Transmission"
TITLE = "Continuously Variable Transmission"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Transmission/Transmission Systems/Continuously_Variable_Transmission.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Push belt continuously variable transmission with independent radii control"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Continuously Variable Transmission block implements a push belt continuously variable transmission (CVT) with independent radii control. Use the block for control system design, powertrain matching, and fuel economy studies."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Dir", "unknown", "Direction request scalar"),
    ("PllyRatioReq", "unknown", "Pulley ratio request scalar"),
    ("PriDisp", "unknown", "Primary pulley displacement scalar"),
    ("SecDisp", "unknown", "Secondary pulley displacement scalar"),
    ("EngTrq", "unknown", "Input drive shaft torque scalar"),
    ("DiffTrq", "unknown", "Output drive shaft torque scalar"),
    ("Info", "output", "Bus signal bus"),
    ("EngSpd", "output", "Input drive shaft speed scalar"),
    ("DiffSpd", "output", "Output drive shaft speed scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Control mode", "Control mode", "External or internal", "choice", "Ideal integrated controller"),
    ("Maximum variator primary pulley radius, rp_max", "Maximum variator primary pulley radius, rp_max", "Radius", "value", ".08"),
    ("Maximum variator secondary pulley radius, rs_max", "Maximum variator secondary pulley radius, rs_max", "Radius", "value", ".07"),
    ("Minimum variator primary pulley radius, rp_min", "Minimum variator primary pulley radius, rp_min", "Radius", "value", ".03"),
    ("Minimum variator secondary pulley radius, rs_min", "Minimum variator secondary pulley radius, rs_min", "Radius", "value", ".03"),
    ("Gap distance between variator pulleys, rgap", "Gap distance between variator pulleys, rgap", "Specify crown wheel connection", "value", ".025"),
    ("Variator wedge angle, thetawedge", "Variator wedge angle, thetawedge", "Specify crown wheel connection", "value", "11"),
    ("Primary pulley inertia, J_pri", "Primary pulley inertia, J_pri", "Inertia", "value", "0.1"),
    ("Secondary pulley inertia, J_sec", "Secondary pulley inertia, J_sec", "Inertia", "value", "0.1"),
    ("Primary pulley damping coefficient, b_pri", "Primary pulley damping coefficient, b_pri", "Damping", "value", "0.001"),
    ("Secondary pulley damping coefficient, b_sec", "Secondary pulley damping coefficient, b_sec", "Damping", "value", "0.001"),
    ("Belt damping coefficient, b_b", "Belt damping coefficient, b_b", "Damping", "value", "0.0025"),
    ("Static friction coefficient, mu_static", "Static friction coefficient, mu_static", "Friction", "value", "0.3"),
    ("Kinetic friction coefficient, mu_kin", "Kinetic friction coefficient, mu_kin", "Friction", "value", "0.2"),
    ("Belt mass, m_b", "Belt mass, m_b", "Mass", "value", "3"),
    ("Pulley clamp force, F_ax", "Pulley clamp force, F_ax", "Pulley clamp force", "value", "5000"),
    ("Forward inertia, J_fwd", "Forward inertia, J_fwd", "Inertia", "value", "0.1"),
    ("Reverse inertia, J_rev", "Reverse inertia, J_rev", "Inertia", "value", "0.1"),
    ("Forward efficiency, eta_fwd", "Forward efficiency, eta_fwd", "Efficiency", "value", "0.95"),
    ("Reverse efficiency, eta_rev", "Reverse efficiency, eta_rev", "Efficiency", "value", "0.95"),
    ("Reverse gear ratio, N_rev", "Reverse gear ratio, N_rev", "Ratio", "value", "2"),
    ("Shift time constant, tau_s", "Shift time constant, tau_s", "Constant", "value", ".01"),
    ("Output gear ratio, N_o", "Output gear ratio, N_o", "Ratio", "value", "2"),
    ("Output gear efficiency, eta_o", "Output gear efficiency, eta_o", "Efficiency", "value", "0.98"),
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
    # Control mode：选择量，按文档取值分支
    _v = _get(values, "Control mode")
    if _v is None:
        parts.append("External or internal = Ideal integrated controller")
    elif _same(_v, "Ideal integrated controller"):
        parts.append("External or internal = Ideal integrated controller")
    elif _same(_v, "External control"):
        parts.append("External or internal = External control")
    else:
        parts.append("External or internal = " + _one(_v))
    # Maximum variator primary pulley radius, rp_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum variator primary pulley radius, rp_max")
    if _v in (None, ''):
        parts.append("Radius = .08")
    else:
        parts.append("Radius = " + _one(_v))
    # Maximum variator secondary pulley radius, rs_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum variator secondary pulley radius, rs_max")
    if _v in (None, ''):
        parts.append("Radius = .07")
    else:
        parts.append("Radius = " + _one(_v))
    # Minimum variator primary pulley radius, rp_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum variator primary pulley radius, rp_min")
    if _v in (None, ''):
        parts.append("Radius = .03")
    else:
        parts.append("Radius = " + _one(_v))
    # Minimum variator secondary pulley radius, rs_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum variator secondary pulley radius, rs_min")
    if _v in (None, ''):
        parts.append("Radius = .03")
    else:
        parts.append("Radius = " + _one(_v))
    # Gap distance between variator pulleys, rgap：要填值或数据，取实例值或占位符
    _v = _get(values, "Gap distance between variator pulleys, rgap")
    if _v in (None, ''):
        parts.append("Specify crown wheel connection = .025")
    else:
        parts.append("Specify crown wheel connection = " + _one(_v))
    # Variator wedge angle, thetawedge：要填值或数据，取实例值或占位符
    _v = _get(values, "Variator wedge angle, thetawedge")
    if _v in (None, ''):
        parts.append("Specify crown wheel connection = 11")
    else:
        parts.append("Specify crown wheel connection = " + _one(_v))
    # Primary pulley inertia, J_pri：要填值或数据，取实例值或占位符
    _v = _get(values, "Primary pulley inertia, J_pri")
    if _v in (None, ''):
        parts.append("Inertia = 0.1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Secondary pulley inertia, J_sec：要填值或数据，取实例值或占位符
    _v = _get(values, "Secondary pulley inertia, J_sec")
    if _v in (None, ''):
        parts.append("Inertia = 0.1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Primary pulley damping coefficient, b_pri：要填值或数据，取实例值或占位符
    _v = _get(values, "Primary pulley damping coefficient, b_pri")
    if _v in (None, ''):
        parts.append("Damping = 0.001")
    else:
        parts.append("Damping = " + _one(_v))
    # Secondary pulley damping coefficient, b_sec：要填值或数据，取实例值或占位符
    _v = _get(values, "Secondary pulley damping coefficient, b_sec")
    if _v in (None, ''):
        parts.append("Damping = 0.001")
    else:
        parts.append("Damping = " + _one(_v))
    # Belt damping coefficient, b_b：要填值或数据，取实例值或占位符
    _v = _get(values, "Belt damping coefficient, b_b")
    if _v in (None, ''):
        parts.append("Damping = 0.0025")
    else:
        parts.append("Damping = " + _one(_v))
    # Static friction coefficient, mu_static：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mu_static")
    if _v in (None, ''):
        parts.append("Friction = 0.3")
    else:
        parts.append("Friction = " + _one(_v))
    # Kinetic friction coefficient, mu_kin：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, mu_kin")
    if _v in (None, ''):
        parts.append("Friction = 0.2")
    else:
        parts.append("Friction = " + _one(_v))
    # Belt mass, m_b：要填值或数据，取实例值或占位符
    _v = _get(values, "Belt mass, m_b")
    if _v in (None, ''):
        parts.append("Mass = 3")
    else:
        parts.append("Mass = " + _one(_v))
    # Pulley clamp force, F_ax：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulley clamp force, F_ax")
    if _v in (None, ''):
        parts.append("Pulley clamp force = 5000")
    else:
        parts.append("Pulley clamp force = " + _one(_v))
    # Forward inertia, J_fwd：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward inertia, J_fwd")
    if _v in (None, ''):
        parts.append("Inertia = 0.1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Reverse inertia, J_rev：要填值或数据，取实例值或占位符
    _v = _get(values, "Reverse inertia, J_rev")
    if _v in (None, ''):
        parts.append("Inertia = 0.1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Forward efficiency, eta_fwd：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward efficiency, eta_fwd")
    if _v in (None, ''):
        parts.append("Efficiency = 0.95")
    else:
        parts.append("Efficiency = " + _one(_v))
    # Reverse efficiency, eta_rev：要填值或数据，取实例值或占位符
    _v = _get(values, "Reverse efficiency, eta_rev")
    if _v in (None, ''):
        parts.append("Efficiency = 0.95")
    else:
        parts.append("Efficiency = " + _one(_v))
    # Reverse gear ratio, N_rev：要填值或数据，取实例值或占位符
    _v = _get(values, "Reverse gear ratio, N_rev")
    if _v in (None, ''):
        parts.append("Ratio = 2")
    else:
        parts.append("Ratio = " + _one(_v))
    # Shift time constant, tau_s：要填值或数据，取实例值或占位符
    _v = _get(values, "Shift time constant, tau_s")
    if _v in (None, ''):
        parts.append("Constant = .01")
    else:
        parts.append("Constant = " + _one(_v))
    # Output gear ratio, N_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Output gear ratio, N_o")
    if _v in (None, ''):
        parts.append("Ratio = 2")
    else:
        parts.append("Ratio = " + _one(_v))
    # Output gear efficiency, eta_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Output gear efficiency, eta_o")
    if _v in (None, ''):
        parts.append("Efficiency = 0.98")
    else:
        parts.append("Efficiency = " + _one(_v))

