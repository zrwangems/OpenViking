# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_Current_Reference_Generator.md
"""块描述：SM Current Reference Generator（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM Current Reference Generator"
TITLE = "SM Current Reference Generator"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_Current_Reference_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Synchronous machine current reference generator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM Current Reference Generator block implements a current reference generator for synchronous machine (SM) current control in the rotor d-q reference frame."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("TqRef", "input", "Reference torque, N*m scalar"),
    ("wMechanical", "input", "Rotor mechanical speed, rad/s scalar"),
    ("Vdc", "input", "DC-link voltage, V scalar"),
    ("idqfRef", "output", "Reference currents, A vector"),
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
    ("Maximum power (W)", "Maximum power (W)", "Maximum power 30000", "value", "W"),
    ("Maximum torque (N*m)", "Maximum torque (N*m)", "Maximum torque 250", "value", "N*m"),
    ("Maximum field current (A)", "Maximum field current (A)", "Maximum field current 25", "value", "A"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Current references", "Current references", "Current reference strategy", "choice", "Zero d-axis control"),
    ("Torque constant (N*m/A)", "Torque constant (N*m/A)", "Torque constant", "value", "0.0375"),
    ("Mechanical speed vector, wMechanical (rpm)", "Mechanical speed vector, wMechanical (rpm)", "Rotor speed lookup vector", "value", "[0, 3000]"),
    ("Torque reference vector, TqRef (N*m)", "Torque reference vector, TqRef (N*m)", "Torque reference lookup vector", "value", "[-100, 0, 100]"),
    ("DC-link voltage vector, Vdc (V)", "DC-link voltage vector, Vdc (V)", "DC-link voltage lookup vector", "value", "[300, 350]"),
    ("D-axis current reference matrix, id(wMechanical,TqRef,Vdc), (A)", "D-axis current reference matrix, id(wMechanical,TqRef,Vdc), (A)", "Reference d-axis current values", "value", "zeros(2,3,2)"),
    ("Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc), (A)", "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc), (A)", "Reference q-axis current values", "value", "zeros(2,3,2)"),
    ("Field current reference matrix, iq(wMechanical,TqRef,Vdc), (A)", "Field current reference matrix, iq(wMechanical,TqRef,Vdc), (A)", "Reference field current values", "value", "zeros(2,3,2)"),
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
        parts.append("Maximum power 30000 = W")
    else:
        parts.append("Maximum power 30000 = " + _one(_v))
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
    else:
        parts.append("Current reference strategy = " + _one(_v))
    # Torque constant (N*m/A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque constant (N*m/A)")
    if _v in (None, ''):
        parts.append("Torque constant = 0.0375")
    else:
        parts.append("Torque constant = " + _one(_v))
    # Mechanical speed vector, wMechanical (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mechanical speed vector, wMechanical (rpm)")
    if _v in (None, ''):
        parts.append("Rotor speed lookup vector = [0, 3000]")
    else:
        parts.append("Rotor speed lookup vector = " + _one(_v))
    # Torque reference vector, TqRef (N*m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque reference vector, TqRef (N*m)")
    if _v in (None, ''):
        parts.append("Torque reference lookup vector = [-100, 0, 100]")
    else:
        parts.append("Torque reference lookup vector = " + _one(_v))
    # DC-link voltage vector, Vdc (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC-link voltage vector, Vdc (V)")
    if _v in (None, ''):
        parts.append("DC-link voltage lookup vector = [300, 350]")
    else:
        parts.append("DC-link voltage lookup vector = " + _one(_v))
    # D-axis current reference matrix, id(wMechanical,TqRef,Vdc), (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current reference matrix, id(wMechanical,TqRef,Vdc), (A)")
    if _v in (None, ''):
        parts.append("Reference d-axis current values = zeros(2,3,2)")
    else:
        parts.append("Reference d-axis current values = " + _one(_v))
    # Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc), (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc), (A)")
    if _v in (None, ''):
        parts.append("Reference q-axis current values = zeros(2,3,2)")
    else:
        parts.append("Reference q-axis current values = " + _one(_v))
    # Field current reference matrix, iq(wMechanical,TqRef,Vdc), (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current reference matrix, iq(wMechanical,TqRef,Vdc), (A)")
    if _v in (None, ''):
        parts.append("Reference field current values = zeros(2,3,2)")
    else:
        parts.append("Reference field current values = " + _one(_v))

