# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Electrical Systems/Motors/BLDC.md
"""块描述：BLDC（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "BLDC"
TITLE = "BLDC"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Electrical Systems/Motors/BLDC.md",
    "Simscape/Electrical/Electromechanical/Permanent Magnet/BLDC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Three-phase brushless DC motor with trapezoidal flux distribution"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The BLDC block implements a three-phase brushless DC (BLDC) motor with a trapezoidal back electromotive force that remains constant for a position range of 120 electrical degrees."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("LdTrq", "input", "Load torque on motor scalar"),
    ("Spd", "input", "Motor shaft speed scalar"),
    ("PhaseVolt", "input", "Stator terminal voltages 1 -by- 3 array"),
    ("Info", "output", "Bus signal bus"),
    ("PhaseCurr", "output", "Phase a, b, c current 1-by-3 array"),
    ("MtrTrq", "output", "Motor torque scalar"),
    ("MtrSpd", "output", "Motor speed scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mechanical input configuration", "Mechanical input configuration", "Select port configuration", "choice", "Torque"),
    ("Simulation type", "Simulation type", "Select simulation type", "choice", "Continuous"),
    ("Sample time (s)", "Sample time (s)", "Sample time for discrete integration", "value", "25e-6"),
    ("Number of pole pairs", "Number of pole pairs", "Pole pairs of motor", "value", "4"),
    ("Stator resistance per phase (Ohm)", "Stator resistance per phase (Ohm)", "Stator resistance in each phase", "value", "0.36"),
    ("Stator d-axis inductance (H)", "Stator d-axis inductance (H)", "Stator inductance across d-axis", "value", "2e-4"),
    ("Stator q-axis inductance (H)", "Stator q-axis inductance (H)", "Stator inductance across q-axis", "value", "2e-4"),
    ("Permanent flux linkage constant (Wb)", "Permanent flux linkage constant (Wb)", "Flux-linkage constant", "value", "0.0064"),
    ("Inertia (kgm^2)", "Inertia (kgm^2)", "Rotor inertia", "value", "7.0616e-06"),
    ("Viscous damping (Nm/rad/s)", "Viscous damping (Nm/rad/s)", "Viscous damping", "value", "2.6369e-06"),
    ("Static friction (Nm)", "Static friction (Nm)", "Static friction", "value", "0"),
    ("Initial d-axis current (A)", "Initial d-axis current (A)", "Initial current across d' -axis", "value", "0"),
    ("Initial q-axis current (A)", "Initial q-axis current (A)", "Initial current across q' -axis", "value", "0"),
    ("Initial rotor mechanical position (rad)", "Initial rotor mechanical position (rad)", "Initial mechanical position of rotor", "value", "0"),
    ("Initial rotor mechanical speed (rad/s)", "Initial rotor mechanical speed (rad/s)", "Initial mechanical speed of rotor", "value", "0"),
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
    # Mechanical input configuration：选择量，按文档取值分支
    _v = _get(values, "Mechanical input configuration")
    if _v is None:
        parts.append("Select port configuration = Torque")
    elif _same(_v, "Torque"):
        parts.append("Select port configuration = Torque")
    elif _same(_v, "Speed"):
        parts.append("Select port configuration = Speed")
    else:
        parts.append("Select port configuration = " + _one(_v))
    # Simulation type：选择量，按文档取值分支
    _v = _get(values, "Simulation type")
    if _v is None:
        parts.append("Select simulation type = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Select simulation type = Continuous")
    elif _same(_v, "Discrete"):
        parts.append("Select simulation type = Discrete")
    else:
        parts.append("Select simulation type = " + _one(_v))
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("Sample time for discrete integration = 25e-6")
    else:
        parts.append("Sample time for discrete integration = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Pole pairs of motor = 4")
    else:
        parts.append("Pole pairs of motor = " + _one(_v))
    # Stator resistance per phase (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance per phase (Ohm)")
    if _v in (None, ''):
        parts.append("Stator resistance in each phase = 0.36")
    else:
        parts.append("Stator resistance in each phase = " + _one(_v))
    # Stator d-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Stator inductance across d-axis = 2e-4")
    else:
        parts.append("Stator inductance across d-axis = " + _one(_v))
    # Stator q-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Stator inductance across q-axis = 2e-4")
    else:
        parts.append("Stator inductance across q-axis = " + _one(_v))
    # Permanent flux linkage constant (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent flux linkage constant (Wb)")
    if _v in (None, ''):
        parts.append("Flux-linkage constant = 0.0064")
    else:
        parts.append("Flux-linkage constant = " + _one(_v))
    # Inertia (kgm^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia (kgm^2)")
    if _v in (None, ''):
        parts.append("Rotor inertia = 7.0616e-06")
    else:
        parts.append("Rotor inertia = " + _one(_v))
    # Viscous damping (Nm/rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Viscous damping (Nm/rad/s)")
    if _v in (None, ''):
        parts.append("Viscous damping = 2.6369e-06")
    else:
        parts.append("Viscous damping = " + _one(_v))
    # Static friction (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction (Nm)")
    if _v in (None, ''):
        parts.append("Static friction = 0")
    else:
        parts.append("Static friction = " + _one(_v))
    # Initial d-axis current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial d-axis current (A)")
    if _v in (None, ''):
        parts.append("Initial current across d' -axis = 0")
    else:
        parts.append("Initial current across d' -axis = " + _one(_v))
    # Initial q-axis current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial q-axis current (A)")
    if _v in (None, ''):
        parts.append("Initial current across q' -axis = 0")
    else:
        parts.append("Initial current across q' -axis = " + _one(_v))
    # Initial rotor mechanical position (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotor mechanical position (rad)")
    if _v in (None, ''):
        parts.append("Initial mechanical position of rotor = 0")
    else:
        parts.append("Initial mechanical position of rotor = " + _one(_v))
    # Initial rotor mechanical speed (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotor mechanical speed (rad/s)")
    if _v in (None, ''):
        parts.append("Initial mechanical speed of rotor = 0")
    else:
        parts.append("Initial mechanical speed of rotor = " + _one(_v))

