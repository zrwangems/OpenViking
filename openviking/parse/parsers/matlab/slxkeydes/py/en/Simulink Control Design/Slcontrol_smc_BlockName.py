# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Sliding Mode/Sliding_Mode_Controller_Reaching_Law.md
"""块描述：Slcontrol:smc:BlockName（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Slcontrol:smc:BlockName"
TITLE = "Sliding Mode Controller (Reaching Law)"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Sliding Mode/Sliding_Mode_Controller_Reaching_Law.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Design sliding mode controller based on reaching law"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sliding Mode Control (SMC) is a robust control strategy that brings the system state trajectory to a specified sliding surface and maintains it there."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "System states vector"),
    ("f(x)", "input", "System dynamics function vector"),
    ("g(x)", "input", "Input function vector"),
    ("x.ref", "input", "State reference trajectories vector"),
    ("x.ref.dot", "input", "Derivative of state reference trajectories vector"),
    ("u", "output", "Control action vector"),
    ("s(x)", "output", "Sliding variable value vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Task Mode", "Task Mode", "Block operation mode Regulation", "choice", "Mode"),
    ("Sliding Coefficient Matrix (C)", "Sliding Coefficient Matrix (C)", "Sliding coefficient matrix", "value", "1"),
    ("Use externally sourced derivative", "Use externally sourced derivative", "Specify derivative of state reference externally", "toggle", "off"),
    ("Output Switching Function", "Output Switching Function", "Output switching function", "toggle", "off"),
    ("Reaching Law", "Reaching Law", "Reaching law Constant", "choice", "Rate"),
    ("Reaching Rate (Eta)", "Reaching Rate (Eta)", "Reaching rate", "value", "0.01"),
    ("Control Gain (K)", "Control Gain (K)", "Control gain", "value", "0.01"),
    ("Power Rate Exponent (Alpha)", "Power Rate Exponent (Alpha)", "Power rate exponent", "value", "0.01"),
    ("Select Boundary Layer", "Select Boundary Layer", "Boundary layer function", "choice", "Sign"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Enable zero-crossing detection", "toggle", "off"),
    ("Phi", "Phi", "Boundary layer thickness", "value", "0.01"),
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
    # Task Mode：选择量，按文档取值分支
    _v = _get(values, "Task Mode")
    if _v is None:
        parts.append("Block operation mode Regulation = Mode")
    elif _same(_v, "Mode"):
        parts.append("Block operation mode Regulation = Mode")
    elif _same(_v, "Tracking Mode"):
        parts.append("Block operation mode Regulation = Tracking Mode")
    else:
        parts.append("Block operation mode Regulation = " + _one(_v))
    # Sliding Coefficient Matrix (C)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sliding Coefficient Matrix (C)")
    if _v in (None, ''):
        parts.append("Sliding coefficient matrix = 1")
    else:
        parts.append("Sliding coefficient matrix = " + _one(_v))
    # Use externally sourced derivative：开关量，if/else 分支
    _v = _get(values, "Use externally sourced derivative")
    if _v is None:
        parts.append("Specify derivative of state reference externally = off")
    elif _on(_v):
        parts.append("Specify derivative of state reference externally = on")
    else:
        parts.append("Specify derivative of state reference externally = off")
    # Output Switching Function：开关量，if/else 分支
    _v = _get(values, "Output Switching Function")
    if _v is None:
        parts.append("Output switching function = off")
    elif _on(_v):
        parts.append("Output switching function = on")
    else:
        parts.append("Output switching function = off")
    # Reaching Law：选择量，按文档取值分支
    _v = _get(values, "Reaching Law")
    if _v is None:
        parts.append("Reaching law Constant = Rate")
    elif _same(_v, "Rate"):
        parts.append("Reaching law Constant = Rate")
    elif _same(_v, "Exponential"):
        parts.append("Reaching law Constant = Exponential")
    elif _same(_v, "Power Rate"):
        parts.append("Reaching law Constant = Power Rate")
    else:
        parts.append("Reaching law Constant = " + _one(_v))
    # Reaching Rate (Eta)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reaching Rate (Eta)")
    if _v in (None, ''):
        parts.append("Reaching rate = 0.01")
    else:
        parts.append("Reaching rate = " + _one(_v))
    # Control Gain (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control Gain (K)")
    if _v in (None, ''):
        parts.append("Control gain = 0.01")
    else:
        parts.append("Control gain = " + _one(_v))
    # Power Rate Exponent (Alpha)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power Rate Exponent (Alpha)")
    if _v in (None, ''):
        parts.append("Power rate exponent = 0.01")
    else:
        parts.append("Power rate exponent = " + _one(_v))
    # Select Boundary Layer：选择量，按文档取值分支
    _v = _get(values, "Select Boundary Layer")
    if _v is None:
        parts.append("Boundary layer function = Sign")
    elif _same(_v, "Sign"):
        parts.append("Boundary layer function = Sign")
    elif _same(_v, "Relay"):
        parts.append("Boundary layer function = Relay")
    elif _same(_v, "Hyperbolic Tangent"):
        parts.append("Boundary layer function = Hyperbolic Tangent")
    elif _same(_v, "Saturation"):
        parts.append("Boundary layer function = Saturation")
    else:
        parts.append("Boundary layer function = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Enable zero-crossing detection = off")
    elif _on(_v):
        parts.append("Enable zero-crossing detection = on")
    else:
        parts.append("Enable zero-crossing detection = off")
    # Phi：要填值或数据，取实例值或占位符
    _v = _get(values, "Phi")
    if _v in (None, ''):
        parts.append("Boundary layer thickness = 0.01")
    else:
        parts.append("Boundary layer thickness = " + _one(_v))

