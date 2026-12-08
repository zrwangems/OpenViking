# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Converter Control/PFC_Rectifier_Controller_Three_Phase.md
"""块描述：PFC Rectifier Controller (Three-Phase)（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PFC Rectifier Controller (Three-Phase)"
TITLE = "PFC Rectifier Controller (Three-Phase)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Converter Control/PFC_Rectifier_Controller_Three_Phase.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "PID-based power factor correction (PFC) rectifier controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PFC Rectifier Controller (Three-Phase) block implements a proportional-integral-derivative (PID)-based power factor correction (PFC) rectifier controller."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VdcRef (V)", "input", "Output DC-link voltage reference, V scalar"),
    ("QRef (pu)", "input", "Reactive power reference, pu scalar"),
    ("VdcSens (V)", "input", "DC-link voltage, V scalar"),
    ("VabcSens (pu)", "input", "Measured AC phase voltage, pu vector"),
    ("IabcSens (pu)", "input", "Measured AC phase current, pu vector"),
    ("VabcRef (pu)", "output", "Reference voltage, pu vector"),
    ("Visualization", "output", "Visualization bus bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("System frequency (Hz)", "System frequency (Hz)", "System frequency", "value", "60"),
    ("AC filter inductance (H)", "AC filter inductance (H)", "AC filter inductance", "value", "1e-4"),
    ("AC side base impedance (Ohm)", "AC side base impedance (Ohm)", "AC-side base impedance", "value", "1.722"),
    ("PLL proportional gain", "PLL proportional gain", "Proportional gain", "value", "0.05"),
    ("PLL integral gain", "PLL integral gain", "Integral gain", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Proportional gain", "Proportional gain", "Proportional gain", "value", "0.4"),
    ("Integral gain", "Integral gain", "Integral gain", "value", "3"),
    ("Derivative gain", "Derivative gain", "Derivative gain", "value", "0"),
    ("Derivative controller filter coefficient (N)", "Derivative controller filter coefficient (N)", "Derivative controller filter coefficient", "value", "3"),
    ("DC bus base voltage (V)", "DC bus base voltage (V)", "DC bus base voltage", "value", "700"),
    ("Controller output upper limit (pu)", "Controller output upper limit (pu)", "Controller output upper limit", "value", "1.5"),
    ("Controller output lower limit (pu)", "Controller output lower limit (pu)", "Controller output lower limit", "value", "-1.5"),
    ("Id proportional gain", "Id proportional gain", "Id proportional gain", "value", "10"),
    ("Id integral gain", "Id integral gain", "Id integral gain", "value", "350"),
    ("Id derivative gain", "Id derivative gain", "Id derivative gain", "value", "0"),
    ("Id controller output upper limit (pu)", "Id controller output upper limit (pu)", "Id controller output upper limit", "value", "1.2"),
    ("Id controller output lower limit (pu)", "Id controller output lower limit (pu)", "Id controller output lower limit", "value", "-1.2"),
    ("Iq proportional gain", "Iq proportional gain", "Iq proportional gain", "value", "10"),
    ("Iq integral gain", "Iq integral gain", "Iq integral gain", "value", "350"),
    ("Iq derivative gain", "Iq derivative gain", "Iq derivative gain", "value", "0"),
    ("Derivative current controller filter coefficient (N)", "Derivative current controller filter coefficient (N)", "Derivative current controller filter coefficient", "value", "100"),
    ("Iq controller output upper limit (pu)", "Iq controller output upper limit (pu)", "Iq controller output upper limit", "value", "1.2"),
    ("Iq controller output lower limit (pu)", "Iq controller output lower limit (pu)", "Iq controller output lower limit", "value", "-1.2"),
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
    # System frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "System frequency (Hz)")
    if _v in (None, ''):
        parts.append("System frequency = 60")
    else:
        parts.append("System frequency = " + _one(_v))
    # AC filter inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC filter inductance (H)")
    if _v in (None, ''):
        parts.append("AC filter inductance = 1e-4")
    else:
        parts.append("AC filter inductance = " + _one(_v))
    # AC side base impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC side base impedance (Ohm)")
    if _v in (None, ''):
        parts.append("AC-side base impedance = 1.722")
    else:
        parts.append("AC-side base impedance = " + _one(_v))
    # PLL proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "PLL proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain = 0.05")
    else:
        parts.append("Proportional gain = " + _one(_v))
    # PLL integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "PLL integral gain")
    if _v in (None, ''):
        parts.append("Integral gain = 1")
    else:
        parts.append("Integral gain = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain = 0.4")
    else:
        parts.append("Proportional gain = " + _one(_v))
    # Integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("Integral gain = 3")
    else:
        parts.append("Integral gain = " + _one(_v))
    # Derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain")
    if _v in (None, ''):
        parts.append("Derivative gain = 0")
    else:
        parts.append("Derivative gain = " + _one(_v))
    # Derivative controller filter coefficient (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative controller filter coefficient (N)")
    if _v in (None, ''):
        parts.append("Derivative controller filter coefficient = 3")
    else:
        parts.append("Derivative controller filter coefficient = " + _one(_v))
    # DC bus base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC bus base voltage (V)")
    if _v in (None, ''):
        parts.append("DC bus base voltage = 700")
    else:
        parts.append("DC bus base voltage = " + _one(_v))
    # Controller output upper limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller output upper limit (pu)")
    if _v in (None, ''):
        parts.append("Controller output upper limit = 1.5")
    else:
        parts.append("Controller output upper limit = " + _one(_v))
    # Controller output lower limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller output lower limit (pu)")
    if _v in (None, ''):
        parts.append("Controller output lower limit = -1.5")
    else:
        parts.append("Controller output lower limit = " + _one(_v))
    # Id proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Id proportional gain")
    if _v in (None, ''):
        parts.append("Id proportional gain = 10")
    else:
        parts.append("Id proportional gain = " + _one(_v))
    # Id integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Id integral gain")
    if _v in (None, ''):
        parts.append("Id integral gain = 350")
    else:
        parts.append("Id integral gain = " + _one(_v))
    # Id derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Id derivative gain")
    if _v in (None, ''):
        parts.append("Id derivative gain = 0")
    else:
        parts.append("Id derivative gain = " + _one(_v))
    # Id controller output upper limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Id controller output upper limit (pu)")
    if _v in (None, ''):
        parts.append("Id controller output upper limit = 1.2")
    else:
        parts.append("Id controller output upper limit = " + _one(_v))
    # Id controller output lower limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Id controller output lower limit (pu)")
    if _v in (None, ''):
        parts.append("Id controller output lower limit = -1.2")
    else:
        parts.append("Id controller output lower limit = " + _one(_v))
    # Iq proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq proportional gain")
    if _v in (None, ''):
        parts.append("Iq proportional gain = 10")
    else:
        parts.append("Iq proportional gain = " + _one(_v))
    # Iq integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq integral gain")
    if _v in (None, ''):
        parts.append("Iq integral gain = 350")
    else:
        parts.append("Iq integral gain = " + _one(_v))
    # Iq derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq derivative gain")
    if _v in (None, ''):
        parts.append("Iq derivative gain = 0")
    else:
        parts.append("Iq derivative gain = " + _one(_v))
    # Derivative current controller filter coefficient (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative current controller filter coefficient (N)")
    if _v in (None, ''):
        parts.append("Derivative current controller filter coefficient = 100")
    else:
        parts.append("Derivative current controller filter coefficient = " + _one(_v))
    # Iq controller output upper limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq controller output upper limit (pu)")
    if _v in (None, ''):
        parts.append("Iq controller output upper limit = 1.2")
    else:
        parts.append("Iq controller output upper limit = " + _one(_v))
    # Iq controller output lower limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq controller output lower limit (pu)")
    if _v in (None, ''):
        parts.append("Iq controller output lower limit = -1.2")
    else:
        parts.append("Iq controller output lower limit = " + _one(_v))

