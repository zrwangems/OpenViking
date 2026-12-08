# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Direction of Arrival/TOA_Estimator.md
"""块描述：phased.internal.SimulinkTOAEstimator（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkTOAEstimator"
TITLE = "TOA Estimator"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Direction of Arrival/TOA_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate time of arrival, time-difference of arrival, and position"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The TOA Estimator block Simulink® estimates time-of-arrival (TOA) or time-difference of arrival (TDOA) at multiple devices."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Channel estimation matrices N -by- M complex-valued matrix | N -by- M -by- L complex-valued array | 1-by- L cell array"),
    ("FreqSpacing", "input", "Frequency spacings of channel estimates 900000"),
    ("DelayOffset", "input", "Known delay offset scalar | real-valued 1-by- L vector"),
    ("NPow", "input", "Gaussian white noise power scalar | positive real-valued 1-by- L vector"),
    ("AnchorPos", "input", "Anchor positions Q -by- L real-valued matrix"),
    ("Y", "output", "TOA and TDOA estimation results 1-by- L real-valued vector | 1-by-( L -1) real-valued vector"),
    ("Var", "output", "Measurement variance 1-by- L vector | 1-by-( L -1) vector"),
    ("TgtPosEst", "output", "Target position estimate real-valued Q -by-1 vector"),
    ("TgtPosCov", "output", "Target position covariance estimates Q -by- Q real positive semi-definite symmetric matrix"),
    ("TOAResp", "output", "FFT-based TOA response P -by- M -by- L matrix | 1-by- L cell array"),
    ("TOAGrid", "output", "TOA grid P -by- L matrix | 1-by- L cell array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("TOA/TDOA measurement", "TOA/TDOA measurement", "Measurement type", "choice", "TOA"),
    ("TOA spectrum analysis method", "TOA spectrum analysis method", "Spectrum analysis method", "choice", "FFT"),
    ("Enable known delay offset input", "Enable known delay offset input", "Enable input of delay offsets", "choice", "0"),
    ("Output variance of TOA/TDOA estimates", "Output variance of TOA/TDOA estimates", "Enable output variance of", "choice", "TOA/TDOA estimates 0"),
    ("Output FFT-based TOA response", "Output FFT-based TOA response", "Enable output of FFT-based", "choice", "TOA response 0"),
    ("Enable forward-backward averaging", "Enable forward-backward averaging", "Enable forward-backward averaging", "choice", "0"),
    ("Spatial smoothing", "Spatial smoothing", "Spatial smoothing parameter", "value", "0"),
    ("Output estimated target position", "Output estimated target position", "Enable output of estimated target position", "choice", "0"),
    ("Source of noise power", "Source of noise power", "Source of noise power", "choice", "Property"),
    ("Noise power (W)", "Noise power (W)", "Gaussian white noise power positive", "value", None),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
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
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # TOA/TDOA measurement：选择量，按文档取值分支
    _v = _get(values, "TOA/TDOA measurement")
    if _v is None:
        parts.append("Measurement type = TOA")
    elif _same(_v, "TOA"):
        parts.append("Measurement type = TOA")
    elif _same(_v, "TDOA"):
        parts.append("Measurement type = TDOA")
    else:
        parts.append("Measurement type = " + _one(_v))
    # TOA spectrum analysis method：选择量，按文档取值分支
    _v = _get(values, "TOA spectrum analysis method")
    if _v is None:
        parts.append("Spectrum analysis method = FFT")
    elif _same(_v, "FFT"):
        parts.append("Spectrum analysis method = FFT")
    elif _same(_v, "MUSIC"):
        parts.append("Spectrum analysis method = MUSIC")
    else:
        parts.append("Spectrum analysis method = " + _one(_v))
    # Enable known delay offset input：选择量，按文档取值分支
    _v = _get(values, "Enable known delay offset input")
    if _v is None:
        parts.append("Enable input of delay offsets = 0")
    elif _same(_v, "0"):
        parts.append("Enable input of delay offsets = 0")
    elif _same(_v, "1"):
        parts.append("Enable input of delay offsets = 1")
    else:
        parts.append("Enable input of delay offsets = " + _one(_v))
    # Output variance of TOA/TDOA estimates：选择量，按文档取值分支
    _v = _get(values, "Output variance of TOA/TDOA estimates")
    if _v is None:
        parts.append("Enable output variance of = TOA/TDOA estimates 0")
    elif _same(_v, "TOA/TDOA estimates 0"):
        parts.append("Enable output variance of = TOA/TDOA estimates 0")
    elif _same(_v, "1"):
        parts.append("Enable output variance of = 1")
    else:
        parts.append("Enable output variance of = " + _one(_v))
    # Output FFT-based TOA response：选择量，按文档取值分支
    _v = _get(values, "Output FFT-based TOA response")
    if _v is None:
        parts.append("Enable output of FFT-based = TOA response 0")
    elif _same(_v, "TOA response 0"):
        parts.append("Enable output of FFT-based = TOA response 0")
    elif _same(_v, "1"):
        parts.append("Enable output of FFT-based = 1")
    else:
        parts.append("Enable output of FFT-based = " + _one(_v))
    # Enable forward-backward averaging：选择量，按文档取值分支
    _v = _get(values, "Enable forward-backward averaging")
    if _v is None:
        parts.append("Enable forward-backward averaging = 0")
    elif _same(_v, "0"):
        parts.append("Enable forward-backward averaging = 0")
    elif _same(_v, "1"):
        parts.append("Enable forward-backward averaging = 1")
    else:
        parts.append("Enable forward-backward averaging = " + _one(_v))
    # Spatial smoothing：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial smoothing")
    if _v in (None, ''):
        parts.append("Spatial smoothing parameter = 0")
    else:
        parts.append("Spatial smoothing parameter = " + _one(_v))
    # Output estimated target position：选择量，按文档取值分支
    _v = _get(values, "Output estimated target position")
    if _v is None:
        parts.append("Enable output of estimated target position = 0")
    elif _same(_v, "0"):
        parts.append("Enable output of estimated target position = 0")
    elif _same(_v, "1"):
        parts.append("Enable output of estimated target position = 1")
    else:
        parts.append("Enable output of estimated target position = " + _one(_v))
    # Source of noise power：选择量，按文档取值分支
    _v = _get(values, "Source of noise power")
    if _v is None:
        parts.append("Source of noise power = Property")
    elif _same(_v, "Property"):
        parts.append("Source of noise power = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of noise power = Input port")
    else:
        parts.append("Source of noise power = " + _one(_v))
    # Noise power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise power (W)")
    if _v not in (None, ''):
        parts.append("Gaussian white noise power positive = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))

