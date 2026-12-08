# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Testbenches/S_Parameter_Testbench.md
"""块描述：S-parameter Testbench（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "S-parameter Testbench"
TITLE = "S-Parameter Testbench"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Testbenches/S_Parameter_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure S-parameters of system"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the S-Parameter Testbench block to measure the S-parameter data of a general RF system."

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
    ("Use Internal Configuration block", "Use Internal Configuration block", "Use testbench internal configuration block", "toggle", "on"),
    ("Input power amplitude (dBm)", "Input power amplitude (dBm)", "Input power to", "value", "DUT -30"),
    ("Number of ports", "Number of ports", "Number of measured ports", "value", "2"),
    ("Measure all S-parameters", "Measure all S-parameters", "Measure entire S-parameters matrix", "toggle", "on"),
    ("Export measurement results to sNp", "Export measurement results to sNp", "Save S-parameters data to Touchstone file button", "action", None),
    ("S-Parameter elements", "S-Parameter elements", "S-parameter elements to measure", "value", "[1 1]"),
    ("Workspace variable name", "Workspace variable name", "Variable name to store the measurement data in MATLAB workspace", "value", "'SparamObjOut'"),
    ("Input frequency (Hz)", "Input frequency (Hz)", "Carrier frequency of", "value", "DUT 2.1e9"),
    ("Baseband bandwidth (Hz)", "Baseband bandwidth (Hz)", "Baseband bandwidth of input signal", "value", "10e6"),
    ("Reference Impedance (Ohm)", "Reference Impedance (Ohm)", "Impedance for", "value", "S-parameter measurement 50"),
    ("Show S-Parameter spectrum", "Show S-Parameter spectrum", "View measured values of specified S-parameters over the specified frequency bandwidth", "toggle", "off"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "Internally ground and hide RF circuit terminals", "toggle", "on"),
    ("FFT Length", "FFT Length", "Number of", "value", "FFT bins 128"),
    ("Measurement Time", "Measurement Time", "Total time duration 12.8", "value", "μs"),
    ("Ratio of wait time to measurement time", "Ratio of wait time to measurement time", "Intermission between sequential measurements", "value", "0"),
    ("Ratio of Envelope to Baseband bandwidths", "Ratio of Envelope to Baseband bandwidths", "Ratio of internal solver envelope bandwidth to measured bandwidth", "value", "8"),
    ("Adjust for steady state external signals", "Adjust for steady state external signals", "Adjust for large steady state signals", "toggle", "off"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "Output carrier frequency", "value", "2.1e9"),
    ("Approximate transient as small signal", "Approximate transient as small signal", "Choose small subset of frequencies for transient small signal analysis", "toggle", "off"),
    ("Use all steady-state simulation frequencies for small signal analysis", "Use all steady-state simulation frequencies for small signal analysis", "Use all frequencies automatically chosen for full-harmonic balance nonlinear solution", "toggle", "on"),
    ("Small signal frequencies (Hz)", "Small signal frequencies (Hz)", "Frequencies that carry small signal transient", "value", "2.1e9"),
    ("Populate Frequencies", "Populate Frequencies", "Tool to choose small signal transient frequencies button", "action", None),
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
    # Use Internal Configuration block：开关量，if/else 分支
    _v = _get(values, "Use Internal Configuration block")
    if _v is None:
        parts.append("Use testbench internal configuration block = on")
    elif _on(_v):
        parts.append("Use testbench internal configuration block = on")
    else:
        parts.append("Use testbench internal configuration block = off")
    # Input power amplitude (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input power amplitude (dBm)")
    if _v in (None, ''):
        parts.append("Input power to = DUT -30")
    else:
        parts.append("Input power to = " + _one(_v))
    # Number of ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of ports")
    if _v in (None, ''):
        parts.append("Number of measured ports = 2")
    else:
        parts.append("Number of measured ports = " + _one(_v))
    # Measure all S-parameters：开关量，if/else 分支
    _v = _get(values, "Measure all S-parameters")
    if _v is None:
        parts.append("Measure entire S-parameters matrix = on")
    elif _on(_v):
        parts.append("Measure entire S-parameters matrix = on")
    else:
        parts.append("Measure entire S-parameters matrix = off")
    # Export measurement results to sNp：按钮型，只有帮助说明
    parts.append("Save S-parameters data to Touchstone file")
    # S-Parameter elements：要填值或数据，取实例值或占位符
    _v = _get(values, "S-Parameter elements")
    if _v in (None, ''):
        parts.append("S-parameter elements to measure = [1 1]")
    else:
        parts.append("S-parameter elements to measure = " + _one(_v))
    # Workspace variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Workspace variable name")
    if _v in (None, ''):
        parts.append("Variable name to store the measurement data in MATLAB workspace = 'SparamObjOut'")
    else:
        parts.append("Variable name to store the measurement data in MATLAB workspace = " + _one(_v))
    # Input frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input frequency (Hz)")
    if _v in (None, ''):
        parts.append("Carrier frequency of = DUT 2.1e9")
    else:
        parts.append("Carrier frequency of = " + _one(_v))
    # Baseband bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Baseband bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Baseband bandwidth of input signal = 10e6")
    else:
        parts.append("Baseband bandwidth of input signal = " + _one(_v))
    # Reference Impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference Impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Impedance for = S-parameter measurement 50")
    else:
        parts.append("Impedance for = " + _one(_v))
    # Show S-Parameter spectrum：开关量，if/else 分支
    _v = _get(values, "Show S-Parameter spectrum")
    if _v is None:
        parts.append("View measured values of specified S-parameters over the specified frequency bandwidth = off")
    elif _on(_v):
        parts.append("View measured values of specified S-parameters over the specified frequency bandwidth = on")
    else:
        parts.append("View measured values of specified S-parameters over the specified frequency bandwidth = off")
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("Internally ground and hide RF circuit terminals = on")
    elif _on(_v):
        parts.append("Internally ground and hide RF circuit terminals = on")
    else:
        parts.append("Internally ground and hide RF circuit terminals = off")
    # FFT Length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT Length")
    if _v in (None, ''):
        parts.append("Number of = FFT bins 128")
    else:
        parts.append("Number of = " + _one(_v))
    # Measurement Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement Time")
    if _v in (None, ''):
        parts.append("Total time duration 12.8 = μs")
    else:
        parts.append("Total time duration 12.8 = " + _one(_v))
    # Ratio of wait time to measurement time：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio of wait time to measurement time")
    if _v in (None, ''):
        parts.append("Intermission between sequential measurements = 0")
    else:
        parts.append("Intermission between sequential measurements = " + _one(_v))
    # Ratio of Envelope to Baseband bandwidths：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio of Envelope to Baseband bandwidths")
    if _v in (None, ''):
        parts.append("Ratio of internal solver envelope bandwidth to measured bandwidth = 8")
    else:
        parts.append("Ratio of internal solver envelope bandwidth to measured bandwidth = " + _one(_v))
    # Adjust for steady state external signals：开关量，if/else 分支
    _v = _get(values, "Adjust for steady state external signals")
    if _v is None:
        parts.append("Adjust for large steady state signals = off")
    elif _on(_v):
        parts.append("Adjust for large steady state signals = on")
    else:
        parts.append("Adjust for large steady state signals = off")
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("Output carrier frequency = 2.1e9")
    else:
        parts.append("Output carrier frequency = " + _one(_v))
    # Approximate transient as small signal：开关量，if/else 分支
    _v = _get(values, "Approximate transient as small signal")
    if _v is None:
        parts.append("Choose small subset of frequencies for transient small signal analysis = off")
    elif _on(_v):
        parts.append("Choose small subset of frequencies for transient small signal analysis = on")
    else:
        parts.append("Choose small subset of frequencies for transient small signal analysis = off")
    # Use all steady-state simulation frequencies for small signal analysis：开关量，if/else 分支
    _v = _get(values, "Use all steady-state simulation frequencies for small signal analysis")
    if _v is None:
        parts.append("Use all frequencies automatically chosen for full-harmonic balance nonlinear solution = on")
    elif _on(_v):
        parts.append("Use all frequencies automatically chosen for full-harmonic balance nonlinear solution = on")
    else:
        parts.append("Use all frequencies automatically chosen for full-harmonic balance nonlinear solution = off")
    # Small signal frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Small signal frequencies (Hz)")
    if _v in (None, ''):
        parts.append("Frequencies that carry small signal transient = 2.1e9")
    else:
        parts.append("Frequencies that carry small signal transient = " + _one(_v))
    # Populate Frequencies：按钮型，只有帮助说明
    parts.append("Tool to choose small signal transient frequencies")

