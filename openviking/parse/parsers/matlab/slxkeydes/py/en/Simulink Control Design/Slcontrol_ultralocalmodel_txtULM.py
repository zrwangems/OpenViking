# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Disturbance Observer/Ultra_Local_Model.md
"""块描述：Slcontrol:ultralocalmodel:txtULM（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Slcontrol:ultralocalmodel:txtULM"
TITLE = "Ultra-Local Model"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Disturbance Observer/Ultra_Local_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate nonlinear plant as single or double integrator systems with an affine term that captures unknown dynamics and disturbances"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Ultra-local model (ULM) is an estimation technique that allows you to approximate a nonlinear plant as a single or double integrator system with an affine term that captures unknown dynamics and disturbances."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Plant input scalar"),
    ("y", "input", "Plant output scalar"),
    ("Fhat", "output", "Estimated disturbances and unmodeled dynamics scalar"),
    ("yhat", "output", "Estimated output scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input gain (α)", "Input gain (α)", "Input gain", "value", "1"),
    ("Model Order", "Model Order", "Ultra-local model order", "choice", "1"),
    ("Estimator sample time", "Estimator sample time", "Estimator sample time 0.01", "value", None),
    ("Integration window (steps)", "Integration window (steps)", "Integration window", "value", "3"),
    ("Include current time inputs for F estimation", "Include current time inputs for F estimation", "Include current time inputs for estimation", "toggle", "off"),
    ("Output estimated yhat", "Output estimated yhat", "Output one-step estimation of output", "toggle", "off"),
    ("Observer gain (L)", "Observer gain (L)", "Observer gain", "value", "0"),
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
    # Input gain (α)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input gain (α)")
    if _v in (None, ''):
        parts.append("Input gain = 1")
    else:
        parts.append("Input gain = " + _one(_v))
    # Model Order：选择量，按文档取值分支
    _v = _get(values, "Model Order")
    if _v is None:
        parts.append("Ultra-local model order = 1")
    elif _same(_v, "1"):
        parts.append("Ultra-local model order = 1")
    elif _same(_v, "2"):
        parts.append("Ultra-local model order = 2")
    else:
        parts.append("Ultra-local model order = " + _one(_v))
    # Estimator sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Estimator sample time")
    if _v not in (None, ''):
        parts.append("Estimator sample time 0.01 = " + _one(_v))
    # Integration window (steps)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integration window (steps)")
    if _v in (None, ''):
        parts.append("Integration window = 3")
    else:
        parts.append("Integration window = " + _one(_v))
    # Include current time inputs for F estimation：开关量，if/else 分支
    _v = _get(values, "Include current time inputs for F estimation")
    if _v is None:
        parts.append("Include current time inputs for estimation = off")
    elif _on(_v):
        parts.append("Include current time inputs for estimation = on")
    else:
        parts.append("Include current time inputs for estimation = off")
    # Output estimated yhat：开关量，if/else 分支
    _v = _get(values, "Output estimated yhat")
    if _v is None:
        parts.append("Output one-step estimation of output = off")
    elif _on(_v):
        parts.append("Output one-step estimation of output = on")
    else:
        parts.append("Output one-step estimation of output = off")
    # Observer gain (L)：要填值或数据，取实例值或占位符
    _v = _get(values, "Observer gain (L)")
    if _v in (None, ''):
        parts.append("Observer gain = 0")
    else:
        parts.append("Observer gain = " + _one(_v))

