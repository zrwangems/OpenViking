# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/PMSM Control/PMSM_Current_Reference_Generator.md
"""块描述：PMSM Current Reference Generator（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PMSM Current Reference Generator"
TITLE = "PMSM Current Reference Generator"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/PMSM Control/PMSM_Current_Reference_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Permanent magnet synchronous machine current reference generator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PMSM Current Reference Generator block implements a current reference generator for permanent magnet synchronous machine (PMSM) current control in the rotor d-q reference frame."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("TqRef", "input", "Reference torque, N*m scalar"),
    ("wMechanical", "input", "Rotor mechanical speed, rad/s scalar"),
    ("Vdc", "input", "DC-link voltage, V scalar"),
    ("idqRef", "output", "Reference currents, A vector"),
    ("TqRefSat", "output", "Reference torque, N*m scalar"),
    ("TqLim", "output", "Torque limit, N*m scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Nominal dc-link voltage (V)", "Nominal dc-link voltage (V)", "Rated DC voltage 300", "value", "V"),
    ("Maximum power (W)", "Maximum power (W)", "Rated power 30000", "value", "W"),
    ("Maximum torque (N*m)", "Maximum torque (N*m)", "Rated torque 250", "value", "N*m"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Current references", "Current references", "Current reference strategy", "choice", "Zero d-axis control"),
    ("Mechanical speed vector, wMechanical (rpm)", "Mechanical speed vector, wMechanical (rpm)", "Rotor speed lookup vector", "value", "[0, 3000] rpm"),
    ("Torque reference vector, TqRef (N*m)", "Torque reference vector, TqRef (N*m)", "Torque reference lookup vector", "value", "[-100, 0, 100] N*m"),
    ("DC-link voltage vector, Vdc (V)", "DC-link voltage vector, Vdc (V)", "DC-link voltage lookup vector", "value", "[300, 350] V"),
    ("D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)", "D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)", "Reference d-axis current values zeros(2,3,2)", "value", "A"),
    ("Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)", "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)", "Reference q-axis current values zeros(2,3,2)", "value", "A"),
    ("PWM method", "PWM method", "Pulse width modulation method", "value", None),
    ("Modulation factor", "Modulation factor", "Modulation factor", "value", "1"),
    ("Number of pole pairs", "Number of pole pairs", "Pole pairs", "value", "8"),
    ("Permanent magnet flux linkage (Wb)", "Permanent magnet flux linkage (Wb)", "PM Flux Linkage 0.04", "value", "Wb"),
    ("D-axis inductance (H)", "D-axis inductance (H)", "Inductance of d-axis", "value", "0.00024"),
    ("Q-axis inductance (H)", "Q-axis inductance (H)", "Inductance of q-axis", "value", "0.00029"),
    ("Stator resistance (Ohm)", "Stator resistance (Ohm)", "Resistance of stator", "value", "0.01"),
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
    # Nominal dc-link voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal dc-link voltage (V)")
    if _v in (None, ''):
        parts.append("Rated DC voltage 300 = V")
    else:
        parts.append("Rated DC voltage 300 = " + _one(_v))
    # Maximum power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum power (W)")
    if _v in (None, ''):
        parts.append("Rated power 30000 = W")
    else:
        parts.append("Rated power 30000 = " + _one(_v))
    # Maximum torque (N*m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque (N*m)")
    if _v in (None, ''):
        parts.append("Rated torque 250 = N*m")
    else:
        parts.append("Rated torque 250 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Current references：选择量，按文档取值分支
    _v = _get(values, "Current references")
    if _v is None:
        parts.append("Current reference strategy = Zero d-axis control")
    elif _same(_v, "Zero d-axis control"):
        parts.append("Current reference strategy = Zero d-axis control")
    elif _same(_v, "Lookup-table based"):
        parts.append("Current reference strategy = Lookup-table based")
    elif _same(_v, "Automatically generated lookup-table"):
        parts.append("Current reference strategy = Automatically generated lookup-table")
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
    # PWM method：要填值或数据，取实例值或占位符
    _v = _get(values, "PWM method")
    if _v not in (None, ''):
        parts.append("Pulse width modulation method = " + _one(_v))
    # Modulation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation factor")
    if _v in (None, ''):
        parts.append("Modulation factor = 1")
    else:
        parts.append("Modulation factor = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Pole pairs = 8")
    else:
        parts.append("Pole pairs = " + _one(_v))
    # Permanent magnet flux linkage (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage (Wb)")
    if _v in (None, ''):
        parts.append("PM Flux Linkage 0.04 = Wb")
    else:
        parts.append("PM Flux Linkage 0.04 = " + _one(_v))
    # D-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Inductance of d-axis = 0.00024")
    else:
        parts.append("Inductance of d-axis = " + _one(_v))
    # Q-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Inductance of q-axis = 0.00029")
    else:
        parts.append("Inductance of q-axis = " + _one(_v))
    # Stator resistance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (Ohm)")
    if _v in (None, ''):
        parts.append("Resistance of stator = 0.01")
    else:
        parts.append("Resistance of stator = " + _one(_v))

