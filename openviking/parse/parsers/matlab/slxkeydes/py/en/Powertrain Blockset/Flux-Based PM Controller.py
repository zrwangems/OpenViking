# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Electric Motor Controllers/Flux_Based_PM_Controller.md
"""块描述：Flux-Based PM Controller（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Flux-Based PM Controller"
TITLE = "Flux-Based PM Controller"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Electric Motor Controllers/Flux_Based_PM_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Controller for a flux-based permanent magnet synchronous motor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Flux Based PM Controller block implements a flux-based, field-oriented controller for an interior permanent magnet synchronous motor (PMSM) with an optional outer-loop speed controller."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SpdReq", "input", "Rotor speed command scalar"),
    ("TrqCmd", "input", "Torque command scalar"),
    ("BusVolt", "input", "DC bus voltage scalar"),
    ("PhaseCurrA", "input", "Current scalar"),
    ("PhaseCurrB", "input", "Current scalar"),
    ("SpdFdbk", "input", "Rotor speed scalar"),
    ("PosFdbk", "input", "Rotor electrical angle scalar"),
    ("Info", "output", "Bus signal bus"),
    ("BusCurr", "output", "Bus current scalar"),
    ("PhaseVolt", "output", "Stator terminal voltages array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Control Type", "Control Type", "Select control Torque", "choice", "Control"),
    ("Number of pole pairs, PolePairs", "Number of pole pairs, PolePairs", "Poles", "value", "4"),
    ("Vector of d-axis current breakpoints, id_index", "Vector of d-axis current breakpoints, id_index", "Current vector", "value", None),
    ("Vector of q-axis current breakpoints, iq_index", "Vector of q-axis current breakpoints, iq_index", "current vector", "value", None),
    ("Corresponding d-axis flux, lambda_d", "Corresponding d-axis flux, lambda_d", "Flux vector", "value", None),
    ("Corresponding q-axis flux, lambda_q", "Corresponding q-axis flux, lambda_q", "Flux vector", "value", None),
    ("Sample time for the torque control, Tst", "Sample time for the torque control, Tst", "Time", "value", "1e-4"),
    ("D-axis proportional gain, Kp_d", "D-axis proportional gain, Kp_d", "Gain", "value", "2.4056"),
    ("Q-axis proportional gain, Kp_q", "Q-axis proportional gain, Kp_q", "Gain", "value", "2.4056"),
    ("D-axis integral gain, Ki_d", "D-axis integral gain, Ki_d", "Gain", "value", "192.45"),
    ("Q-axis integral gain, Ki_q", "Q-axis integral gain, Ki_q", "Gain", "value", "192.45"),
    ("Vector of speed breakpoints, wbp", "Vector of speed breakpoints, wbp", "Breakpoints vector", "value", None),
    ("Vector of torque breakpoints, tbp", "Vector of torque breakpoints, tbp", "Breakpoints vector", "value", None),
    ("Corresponding d-axis current reference, id_ref", "Corresponding d-axis current reference, id_ref", "Current vector", "value", None),
    ("Corresponding q-axis current reference, iq_ref", "Corresponding q-axis current reference, iq_ref", "Current vector", "value", None),
    ("Speed regulation time constant, Ksf", "Speed regulation time constant, Ksf", "Time", "value", ".1"),
    ("Proportional gain, Kp_w", "Proportional gain, Kp_w", "Gain", "value", "0.40475"),
    ("Integral gain, Ki_w", "Integral gain, Ki_w", "Gain", "value", "10.1615"),
    ("Inertia compensation, Jcomp", "Inertia compensation, Jcomp", "Inertia", "value", "0.0027"),
    ("Static friction, Fs", "Static friction, Fs", "Friction", "value", "0"),
    ("Viscous damping compensation, Fv", "Viscous damping compensation, Fv", "Dampint", "value", "0.0004924"),
    ("Parameterize losses by", "Parameterize losses by", "Select type", "choice", "Single efficiency measurement"),
    ("Overall inverter efficiency, eff", "Overall inverter efficiency, eff", "Constant", "value", "98"),
    ("Vector of speeds (w) for tabulated loss, w_loss_bp", "Vector of speeds (w) for tabulated loss, w_loss_bp", "Breakpoints", "value", "[0 200 400 600 800 1000]"),
    ("Vector of torques (T) for tabulated loss, T_loss_bp", "Vector of torques (T) for tabulated loss, T_loss_bp", "Breakpoints", "value", "[0 25 50 75 100]"),
    ("Corresponding losses, losses_table", "Corresponding losses, losses_table", "Table", "value", "[100 100 100 100 100;100 150 200 250 300;100 200 300 400 500;100 250 400 550 700;100 300 500 700 900;100 350 600 850 1100]"),
    ("Vector of speeds (w) for tabulated efficiency, w_eff_bp", "Vector of speeds (w) for tabulated efficiency, w_eff_bp", "Breakpoints", "value", "[200 400 600 800 1000]"),
    ("Vector of torques (T) for tabulated efficiency, T_eff_bp", "Vector of torques (T) for tabulated efficiency, T_eff_bp", "Breakpoints", "value", "[25 50 75 100]"),
    ("Corresponding efficiency, efficiency_table", "Corresponding efficiency, efficiency_table", "Table", "value", "[96.2 98.1 98.7 99;98.1 99 99.4 99.5;98.7 99.4 99.6 99.7;99 99.5 99.7 99.8;99.2 99.6 99.7 99.8]"),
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
    # Control Type：选择量，按文档取值分支
    _v = _get(values, "Control Type")
    if _v is None:
        parts.append("Select control Torque = Control")
    elif _same(_v, "Control"):
        parts.append("Select control Torque = Control")
    elif _same(_v, "Speed Control"):
        parts.append("Select control Torque = Speed Control")
    else:
        parts.append("Select control Torque = " + _one(_v))
    # Number of pole pairs, PolePairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs, PolePairs")
    if _v in (None, ''):
        parts.append("Poles = 4")
    else:
        parts.append("Poles = " + _one(_v))
    # Vector of d-axis current breakpoints, id_index：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of d-axis current breakpoints, id_index")
    if _v not in (None, ''):
        parts.append("Current vector = " + _one(_v))
    # Vector of q-axis current breakpoints, iq_index：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of q-axis current breakpoints, iq_index")
    if _v not in (None, ''):
        parts.append("current vector = " + _one(_v))
    # Corresponding d-axis flux, lambda_d：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding d-axis flux, lambda_d")
    if _v not in (None, ''):
        parts.append("Flux vector = " + _one(_v))
    # Corresponding q-axis flux, lambda_q：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding q-axis flux, lambda_q")
    if _v not in (None, ''):
        parts.append("Flux vector = " + _one(_v))
    # Sample time for the torque control, Tst：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time for the torque control, Tst")
    if _v in (None, ''):
        parts.append("Time = 1e-4")
    else:
        parts.append("Time = " + _one(_v))
    # D-axis proportional gain, Kp_d：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis proportional gain, Kp_d")
    if _v in (None, ''):
        parts.append("Gain = 2.4056")
    else:
        parts.append("Gain = " + _one(_v))
    # Q-axis proportional gain, Kp_q：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis proportional gain, Kp_q")
    if _v in (None, ''):
        parts.append("Gain = 2.4056")
    else:
        parts.append("Gain = " + _one(_v))
    # D-axis integral gain, Ki_d：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis integral gain, Ki_d")
    if _v in (None, ''):
        parts.append("Gain = 192.45")
    else:
        parts.append("Gain = " + _one(_v))
    # Q-axis integral gain, Ki_q：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis integral gain, Ki_q")
    if _v in (None, ''):
        parts.append("Gain = 192.45")
    else:
        parts.append("Gain = " + _one(_v))
    # Vector of speed breakpoints, wbp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of speed breakpoints, wbp")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Vector of torque breakpoints, tbp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of torque breakpoints, tbp")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Corresponding d-axis current reference, id_ref：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding d-axis current reference, id_ref")
    if _v not in (None, ''):
        parts.append("Current vector = " + _one(_v))
    # Corresponding q-axis current reference, iq_ref：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding q-axis current reference, iq_ref")
    if _v not in (None, ''):
        parts.append("Current vector = " + _one(_v))
    # Speed regulation time constant, Ksf：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed regulation time constant, Ksf")
    if _v in (None, ''):
        parts.append("Time = .1")
    else:
        parts.append("Time = " + _one(_v))
    # Proportional gain, Kp_w：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, Kp_w")
    if _v in (None, ''):
        parts.append("Gain = 0.40475")
    else:
        parts.append("Gain = " + _one(_v))
    # Integral gain, Ki_w：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, Ki_w")
    if _v in (None, ''):
        parts.append("Gain = 10.1615")
    else:
        parts.append("Gain = " + _one(_v))
    # Inertia compensation, Jcomp：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia compensation, Jcomp")
    if _v in (None, ''):
        parts.append("Inertia = 0.0027")
    else:
        parts.append("Inertia = " + _one(_v))
    # Static friction, Fs：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction, Fs")
    if _v in (None, ''):
        parts.append("Friction = 0")
    else:
        parts.append("Friction = " + _one(_v))
    # Viscous damping compensation, Fv：要填值或数据，取实例值或占位符
    _v = _get(values, "Viscous damping compensation, Fv")
    if _v in (None, ''):
        parts.append("Dampint = 0.0004924")
    else:
        parts.append("Dampint = " + _one(_v))
    # Parameterize losses by：选择量，按文档取值分支
    _v = _get(values, "Parameterize losses by")
    if _v is None:
        parts.append("Select type = Single efficiency measurement")
    elif _same(_v, "Single efficiency measurement"):
        parts.append("Select type = Single efficiency measurement")
    elif _same(_v, "Tabulated loss data"):
        parts.append("Select type = Tabulated loss data")
    elif _same(_v, "Tabulated efficiency data"):
        parts.append("Select type = Tabulated efficiency data")
    else:
        parts.append("Select type = " + _one(_v))
    # Overall inverter efficiency, eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Overall inverter efficiency, eff")
    if _v in (None, ''):
        parts.append("Constant = 98")
    else:
        parts.append("Constant = " + _one(_v))
    # Vector of speeds (w) for tabulated loss, w_loss_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of speeds (w) for tabulated loss, w_loss_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 200 400 600 800 1000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Vector of torques (T) for tabulated loss, T_loss_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of torques (T) for tabulated loss, T_loss_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 25 50 75 100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Corresponding losses, losses_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding losses, losses_table")
    if _v in (None, ''):
        parts.append("Table = [100 100 100 100 100;100 150 200 250 300;100 200 300 400 500;100 250 400 550 700;100 300 500 700 900;100 350 600 850 1100]")
    else:
        parts.append("Table = " + _one(_v))
    # Vector of speeds (w) for tabulated efficiency, w_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of speeds (w) for tabulated efficiency, w_eff_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [200 400 600 800 1000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Vector of torques (T) for tabulated efficiency, T_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of torques (T) for tabulated efficiency, T_eff_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [25 50 75 100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Corresponding efficiency, efficiency_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding efficiency, efficiency_table")
    if _v in (None, ''):
        parts.append("Table = [96.2 98.1 98.7 99;98.1 99 99.4 99.5;98.7 99.4 99.6 99.7;99 99.5 99.7 99.8;99.2 99.6 99.7 99.8]")
    else:
        parts.append("Table = " + _one(_v))

