# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Observers/Luenberger_Observer.md
"""块描述：Luenberger Observer（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Luenberger Observer"
TITLE = "Luenberger Observer"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Observers/Luenberger_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time Luenberger observer"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Luenberger Observer block implements a discrete time Luenberger observer. Use this block to estimate the states of an observable system using: The discrete inputs and outputs of the system、A discrete state-space representation of the sy…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Control input vector"),
    ("y", "input", "System output vector"),
    ("xhat", "output", "State estimate vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("State-space parameterization", "State-space parameterization", "State-space parameterization", "choice", "Discrete-time"),
    ("Discrete A matrix", "Discrete A matrix", "A matrix in discrete time", "value", "1"),
    ("Discrete B matrix", "Discrete B matrix", "B matrix in discrete time", "value", "1"),
    ("Discrete C matrix", "Discrete C matrix", "C matrix in discrete time", "value", "1"),
    ("Discrete D matrix", "Discrete D matrix", "D matrix in discrete time", "value", "1"),
    ("Continuous A matrix", "Continuous A matrix", "A matrix in continuous time", "value", "1"),
    ("Continuous B matrix", "Continuous B matrix", "B matrix in continuous time", "value", "1"),
    ("Continuous C matrix", "Continuous C matrix", "C matrix in continuous time", "value", "1"),
    ("Continuous D matrix", "Continuous D matrix", "D matrix in continuous time", "value", "1"),
    ("Observer design", "Observer design", "State-space parameterization", "choice", "Desired eigenvalues"),
    ("Observer gain", "Observer gain", "Observer gain", "value", "1"),
    ("Desired eigenvalues", "Desired eigenvalues", "Observer eigenvalues", "value", "0"),
    ("Initial conditions", "Initial conditions", "Initial conditions", "value", "0"),
    ("Discretization sample time", "Discretization sample time", "Discretization sample time", "value", "0.1"),
    ("Sample time", "Sample time", "Sample time", "value", "0.1"),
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
    # State-space parameterization：选择量，按文档取值分支
    _v = _get(values, "State-space parameterization")
    if _v is None:
        parts.append("State-space parameterization = Discrete-time")
    elif _same(_v, "Discrete-time"):
        parts.append("State-space parameterization = Discrete-time")
    elif _same(_v, "Continuous-time"):
        parts.append("State-space parameterization = Continuous-time")
    else:
        parts.append("State-space parameterization = " + _one(_v))
    # Discrete A matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete A matrix")
    if _v in (None, ''):
        parts.append("A matrix in discrete time = 1")
    else:
        parts.append("A matrix in discrete time = " + _one(_v))
    # Discrete B matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete B matrix")
    if _v in (None, ''):
        parts.append("B matrix in discrete time = 1")
    else:
        parts.append("B matrix in discrete time = " + _one(_v))
    # Discrete C matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete C matrix")
    if _v in (None, ''):
        parts.append("C matrix in discrete time = 1")
    else:
        parts.append("C matrix in discrete time = " + _one(_v))
    # Discrete D matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete D matrix")
    if _v in (None, ''):
        parts.append("D matrix in discrete time = 1")
    else:
        parts.append("D matrix in discrete time = " + _one(_v))
    # Continuous A matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous A matrix")
    if _v in (None, ''):
        parts.append("A matrix in continuous time = 1")
    else:
        parts.append("A matrix in continuous time = " + _one(_v))
    # Continuous B matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous B matrix")
    if _v in (None, ''):
        parts.append("B matrix in continuous time = 1")
    else:
        parts.append("B matrix in continuous time = " + _one(_v))
    # Continuous C matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous C matrix")
    if _v in (None, ''):
        parts.append("C matrix in continuous time = 1")
    else:
        parts.append("C matrix in continuous time = " + _one(_v))
    # Continuous D matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous D matrix")
    if _v in (None, ''):
        parts.append("D matrix in continuous time = 1")
    else:
        parts.append("D matrix in continuous time = " + _one(_v))
    # Observer design：选择量，按文档取值分支
    _v = _get(values, "Observer design")
    if _v is None:
        parts.append("State-space parameterization = Desired eigenvalues")
    elif _same(_v, "Desired eigenvalues"):
        parts.append("State-space parameterization = Desired eigenvalues")
    elif _same(_v, "Observer gain"):
        parts.append("State-space parameterization = Observer gain")
    else:
        parts.append("State-space parameterization = " + _one(_v))
    # Observer gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Observer gain")
    if _v in (None, ''):
        parts.append("Observer gain = 1")
    else:
        parts.append("Observer gain = " + _one(_v))
    # Desired eigenvalues：要填值或数据，取实例值或占位符
    _v = _get(values, "Desired eigenvalues")
    if _v in (None, ''):
        parts.append("Observer eigenvalues = 0")
    else:
        parts.append("Observer eigenvalues = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("Initial conditions = 0")
    else:
        parts.append("Initial conditions = " + _one(_v))
    # Discretization sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Discretization sample time")
    if _v in (None, ''):
        parts.append("Discretization sample time = 0.1")
    else:
        parts.append("Discretization sample time = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = 0.1")
    else:
        parts.append("Sample time = " + _one(_v))

