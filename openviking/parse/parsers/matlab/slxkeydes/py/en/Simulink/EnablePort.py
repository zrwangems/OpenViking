# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Ports & Subsystems/Enable.md
"""块描述：EnablePort（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EnablePort"
TITLE = "Enable"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Ports & Subsystems/Enable.md",
    "HDL Coder/Ports & Subsystems/Enable.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Add enable port to subsystem or model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Enable block allows an external signal to control execution of a subsystem or a model. To enable this functionality, add the block to a Subsystem block or at the root level of a model that is referenced by a Model block."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Enable signal", "output", "External enable signal for a subsystem or model scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Zero-Crossing Detection")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("States when enabling", "States when enabling", "Select block states when subsystem or model is disabled", "choice", "held"),
    ("Propagate sizes of variable-size signals", "Propagate sizes of variable-size signals", "Select when to propagate a variable-size signal", "choice", "Only when enabling"),
    ("Show output port", "Show output port", "Control display of output port for enable signal", "toggle", "off"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Control zero-crossing detection", "toggle", "on"),
    ("Port dimensions", "Port dimensions", "Specify dimensions for the enable signal", "choice", "1"),
    ("Sample time", "Sample time", "Specify time interval", "choice", "-1"),
    ("Minimum", "Minimum", "Specify minimum output value for the enable signal", "value", "[]"),
    ("Maximum", "Maximum", "Specify maximum output value for the enable signal", "value", "[]"),
    ("Data type", "Data type", "Specify output data type for the enable signal", "value", "double"),
    ("Mode", "Mode", "Select data type category", "value", "Built in"),
    ("Interpolate data", "Interpolate data", "Specify value of missing workspace data", "toggle", "on"),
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
    # States when enabling：选择量，按文档取值分支
    _v = _get(values, "States when enabling")
    if _v is None:
        parts.append("Select block states when subsystem or model is disabled = held")
    elif _same(_v, "held"):
        parts.append("Select block states when subsystem or model is disabled = held")
    elif _same(_v, "reset"):
        parts.append("Select block states when subsystem or model is disabled = reset")
    else:
        parts.append("Select block states when subsystem or model is disabled = " + _one(_v))
    # Propagate sizes of variable-size signals：选择量，按文档取值分支
    _v = _get(values, "Propagate sizes of variable-size signals")
    if _v is None:
        parts.append("Select when to propagate a variable-size signal = Only when enabling")
    elif _same(_v, "Only when enabling"):
        parts.append("Select when to propagate a variable-size signal = Only when enabling")
    elif _same(_v, "During execution"):
        parts.append("Select when to propagate a variable-size signal = During execution")
    else:
        parts.append("Select when to propagate a variable-size signal = " + _one(_v))
    # Show output port：开关量，if/else 分支
    _v = _get(values, "Show output port")
    if _v is None:
        parts.append("Control display of output port for enable signal = off")
    elif _on(_v):
        parts.append("Control display of output port for enable signal = on")
    else:
        parts.append("Control display of output port for enable signal = off")
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Control zero-crossing detection = on")
    elif _on(_v):
        parts.append("Control zero-crossing detection = on")
    else:
        parts.append("Control zero-crossing detection = off")
    # Port dimensions：选择量，按文档取值分支
    _v = _get(values, "Port dimensions")
    if _v is None:
        parts.append("Specify dimensions for the enable signal = 1")
    elif _same(_v, "1"):
        parts.append("Specify dimensions for the enable signal = 1")
    elif _same(_v, "[n]"):
        parts.append("Specify dimensions for the enable signal = [n]")
    elif _same(_v, "[m n]"):
        parts.append("Specify dimensions for the enable signal = [m n]")
    else:
        parts.append("Specify dimensions for the enable signal = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("Specify time interval = -1")
    elif _same(_v, "-1"):
        parts.append("Specify time interval = -1")
    elif _same(_v, "Ts"):
        parts.append("Specify time interval = Ts")
    elif _same(_v, "[Ts, To]"):
        parts.append("Specify time interval = [Ts, To]")
    else:
        parts.append("Specify time interval = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Specify minimum output value for the enable signal = []")
    else:
        parts.append("Specify minimum output value for the enable signal = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Specify maximum output value for the enable signal = []")
    else:
        parts.append("Specify maximum output value for the enable signal = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Specify output data type for the enable signal = double")
    else:
        parts.append("Specify output data type for the enable signal = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Select data type category = Built in")
    else:
        parts.append("Select data type category = " + _one(_v))
    # Interpolate data：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("Specify value of missing workspace data = on")
    elif _on(_v):
        parts.append("Specify value of missing workspace data = on")
    else:
        parts.append("Specify value of missing workspace data = off")

