# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset HDL Support/Controls/Control Reference/ACIM_Control_Reference.md
"""块描述：ACIM Control Reference（Motor Control Blockset HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ACIM Control Reference"
TITLE = "ACIM Control Reference"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Controls/Control Reference/ACIM_Control_Reference.md",
    "Motor Control Blockset/Controls/Control Reference/ACIM_Control_Reference.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute reference currents for field-oriented control of induction motor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The ACIM Control Reference block computes the d-axis and q-axis reference currents for the field-oriented control (and field-weakening) operation."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("T ref", "input", "Reference torque value scalar"),
    ("⍵ m", "input", "Mechanical speed scalar"),
    ("I sd ref", "output", "Reference d -axis stator current scalar"),
    ("I sq ref", "output", "Reference q -axis stator current scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of pole pairs", "Number of pole pairs", "Number of pole pairs available in motor", "value", "2"),
    ("Rotor leakage inductance (H)", "Rotor leakage inductance (H)", "Leakage inductance of rotor winding", "value", "6.81e-3"),
    ("Magnetizing Inductance (H)", "Magnetizing Inductance (H)", "Magnetizing inductance of induction motor", "value", "30e-3"),
    ("Rated Flux (Wb)", "Rated Flux (Wb)", "Rated flux of motor", "value", "38.2e-3"),
    ("Rated Speed (rpm)", "Rated Speed (rpm)", "Rated speed of motor", "value", "1150"),
    ("Synchronous Speed (rpm)", "Synchronous Speed (rpm)", "Synchronous speed of motor", "value", "1500"),
    ("Max current (A)", "Max current (A)", "Maximum phase current limit for motor", "value", "(amperes) 3"),
    ("Input units", "Input units", "Unit of input values Per-Unit", "choice", "(PU)"),
    ("Base Current (A)", "Base Current (A)", "Base current for per-unit system", "value", "5.3611"),
    ("Base torque (Nm)", "Base torque (Nm)", "Base torque for per-unit system", "value", "0.50072"),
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
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Number of pole pairs available in motor = 2")
    else:
        parts.append("Number of pole pairs available in motor = " + _one(_v))
    # Rotor leakage inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor leakage inductance (H)")
    if _v in (None, ''):
        parts.append("Leakage inductance of rotor winding = 6.81e-3")
    else:
        parts.append("Leakage inductance of rotor winding = " + _one(_v))
    # Magnetizing Inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing Inductance (H)")
    if _v in (None, ''):
        parts.append("Magnetizing inductance of induction motor = 30e-3")
    else:
        parts.append("Magnetizing inductance of induction motor = " + _one(_v))
    # Rated Flux (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated Flux (Wb)")
    if _v in (None, ''):
        parts.append("Rated flux of motor = 38.2e-3")
    else:
        parts.append("Rated flux of motor = " + _one(_v))
    # Rated Speed (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated Speed (rpm)")
    if _v in (None, ''):
        parts.append("Rated speed of motor = 1150")
    else:
        parts.append("Rated speed of motor = " + _one(_v))
    # Synchronous Speed (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronous Speed (rpm)")
    if _v in (None, ''):
        parts.append("Synchronous speed of motor = 1500")
    else:
        parts.append("Synchronous speed of motor = " + _one(_v))
    # Max current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Max current (A)")
    if _v in (None, ''):
        parts.append("Maximum phase current limit for motor = (amperes) 3")
    else:
        parts.append("Maximum phase current limit for motor = " + _one(_v))
    # Input units：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("Unit of input values Per-Unit = (PU)")
    elif _same(_v, "(PU)"):
        parts.append("Unit of input values Per-Unit = (PU)")
    elif _same(_v, "SI Units"):
        parts.append("Unit of input values Per-Unit = SI Units")
    else:
        parts.append("Unit of input values Per-Unit = " + _one(_v))
    # Base Current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base Current (A)")
    if _v in (None, ''):
        parts.append("Base current for per-unit system = 5.3611")
    else:
        parts.append("Base current for per-unit system = " + _one(_v))
    # Base torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base torque (Nm)")
    if _v in (None, ''):
        parts.append("Base torque for per-unit system = 0.50072")
    else:
        parts.append("Base torque for per-unit system = " + _one(_v))

