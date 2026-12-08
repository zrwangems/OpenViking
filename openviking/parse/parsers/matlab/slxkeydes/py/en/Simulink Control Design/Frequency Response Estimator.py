# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Frequency Response Estimation/Frequency_Response_Estimator.md
"""块描述：Frequency Response Estimator（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Frequency Response Estimator"
TITLE = "Frequency Response Estimator"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Frequency Response Estimation/Frequency_Response_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate plant frequency responses during simulation or in real time"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Frequency Response Estimator block to perform experiment-based estimation in real time with a physical plant or in a Simulink® model during simulation."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Plant input before perturbation scalar"),
    ("y", "input", "Plant output scalar"),
    ("start/stop", "input", "Start and stop the estimation experiment scalar"),
    ("w", "input", "Frequencies for estimation experiment vector"),
    ("amp", "input", "Perturbation amplitudes scalar | vector"),
    ("u + Δu", "output", "Perturbed plant input scalar"),
    ("Δu", "output", "Plant input perturbation scalar"),
    ("data", "output", "Experiment data bus"),
    ("frd", "output", "Estimated frequency responses vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time (Ts)", "Sample time (Ts)", "Experiment sample time", "value", "0.1"),
    ("Output Signal Configuration", "Output Signal Configuration", "Provide control signal plus perturbation or perturbation only control action +", "choice", "perturbation"),
    ("Data Type", "Data Type", "Floating point precision", "choice", "double"),
    ("Excitation signal source", "Excitation signal source", "Excitation signal source", "choice", "Block parameters"),
    ("Frequencies", "Frequencies", "Frequencies for estimation", "value", "[0.5 1 2]"),
    ("Frequency units", "Frequency units", "Frequency units", "choice", "rad/s"),
    ("Amplitudes", "Amplitudes", "Amplitudes of injected perturbations", "value", "1"),
    ("Number of frequencies in the excitation signal", "Number of frequencies in the excitation signal", "Number of externally supplied frequencies", "value", "3"),
    ("Experiment mode", "Experiment mode", "Experiment mode", "choice", "Sinestream"),
    ("Number of settling periods", "Number of settling periods", "Number of periods to wait for settling of transients", "value", "2"),
    ("Number of estimation periods", "Number of estimation periods", "Number of periods after settling to use for estimation", "value", "4"),
    ("Number of periods of the lowest frequency used for estimation", "Number of periods of the lowest frequency used for estimation", "Duration of data-collection window", "value", "3"),
    ("Number of periods", "Number of periods", "Number of periods in", "value", "PRBS signal 1"),
    ("Signal order", "Signal order", "PRBS signal order", "value", "12"),
    ("Use Auto-Generated Value", "Use Auto-Generated Value", "Set PRBS signal parameters automatically", "toggle", "off"),
    ("Estimation mode", "Estimation mode", "Whether block performs estimation or only collects response data", "choice", "Online"),
    ("Display Bode plot", "Display Bode plot", "Plot estimated frequency response", "toggle", "off"),
    ("Baseline plant model", "Baseline plant model", "Baseline model for Bode plot", "value", "[]"),
    ("Refresh plot every N*Ts seconds where N is", "Refresh plot every N*Ts seconds where N is", "How often to update", "value", "Bode plot 100"),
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
    # Sample time (Ts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (Ts)")
    if _v in (None, ''):
        parts.append("Experiment sample time = 0.1")
    else:
        parts.append("Experiment sample time = " + _one(_v))
    # Output Signal Configuration：选择量，按文档取值分支
    _v = _get(values, "Output Signal Configuration")
    if _v is None:
        parts.append("Provide control signal plus perturbation or perturbation only control action + = perturbation")
    elif _same(_v, "perturbation"):
        parts.append("Provide control signal plus perturbation or perturbation only control action + = perturbation")
    elif _same(_v, "perturbation only"):
        parts.append("Provide control signal plus perturbation or perturbation only control action + = perturbation only")
    else:
        parts.append("Provide control signal plus perturbation or perturbation only control action + = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("Floating point precision = double")
    elif _same(_v, "double"):
        parts.append("Floating point precision = double")
    elif _same(_v, "single"):
        parts.append("Floating point precision = single")
    else:
        parts.append("Floating point precision = " + _one(_v))
    # Excitation signal source：选择量，按文档取值分支
    _v = _get(values, "Excitation signal source")
    if _v is None:
        parts.append("Excitation signal source = Block parameters")
    elif _same(_v, "Block parameters"):
        parts.append("Excitation signal source = Block parameters")
    elif _same(_v, "External ports"):
        parts.append("Excitation signal source = External ports")
    else:
        parts.append("Excitation signal source = " + _one(_v))
    # Frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies")
    if _v in (None, ''):
        parts.append("Frequencies for estimation = [0.5 1 2]")
    else:
        parts.append("Frequencies for estimation = " + _one(_v))
    # Frequency units：选择量，按文档取值分支
    _v = _get(values, "Frequency units")
    if _v is None:
        parts.append("Frequency units = rad/s")
    elif _same(_v, "rad/s"):
        parts.append("Frequency units = rad/s")
    elif _same(_v, "Hz"):
        parts.append("Frequency units = Hz")
    else:
        parts.append("Frequency units = " + _one(_v))
    # Amplitudes：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitudes")
    if _v in (None, ''):
        parts.append("Amplitudes of injected perturbations = 1")
    else:
        parts.append("Amplitudes of injected perturbations = " + _one(_v))
    # Number of frequencies in the excitation signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of frequencies in the excitation signal")
    if _v in (None, ''):
        parts.append("Number of externally supplied frequencies = 3")
    else:
        parts.append("Number of externally supplied frequencies = " + _one(_v))
    # Experiment mode：选择量，按文档取值分支
    _v = _get(values, "Experiment mode")
    if _v is None:
        parts.append("Experiment mode = Sinestream")
    elif _same(_v, "Sinestream"):
        parts.append("Experiment mode = Sinestream")
    elif _same(_v, "Superposition"):
        parts.append("Experiment mode = Superposition")
    elif _same(_v, "PRBS (since R2023a)"):
        parts.append("Experiment mode = PRBS (since R2023a)")
    else:
        parts.append("Experiment mode = " + _one(_v))
    # Number of settling periods：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of settling periods")
    if _v in (None, ''):
        parts.append("Number of periods to wait for settling of transients = 2")
    else:
        parts.append("Number of periods to wait for settling of transients = " + _one(_v))
    # Number of estimation periods：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of estimation periods")
    if _v in (None, ''):
        parts.append("Number of periods after settling to use for estimation = 4")
    else:
        parts.append("Number of periods after settling to use for estimation = " + _one(_v))
    # Number of periods of the lowest frequency used for estimation：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of periods of the lowest frequency used for estimation")
    if _v in (None, ''):
        parts.append("Duration of data-collection window = 3")
    else:
        parts.append("Duration of data-collection window = " + _one(_v))
    # Number of periods：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of periods")
    if _v in (None, ''):
        parts.append("Number of periods in = PRBS signal 1")
    else:
        parts.append("Number of periods in = " + _one(_v))
    # Signal order：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal order")
    if _v in (None, ''):
        parts.append("PRBS signal order = 12")
    else:
        parts.append("PRBS signal order = " + _one(_v))
    # Use Auto-Generated Value：开关量，if/else 分支
    _v = _get(values, "Use Auto-Generated Value")
    if _v is None:
        parts.append("Set PRBS signal parameters automatically = off")
    elif _on(_v):
        parts.append("Set PRBS signal parameters automatically = on")
    else:
        parts.append("Set PRBS signal parameters automatically = off")
    # Estimation mode：选择量，按文档取值分支
    _v = _get(values, "Estimation mode")
    if _v is None:
        parts.append("Whether block performs estimation or only collects response data = Online")
    elif _same(_v, "Online"):
        parts.append("Whether block performs estimation or only collects response data = Online")
    elif _same(_v, "Offline"):
        parts.append("Whether block performs estimation or only collects response data = Offline")
    else:
        parts.append("Whether block performs estimation or only collects response data = " + _one(_v))
    # Display Bode plot：开关量，if/else 分支
    _v = _get(values, "Display Bode plot")
    if _v is None:
        parts.append("Plot estimated frequency response = off")
    elif _on(_v):
        parts.append("Plot estimated frequency response = on")
    else:
        parts.append("Plot estimated frequency response = off")
    # Baseline plant model：要填值或数据，取实例值或占位符
    _v = _get(values, "Baseline plant model")
    if _v in (None, ''):
        parts.append("Baseline model for Bode plot = []")
    else:
        parts.append("Baseline model for Bode plot = " + _one(_v))
    # Refresh plot every N*Ts seconds where N is：要填值或数据，取实例值或占位符
    _v = _get(values, "Refresh plot every N*Ts seconds where N is")
    if _v in (None, ''):
        parts.append("How often to update = Bode plot 100")
    else:
        parts.append("How often to update = " + _one(_v))

