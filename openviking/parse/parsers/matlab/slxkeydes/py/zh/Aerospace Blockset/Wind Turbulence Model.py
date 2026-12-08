# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Environment/Wind/Dryden_Wind_Turbulence_Model_Continuous_q_r.md
"""块描述：Wind Turbulence Model（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Wind Turbulence Model"
TITLE = "Dryden Wind Turbulence Model (Continuous (+q -r))"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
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
SUMMARY = "使用 Dryden 速度谱生成连续风湍流"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Dryden Wind Turbulence Model (Continuous) 模块使用 Dryden 谱表示，通过让带限白噪声通过适当的成形滤波器，将湍流添加到航空航天模型中。此模块实现 Military Specification MIL-F-8785C、Military Handbook MIL-HDBK-1797、Military Handbook MIL-HDBK-1797B 中的数学表示。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("h", "input", "高度 scalar"),
    ("V", "input", "飞行器速度 scalar"),
    ("DCM", "input", "方向余弦矩阵 3-by-3 matrix"),
    ("V wind", "output", "湍流速度 three-element vector"),
    ("ω wind", "output", "湍流角速率 three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "风速单位 Metric", "choice", "(MKS)"),
    ("Specification", "Specification", "军用参考标准", "choice", "MIL-F-8785C"),
    ("Model type", "Model type", "湍流模型 Continuous Dryden", "value", "(+q -r)"),
    ("Wind speed at 6 m defines the low altitude intensity", "Wind speed at 6 m defines the low altitude intensity", "实测风速", "value", "15"),
    ("Wind direction at 6 m (degrees clockwise from north)", "Wind direction at 6 m (degrees clockwise from north)", "实测风向", "value", "0"),
    ("Probability of exceedance of high-altitude intensity", "Probability of exceedance of high-altitude intensity", "湍流强度 10^-2 -", "value", "Light"),
    ("Scale length at medium/high altitudes (m)", "Scale length at medium/high altitudes (m)", "湍流尺度长度", "value", "533.4"),
    ("Wingspan", "Wingspan", "翼展", "value", "10"),
    ("Band limited noise sample time (seconds)", "Band limited noise sample time (seconds)", "噪声采样时间", "value", "0.1"),
    ("Random noise seeds", "Random noise seeds", "噪声种子", "value", "[ug vg wg pg] [23341 23342 23343 23344]"),
    ("Turbulence on", "Turbulence on", "湍流信号", "toggle", "on"),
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
        parts.append("风速单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("风速单位 Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("风速单位 Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("风速单位 Metric = English (Velocity in kts)")
    else:
        parts.append("风速单位 Metric = " + _one(_v))
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("军用参考标准 = MIL-F-8785C")
    elif _same(_v, "MIL-F-8785C"):
        parts.append("军用参考标准 = MIL-F-8785C")
    elif _same(_v, "MIL-HDBK-1797"):
        parts.append("军用参考标准 = MIL-HDBK-1797")
    elif _same(_v, "MIL-HDBK-1797B"):
        parts.append("军用参考标准 = MIL-HDBK-1797B")
    else:
        parts.append("军用参考标准 = " + _one(_v))
    # Model type：要填值或数据，取实例值或占位符
    _v = _get(values, "Model type")
    if _v in (None, ''):
        parts.append("湍流模型 Continuous Dryden = (+q -r)")
    else:
        parts.append("湍流模型 Continuous Dryden = " + _one(_v))
    # Wind speed at 6 m defines the low altitude intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Wind speed at 6 m defines the low altitude intensity")
    if _v in (None, ''):
        parts.append("实测风速 = 15")
    else:
        parts.append("实测风速 = " + _one(_v))
    # Wind direction at 6 m (degrees clockwise from north)：要填值或数据，取实例值或占位符
    _v = _get(values, "Wind direction at 6 m (degrees clockwise from north)")
    if _v in (None, ''):
        parts.append("实测风向 = 0")
    else:
        parts.append("实测风向 = " + _one(_v))
    # Probability of exceedance of high-altitude intensity：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of exceedance of high-altitude intensity")
    if _v in (None, ''):
        parts.append("湍流强度 10^-2 - = Light")
    else:
        parts.append("湍流强度 10^-2 - = " + _one(_v))
    # Scale length at medium/high altitudes (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale length at medium/high altitudes (m)")
    if _v in (None, ''):
        parts.append("湍流尺度长度 = 533.4")
    else:
        parts.append("湍流尺度长度 = " + _one(_v))
    # Wingspan：要填值或数据，取实例值或占位符
    _v = _get(values, "Wingspan")
    if _v in (None, ''):
        parts.append("翼展 = 10")
    else:
        parts.append("翼展 = " + _one(_v))
    # Band limited noise sample time (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Band limited noise sample time (seconds)")
    if _v in (None, ''):
        parts.append("噪声采样时间 = 0.1")
    else:
        parts.append("噪声采样时间 = " + _one(_v))
    # Random noise seeds：要填值或数据，取实例值或占位符
    _v = _get(values, "Random noise seeds")
    if _v in (None, ''):
        parts.append("噪声种子 = [ug vg wg pg] [23341 23342 23343 23344]")
    else:
        parts.append("噪声种子 = " + _one(_v))
    # Turbulence on：开关量，if/else 分支
    _v = _get(values, "Turbulence on")
    if _v is None:
        parts.append("湍流信号 = 开")
    elif _on(_v):
        parts.append("湍流信号 = 开")
    else:
        parts.append("湍流信号 = 关")

