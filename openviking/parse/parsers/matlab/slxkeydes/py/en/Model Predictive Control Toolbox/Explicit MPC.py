# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Model Predictive Control Toolbox/Explicit_MPC_Controller.md
"""块描述：Explicit MPC（Model Predictive Control Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Explicit MPC"
TITLE = "Explicit MPC Controller"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/Explicit_MPC_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Explicit model predictive controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Explicit MPC Controller block uses the following input signals: Either measured plant outputs (mo) or custom state estimate。 (x[k|k]) Reference or setpoint (ref)、Measured plant disturbance (md), if any。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mo", "input", "Measured outputs vector"),
    ("x[k|k]", "input", "Custom state estimate vector"),
    ("ref", "input", "Model reference output vector"),
    ("md", "input", "Measured disturbances vector"),
    ("ext.mv", "input", "Control signals used in plant at previous control interval vector"),
    ("switch", "input", "Disable evaluation scalar"),
    ("mv", "output", "Optimal manipulated variable control action column vector"),
    ("status", "output", "Status of piecewise affine function evaluation 1 | 0 | -1"),
    ("region", "output", "Region number of evaluated piecewise affine function nonnegative integer"),
    ("est.state", "output", "Estimated controller states vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Explicit MPC Controller", "Explicit MPC Controller", "Explicit controller object explicitMPC object name", "value", None),
    ("Initial Controller State", "Initial Controller State", "Initial state mpcstate object name", "value", None),
    ("Measured disturbance", "Measured disturbance", "Add measured disturbance input port", "toggle", "on"),
    ("External manipulated variable", "External manipulated variable", "Add external manipulated variable input port", "toggle", "off"),
    ("Status of piecewise affine function evaluation", "Status of piecewise affine function evaluation", "Add evaluation status output port", "toggle", "off"),
    ("Region number of evaluated piecewise affine function", "Region number of evaluated piecewise affine function", "Add region number output port", "toggle", "off"),
    ("Estimated controller states", "Estimated controller states", "Add estimated states output port", "toggle", "off"),
    ("Use custom state estimation instead of using the built-in Kalman filter", "Use custom state estimation instead of using the built-in Kalman filter", "Use custom state estimate input port", "toggle", "off"),
    ("Block data type", "Block data type", "Specify data type of manipulated variables", "value", "double"),
    ("Inherit sample time", "Inherit sample time", "Inherit block sample time from parent subsystem", "toggle", "off"),
    ("Use external signal to enable controller evaluation", "Use external signal to enable controller evaluation", "Add a switch-off input port", "toggle", "off"),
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
    # Explicit MPC Controller：要填值或数据，取实例值或占位符
    _v = _get(values, "Explicit MPC Controller")
    if _v not in (None, ''):
        parts.append("Explicit controller object explicitMPC object name = " + _one(_v))
    # Initial Controller State：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Controller State")
    if _v not in (None, ''):
        parts.append("Initial state mpcstate object name = " + _one(_v))
    # Measured disturbance：开关量，if/else 分支
    _v = _get(values, "Measured disturbance")
    if _v is None:
        parts.append("Add measured disturbance input port = on")
    elif _on(_v):
        parts.append("Add measured disturbance input port = on")
    else:
        parts.append("Add measured disturbance input port = off")
    # External manipulated variable：开关量，if/else 分支
    _v = _get(values, "External manipulated variable")
    if _v is None:
        parts.append("Add external manipulated variable input port = off")
    elif _on(_v):
        parts.append("Add external manipulated variable input port = on")
    else:
        parts.append("Add external manipulated variable input port = off")
    # Status of piecewise affine function evaluation：开关量，if/else 分支
    _v = _get(values, "Status of piecewise affine function evaluation")
    if _v is None:
        parts.append("Add evaluation status output port = off")
    elif _on(_v):
        parts.append("Add evaluation status output port = on")
    else:
        parts.append("Add evaluation status output port = off")
    # Region number of evaluated piecewise affine function：开关量，if/else 分支
    _v = _get(values, "Region number of evaluated piecewise affine function")
    if _v is None:
        parts.append("Add region number output port = off")
    elif _on(_v):
        parts.append("Add region number output port = on")
    else:
        parts.append("Add region number output port = off")
    # Estimated controller states：开关量，if/else 分支
    _v = _get(values, "Estimated controller states")
    if _v is None:
        parts.append("Add estimated states output port = off")
    elif _on(_v):
        parts.append("Add estimated states output port = on")
    else:
        parts.append("Add estimated states output port = off")
    # Use custom state estimation instead of using the built-in Kalman filter：开关量，if/else 分支
    _v = _get(values, "Use custom state estimation instead of using the built-in Kalman filter")
    if _v is None:
        parts.append("Use custom state estimate input port = off")
    elif _on(_v):
        parts.append("Use custom state estimate input port = on")
    else:
        parts.append("Use custom state estimate input port = off")
    # Block data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Block data type")
    if _v in (None, ''):
        parts.append("Specify data type of manipulated variables = double")
    else:
        parts.append("Specify data type of manipulated variables = " + _one(_v))
    # Inherit sample time：开关量，if/else 分支
    _v = _get(values, "Inherit sample time")
    if _v is None:
        parts.append("Inherit block sample time from parent subsystem = off")
    elif _on(_v):
        parts.append("Inherit block sample time from parent subsystem = on")
    else:
        parts.append("Inherit block sample time from parent subsystem = off")
    # Use external signal to enable controller evaluation：开关量，if/else 分支
    _v = _get(values, "Use external signal to enable controller evaluation")
    if _v is None:
        parts.append("Add a switch-off input port = off")
    elif _on(_v):
        parts.append("Add a switch-off input port = on")
    else:
        parts.append("Add a switch-off input port = off")

