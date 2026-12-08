# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_Field_Oriented_Control.md
"""块描述：SM Field-Oriented Control（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM Field-Oriented Control"
TITLE = "SM Field-Oriented Control"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_Field_Oriented_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Synchronous machine field-oriented control"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM Field-Oriented Control block implements a synchronous machine (SM) field-oriented control structure."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Reference", "input", "System reference scalar"),
    ("iabcSens", "input", "Measured phase currents vector"),
    ("ifSens", "input", "Measured field current scalar"),
    ("wSens", "input", "Rotor speed scalar"),
    ("thSens", "input", "Rotor angle scalar"),
    ("vdcSens", "input", "DC-link voltage scalar"),
    ("G", "output", "Stator converter gate pulses vector"),
    ("Gr", "output", "Excitation chopper gate pulses vector"),
    ("Visualization", "output", "Visualization signals bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Control mode", "Control mode", "Control mode strategy", "choice", "Velocity control"),
    ("Nominal dc-link voltage (V)", "Nominal dc-link voltage (V)", "Rated DC voltage 300", "value", "V"),
    ("Maximum power (W)", "Maximum power (W)", "Maximum power 60000", "value", "W"),
    ("Maximum torque (N*m)", "Maximum torque (N*m)", "Maximum torque 250", "value", "N*m"),
    ("Maximum field current (A)", "Maximum field current (A)", "Maximum field current 25", "value", "A"),
    ("Inverter dc-link voltage threshold (V)", "Inverter dc-link voltage threshold (V)", "DC-link voltage threshold 100", "value", "V"),
    ("Number of rotor pole pairs", "Number of rotor pole pairs", "Pole pairs", "value", "4"),
    ("Fundamental sample time (s)", "Fundamental sample time (s)", "Block sample time", "value", "5e-6"),
    ("Control Type", "Control Type", "Control type strategy", "choice", "PI control"),
    ("Controller proportional gain", "Controller proportional gain", "Proportional gain of", "value", "PI controller 1"),
    ("Controller integral gain", "Controller integral gain", "Integral gain of", "value", "PI controller 1"),
    ("P controller proportional gain", "P controller proportional gain", "Proportional gain of", "value", "P controller 1"),
    ("Integral anti-windup gain", "Integral anti-windup gain", "Anti-windup gain", "value", "1"),
    ("Current references", "Current references", "Current reference strategy", "choice", "Zero d-axis control"),
    ("Mechanical speed vector, wMechanical (rpm)", "Mechanical speed vector, wMechanical (rpm)", "Rotor speed lookup vector", "value", "[0, 3000] rpm"),
    ("Torque reference vector, TqRef (N*m)", "Torque reference vector, TqRef (N*m)", "Torque reference lookup vector", "value", "[-100, 0, 100] N*m"),
    ("DC-link voltage vector, Vdc (V)", "DC-link voltage vector, Vdc (V)", "DC-link voltage lookup vector", "value", "[300, 350] V"),
    ("D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)", "D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)", "Reference d-axis current values zeros(2,3,2)", "value", "A"),
    ("Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)", "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)", "Reference q-axis current values zeros(2,3,2)", "value", "A"),
    ("Field current reference matrix, if(wMechanical,TqRef,Vdc), (A)", "Field current reference matrix, if(wMechanical,TqRef,Vdc), (A)", "Reference field current values zeros(2,3,2)", "value", "A"),
    ("Torque constant", "Torque constant", "Motor torque constant 0.04", "value", "N*m/A"),
    ("D-axis current proportional gain", "D-axis current proportional gain", "D-axis proportional gain", "value", "1"),
    ("D-axis current integral gain", "D-axis current integral gain", "D-axis integral gain", "value", "100"),
    ("D-axis current anti-windup gain", "D-axis current anti-windup gain", "D-axis anti-windup gain", "value", "1"),
    ("Q-axis current proportional gain", "Q-axis current proportional gain", "Q-axis proportional gain", "value", "1"),
    ("Q-axis current integral gain", "Q-axis current integral gain", "Q-axis integral gain", "value", "100"),
    ("Q-axis current anti-windup gain", "Q-axis current anti-windup gain", "Q-axis anti-windup gain", "value", "1"),
    ("Field current proportional gain", "Field current proportional gain", "Field winding proportional gain", "value", "10"),
    ("Field current integral gain", "Field current integral gain", "Field winding integral gain", "value", "1000"),
    ("Field current anti-windup gain", "Field current anti-windup gain", "Field winding anti-windup gain", "value", "1"),
    ("Axis prioritization", "Axis prioritization", "Axis prioritization for voltage limiter", "choice", "q-axis"),
    ("Enable zero cancellation", "Enable zero cancellation", "Feedforward zero cancellation", "toggle", "off"),
    ("Enable pre-control voltage", "Enable pre-control voltage", "pre-control voltage", "toggle", "on"),
    ("Machine parameters", "Machine parameters", "Machine parameterization", "choice", "Constant parameters"),
    ("D-axis inductance (H)", "D-axis inductance (H)", "Feedforward d-axis inductance", "value", "0.00024"),
    ("Q-axis inductance (H)", "Q-axis inductance (H)", "Feedforward q-axis inductance", "value", "0.00029"),
    ("Mutual field armature inductance (H)", "Mutual field armature inductance (H)", "Mutual inductance between field and armature 0.007", "value", None),
    ("D-axis current vector, id (A)", "D-axis current vector, id (A)", "D-axis current breakpoint vector", "value", "[-200,0,200] A"),
    ("Q-axis current vector, iq (A)", "Q-axis current vector, iq (A)", "Q-axis current breakpoint vector", "value", "[-200,0,200] A"),
    ("Field current vector, if (A)", "Field current vector, if (A)", "Field winding current vector", "value", "[0,20] A"),
    ("Ld matrix, Ld(id,iq) (H)", "Ld matrix, Ld(id,iq) (H)", "D-axis inductance lookup data 0.0002 * ones(3, 3)", "value", "H"),
    ("Lq matrix, Lq(id,iq) (H)", "Lq matrix, Lq(id,iq) (H)", "Q-axis inductance lookup data 0.0002 * ones(3, 3)", "value", "H"),
    ("Lmf matrix, Lmf(id,iq,if), (H)", "Lmf matrix, Lmf(id,iq,if), (H)", "Field-armature mutual inductance lookup 0.007 * ones(2,2,2)", "value", "H"),
    ("PWM method", "PWM method", "Pulse width modulation method", "value", None),
    ("Sampling mode", "Sampling mode", "Wave-sampling method", "choice", "Natural"),
    ("Switching frequency (Hz)", "Switching frequency (Hz)", "Switching rate 1000", "value", "Hz"),
    ("Chopper type", "Chopper type", "DC-DC chopper type", "choice", "First and fourth quadrant chopper"),
    ("Switching frequency excitation (Hz)", "Switching frequency excitation (Hz)", "Excitation system switching frequency 1000", "value", "Hz"),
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
        parts.append("Control mode strategy = Velocity control")
    elif _same(_v, "Velocity control"):
        parts.append("Control mode strategy = Velocity control")
    elif _same(_v, "Torque control"):
        parts.append("Control mode strategy = Torque control")
    else:
        parts.append("Control mode strategy = " + _one(_v))
    # Nominal dc-link voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal dc-link voltage (V)")
    if _v in (None, ''):
        parts.append("Rated DC voltage 300 = V")
    else:
        parts.append("Rated DC voltage 300 = " + _one(_v))
    # Maximum power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum power (W)")
    if _v in (None, ''):
        parts.append("Maximum power 60000 = W")
    else:
        parts.append("Maximum power 60000 = " + _one(_v))
    # Maximum torque (N*m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque (N*m)")
    if _v in (None, ''):
        parts.append("Maximum torque 250 = N*m")
    else:
        parts.append("Maximum torque 250 = " + _one(_v))
    # Maximum field current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum field current (A)")
    if _v in (None, ''):
        parts.append("Maximum field current 25 = A")
    else:
        parts.append("Maximum field current 25 = " + _one(_v))
    # Inverter dc-link voltage threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inverter dc-link voltage threshold (V)")
    if _v in (None, ''):
        parts.append("DC-link voltage threshold 100 = V")
    else:
        parts.append("DC-link voltage threshold 100 = " + _one(_v))
    # Number of rotor pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of rotor pole pairs")
    if _v in (None, ''):
        parts.append("Pole pairs = 4")
    else:
        parts.append("Pole pairs = " + _one(_v))
    # Fundamental sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Fundamental sample time (s)")
    if _v in (None, ''):
        parts.append("Block sample time = 5e-6")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Control Type：选择量，按文档取值分支
    _v = _get(values, "Control Type")
    if _v is None:
        parts.append("Control type strategy = PI control")
    elif _same(_v, "PI control"):
        parts.append("Control type strategy = PI control")
    elif _same(_v, "P control"):
        parts.append("Control type strategy = P control")
    elif _same(_v, "P-PI control"):
        parts.append("Control type strategy = P-PI control")
    else:
        parts.append("Control type strategy = " + _one(_v))
    # Controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain of = PI controller 1")
    else:
        parts.append("Proportional gain of = " + _one(_v))
    # Controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller integral gain")
    if _v in (None, ''):
        parts.append("Integral gain of = PI controller 1")
    else:
        parts.append("Integral gain of = " + _one(_v))
    # P controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "P controller proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain of = P controller 1")
    else:
        parts.append("Proportional gain of = " + _one(_v))
    # Integral anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral anti-windup gain")
    if _v in (None, ''):
        parts.append("Anti-windup gain = 1")
    else:
        parts.append("Anti-windup gain = " + _one(_v))
    # Current references：选择量，按文档取值分支
    _v = _get(values, "Current references")
    if _v is None:
        parts.append("Current reference strategy = Zero d-axis control")
    elif _same(_v, "Zero d-axis control"):
        parts.append("Current reference strategy = Zero d-axis control")
    elif _same(_v, "Lookup-table based"):
        parts.append("Current reference strategy = Lookup-table based")
    else:
        parts.append("Current reference strategy = " + _one(_v))
    # Mechanical speed vector, wMechanical (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mechanical speed vector, wMechanical (rpm)")
    if _v in (None, ''):
        parts.append("Rotor speed lookup vector = [0, 3000] rpm")
    else:
        parts.append("Rotor speed lookup vector = " + _one(_v))
    # Torque reference vector, TqRef (N*m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque reference vector, TqRef (N*m)")
    if _v in (None, ''):
        parts.append("Torque reference lookup vector = [-100, 0, 100] N*m")
    else:
        parts.append("Torque reference lookup vector = " + _one(_v))
    # DC-link voltage vector, Vdc (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC-link voltage vector, Vdc (V)")
    if _v in (None, ''):
        parts.append("DC-link voltage lookup vector = [300, 350] V")
    else:
        parts.append("DC-link voltage lookup vector = " + _one(_v))
    # D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)")
    if _v in (None, ''):
        parts.append("Reference d-axis current values zeros(2,3,2) = A")
    else:
        parts.append("Reference d-axis current values zeros(2,3,2) = " + _one(_v))
    # Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)")
    if _v in (None, ''):
        parts.append("Reference q-axis current values zeros(2,3,2) = A")
    else:
        parts.append("Reference q-axis current values zeros(2,3,2) = " + _one(_v))
    # Field current reference matrix, if(wMechanical,TqRef,Vdc), (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current reference matrix, if(wMechanical,TqRef,Vdc), (A)")
    if _v in (None, ''):
        parts.append("Reference field current values zeros(2,3,2) = A")
    else:
        parts.append("Reference field current values zeros(2,3,2) = " + _one(_v))
    # Torque constant：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque constant")
    if _v in (None, ''):
        parts.append("Motor torque constant 0.04 = N*m/A")
    else:
        parts.append("Motor torque constant 0.04 = " + _one(_v))
    # D-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current proportional gain")
    if _v in (None, ''):
        parts.append("D-axis proportional gain = 1")
    else:
        parts.append("D-axis proportional gain = " + _one(_v))
    # D-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current integral gain")
    if _v in (None, ''):
        parts.append("D-axis integral gain = 100")
    else:
        parts.append("D-axis integral gain = " + _one(_v))
    # D-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("D-axis anti-windup gain = 1")
    else:
        parts.append("D-axis anti-windup gain = " + _one(_v))
    # Q-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current proportional gain")
    if _v in (None, ''):
        parts.append("Q-axis proportional gain = 1")
    else:
        parts.append("Q-axis proportional gain = " + _one(_v))
    # Q-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current integral gain")
    if _v in (None, ''):
        parts.append("Q-axis integral gain = 100")
    else:
        parts.append("Q-axis integral gain = " + _one(_v))
    # Q-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("Q-axis anti-windup gain = 1")
    else:
        parts.append("Q-axis anti-windup gain = " + _one(_v))
    # Field current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current proportional gain")
    if _v in (None, ''):
        parts.append("Field winding proportional gain = 10")
    else:
        parts.append("Field winding proportional gain = " + _one(_v))
    # Field current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current integral gain")
    if _v in (None, ''):
        parts.append("Field winding integral gain = 1000")
    else:
        parts.append("Field winding integral gain = " + _one(_v))
    # Field current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current anti-windup gain")
    if _v in (None, ''):
        parts.append("Field winding anti-windup gain = 1")
    else:
        parts.append("Field winding anti-windup gain = " + _one(_v))
    # Axis prioritization：选择量，按文档取值分支
    _v = _get(values, "Axis prioritization")
    if _v is None:
        parts.append("Axis prioritization for voltage limiter = q-axis")
    elif _same(_v, "q-axis"):
        parts.append("Axis prioritization for voltage limiter = q-axis")
    elif _same(_v, "d-axis"):
        parts.append("Axis prioritization for voltage limiter = d-axis")
    elif _same(_v, "d-q equivalence"):
        parts.append("Axis prioritization for voltage limiter = d-q equivalence")
    else:
        parts.append("Axis prioritization for voltage limiter = " + _one(_v))
    # Enable zero cancellation：开关量，if/else 分支
    _v = _get(values, "Enable zero cancellation")
    if _v is None:
        parts.append("Feedforward zero cancellation = off")
    elif _on(_v):
        parts.append("Feedforward zero cancellation = on")
    else:
        parts.append("Feedforward zero cancellation = off")
    # Enable pre-control voltage：开关量，if/else 分支
    _v = _get(values, "Enable pre-control voltage")
    if _v is None:
        parts.append("pre-control voltage = on")
    elif _on(_v):
        parts.append("pre-control voltage = on")
    else:
        parts.append("pre-control voltage = off")
    # Machine parameters：选择量，按文档取值分支
    _v = _get(values, "Machine parameters")
    if _v is None:
        parts.append("Machine parameterization = Constant parameters")
    elif _same(_v, "Constant parameters"):
        parts.append("Machine parameterization = Constant parameters")
    elif _same(_v, "Lookup table based parameters"):
        parts.append("Machine parameterization = Lookup table based parameters")
    else:
        parts.append("Machine parameterization = " + _one(_v))
    # D-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Feedforward d-axis inductance = 0.00024")
    else:
        parts.append("Feedforward d-axis inductance = " + _one(_v))
    # Q-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Feedforward q-axis inductance = 0.00029")
    else:
        parts.append("Feedforward q-axis inductance = " + _one(_v))
    # Mutual field armature inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mutual field armature inductance (H)")
    if _v not in (None, ''):
        parts.append("Mutual inductance between field and armature 0.007 = " + _one(_v))
    # D-axis current vector, id (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current vector, id (A)")
    if _v in (None, ''):
        parts.append("D-axis current breakpoint vector = [-200,0,200] A")
    else:
        parts.append("D-axis current breakpoint vector = " + _one(_v))
    # Q-axis current vector, iq (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current vector, iq (A)")
    if _v in (None, ''):
        parts.append("Q-axis current breakpoint vector = [-200,0,200] A")
    else:
        parts.append("Q-axis current breakpoint vector = " + _one(_v))
    # Field current vector, if (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current vector, if (A)")
    if _v in (None, ''):
        parts.append("Field winding current vector = [0,20] A")
    else:
        parts.append("Field winding current vector = " + _one(_v))
    # Ld matrix, Ld(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ld matrix, Ld(id,iq) (H)")
    if _v in (None, ''):
        parts.append("D-axis inductance lookup data 0.0002 * ones(3, 3) = H")
    else:
        parts.append("D-axis inductance lookup data 0.0002 * ones(3, 3) = " + _one(_v))
    # Lq matrix, Lq(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lq matrix, Lq(id,iq) (H)")
    if _v in (None, ''):
        parts.append("Q-axis inductance lookup data 0.0002 * ones(3, 3) = H")
    else:
        parts.append("Q-axis inductance lookup data 0.0002 * ones(3, 3) = " + _one(_v))
    # Lmf matrix, Lmf(id,iq,if), (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lmf matrix, Lmf(id,iq,if), (H)")
    if _v in (None, ''):
        parts.append("Field-armature mutual inductance lookup 0.007 * ones(2,2,2) = H")
    else:
        parts.append("Field-armature mutual inductance lookup 0.007 * ones(2,2,2) = " + _one(_v))
    # PWM method：要填值或数据，取实例值或占位符
    _v = _get(values, "PWM method")
    if _v not in (None, ''):
        parts.append("Pulse width modulation method = " + _one(_v))
    # Sampling mode：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("Wave-sampling method = Natural")
    elif _same(_v, "Natural"):
        parts.append("Wave-sampling method = Natural")
    elif _same(_v, "Asymmetric"):
        parts.append("Wave-sampling method = Asymmetric")
    elif _same(_v, "Symmetric"):
        parts.append("Wave-sampling method = Symmetric")
    else:
        parts.append("Wave-sampling method = " + _one(_v))
    # Switching frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency (Hz)")
    if _v in (None, ''):
        parts.append("Switching rate 1000 = Hz")
    else:
        parts.append("Switching rate 1000 = " + _one(_v))
    # Chopper type：选择量，按文档取值分支
    _v = _get(values, "Chopper type")
    if _v is None:
        parts.append("DC-DC chopper type = First and fourth quadrant chopper")
    elif _same(_v, "First and fourth quadrant chopper"):
        parts.append("DC-DC chopper type = First and fourth quadrant chopper")
    elif _same(_v, "Four-quadrant chopper"):
        parts.append("DC-DC chopper type = Four-quadrant chopper")
    else:
        parts.append("DC-DC chopper type = " + _one(_v))
    # Switching frequency excitation (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency excitation (Hz)")
    if _v in (None, ''):
        parts.append("Excitation system switching frequency 1000 = Hz")
    else:
        parts.append("Excitation system switching frequency 1000 = " + _one(_v))

