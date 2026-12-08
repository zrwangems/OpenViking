# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset HDL Support/Sensorless Estimators/Flux_Observer.md
"""块描述：Flux Observer（Motor Control Blockset HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Flux Observer"
TITLE = "Flux Observer"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Sensorless Estimators/Flux_Observer.md",
    "Motor Control Blockset/Sensorless Estimators/Flux_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute electrical position, magnetic flux, and electrical torque of rotor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Flux Observer block computes the electrical position, magnetic flux, and electrical torque of a surface-mount permanent magnet synchronous motor (SPMSM) or an induction motor by using the per unit voltage and current values along the *α…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V α", "input", "α- axis voltage scalar"),
    ("V β", "input", "β- axis voltage scalar"),
    ("I α", "input", "α- axis current scalar"),
    ("I β", "input", "β- axis current scalar"),
    ("Rst", "input", "Reset block scalar"),
    ("ParameterBus", "input", "Computed parameters for flux observer bus"),
    ("θ e", "output", "Electrical position of motor scalar"),
    ("Ψ", "output", "Rotor flux of motor scalar"),
    ("T e", "output", "Electrical torque of motor scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor selection", "Motor selection", "Type of motor", "choice", "PMSM"),
    ("Support 16-bit fixedpoint datatype", "Support 16-bit fixedpoint datatype", "Support the data type of 16-bit fixed-point", "toggle", "off"),
    ("Input unit", "Input unit", "Unit of voltage and current inputs", "choice", "SI unit"),
    ("Base voltage (V)", "Base voltage (V)", "Nominal voltage corresponding to one per-unit", "value", "13.86"),
    ("Base current (A)", "Base current (A)", "Nominal current corresponding to one per-unit", "value", "19.3"),
    ("Block output", "Block output", "Block output options", "choice", "Position"),
    ("Pole pairs", "Pole pairs", "Number of pole pairs available in motor", "value", "4"),
    ("Stator resistance (ohm)", "Stator resistance (ohm)", "Stator winding resistance", "value", "0.36"),
    ("Stator d-axis inductance (H)", "Stator d-axis inductance (H)", "Stator winding inductance along d -axis", "value", "0.2e-3"),
    ("Stator leakage inductance (H)", "Stator leakage inductance (H)", "Leakage inductance of stator winding", "value", "0.0068"),
    ("Rotor leakage inductance (H)", "Rotor leakage inductance (H)", "Leakage inductance of rotor winding", "value", "0.0068"),
    ("Magnetizing inductance (H)", "Magnetizing inductance (H)", "Magnetizing inductance of induction motor", "value", "0.0300"),
    ("Cutoff frequency (Hz)", "Cutoff frequency (Hz)", "Cutoff frequency of internal highpass filter", "value", "3.1863"),
    ("Discrete step size (s)", "Discrete step size (s)", "Interval between consecutive block executions", "value", "50e-6"),
    ("Use input port for computed parameters (run-time motor swap)", "Use input port for computed parameters (run-time motor swap)", "Option to enable input port to accept computed parameters", "toggle", "off"),
    ("Position unit", "Position unit", "Unit of electrical position output", "choice", "Radians"),
    ("Position datatype", "Position datatype", "Data type of electrical position output", "choice", "single"),
    ("Flux unit", "Flux unit", "Unit of magnetic flux output", "choice", "Weber"),
    ("Per unit flux (Wb)", "Per unit flux (Wb)", "Flux corresponding to one per-unit", "value", "0.1"),
    ("Flux datatype", "Flux datatype", "Data type of magnetic flux output", "choice", "single"),
    ("Torque unit", "Torque unit", "Unit of electrical torque output", "choice", "Nm"),
    ("Per unit torque (Nm)", "Per unit torque (Nm)", "Torque corresponding to one per-unit", "value", "100"),
    ("Torque datatype", "Torque datatype", "Data type of electrical torque output", "choice", "single"),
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
    # Motor selection：选择量，按文档取值分支
    _v = _get(values, "Motor selection")
    if _v is None:
        parts.append("Type of motor = PMSM")
    elif _same(_v, "PMSM"):
        parts.append("Type of motor = PMSM")
    elif _same(_v, "ACIM"):
        parts.append("Type of motor = ACIM")
    else:
        parts.append("Type of motor = " + _one(_v))
    # Support 16-bit fixedpoint datatype：开关量，if/else 分支
    _v = _get(values, "Support 16-bit fixedpoint datatype")
    if _v is None:
        parts.append("Support the data type of 16-bit fixed-point = off")
    elif _on(_v):
        parts.append("Support the data type of 16-bit fixed-point = on")
    else:
        parts.append("Support the data type of 16-bit fixed-point = off")
    # Input unit：选择量，按文档取值分支
    _v = _get(values, "Input unit")
    if _v is None:
        parts.append("Unit of voltage and current inputs = SI unit")
    elif _same(_v, "SI unit"):
        parts.append("Unit of voltage and current inputs = SI unit")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of voltage and current inputs = Per-unit")
    else:
        parts.append("Unit of voltage and current inputs = " + _one(_v))
    # Base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("Nominal voltage corresponding to one per-unit = 13.86")
    else:
        parts.append("Nominal voltage corresponding to one per-unit = " + _one(_v))
    # Base current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("Nominal current corresponding to one per-unit = 19.3")
    else:
        parts.append("Nominal current corresponding to one per-unit = " + _one(_v))
    # Block output：选择量，按文档取值分支
    _v = _get(values, "Block output")
    if _v is None:
        parts.append("Block output options = Position")
    elif _same(_v, "Position"):
        parts.append("Block output options = Position")
    elif _same(_v, "Flux"):
        parts.append("Block output options = Flux")
    elif _same(_v, "Torque"):
        parts.append("Block output options = Torque")
    else:
        parts.append("Block output options = " + _one(_v))
    # Pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Pole pairs")
    if _v in (None, ''):
        parts.append("Number of pole pairs available in motor = 4")
    else:
        parts.append("Number of pole pairs available in motor = " + _one(_v))
    # Stator resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (ohm)")
    if _v in (None, ''):
        parts.append("Stator winding resistance = 0.36")
    else:
        parts.append("Stator winding resistance = " + _one(_v))
    # Stator d-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Stator winding inductance along d -axis = 0.2e-3")
    else:
        parts.append("Stator winding inductance along d -axis = " + _one(_v))
    # Stator leakage inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator leakage inductance (H)")
    if _v in (None, ''):
        parts.append("Leakage inductance of stator winding = 0.0068")
    else:
        parts.append("Leakage inductance of stator winding = " + _one(_v))
    # Rotor leakage inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor leakage inductance (H)")
    if _v in (None, ''):
        parts.append("Leakage inductance of rotor winding = 0.0068")
    else:
        parts.append("Leakage inductance of rotor winding = " + _one(_v))
    # Magnetizing inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing inductance (H)")
    if _v in (None, ''):
        parts.append("Magnetizing inductance of induction motor = 0.0300")
    else:
        parts.append("Magnetizing inductance of induction motor = " + _one(_v))
    # Cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Cutoff frequency of internal highpass filter = 3.1863")
    else:
        parts.append("Cutoff frequency of internal highpass filter = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Interval between consecutive block executions = 50e-6")
    else:
        parts.append("Interval between consecutive block executions = " + _one(_v))
    # Use input port for computed parameters (run-time motor swap)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("Option to enable input port to accept computed parameters = off")
    elif _on(_v):
        parts.append("Option to enable input port to accept computed parameters = on")
    else:
        parts.append("Option to enable input port to accept computed parameters = off")
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of electrical position output = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of electrical position output = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of electrical position output = Degrees")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of electrical position output = Per-unit")
    else:
        parts.append("Unit of electrical position output = " + _one(_v))
    # Position datatype：选择量，按文档取值分支
    _v = _get(values, "Position datatype")
    if _v is None:
        parts.append("Data type of electrical position output = single")
    elif _same(_v, "single"):
        parts.append("Data type of electrical position output = single")
    elif _same(_v, "double"):
        parts.append("Data type of electrical position output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of electrical position output = fixed point")
    else:
        parts.append("Data type of electrical position output = " + _one(_v))
    # Flux unit：选择量，按文档取值分支
    _v = _get(values, "Flux unit")
    if _v is None:
        parts.append("Unit of magnetic flux output = Weber")
    elif _same(_v, "Weber"):
        parts.append("Unit of magnetic flux output = Weber")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of magnetic flux output = Per-unit")
    else:
        parts.append("Unit of magnetic flux output = " + _one(_v))
    # Per unit flux (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit flux (Wb)")
    if _v in (None, ''):
        parts.append("Flux corresponding to one per-unit = 0.1")
    else:
        parts.append("Flux corresponding to one per-unit = " + _one(_v))
    # Flux datatype：选择量，按文档取值分支
    _v = _get(values, "Flux datatype")
    if _v is None:
        parts.append("Data type of magnetic flux output = single")
    elif _same(_v, "single"):
        parts.append("Data type of magnetic flux output = single")
    elif _same(_v, "double"):
        parts.append("Data type of magnetic flux output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of magnetic flux output = fixed point")
    else:
        parts.append("Data type of magnetic flux output = " + _one(_v))
    # Torque unit：选择量，按文档取值分支
    _v = _get(values, "Torque unit")
    if _v is None:
        parts.append("Unit of electrical torque output = Nm")
    elif _same(_v, "Nm"):
        parts.append("Unit of electrical torque output = Nm")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of electrical torque output = Per-unit")
    else:
        parts.append("Unit of electrical torque output = " + _one(_v))
    # Per unit torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit torque (Nm)")
    if _v in (None, ''):
        parts.append("Torque corresponding to one per-unit = 100")
    else:
        parts.append("Torque corresponding to one per-unit = " + _one(_v))
    # Torque datatype：选择量，按文档取值分支
    _v = _get(values, "Torque datatype")
    if _v is None:
        parts.append("Data type of electrical torque output = single")
    elif _same(_v, "single"):
        parts.append("Data type of electrical torque output = single")
    elif _same(_v, "double"):
        parts.append("Data type of electrical torque output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of electrical torque output = fixed point")
    else:
        parts.append("Data type of electrical torque output = " + _one(_v))

