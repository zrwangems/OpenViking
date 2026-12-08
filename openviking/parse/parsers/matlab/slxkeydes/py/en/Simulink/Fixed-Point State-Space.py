# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Additional Math & Discrete/Additional Discrete/Fixed_Point_State_Space.md
"""块描述：Fixed-Point State-Space（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Fixed-Point State-Space"
TITLE = "Fixed-Point State-Space"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Additional Math & Discrete/Additional Discrete/Fixed_Point_State_Space.md",
    "HDL Coder/RCP and HIL/Fixed_Point_State_Space.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement discrete-time state space"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Fixed-Point State-Space block implements the system described by y(n)=Cx(n)+Du(n) x(n+1)=Ax(n)+Bu(n) where u is the input, x is the state, and y is the output. Both equations have the same data type. A must be an n-by-n。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("Port_1", "output", "Output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("State Matrix A", "State Matrix A", "Matrix of states", "value", "[2.6020 -2.2793 0.6708; 1 0 0; 0 1 0]"),
    ("Input Matrix B", "Input Matrix B", "Column vector of inputs", "value", "[ 1; 0; 0]"),
    ("Output Matrix C", "Output Matrix C", "Column vector of outputs", "value", "[0.0184 0.0024 0.0055]"),
    ("Direct Feedthrough Matrix D", "Direct Feedthrough Matrix D", "Matrix for direct feedthrough", "value", "[0.0033]"),
    ("Initial condition for state", "Initial condition for state", "Initial state vector", "value", "0.0"),
    ("Data type for internal calculations", "Data type for internal calculations", "Data type for internal calculations", "choice", "fixdt('double')"),
    ("Scaling for State Equation AX+BU", "Scaling for State Equation AX+BU", "Scaling for state equations", "value", "2^0"),
    ("Scaling for Output Equation CX+DU", "Scaling for Output Equation CX+DU", "Scaling for output equations", "value", "2^0"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate to max or min when overflows occur", "Saturate to max or min when overflows occur", "Method of overflow action", "toggle", "off"),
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
    # State Matrix A：要填值或数据，取实例值或占位符
    _v = _get(values, "State Matrix A")
    if _v in (None, ''):
        parts.append("Matrix of states = [2.6020 -2.2793 0.6708; 1 0 0; 0 1 0]")
    else:
        parts.append("Matrix of states = " + _one(_v))
    # Input Matrix B：要填值或数据，取实例值或占位符
    _v = _get(values, "Input Matrix B")
    if _v in (None, ''):
        parts.append("Column vector of inputs = [ 1; 0; 0]")
    else:
        parts.append("Column vector of inputs = " + _one(_v))
    # Output Matrix C：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Matrix C")
    if _v in (None, ''):
        parts.append("Column vector of outputs = [0.0184 0.0024 0.0055]")
    else:
        parts.append("Column vector of outputs = " + _one(_v))
    # Direct Feedthrough Matrix D：要填值或数据，取实例值或占位符
    _v = _get(values, "Direct Feedthrough Matrix D")
    if _v in (None, ''):
        parts.append("Matrix for direct feedthrough = [0.0033]")
    else:
        parts.append("Matrix for direct feedthrough = " + _one(_v))
    # Initial condition for state：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition for state")
    if _v in (None, ''):
        parts.append("Initial state vector = 0.0")
    else:
        parts.append("Initial state vector = " + _one(_v))
    # Data type for internal calculations：选择量，按文档取值分支
    _v = _get(values, "Data type for internal calculations")
    if _v is None:
        parts.append("Data type for internal calculations = fixdt('double')")
    elif _same(_v, "fixdt('double')"):
        parts.append("Data type for internal calculations = fixdt('double')")
    elif _same(_v, "data type string"):
        parts.append("Data type for internal calculations = data type string")
    else:
        parts.append("Data type for internal calculations = " + _one(_v))
    # Scaling for State Equation AX+BU：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling for State Equation AX+BU")
    if _v in (None, ''):
        parts.append("Scaling for state equations = 2^0")
    else:
        parts.append("Scaling for state equations = " + _one(_v))
    # Scaling for Output Equation CX+DU：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling for Output Equation CX+DU")
    if _v in (None, ''):
        parts.append("Scaling for output equations = 2^0")
    else:
        parts.append("Scaling for output equations = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate to max or min when overflows occur：开关量，if/else 分支
    _v = _get(values, "Saturate to max or min when overflows occur")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")

