# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Adaptive Control/Extremum_Seeking_Control.md
"""块描述：Extremum Seeking Controller（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Extremum Seeking Controller"
TITLE = "Extremum Seeking Control"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Adaptive Control/Extremum_Seeking_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute controller parameters in real time by maximizing objective function"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Extremum Seeking Control block tunes controller parameters to maximize an objective function."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("J", "input", "Objective function scalar"),
    ("theta", "output", "Perturbed parameters scalar | vector"),
    ("theta_hat", "output", "Estimated parameters scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time Domain", "Time Domain", "Filter and integrator time domain", "choice", "Continuous time"),
    ("Sample time", "Sample time", "Discrete-time filter and integrator sample time", "value", "0.1"),
    ("Integrator method", "Integrator method", "Discrete-time integration method Forward", "choice", "Euler"),
    ("Number of parameters", "Number of parameters", "Number of parameters", "value", "1"),
    ("Initial condition x0", "Initial condition x0", "Initial parameter values", "value", "0"),
    ("Forcing frequency omega (rad/s)", "Forcing frequency omega (rad/s)", "Forcing frequency", "value", "1"),
    ("Learning rate k", "Learning rate k", "Parameter update rate", "value", "1"),
    ("Demodulation amplitude a", "Demodulation amplitude a", "Demodulation signal amplitude", "value", "1"),
    ("Demodulation phase phi_1 (rad)", "Demodulation phase phi_1 (rad)", "Demodulation signal phase", "value", "0"),
    ("Modulation amplitude b", "Modulation amplitude b", "Modulation signal amplitude", "value", "0.1"),
    ("Modulation phase phi_2 (rad)", "Modulation phase phi_2 (rad)", "Modulation signal phase", "value", "0"),
    ("Enable HPF", "Enable HPF", "Enable high-pass filtering of objective function signal", "toggle", "off"),
    ("HPF frequency omega_h (rad/s)", "HPF frequency omega_h (rad/s)", "High-pass filter cutoff frequency", "value", "1"),
    ("Enable LPF", "Enable LPF", "Enable low-pass filtering of demodulated signal", "toggle", "off"),
    ("LPF frequency omega_l (rad/s)", "LPF frequency omega_l (rad/s)", "Low-pass filter cutoff frequency ω l", "value", "1"),
    ("Output estimated parameters", "Output estimated parameters", "Add estimated parameters output port", "toggle", "off"),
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
    # Time Domain：选择量，按文档取值分支
    _v = _get(values, "Time Domain")
    if _v is None:
        parts.append("Filter and integrator time domain = Continuous time")
    elif _same(_v, "Continuous time"):
        parts.append("Filter and integrator time domain = Continuous time")
    elif _same(_v, "Discrete time"):
        parts.append("Filter and integrator time domain = Discrete time")
    else:
        parts.append("Filter and integrator time domain = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Discrete-time filter and integrator sample time = 0.1")
    else:
        parts.append("Discrete-time filter and integrator sample time = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("Discrete-time integration method Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Discrete-time integration method Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Discrete-time integration method Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Discrete-time integration method Forward = Trapezoidal")
    else:
        parts.append("Discrete-time integration method Forward = " + _one(_v))
    # Number of parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of parameters")
    if _v in (None, ''):
        parts.append("Number of parameters = 1")
    else:
        parts.append("Number of parameters = " + _one(_v))
    # Initial condition x0：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition x0")
    if _v in (None, ''):
        parts.append("Initial parameter values = 0")
    else:
        parts.append("Initial parameter values = " + _one(_v))
    # Forcing frequency omega (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Forcing frequency omega (rad/s)")
    if _v in (None, ''):
        parts.append("Forcing frequency = 1")
    else:
        parts.append("Forcing frequency = " + _one(_v))
    # Learning rate k：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate k")
    if _v in (None, ''):
        parts.append("Parameter update rate = 1")
    else:
        parts.append("Parameter update rate = " + _one(_v))
    # Demodulation amplitude a：要填值或数据，取实例值或占位符
    _v = _get(values, "Demodulation amplitude a")
    if _v in (None, ''):
        parts.append("Demodulation signal amplitude = 1")
    else:
        parts.append("Demodulation signal amplitude = " + _one(_v))
    # Demodulation phase phi_1 (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demodulation phase phi_1 (rad)")
    if _v in (None, ''):
        parts.append("Demodulation signal phase = 0")
    else:
        parts.append("Demodulation signal phase = " + _one(_v))
    # Modulation amplitude b：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation amplitude b")
    if _v in (None, ''):
        parts.append("Modulation signal amplitude = 0.1")
    else:
        parts.append("Modulation signal amplitude = " + _one(_v))
    # Modulation phase phi_2 (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation phase phi_2 (rad)")
    if _v in (None, ''):
        parts.append("Modulation signal phase = 0")
    else:
        parts.append("Modulation signal phase = " + _one(_v))
    # Enable HPF：开关量，if/else 分支
    _v = _get(values, "Enable HPF")
    if _v is None:
        parts.append("Enable high-pass filtering of objective function signal = off")
    elif _on(_v):
        parts.append("Enable high-pass filtering of objective function signal = on")
    else:
        parts.append("Enable high-pass filtering of objective function signal = off")
    # HPF frequency omega_h (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "HPF frequency omega_h (rad/s)")
    if _v in (None, ''):
        parts.append("High-pass filter cutoff frequency = 1")
    else:
        parts.append("High-pass filter cutoff frequency = " + _one(_v))
    # Enable LPF：开关量，if/else 分支
    _v = _get(values, "Enable LPF")
    if _v is None:
        parts.append("Enable low-pass filtering of demodulated signal = off")
    elif _on(_v):
        parts.append("Enable low-pass filtering of demodulated signal = on")
    else:
        parts.append("Enable low-pass filtering of demodulated signal = off")
    # LPF frequency omega_l (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "LPF frequency omega_l (rad/s)")
    if _v in (None, ''):
        parts.append("Low-pass filter cutoff frequency ω l = 1")
    else:
        parts.append("Low-pass filter cutoff frequency ω l = " + _one(_v))
    # Output estimated parameters：开关量，if/else 分支
    _v = _get(values, "Output estimated parameters")
    if _v is None:
        parts.append("Add estimated parameters output port = off")
    elif _on(_v):
        parts.append("Add estimated parameters output port = on")
    else:
        parts.append("Add estimated parameters output port = off")

