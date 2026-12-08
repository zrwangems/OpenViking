# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Continuous_q_r.md
"""块描述：Wind Turbulence Model（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Wind Turbulence Model"
TITLE = "Dryden Wind Turbulence Model (Continuous (+q -r))"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Continuous_q_r.md",
    "Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Continuous_q_r_2.md",
    "Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Continuous_q_r_3.md",
    "Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Discrete_q_r.md",
    "Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Discrete_q_r_2.md",
    "Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Discrete_q_r_3.md",
    "Aerospace Blockset/Environment/Wind/Von_Karman_Wind_Turbulence_Model_Continuous_q_r.md",
    "Aerospace Blockset/Environment/Wind/Von_Karman_Wind_Turbulence_Model_Continuous_q_r_2.md",
    "Aerospace Blockset/Environment/Wind/Von_Karman_Wind_Turbulence_Model_Continuous_q_r_3.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate continuous wind turbulence with Dryden velocity spectra"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Dryden Wind Turbulence Model (Continuous) block uses the Dryden spectral representation to add turbulence to the aerospace model by passing band-limited white noise through appropriate forming filters."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("h", "input", "Altitude scalar"),
    ("V", "input", "Aircraft speed scalar"),
    ("DCM", "input", "Direction cosine matrix 3-by-3 matrix"),
    ("V wind", "output", "Turbulence velocities three-element vector"),
    ("ω wind", "output", "Turbulence angular rates three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Wind speed units Metric", "choice", "(MKS)"),
    ("Specification", "Specification", "Military reference", "choice", "MIL-F-8785C"),
    ("Model type", "Model type", "Turbulence model Continuous Dryden", "value", "(+q -r)"),
    ("Wind speed at 6 m defines the low altitude intensity", "Wind speed at 6 m defines the low altitude intensity", "Measured wind speed", "value", "15"),
    ("Wind direction at 6 m (degrees clockwise from north)", "Wind direction at 6 m (degrees clockwise from north)", "Measured wind direction", "value", "0"),
    ("Probability of exceedance of high-altitude intensity", "Probability of exceedance of high-altitude intensity", "Turbulence intensity 10^-2 -", "value", "Light"),
    ("Scale length at medium/high altitudes (m)", "Scale length at medium/high altitudes (m)", "Turbulence scale length", "value", "533.4"),
    ("Wingspan", "Wingspan", "Wingspan", "value", "10"),
    ("Band limited noise sample time (seconds)", "Band limited noise sample time (seconds)", "Noise sample time", "value", "0.1"),
    ("Random noise seeds", "Random noise seeds", "Noise seeds", "value", "[ug vg wg pg] [23341 23342 23343 23344]"),
    ("Turbulence on", "Turbulence on", "Turbulence signals", "toggle", "on"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Wind speed units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Wind speed units Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("Wind speed units Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("Wind speed units Metric = English (Velocity in kts)")
    else:
        parts.append("Wind speed units Metric = " + _one(_v))
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("Military reference = MIL-F-8785C")
    elif _same(_v, "MIL-F-8785C"):
        parts.append("Military reference = MIL-F-8785C")
    elif _same(_v, "MIL-HDBK-1797"):
        parts.append("Military reference = MIL-HDBK-1797")
    elif _same(_v, "MIL-HDBK-1797B"):
        parts.append("Military reference = MIL-HDBK-1797B")
    else:
        parts.append("Military reference = " + _one(_v))
    # Model type：要填值或数据，取实例值或占位符
    _v = _get(values, "Model type")
    if _v in (None, ''):
        parts.append("Turbulence model Continuous Dryden = (+q -r)")
    else:
        parts.append("Turbulence model Continuous Dryden = " + _one(_v))
    # Wind speed at 6 m defines the low altitude intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Wind speed at 6 m defines the low altitude intensity")
    if _v in (None, ''):
        parts.append("Measured wind speed = 15")
    else:
        parts.append("Measured wind speed = " + _one(_v))
    # Wind direction at 6 m (degrees clockwise from north)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wind direction at 6 m (degrees clockwise from north)")
    if _v in (None, ''):
        parts.append("Measured wind direction = 0")
    else:
        parts.append("Measured wind direction = " + _one(_v))
    # Probability of exceedance of high-altitude intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of exceedance of high-altitude intensity")
    if _v in (None, ''):
        parts.append("Turbulence intensity 10^-2 - = Light")
    else:
        parts.append("Turbulence intensity 10^-2 - = " + _one(_v))
    # Scale length at medium/high altitudes (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale length at medium/high altitudes (m)")
    if _v in (None, ''):
        parts.append("Turbulence scale length = 533.4")
    else:
        parts.append("Turbulence scale length = " + _one(_v))
    # Wingspan：要填值或数据，取实例值或占位符
    _v = _get(values, "Wingspan")
    if _v in (None, ''):
        parts.append("Wingspan = 10")
    else:
        parts.append("Wingspan = " + _one(_v))
    # Band limited noise sample time (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Band limited noise sample time (seconds)")
    if _v in (None, ''):
        parts.append("Noise sample time = 0.1")
    else:
        parts.append("Noise sample time = " + _one(_v))
    # Random noise seeds：要填值或数据，取实例值或占位符
    _v = _get(values, "Random noise seeds")
    if _v in (None, ''):
        parts.append("Noise seeds = [ug vg wg pg] [23341 23342 23343 23344]")
    else:
        parts.append("Noise seeds = " + _one(_v))
    # Turbulence on：开关量，if/else 分支
    _v = _get(values, "Turbulence on")
    if _v is None:
        parts.append("Turbulence signals = on")
    elif _on(_v):
        parts.append("Turbulence signals = on")
    else:
        parts.append("Turbulence signals = off")

