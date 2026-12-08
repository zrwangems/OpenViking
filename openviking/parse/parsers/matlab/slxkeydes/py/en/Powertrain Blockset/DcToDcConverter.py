# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Energy Storage and Auxiliary Drive/DC-DC/Bidirectional_DC_DC.md
"""块描述：DcToDcConverter（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DcToDcConverter"
TITLE = "Bidirectional DC-DC"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Energy Storage and Auxiliary Drive/DC-DC/Bidirectional_DC_DC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "DC-to-DC converter that supports bidirectional boost and buck"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Bidirectional DC-DC block implements a DC-to-DC converter that supports bidirectional boost and buck (lower) operation. Unless the DC-to-DC conversion limits the power, the output voltage tracks the voltage command."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VoltCmd", "unknown", "Commanded voltage scalar"),
    ("SrcVolt", "unknown", "Input voltage scalar"),
    ("LdCurr", "unknown", "Load current scalar"),
    ("Info", "output", "Bus signal bus"),
    ("LdVolt", "output", "Load voltage scalar"),
    ("SrcCurr", "output", "Source current scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Converter response time constant, Tc", "Converter response time constant, Tc", "Constant", "value", "1/1000"),
    ("Converter response initial voltage, Vinit", "Converter response initial voltage, Vinit", "Voltage", "value", "0"),
    ("Converter power limit, Plimit", "Converter power limit, Plimit", "Power", "value", "100000"),
    ("Parameterize losses by", "Parameterize losses by", "Loss calculation", "choice", "Single efficiency measurement"),
    ("Overall DC to DC converter efficiency, eff", "Overall DC to DC converter efficiency, eff", "Constant", "value", "98"),
    ("Vector of voltages (v) for tabulated loss, v_loss_bp", "Vector of voltages (v) for tabulated loss, v_loss_bp", "Breakpoints", "value", "[0 200 400 600 800 1000]"),
    ("Vector of currents (i) for tabulated loss, i_loss_bp", "Vector of currents (i) for tabulated loss, i_loss_bp", "Breakpoints", "value", "[0 25 50 75 100]"),
    ("Corresponding losses, losses_table", "Corresponding losses, losses_table", "2-D lookup table N -by- M matrix", "value", None),
    ("Vector of voltages (v) for tabulated efficiency, v_eff_bp", "Vector of voltages (v) for tabulated efficiency, v_eff_bp", "Breakpoints", "value", "[200 400 600 800 1000]"),
    ("Vector of currents (i) for tabulated efficiency, i_eff_bp", "Vector of currents (i) for tabulated efficiency, i_eff_bp", "Breakpoints", "value", "[25 50 75 100]"),
    ("Corresponding efficiency, efficiency_table", "Corresponding efficiency, efficiency_table", "2-D lookup table N -by- M matrix", "value", None),
    ("Calibrate Maps", "Calibrate Maps", "Calibrate tables with measured data selection", "value", None),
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
    # Converter response time constant, Tc：要填值或数据，取实例值或占位符
    _v = _get(values, "Converter response time constant, Tc")
    if _v in (None, ''):
        parts.append("Constant = 1/1000")
    else:
        parts.append("Constant = " + _one(_v))
    # Converter response initial voltage, Vinit：要填值或数据，取实例值或占位符
    _v = _get(values, "Converter response initial voltage, Vinit")
    if _v in (None, ''):
        parts.append("Voltage = 0")
    else:
        parts.append("Voltage = " + _one(_v))
    # Converter power limit, Plimit：要填值或数据，取实例值或占位符
    _v = _get(values, "Converter power limit, Plimit")
    if _v in (None, ''):
        parts.append("Power = 100000")
    else:
        parts.append("Power = " + _one(_v))
    # Parameterize losses by：选择量，按文档取值分支
    _v = _get(values, "Parameterize losses by")
    if _v is None:
        parts.append("Loss calculation = Single efficiency measurement")
    elif _same(_v, "Single efficiency measurement"):
        parts.append("Loss calculation = Single efficiency measurement")
    elif _same(_v, "Tabulated loss data"):
        parts.append("Loss calculation = Tabulated loss data")
    elif _same(_v, "Tabulated efficiency data"):
        parts.append("Loss calculation = Tabulated efficiency data")
    else:
        parts.append("Loss calculation = " + _one(_v))
    # Overall DC to DC converter efficiency, eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Overall DC to DC converter efficiency, eff")
    if _v in (None, ''):
        parts.append("Constant = 98")
    else:
        parts.append("Constant = " + _one(_v))
    # Vector of voltages (v) for tabulated loss, v_loss_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of voltages (v) for tabulated loss, v_loss_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 200 400 600 800 1000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Vector of currents (i) for tabulated loss, i_loss_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of currents (i) for tabulated loss, i_loss_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 25 50 75 100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Corresponding losses, losses_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding losses, losses_table")
    if _v not in (None, ''):
        parts.append("2-D lookup table N -by- M matrix = " + _one(_v))
    # Vector of voltages (v) for tabulated efficiency, v_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of voltages (v) for tabulated efficiency, v_eff_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [200 400 600 800 1000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Vector of currents (i) for tabulated efficiency, i_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of currents (i) for tabulated efficiency, i_eff_bp")
    if _v in (None, ''):
        parts.append("Breakpoints = [25 50 75 100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Corresponding efficiency, efficiency_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding efficiency, efficiency_table")
    if _v not in (None, ''):
        parts.append("2-D lookup table N -by- M matrix = " + _one(_v))
    # Calibrate Maps：要填值或数据，取实例值或占位符
    _v = _get(values, "Calibrate Maps")
    if _v not in (None, ''):
        parts.append("Calibrate tables with measured data selection = " + _one(_v))

