# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Electric Motors and Inverters/Flux_Based_PMSM.md
"""块描述：Flux-Based PMSM（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Flux-Based PMSM"
TITLE = "Flux-Based PMSM"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Electric Motors and Inverters/Flux_Based_PMSM.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Flux-based permanent magnet synchronous motor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Flux-Based PMSM block implements a flux-based three-phase permanent magnet synchronous motor (PMSM) with a tabular-based electromotive force."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("LdTrq", "input", "Rotor shaft torque scalar"),
    ("Spd", "input", "Rotor shaft speed scalar"),
    ("PhaseVolt", "input", "Stator terminal voltages 1 -by- 3 array"),
    ("Info", "output", "Bus signal bus"),
    ("PhaseCurr", "output", "Phase a, b, c current 1 -by- 3 array"),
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
    ("Simulation type", "Simulation type", "Select simulation type", "choice", "Continuous"),
    ("Sample time, Ts", "Sample time, Ts", "Sample time for discrete integration", "value", "0.001"),
    ("Port Configuration", "Port Configuration", "Select port configuration", "choice", "Torque"),
    ("Enable memory optimized 2D LUT", "Enable memory optimized 2D LUT", "Selection", "toggle", "off"),
    ("Vector of d-axis flux, flux_d", "Vector of d-axis flux, flux_d", "Flux breakpoints 1 -by- M vector", "value", None),
    ("Resample storage size for flux_d, n1", "Resample storage size for flux_d, n1", "Flux bit size", "value", "2"),
    ("Vector of q-axis flux, flux_q", "Vector of q-axis flux, flux_q", "Flux breakpoints 1 -by- N vector", "value", None),
    ("Resample storage size for flux_q, n2", "Resample storage size for flux_q, n2", "Flux bit size", "value", "2"),
    ("Corresponding d-axis current, id", "Corresponding d-axis current, id", "2D lookup table M -by- N array", "value", None),
    ("Corresponding q-axis current, iq", "Corresponding q-axis current, iq", "2D lookup table M -by- N array", "value", None),
    ("flux_d max endpoint, u1max", "flux_d max endpoint, u1max", "Flux breakpoint", "value", "0.22457"),
    ("flux_d min endpoint, u1min", "flux_d min endpoint, u1min", "Flux breakpoint", "value", "-0.22607"),
    ("flux_q max endpoint, u2max", "flux_q max endpoint, u2max", "Flux breakpoint", "value", "0.42959"),
    ("flux_q min endpoint, u2min", "flux_q min endpoint, u2min", "Flux breakpoint", "value", "-0.4296"),
    ("Stator phase resistance, Rs", "Stator phase resistance, Rs", "Resistance", "value", "0.02"),
    ("Number of pole pairs, P", "Number of pole pairs, P", "Pole pairs", "value", "4"),
    ("Initial flux, fluxdq0", "Initial flux, fluxdq0", "Flux", "value", "[0 0]"),
    ("Initial mechanical position, theta_init", "Initial mechanical position, theta_init", "Angle", "value", "0"),
    ("Initial mechanical speed, omega_init", "Initial mechanical speed, omega_init", "Speed", "value", "0"),
    ("Physical inertia, viscous damping, and static friction, mechanical", "Physical inertia, viscous damping, and static friction, mechanical", "Inertia, damping, friction", "value", "[0.0027, 4.924e-4, 0]"),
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
    # Sample time, Ts：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time, Ts")
    if _v in (None, ''):
        parts.append("Sample time for discrete integration = 0.001")
    else:
        parts.append("Sample time for discrete integration = " + _one(_v))
    # Port Configuration：选择量，按文档取值分支
    _v = _get(values, "Port Configuration")
    if _v is None:
        parts.append("Select port configuration = Torque")
    elif _same(_v, "Torque"):
        parts.append("Select port configuration = Torque")
    elif _same(_v, "Speed"):
        parts.append("Select port configuration = Speed")
    else:
        parts.append("Select port configuration = " + _one(_v))
    # Enable memory optimized 2D LUT：开关量，if/else 分支
    _v = _get(values, "Enable memory optimized 2D LUT")
    if _v is None:
        parts.append("Selection = off")
    elif _on(_v):
        parts.append("Selection = on")
    else:
        parts.append("Selection = off")
    # Vector of d-axis flux, flux_d：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of d-axis flux, flux_d")
    if _v not in (None, ''):
        parts.append("Flux breakpoints 1 -by- M vector = " + _one(_v))
    # Resample storage size for flux_d, n1：要填值或数据，取实例值或占位符
    _v = _get(values, "Resample storage size for flux_d, n1")
    if _v in (None, ''):
        parts.append("Flux bit size = 2")
    else:
        parts.append("Flux bit size = " + _one(_v))
    # Vector of q-axis flux, flux_q：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of q-axis flux, flux_q")
    if _v not in (None, ''):
        parts.append("Flux breakpoints 1 -by- N vector = " + _one(_v))
    # Resample storage size for flux_q, n2：要填值或数据，取实例值或占位符
    _v = _get(values, "Resample storage size for flux_q, n2")
    if _v in (None, ''):
        parts.append("Flux bit size = 2")
    else:
        parts.append("Flux bit size = " + _one(_v))
    # Corresponding d-axis current, id：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding d-axis current, id")
    if _v not in (None, ''):
        parts.append("2D lookup table M -by- N array = " + _one(_v))
    # Corresponding q-axis current, iq：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding q-axis current, iq")
    if _v not in (None, ''):
        parts.append("2D lookup table M -by- N array = " + _one(_v))
    # flux_d max endpoint, u1max：要填值或数据，取实例值或占位符
    _v = _get(values, "flux_d max endpoint, u1max")
    if _v in (None, ''):
        parts.append("Flux breakpoint = 0.22457")
    else:
        parts.append("Flux breakpoint = " + _one(_v))
    # flux_d min endpoint, u1min：要填值或数据，取实例值或占位符
    _v = _get(values, "flux_d min endpoint, u1min")
    if _v in (None, ''):
        parts.append("Flux breakpoint = -0.22607")
    else:
        parts.append("Flux breakpoint = " + _one(_v))
    # flux_q max endpoint, u2max：要填值或数据，取实例值或占位符
    _v = _get(values, "flux_q max endpoint, u2max")
    if _v in (None, ''):
        parts.append("Flux breakpoint = 0.42959")
    else:
        parts.append("Flux breakpoint = " + _one(_v))
    # flux_q min endpoint, u2min：要填值或数据，取实例值或占位符
    _v = _get(values, "flux_q min endpoint, u2min")
    if _v in (None, ''):
        parts.append("Flux breakpoint = -0.4296")
    else:
        parts.append("Flux breakpoint = " + _one(_v))
    # Stator phase resistance, Rs：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator phase resistance, Rs")
    if _v in (None, ''):
        parts.append("Resistance = 0.02")
    else:
        parts.append("Resistance = " + _one(_v))
    # Number of pole pairs, P：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs, P")
    if _v in (None, ''):
        parts.append("Pole pairs = 4")
    else:
        parts.append("Pole pairs = " + _one(_v))
    # Initial flux, fluxdq0：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial flux, fluxdq0")
    if _v in (None, ''):
        parts.append("Flux = [0 0]")
    else:
        parts.append("Flux = " + _one(_v))
    # Initial mechanical position, theta_init：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mechanical position, theta_init")
    if _v in (None, ''):
        parts.append("Angle = 0")
    else:
        parts.append("Angle = " + _one(_v))
    # Initial mechanical speed, omega_init：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mechanical speed, omega_init")
    if _v in (None, ''):
        parts.append("Speed = 0")
    else:
        parts.append("Speed = " + _one(_v))
    # Physical inertia, viscous damping, and static friction, mechanical：要填值或数据，取实例值或占位符
    _v = _get(values, "Physical inertia, viscous damping, and static friction, mechanical")
    if _v in (None, ''):
        parts.append("Inertia, damping, friction = [0.0027, 4.924e-4, 0]")
    else:
        parts.append("Inertia, damping, friction = " + _one(_v))

