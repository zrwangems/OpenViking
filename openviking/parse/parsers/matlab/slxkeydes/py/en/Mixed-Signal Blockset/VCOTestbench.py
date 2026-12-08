# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/PLL/Measurements & Testbenches/VCO_Testbench.md
"""块描述：VCOTestbench（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VCOTestbench"
TITLE = "VCO Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Measurements & Testbenches/VCO_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Validate voltage controlled oscillator (VCO) by measuring phase noise metrics or VCO characteristics"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The VCO Testbench block validates the VCO device under test (DUT) by measuring one of the two target metrics: phase noise, or voltage sensitivity and quiescent frequency."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from vco", "input", "Input signal scalar"),
    ("to vco", "output", "Output signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement", "Measurement", "Target metric to be measured", "choice", "Phase noise"),
    ("Set stop time", "Set stop time", "Set recommended minimum simulation stop time as model stop time button", "action", None),
    ("Plot measurement", "Plot measurement", "Plot measurements button", "action", None),
    ("Export measurement results", "Export measurement results", "Export measurement results button", "action", None),
    ("Control voltage (V)", "Control voltage (V)", "VCO control voltage", "value", "2"),
    ("Range of control voltage (V)", "Range of control voltage (V)", "Range of VCO control voltages", "value", "[2 7]"),
    ("Autofill setup parameters", "Autofill setup parameters", "Automatically calculate setup parameters for phase noise measurement button", "action", None),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "Smallest positive frequency that can be resolved", "value", "30e3"),
    ("No. of spectral averages", "No. of spectral averages", "Number of spectral averages", "value", "8"),
    ("Hold-off time (s)", "Hold-off time (s)", "Delays measurement analysis to avoid transients 0", "value", None),
    ("Autofill target metric", "Autofill target metric", "Automatically populate target phase noise metric button", "action", None),
    ("Phase noise frequency offset vector (Hz)", "Phase noise frequency offset vector (Hz)", "Phase noise frequency offset vector", "value", "[30e3 100e3 1e6 3e6 10e6]"),
    ("Phase noise vector (dBc/Hz)", "Phase noise vector (dBc/Hz)", "Phase noise vector", "value", "[-45 -55 -65 -75 -100]"),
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
    # Measurement：选择量，按文档取值分支
    _v = _get(values, "Measurement")
    if _v is None:
        parts.append("Target metric to be measured = Phase noise")
    elif _same(_v, "Phase noise"):
        parts.append("Target metric to be measured = Phase noise")
    elif _same(_v, "Kvco and Fo"):
        parts.append("Target metric to be measured = Kvco and Fo")
    else:
        parts.append("Target metric to be measured = " + _one(_v))
    # Set stop time：按钮型，只有帮助说明
    parts.append("Set recommended minimum simulation stop time as model stop time")
    # Plot measurement：按钮型，只有帮助说明
    parts.append("Plot measurements")
    # Export measurement results：按钮型，只有帮助说明
    parts.append("Export measurement results")
    # Control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control voltage (V)")
    if _v in (None, ''):
        parts.append("VCO control voltage = 2")
    else:
        parts.append("VCO control voltage = " + _one(_v))
    # Range of control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range of control voltage (V)")
    if _v in (None, ''):
        parts.append("Range of VCO control voltages = [2 7]")
    else:
        parts.append("Range of VCO control voltages = " + _one(_v))
    # Autofill setup parameters：按钮型，只有帮助说明
    parts.append("Automatically calculate setup parameters for phase noise measurement")
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Smallest positive frequency that can be resolved = 30e3")
    else:
        parts.append("Smallest positive frequency that can be resolved = " + _one(_v))
    # No. of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "No. of spectral averages")
    if _v in (None, ''):
        parts.append("Number of spectral averages = 8")
    else:
        parts.append("Number of spectral averages = " + _one(_v))
    # Hold-off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold-off time (s)")
    if _v not in (None, ''):
        parts.append("Delays measurement analysis to avoid transients 0 = " + _one(_v))
    # Autofill target metric：按钮型，只有帮助说明
    parts.append("Automatically populate target phase noise metric")
    # Phase noise frequency offset vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset vector (Hz)")
    if _v in (None, ''):
        parts.append("Phase noise frequency offset vector = [30e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("Phase noise frequency offset vector = " + _one(_v))
    # Phase noise vector (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise vector (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise vector = [-45 -55 -65 -75 -100]")
    else:
        parts.append("Phase noise vector = " + _one(_v))

