# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Controls/Control Reference/SynRM_FeedForward_Control.md
"""块描述：SynRM Feed Forward Control（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SynRM Feed Forward Control"
TITLE = "SynRM FeedForward Control"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Control Reference/SynRM_FeedForward_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Decouple d -axis and q -axis current to eliminate disturbance"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SynRM FeedForward Control block decouples d-axis and q-axis current controls and generates the corresponding feedforward voltage gains to enable field-oriented control of a synchronous reluctance motor (SynRM) and permanent magnet-a…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I d", "input", "D-axis current scalar"),
    ("I q", "input", "Q-axis current scalar"),
    ("ω m", "input", "Mechanical speed of rotor scalar"),
    ("L d", "input", "D-axis inductance scalar"),
    ("L q", "input", "Q-axis inductance scalar"),
    ("Flux PM", "input", "Permanent magnet flux linkage scalar"),
    ("V sat", "input", "Output voltage saturation limit scalar"),
    ("V d FF", "output", "D-axis feedforward voltage gain scalar"),
    ("V q FF", "output", "Q-axis feedforward voltage gain scalar"),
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
    ("Motor parameter input method", "Motor parameter input method", "Type of motor parameters", "choice", "Linear model with lumped parameters"),
    ("Vsat input method", "Vsat input method", "Input method for Vsat", "choice", "Specify via dialog"),
    ("Output saturation (V)", "Output saturation (V)", "Saturation limit for output values", "value", "24/sqrt(3)"),
    ("D-axis current breakpoint vector (A)", "D-axis current breakpoint vector (A)", "D-axis current lookup vector", "value", "[0,10,20,30]"),
    ("Q-axis current breakpoint vector (A)", "Q-axis current breakpoint vector (A)", "Q-axis current lookup vector", "value", "[0,10,20,30,40]"),
    ("Stator d-axis inductance (H)", "Stator d-axis inductance (H)", "D-axis stator winding inductance", "value", "0.9e-3"),
    ("Stator q-axis inductance (H)", "Stator q-axis inductance (H)", "Q-axis stator winding inductance", "value", "0.15e-3"),
    ("Permanent magnet flux linkage (Wb)", "Permanent magnet flux linkage (Wb)", "PM flux linkage", "value", "6.4e-3"),
    ("D-axis flux linkage LUT, FluxD(id,iq) (Wb)", "D-axis flux linkage LUT, FluxD(id,iq) (Wb)", "D-axis flux linkage lookup data", "value", "[0,0,0,0,0;0,0,0,0,0.0090;0,0,0,0,0.0180;0,0,0,0,0.0270]"),
    ("Q-axis flux linkage LUT, FluxQ(id,iq) (Wb)", "Q-axis flux linkage LUT, FluxQ(id,iq) (Wb)", "Q-axis flux linkage lookup data", "value", "[0,0,0,0,0.0060;0,0,0,0,0.0060;0,0,0,0,0.0060;0,0,0,0,0.0060]"),
    ("Ld LUT, Ld(id,iq) (H)", "Ld LUT, Ld(id,iq) (H)", "D-axis inductance lookup data 0.9e-3 * ones(4", "value", "5)"),
    ("Lq LUT, Lq(id,iq) (H)", "Lq LUT, Lq(id,iq) (H)", "Q-axis inductance lookup data 0.15e-3 * ones(4", "value", "5)"),
    ("PM flux linkage LUT, FluxPM(id,iq) (Wb)", "PM flux linkage LUT, FluxPM(id,iq) (Wb)", "PM flux linkage lookup data 6.4e-3 * ones(4", "value", "5)"),
    ("Input units", "Input units", "Unit of input values Per-Unit", "choice", "(PU)"),
    ("Base voltage (V)", "Base voltage (V)", "Nominal voltage limit", "value", "24/sqrt(3)"),
    ("Base current (A)", "Base current (A)", "Nominal current limit", "value", "19.3"),
    ("Base speed (rpm)", "Base speed (rpm)", "Nominal speed limit", "value", "4107"),
    ("Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)", "Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)", "Scale down internal parameters to match per-unit scale", "toggle", "on"),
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
    elif _same(_v, "Non-linear model with Ld, Lq and FluxPM LUTs"):
        parts.append("Type of motor parameters = Non-linear model with Ld, Lq and FluxPM LUTs")
    elif _same(_v, "Input port based Ld and Lq"):
        parts.append("Type of motor parameters = Input port based Ld and Lq")
    elif _same(_v, "Input port based Ld, Lq, and FluxPM"):
        parts.append("Type of motor parameters = Input port based Ld, Lq, and FluxPM")
    else:
        parts.append("Type of motor parameters = " + _one(_v))
    # Vsat input method：选择量，按文档取值分支
    _v = _get(values, "Vsat input method")
    if _v is None:
        parts.append("Input method for Vsat = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Input method for Vsat = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Input method for Vsat = Input port")
    else:
        parts.append("Input method for Vsat = " + _one(_v))
    # Output saturation (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation (V)")
    if _v in (None, ''):
        parts.append("Saturation limit for output values = 24/sqrt(3)")
    else:
        parts.append("Saturation limit for output values = " + _one(_v))
    # D-axis current breakpoint vector (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current breakpoint vector (A)")
    if _v in (None, ''):
        parts.append("D-axis current lookup vector = [0,10,20,30]")
    else:
        parts.append("D-axis current lookup vector = " + _one(_v))
    # Q-axis current breakpoint vector (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current breakpoint vector (A)")
    if _v in (None, ''):
        parts.append("Q-axis current lookup vector = [0,10,20,30,40]")
    else:
        parts.append("Q-axis current lookup vector = " + _one(_v))
    # Stator d-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("D-axis stator winding inductance = 0.9e-3")
    else:
        parts.append("D-axis stator winding inductance = " + _one(_v))
    # Stator q-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Q-axis stator winding inductance = 0.15e-3")
    else:
        parts.append("Q-axis stator winding inductance = " + _one(_v))
    # Permanent magnet flux linkage (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage (Wb)")
    if _v in (None, ''):
        parts.append("PM flux linkage = 6.4e-3")
    else:
        parts.append("PM flux linkage = " + _one(_v))
    # D-axis flux linkage LUT, FluxD(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis flux linkage LUT, FluxD(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("D-axis flux linkage lookup data = [0,0,0,0,0;0,0,0,0,0.0090;0,0,0,0,0.0180;0,0,0,0,0.0270]")
    else:
        parts.append("D-axis flux linkage lookup data = " + _one(_v))
    # Q-axis flux linkage LUT, FluxQ(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis flux linkage LUT, FluxQ(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("Q-axis flux linkage lookup data = [0,0,0,0,0.0060;0,0,0,0,0.0060;0,0,0,0,0.0060;0,0,0,0,0.0060]")
    else:
        parts.append("Q-axis flux linkage lookup data = " + _one(_v))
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
        parts.append("PM flux linkage lookup data 6.4e-3 * ones(4 = 5)")
    else:
        parts.append("PM flux linkage lookup data 6.4e-3 * ones(4 = " + _one(_v))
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
    # Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)：开关量，if/else 分支
    _v = _get(values, "Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)")
    if _v is None:
        parts.append("Scale down internal parameters to match per-unit scale = on")
    elif _on(_v):
        parts.append("Scale down internal parameters to match per-unit scale = on")
    else:
        parts.append("Scale down internal parameters to match per-unit scale = off")

