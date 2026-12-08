# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Sources/Continuous_Wave.md
"""块描述：CW Source（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CW Source"
TITLE = "Continuous Wave"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Sources/Continuous_Wave.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model constant envelope source"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Continuous Wave block models a constant modulation on a carrier in the RF Blockset™ circuit envelope simulation environment. For an introduction to RF simulation, see the example, Simulate High Frequency Components."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source type", "Source type", "Wave type", "choice", "Ideal voltage"),
    ("Constant in-phase value", "Constant in-phase value", "In-phase modulations of carrier frequencies 0", "value", "V"),
    ("Constant quadrature value", "Constant quadrature value", "Quadrature modulations of carrier frequencies 0", "value", "V"),
    ("Source impedance(Ohm)", "Source impedance(Ohm)", "Input impedance of source", "value", "50"),
    ("Available power", "Available power", "Available power of carrier frequencies 0", "value", "W"),
    ("Angle(degrees)", "Angle(degrees)", "Phase angle of power waves", "value", "0"),
    ("Carrier frequencies", "Carrier frequencies", "Carrier frequencies", "value", "0"),
    ("Add phase noise", "Add phase noise", "Add phase noise", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "Phase noise frequency offset", "value", "0"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Phase noise level", "value", "0"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "Impulse response duration 1e-10", "value", "s"),
    ("Plot phase noise characteristics", "Plot phase noise characteristics", "Phase noise magnitude response button", "action", None),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "Ground RF circuit terminals", "toggle", "on"),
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
    # Source type：选择量，按文档取值分支
    _v = _get(values, "Source type")
    if _v is None:
        parts.append("Wave type = Ideal voltage")
    elif _same(_v, "Ideal voltage"):
        parts.append("Wave type = Ideal voltage")
    elif _same(_v, "Ideal current"):
        parts.append("Wave type = Ideal current")
    elif _same(_v, "Power"):
        parts.append("Wave type = Power")
    else:
        parts.append("Wave type = " + _one(_v))
    # Constant in-phase value：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant in-phase value")
    if _v in (None, ''):
        parts.append("In-phase modulations of carrier frequencies 0 = V")
    else:
        parts.append("In-phase modulations of carrier frequencies 0 = " + _one(_v))
    # Constant quadrature value：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant quadrature value")
    if _v in (None, ''):
        parts.append("Quadrature modulations of carrier frequencies 0 = V")
    else:
        parts.append("Quadrature modulations of carrier frequencies 0 = " + _one(_v))
    # Source impedance(Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source impedance(Ohm)")
    if _v in (None, ''):
        parts.append("Input impedance of source = 50")
    else:
        parts.append("Input impedance of source = " + _one(_v))
    # Available power：要填值或数据，取实例值或占位符
    _v = _get(values, "Available power")
    if _v in (None, ''):
        parts.append("Available power of carrier frequencies 0 = W")
    else:
        parts.append("Available power of carrier frequencies 0 = " + _one(_v))
    # Angle(degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle(degrees)")
    if _v in (None, ''):
        parts.append("Phase angle of power waves = 0")
    else:
        parts.append("Phase angle of power waves = " + _one(_v))
    # Carrier frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier frequencies")
    if _v in (None, ''):
        parts.append("Carrier frequencies = 0")
    else:
        parts.append("Carrier frequencies = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("Add phase noise = off")
    elif _on(_v):
        parts.append("Add phase noise = on")
    else:
        parts.append("Add phase noise = off")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Phase noise frequency offset = 0")
    else:
        parts.append("Phase noise frequency offset = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise level = 0")
    else:
        parts.append("Phase noise level = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("Automatically estimate impulse response duration = on")
    elif _on(_v):
        parts.append("Automatically estimate impulse response duration = on")
    else:
        parts.append("Automatically estimate impulse response duration = off")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("Impulse response duration 1e-10 = s")
    else:
        parts.append("Impulse response duration 1e-10 = " + _one(_v))
    # Plot phase noise characteristics：按钮型，只有帮助说明
    parts.append("Phase noise magnitude response")
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("Ground RF circuit terminals = on")
    elif _on(_v):
        parts.append("Ground RF circuit terminals = on")
    else:
        parts.append("Ground RF circuit terminals = off")

