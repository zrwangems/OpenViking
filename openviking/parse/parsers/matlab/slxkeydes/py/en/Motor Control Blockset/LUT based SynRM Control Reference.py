# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Controls/Control Reference/LUT_based_SynRM_Control_Reference.md
"""块描述：LUT based SynRM Control Reference（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LUT based SynRM Control Reference"
TITLE = "LUT based SynRM Control Reference"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Control Reference/LUT_based_SynRM_Control_Reference.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate lookup-table-based control reference currents for field-oriented control of SynRM and PMaSynRM"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The LUT based SynRM Control Reference block generates the d-axis and q-axis reference currents for field-oriented control and field-weakening control of a synchronous reluctance motor (SynRM) and a permanent magnet-assisted synchronous…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("T ref", "input", "Reference torque value scalar"),
    ("⍵ m", "input", "Mechanical speed scalar"),
    ("V dc", "input", "DC bus voltage scalar"),
    ("I d ref", "output", "Reference d -axis current scalar"),
    ("I q ref", "output", "Reference q -axis current scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor topology", "Motor topology", "Synchronous reluctance motor topology", "choice", "Synchronous reluctance motor"),
    ("Definition of d-axis and q-axis", "Definition of d-axis and q-axis", "Alignment of d - and q -axes Ld > Lq", "choice", "(different from PMSM)"),
    ("Number of pole pairs", "Number of pole pairs", "Number of pole pairs available in motor", "value", "4"),
    ("Stator resistance per phase, Rs (Ohm)", "Stator resistance per phase, Rs (Ohm)", "Resistance of stator phase winding", "value", "(ohms) 0.8"),
    ("Vdc input method", "Vdc input method", "Input method for Vdc", "choice", "Specify via dialog"),
    ("DC voltage to compute LUTs (V)", "DC voltage to compute LUTs (V)", "DC bus voltage", "value", "(volts) 24"),
    ("DC voltage breakpoint vector, VdcVec (V)", "DC voltage breakpoint vector, VdcVec (V)", "DC bus voltage lookup vector", "value", "(volts) [18,30]"),
    ("Motor parameter input method", "Motor parameter input method", "Type of motor parameters", "choice", "Linear model with lumped parameters"),
    ("Enable percentages for torque breakpoint vector", "Enable percentages for torque breakpoint vector", "Enable percentage values for torque breakpoint vector", "toggle", "off"),
    ("Enable custom breakpoint vectors for torque and speed", "Enable custom breakpoint vectors for torque and speed", "Use custom breakpoints for torque and speed", "toggle", "off"),
    ("Reference percentage torque breakpoint vector, Trefpct (%)", "Reference percentage torque breakpoint vector, Trefpct (%)", "Torque reference lookup vector", "value", "(in percentage) [0,50,100]"),
    ("Torque envelope for speed breakpoint vector, wrpm (rpm)", "Torque envelope for speed breakpoint vector, wrpm (rpm)", "Torque envelope values for speed breakpoint vector", "value", "[0.3 0.3 0.15 0.05]"),
    ("Reference torque breakpoint vector, Tref (Nm)", "Reference torque breakpoint vector, Tref (Nm)", "Torque reference lookup vector", "value", "[0,0.15,0.3]"),
    ("Mechanical speed breakpoint vector, wrpm (rpm)", "Mechanical speed breakpoint vector, wrpm (rpm)", "Rotor speed lookup vector", "value", "[0,1000,2000,6000]"),
    ("Current Limit, I_limit (A)", "Current Limit, I_limit (A)", "Maximum phase current limit for motor", "value", "(amperes) 7.1"),
    ("Viscous damping coefficient, Bv (Nm-s/rad)", "Viscous damping coefficient, Bv (Nm-s/rad)", "Viscous damping coefficient", "value", "1e-6"),
    ("D-axis current breakpoint vector, id (A)", "D-axis current breakpoint vector, id (A)", "D-axis current lookup vector", "value", "[0,10,20,30]"),
    ("Q-axis current breakpoint vector, iq (A)", "Q-axis current breakpoint vector, iq (A)", "Q-axis current lookup vector", "value", "[0, 10, 20, 30, 40]"),
    ("Use measured (instead of computed) torque", "Use measured (instead of computed) torque", "Use measured value of torque", "toggle", "off"),
    ("Measured torque LUT, T(id,iq) (Nm)", "Measured torque LUT, T(id,iq) (Nm)", "Measured lookup data", "value", "[0,0,0,0,0;0,0.4500,0.9000,1.3500,1.8000;0,0.9000,1.8000,2.7000,3.6000;0,1.3500,2.7000,4.0500,5.4000]"),
    ("Stator d-axis inductance, Ld (H)", "Stator d-axis inductance, Ld (H)", "D-axis stator winding inductance", "value", "0.9e-3"),
    ("Stator q-axis inductance, Lq (H)", "Stator q-axis inductance, Lq (H)", "Q-axis stator winding inductance", "value", "0.15e-3"),
    ("Permanent magnet flux linkage (Wb)", "Permanent magnet flux linkage (Wb)", "Permanent magnet flux linkage", "value", "0.4e-3"),
    ("D-axis flux linkage LUT, FluxD (id,iq) (Wb)", "D-axis flux linkage LUT, FluxD (id,iq) (Wb)", "Reference d-axis flux linkage lookup data", "value", "[0,0,0,0,0;0.009,0.009,0.009,0.009,0.0090;0.018,0.018,0.018,0.018,0.0180;0.027,0.027,0.027,0.027,0.0270]"),
    ("Q-axis flux linkage LUT, FluxQ (id,iq) (Wb)", "Q-axis flux linkage LUT, FluxQ (id,iq) (Wb)", "Reference q-axis flux linkage lookup data", "value", "[0,0.0015,0.003,0.0045,0.0060;0,0.0015,0.003,0.0045,0.0060;0,0.0015,0.003,0.0045,0.0060;0,0.0015,0.003,0.0045,0.0060]"),
    ("Ld LUT, Ld(id,iq) (H)", "Ld LUT, Ld(id,iq) (H)", "D-axis inductance lookup data 0.9e-3 * ones(4", "value", "5)"),
    ("Lq LUT, Lq(id,iq) (H)", "Lq LUT, Lq(id,iq) (H)", "Q-axis inductance lookup data 0.15e-3 * ones(4", "value", "5)"),
    ("PM flux linkage LUT, FluxPM(id,iq) (Wb)", "PM flux linkage LUT, FluxPM(id,iq) (Wb)", "Permanent magnet flux linkage lookup data 0.4e-4 * ones(4", "value", "5)"),
    ("Reference id LUT, id(Tref,wrpm) (A)", "Reference id LUT, id(Tref,wrpm) (A)", "Reference d-axis current lookup data", "value", "[0,0,0,0;3.9091,3.9091,3.9091,0;7.1,7.1,7.1,0]"),
    ("Reference id LUT, id(Tref,wrpm,Vdc) (A)", "Reference id LUT, id(Tref,wrpm,Vdc) (A)", "Reference d-axis current lookup data", "value", "cat(3,[0,0,0,0;3.8539,3.8539,3.8539,0;6.9513,6.9513,6.9513,0],[0,0,0,0;3.8539,3.8539,3.8539,3.7611;6.9513,6.9513,6.9513,5.4848])"),
    ("Reference iq LUT, iq(Tref,wrpm) (A)", "Reference iq LUT, iq(Tref,wrpm) (A)", "Reference q-axis current lookup data", "value", "-1*[0,0,0,-7.1;0,0,0,-7.1;0,0,0,-7.1]"),
    ("Reference iq LUT, iq(Tref,wrpm,Vdc) (A)", "Reference iq LUT, iq(Tref,wrpm,Vdc) (A)", "Reference q-axis current lookup data", "value", "-1*cat(3,[0,0,0,-7.1;-0.4579,-0.4579,-0.4579,-7.1;-1.4457,-1.4457,-1.4457,-7.1],[0,0,0,0;-0.4579,-0.4579,-0.4579,-1.2581;-1.4457,-1.4457,-1.4457,-4.5085])"),
    ("Input units", "Input units", "Unit of measure of block input values Per-Unit", "choice", "(PU)"),
    ("Base voltage (V)", "Base voltage (V)", "Nominal voltage limit", "value", "24/sqrt(3)"),
    ("Base current (A)", "Base current (A)", "Nominal current limit", "value", "19.3"),
    ("Base speed (rpm)", "Base speed (rpm)", "Nominal speed limit", "value", "4107"),
    ("Base torque (Nm)", "Base torque (Nm)", "Nominal torque limit 0.74112", "value", None),
    ("Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)", "Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)", "Scale down internal parameters to match per-unit scale", "toggle", "on"),
    ("Enable saving the computed LUTs", "Enable saving the computed LUTs", "Enable block to save computed LUTs", "toggle", "off"),
    ("Compute (and plot) id and iq LUTs", "Compute (and plot) id and iq LUTs", "Compute (and plot) id and iq lookup data button", "action", None),
    ("Use default options for plotting", "Use default options for plotting", "Use default options to plot constraint curves", "toggle", "on"),
    ("Motor speed (RPM)", "Motor speed (RPM)", "Motor speed for plotting constraint curves", "value", "3000"),
    ("Motor torque (Nm)", "Motor torque (Nm)", "Motor torque for plotting constraint curves", "value", "0.1"),
    ("Enable plotting the drive characteristics", "Enable plotting the drive characteristics", "Enable block to plot drive characteristics", "toggle", "off"),
    ("Include the drive characteristics for an increased motor current", "Include the drive characteristics for an increased motor current", "Enable block to plot drive characteristics for an increased motor current", "toggle", "off"),
    ("Plot constraint curves", "Plot constraint curves", "Plot constraint curves of motor button", "action", None),
    ("Compute and show", "Compute and show", "Compute and show characteristic torque and speed button", "action", None),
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
    # Motor topology：选择量，按文档取值分支
    _v = _get(values, "Motor topology")
    if _v is None:
        parts.append("Synchronous reluctance motor topology = Synchronous reluctance motor")
    elif _same(_v, "Synchronous reluctance motor"):
        parts.append("Synchronous reluctance motor topology = Synchronous reluctance motor")
    elif _same(_v, "PM-assisted synchronous reluctance motor"):
        parts.append("Synchronous reluctance motor topology = PM-assisted synchronous reluctance motor")
    else:
        parts.append("Synchronous reluctance motor topology = " + _one(_v))
    # Definition of d-axis and q-axis：选择量，按文档取值分支
    _v = _get(values, "Definition of d-axis and q-axis")
    if _v is None:
        parts.append("Alignment of d - and q -axes Ld > Lq = (different from PMSM)")
    elif _same(_v, "(different from PMSM)"):
        parts.append("Alignment of d - and q -axes Ld > Lq = (different from PMSM)")
    elif _same(_v, "Lq > Ld (same as PMSM)"):
        parts.append("Alignment of d - and q -axes Ld > Lq = Lq > Ld (same as PMSM)")
    else:
        parts.append("Alignment of d - and q -axes Ld > Lq = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Number of pole pairs available in motor = 4")
    else:
        parts.append("Number of pole pairs available in motor = " + _one(_v))
    # Stator resistance per phase, Rs (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance per phase, Rs (Ohm)")
    if _v in (None, ''):
        parts.append("Resistance of stator phase winding = (ohms) 0.8")
    else:
        parts.append("Resistance of stator phase winding = " + _one(_v))
    # Vdc input method：选择量，按文档取值分支
    _v = _get(values, "Vdc input method")
    if _v is None:
        parts.append("Input method for Vdc = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Input method for Vdc = Specify via dialog")
    elif _same(_v, "Input port - use 3D LUT (voltage slice based)"):
        parts.append("Input method for Vdc = Input port - use 3D LUT (voltage slice based)")
    elif _same(_v, "Input port - use 2D LUT (scaled-w based)"):
        parts.append("Input method for Vdc = Input port - use 2D LUT (scaled-w based)")
    else:
        parts.append("Input method for Vdc = " + _one(_v))
    # DC voltage to compute LUTs (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC voltage to compute LUTs (V)")
    if _v in (None, ''):
        parts.append("DC bus voltage = (volts) 24")
    else:
        parts.append("DC bus voltage = " + _one(_v))
    # DC voltage breakpoint vector, VdcVec (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC voltage breakpoint vector, VdcVec (V)")
    if _v in (None, ''):
        parts.append("DC bus voltage lookup vector = (volts) [18,30]")
    else:
        parts.append("DC bus voltage lookup vector = " + _one(_v))
    # Motor parameter input method：选择量，按文档取值分支
    _v = _get(values, "Motor parameter input method")
    if _v is None:
        parts.append("Type of motor parameters = Linear model with lumped parameters")
    elif _same(_v, "Linear model with lumped parameters"):
        parts.append("Type of motor parameters = Linear model with lumped parameters")
    elif _same(_v, "Non-linear model with D,Q-flux linkage LUTs"):
        parts.append("Type of motor parameters = Non-linear model with D,Q-flux linkage LUTs")
    elif _same(_v, "Non-linear model with Ld and Lq LUTs"):
        parts.append("Type of motor parameters = Non-linear model with Ld and Lq LUTs")
    elif _same(_v, "Non-linear model with Ld, Lq, and FluxPM LUTs"):
        parts.append("Type of motor parameters = Non-linear model with Ld, Lq, and FluxPM LUTs")
    elif _same(_v, "Non-linear model with id and iq LUTs"):
        parts.append("Type of motor parameters = Non-linear model with id and iq LUTs")
    else:
        parts.append("Type of motor parameters = " + _one(_v))
    # Enable percentages for torque breakpoint vector：开关量，if/else 分支
    _v = _get(values, "Enable percentages for torque breakpoint vector")
    if _v is None:
        parts.append("Enable percentage values for torque breakpoint vector = off")
    elif _on(_v):
        parts.append("Enable percentage values for torque breakpoint vector = on")
    else:
        parts.append("Enable percentage values for torque breakpoint vector = off")
    # Enable custom breakpoint vectors for torque and speed：开关量，if/else 分支
    _v = _get(values, "Enable custom breakpoint vectors for torque and speed")
    if _v is None:
        parts.append("Use custom breakpoints for torque and speed = off")
    elif _on(_v):
        parts.append("Use custom breakpoints for torque and speed = on")
    else:
        parts.append("Use custom breakpoints for torque and speed = off")
    # Reference percentage torque breakpoint vector, Trefpct (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference percentage torque breakpoint vector, Trefpct (%)")
    if _v in (None, ''):
        parts.append("Torque reference lookup vector = (in percentage) [0,50,100]")
    else:
        parts.append("Torque reference lookup vector = " + _one(_v))
    # Torque envelope for speed breakpoint vector, wrpm (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque envelope for speed breakpoint vector, wrpm (rpm)")
    if _v in (None, ''):
        parts.append("Torque envelope values for speed breakpoint vector = [0.3 0.3 0.15 0.05]")
    else:
        parts.append("Torque envelope values for speed breakpoint vector = " + _one(_v))
    # Reference torque breakpoint vector, Tref (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference torque breakpoint vector, Tref (Nm)")
    if _v in (None, ''):
        parts.append("Torque reference lookup vector = [0,0.15,0.3]")
    else:
        parts.append("Torque reference lookup vector = " + _one(_v))
    # Mechanical speed breakpoint vector, wrpm (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mechanical speed breakpoint vector, wrpm (rpm)")
    if _v in (None, ''):
        parts.append("Rotor speed lookup vector = [0,1000,2000,6000]")
    else:
        parts.append("Rotor speed lookup vector = " + _one(_v))
    # Current Limit, I_limit (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current Limit, I_limit (A)")
    if _v in (None, ''):
        parts.append("Maximum phase current limit for motor = (amperes) 7.1")
    else:
        parts.append("Maximum phase current limit for motor = " + _one(_v))
    # Viscous damping coefficient, Bv (Nm-s/rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Viscous damping coefficient, Bv (Nm-s/rad)")
    if _v in (None, ''):
        parts.append("Viscous damping coefficient = 1e-6")
    else:
        parts.append("Viscous damping coefficient = " + _one(_v))
    # D-axis current breakpoint vector, id (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current breakpoint vector, id (A)")
    if _v in (None, ''):
        parts.append("D-axis current lookup vector = [0,10,20,30]")
    else:
        parts.append("D-axis current lookup vector = " + _one(_v))
    # Q-axis current breakpoint vector, iq (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current breakpoint vector, iq (A)")
    if _v in (None, ''):
        parts.append("Q-axis current lookup vector = [0, 10, 20, 30, 40]")
    else:
        parts.append("Q-axis current lookup vector = " + _one(_v))
    # Use measured (instead of computed) torque：开关量，if/else 分支
    _v = _get(values, "Use measured (instead of computed) torque")
    if _v is None:
        parts.append("Use measured value of torque = off")
    elif _on(_v):
        parts.append("Use measured value of torque = on")
    else:
        parts.append("Use measured value of torque = off")
    # Measured torque LUT, T(id,iq) (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Measured torque LUT, T(id,iq) (Nm)")
    if _v in (None, ''):
        parts.append("Measured lookup data = [0,0,0,0,0;0,0.4500,0.9000,1.3500,1.8000;0,0.9000,1.8000,2.7000,3.6000;0,1.3500,2.7000,4.0500,5.4000]")
    else:
        parts.append("Measured lookup data = " + _one(_v))
    # Stator d-axis inductance, Ld (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance, Ld (H)")
    if _v in (None, ''):
        parts.append("D-axis stator winding inductance = 0.9e-3")
    else:
        parts.append("D-axis stator winding inductance = " + _one(_v))
    # Stator q-axis inductance, Lq (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance, Lq (H)")
    if _v in (None, ''):
        parts.append("Q-axis stator winding inductance = 0.15e-3")
    else:
        parts.append("Q-axis stator winding inductance = " + _one(_v))
    # Permanent magnet flux linkage (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage (Wb)")
    if _v in (None, ''):
        parts.append("Permanent magnet flux linkage = 0.4e-3")
    else:
        parts.append("Permanent magnet flux linkage = " + _one(_v))
    # D-axis flux linkage LUT, FluxD (id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis flux linkage LUT, FluxD (id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("Reference d-axis flux linkage lookup data = [0,0,0,0,0;0.009,0.009,0.009,0.009,0.0090;0.018,0.018,0.018,0.018,0.0180;0.027,0.027,0.027,0.027,0.0270]")
    else:
        parts.append("Reference d-axis flux linkage lookup data = " + _one(_v))
    # Q-axis flux linkage LUT, FluxQ (id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis flux linkage LUT, FluxQ (id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("Reference q-axis flux linkage lookup data = [0,0.0015,0.003,0.0045,0.0060;0,0.0015,0.003,0.0045,0.0060;0,0.0015,0.003,0.0045,0.0060;0,0.0015,0.003,0.0045,0.0060]")
    else:
        parts.append("Reference q-axis flux linkage lookup data = " + _one(_v))
    # Ld LUT, Ld(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ld LUT, Ld(id,iq) (H)")
    if _v in (None, ''):
        parts.append("D-axis inductance lookup data 0.9e-3 * ones(4 = 5)")
    else:
        parts.append("D-axis inductance lookup data 0.9e-3 * ones(4 = " + _one(_v))
    # Lq LUT, Lq(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lq LUT, Lq(id,iq) (H)")
    if _v in (None, ''):
        parts.append("Q-axis inductance lookup data 0.15e-3 * ones(4 = 5)")
    else:
        parts.append("Q-axis inductance lookup data 0.15e-3 * ones(4 = " + _one(_v))
    # PM flux linkage LUT, FluxPM(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "PM flux linkage LUT, FluxPM(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("Permanent magnet flux linkage lookup data 0.4e-4 * ones(4 = 5)")
    else:
        parts.append("Permanent magnet flux linkage lookup data 0.4e-4 * ones(4 = " + _one(_v))
    # Reference id LUT, id(Tref,wrpm) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference id LUT, id(Tref,wrpm) (A)")
    if _v in (None, ''):
        parts.append("Reference d-axis current lookup data = [0,0,0,0;3.9091,3.9091,3.9091,0;7.1,7.1,7.1,0]")
    else:
        parts.append("Reference d-axis current lookup data = " + _one(_v))
    # Reference id LUT, id(Tref,wrpm,Vdc) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference id LUT, id(Tref,wrpm,Vdc) (A)")
    if _v in (None, ''):
        parts.append("Reference d-axis current lookup data = cat(3,[0,0,0,0;3.8539,3.8539,3.8539,0;6.9513,6.9513,6.9513,0],[0,0,0,0;3.8539,3.8539,3.8539,3.7611;6.9513,6.9513,6.9513,5.4848])")
    else:
        parts.append("Reference d-axis current lookup data = " + _one(_v))
    # Reference iq LUT, iq(Tref,wrpm) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference iq LUT, iq(Tref,wrpm) (A)")
    if _v in (None, ''):
        parts.append("Reference q-axis current lookup data = -1*[0,0,0,-7.1;0,0,0,-7.1;0,0,0,-7.1]")
    else:
        parts.append("Reference q-axis current lookup data = " + _one(_v))
    # Reference iq LUT, iq(Tref,wrpm,Vdc) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference iq LUT, iq(Tref,wrpm,Vdc) (A)")
    if _v in (None, ''):
        parts.append("Reference q-axis current lookup data = -1*cat(3,[0,0,0,-7.1;-0.4579,-0.4579,-0.4579,-7.1;-1.4457,-1.4457,-1.4457,-7.1],[0,0,0,0;-0.4579,-0.4579,-0.4579,-1.2581;-1.4457,-1.4457,-1.4457,-4.5085])")
    else:
        parts.append("Reference q-axis current lookup data = " + _one(_v))
    # Input units：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("Unit of measure of block input values Per-Unit = (PU)")
    elif _same(_v, "(PU)"):
        parts.append("Unit of measure of block input values Per-Unit = (PU)")
    elif _same(_v, "SI Units"):
        parts.append("Unit of measure of block input values Per-Unit = SI Units")
    else:
        parts.append("Unit of measure of block input values Per-Unit = " + _one(_v))
    # Base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("Nominal voltage limit = 24/sqrt(3)")
    else:
        parts.append("Nominal voltage limit = " + _one(_v))
    # Base current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("Nominal current limit = 19.3")
    else:
        parts.append("Nominal current limit = " + _one(_v))
    # Base speed (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base speed (rpm)")
    if _v in (None, ''):
        parts.append("Nominal speed limit = 4107")
    else:
        parts.append("Nominal speed limit = " + _one(_v))
    # Base torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base torque (Nm)")
    if _v not in (None, ''):
        parts.append("Nominal torque limit 0.74112 = " + _one(_v))
    # Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)：开关量，if/else 分支
    _v = _get(values, "Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)")
    if _v is None:
        parts.append("Scale down internal parameters to match per-unit scale = on")
    elif _on(_v):
        parts.append("Scale down internal parameters to match per-unit scale = on")
    else:
        parts.append("Scale down internal parameters to match per-unit scale = off")
    # Enable saving the computed LUTs：开关量，if/else 分支
    _v = _get(values, "Enable saving the computed LUTs")
    if _v is None:
        parts.append("Enable block to save computed LUTs = off")
    elif _on(_v):
        parts.append("Enable block to save computed LUTs = on")
    else:
        parts.append("Enable block to save computed LUTs = off")
    # Compute (and plot) id and iq LUTs：按钮型，只有帮助说明
    parts.append("Compute (and plot) id and iq lookup data")
    # Use default options for plotting：开关量，if/else 分支
    _v = _get(values, "Use default options for plotting")
    if _v is None:
        parts.append("Use default options to plot constraint curves = on")
    elif _on(_v):
        parts.append("Use default options to plot constraint curves = on")
    else:
        parts.append("Use default options to plot constraint curves = off")
    # Motor speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor speed (RPM)")
    if _v in (None, ''):
        parts.append("Motor speed for plotting constraint curves = 3000")
    else:
        parts.append("Motor speed for plotting constraint curves = " + _one(_v))
    # Motor torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor torque (Nm)")
    if _v in (None, ''):
        parts.append("Motor torque for plotting constraint curves = 0.1")
    else:
        parts.append("Motor torque for plotting constraint curves = " + _one(_v))
    # Enable plotting the drive characteristics：开关量，if/else 分支
    _v = _get(values, "Enable plotting the drive characteristics")
    if _v is None:
        parts.append("Enable block to plot drive characteristics = off")
    elif _on(_v):
        parts.append("Enable block to plot drive characteristics = on")
    else:
        parts.append("Enable block to plot drive characteristics = off")
    # Include the drive characteristics for an increased motor current：开关量，if/else 分支
    _v = _get(values, "Include the drive characteristics for an increased motor current")
    if _v is None:
        parts.append("Enable block to plot drive characteristics for an increased motor current = off")
    elif _on(_v):
        parts.append("Enable block to plot drive characteristics for an increased motor current = on")
    else:
        parts.append("Enable block to plot drive characteristics for an increased motor current = off")
    # Plot constraint curves：按钮型，只有帮助说明
    parts.append("Plot constraint curves of motor")
    # Compute and show：按钮型，只有帮助说明
    parts.append("Compute and show characteristic torque and speed")

