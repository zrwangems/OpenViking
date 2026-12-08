# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Direction of Arrival/TDOA_Estimator.md
"""块描述：phased.internal.SimulinkTDOAEstimator（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkTDOAEstimator"
TITLE = "TDOA Estimator"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Direction of Arrival/TDOA_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计到达时间差"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "估计从有源设备到多个无源锚点的信号 TDOA。TDOA 基于不同锚点处的时域接收信号进行估计。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "输入数据 N -by- M -by- L complex-valued array"),
    ("DelayOffset", "input", "延迟偏移（秒） scalar | 1-by- L real-valued vector"),
    ("Npow", "input", "输入噪声功率 (W) positive scalar | 1-by- L vector of positive values"),
    ("Y", "output", "TDOA 估计值（秒） K -by-( L -1) real-valued matrix"),
    ("Var", "output", "估计的 TDOA 方差 1-by-( L -1) positive-value vector"),
    ("TDOAResp", "output", "TDOA 响应 P -by- M -by-( L -1) MATLAB ® array"),
    ("TDOAGrid", "output", "TDOA 网格 real-valued P -by-( L -1) matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Inherit sample rate", "Inherit sample rate", "从上游模块继承采样率", "toggle", "on"),
    ("Signal sample rate (Hz)", "Signal sample rate (Hz)", "信号采样率", "value", "1000000"),
    ("Maximum number of TDOA estimates", "Maximum number of TDOA estimates", "TDOA 估计值的最大数量", "value", "TDOA estimates 1"),
    ("Enable known delay offset input", "Enable known delay offset input", "启用已知延迟偏移输入 false", "choice", "(0)"),
    ("Output variance of TDOA Estimates", "Output variance of TDOA Estimates", "输出 TDOA 估计值的方差 false", "choice", "(0)"),
    ("Output TDOA response and TDOA grid", "Output TDOA response and TDOA grid", "输出 TDOA 响应和 TDOA 网格 false", "choice", "(0)"),
    ("Source of noise power", "Source of noise power", "噪声功率源", "choice", "Property"),
    ("Noise power (W)", "Noise power (W)", "噪声功率", "value", "1"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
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
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("从上游模块继承采样率 = 开")
    elif _on(_v):
        parts.append("从上游模块继承采样率 = 开")
    else:
        parts.append("从上游模块继承采样率 = 关")
    # Signal sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal sample rate (Hz)")
    if _v in (None, ''):
        parts.append("信号采样率 = 1000000")
    else:
        parts.append("信号采样率 = " + _one(_v))
    # Maximum number of TDOA estimates：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of TDOA estimates")
    if _v in (None, ''):
        parts.append("TDOA 估计值的最大数量 = 1")
    else:
        parts.append("TDOA 估计值的最大数量 = " + _one(_v))
    # Enable known delay offset input：选择量，按文档取值分支
    _v = _get(values, "Enable known delay offset input")
    if _v is None:
        parts.append("启用已知延迟偏移输入 false = (0)")
    elif _same(_v, "(0)"):
        parts.append("启用已知延迟偏移输入 false = (0)")
    elif _same(_v, "true (1)"):
        parts.append("启用已知延迟偏移输入 false = true (1)")
    else:
        parts.append("启用已知延迟偏移输入 false = " + _one(_v))
    # Output variance of TDOA Estimates：选择量，按文档取值分支
    _v = _get(values, "Output variance of TDOA Estimates")
    if _v is None:
        parts.append("输出 TDOA 估计值的方差 false = (0)")
    elif _same(_v, "(0)"):
        parts.append("输出 TDOA 估计值的方差 false = (0)")
    elif _same(_v, "true (1)"):
        parts.append("输出 TDOA 估计值的方差 false = true (1)")
    else:
        parts.append("输出 TDOA 估计值的方差 false = " + _one(_v))
    # Output TDOA response and TDOA grid：选择量，按文档取值分支
    _v = _get(values, "Output TDOA response and TDOA grid")
    if _v is None:
        parts.append("输出 TDOA 响应和 TDOA 网格 false = (0)")
    elif _same(_v, "(0)"):
        parts.append("输出 TDOA 响应和 TDOA 网格 false = (0)")
    elif _same(_v, "true (1)"):
        parts.append("输出 TDOA 响应和 TDOA 网格 false = true (1)")
    else:
        parts.append("输出 TDOA 响应和 TDOA 网格 false = " + _one(_v))
    # Source of noise power：选择量，按文档取值分支
    _v = _get(values, "Source of noise power")
    if _v is None:
        parts.append("噪声功率源 = Property")
    elif _same(_v, "Property"):
        parts.append("噪声功率源 = Property")
    elif _same(_v, "Input port"):
        parts.append("噪声功率源 = Input port")
    else:
        parts.append("噪声功率源 = " + _one(_v))
    # Noise power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise power (W)")
    if _v in (None, ''):
        parts.append("噪声功率 = 1")
    else:
        parts.append("噪声功率 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))

