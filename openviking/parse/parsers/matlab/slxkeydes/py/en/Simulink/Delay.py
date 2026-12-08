# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Commonly Used Blocks/Delay.md
"""块描述：Delay（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Delay"
TITLE = "Delay"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Delay.md",
    "Simulink/Discrete/Delay.md",
    "Simulink/Discrete/Enabled_Delay.md",
    "Simulink/Discrete/Resettable_Delay.md",
    "Simulink/Discrete/Variable_Integer_Delay.md",
    "Simulink/Quick Insert/Discrete/Delay_One_Step.md",
    "DSP System Toolbox HDL Support/Signal Operations/Delay.md",
    "DSP System Toolbox/Signal Operations/Delay.md",
    "HDL Coder/Commonly Used Blocks/Delay.md",
    "HDL Coder/Discrete/Delay.md",
    "HDL Coder/Discrete/Enabled_Delay.md",
    "HDL Coder/Discrete/Enabled_Resettable_Delay.md",
    "HDL Coder/Discrete/Resettable_Delay.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Delay input signal by fixed or variable sample periods"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Delay block outputs the input of the block after a delay. The block determines the delay time based on the value of the Delay length parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Data input signal scalar | vector"),
    ("d", "input", "Delay length scalar"),
    ("Enable", "input", "External enable signal scalar"),
    ("External reset", "input", "External reset signal scalar"),
    ("x0", "input", "Initial condition scalar | vector"),
    ("Port_1", "output", "Output signal scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Delay length", "Delay length", "Delay length", "choice", "Dialog"),
    ("Initial condition", "Initial condition", "Initial condition", "choice", "Dialog"),
    ("Input processing", "Input processing", "Specify sample- or frame-based processing Elements as channels", "choice", "(sample based)"),
    ("Use circular buffer for state", "Use circular buffer for state", "Circular buffer for storing state", "toggle", "off"),
    ("Prevent direct feedthrough", "Prevent direct feedthrough", "Prevent direct feedthrough", "toggle", "off"),
    ("Remove delay length check in generated code", "Remove delay length check in generated code", "Remove delay length out-of-range check", "toggle", "off"),
    ("Diagnostic for delay length", "Diagnostic for delay length", "Diagnostic checks for delay length", "choice", "None"),
    ("Show enable port", "Show enable port", "Create enable port", "toggle", "off"),
    ("External reset", "External reset", "External state reset", "choice", "None"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Discrete interval between sample time hits", "value", "-1"),
    ("State name", "State name", "Unique name for block state", "choice", "''"),
    ("State name must resolve to Simulink signal object", "State name must resolve to Simulink signal object", "Require state name resolve to a signal object", "toggle", "off"),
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
    # Delay length：选择量，按文档取值分支
    _v = _get(values, "Delay length")
    if _v is None:
        parts.append("Delay length = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Delay length = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Delay length = Input port")
    else:
        parts.append("Delay length = " + _one(_v))
    # Initial condition：选择量，按文档取值分支
    _v = _get(values, "Initial condition")
    if _v is None:
        parts.append("Initial condition = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Initial condition = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Initial condition = Input port")
    else:
        parts.append("Initial condition = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Specify sample- or frame-based processing Elements as channels = (sample based)")
    elif _same(_v, "(sample based)"):
        parts.append("Specify sample- or frame-based processing Elements as channels = (sample based)")
    elif _same(_v, "Columns as channels (frame based)"):
        parts.append("Specify sample- or frame-based processing Elements as channels = Columns as channels (frame based)")
    else:
        parts.append("Specify sample- or frame-based processing Elements as channels = " + _one(_v))
    # Use circular buffer for state：开关量，if/else 分支
    _v = _get(values, "Use circular buffer for state")
    if _v is None:
        parts.append("Circular buffer for storing state = off")
    elif _on(_v):
        parts.append("Circular buffer for storing state = on")
    else:
        parts.append("Circular buffer for storing state = off")
    # Prevent direct feedthrough：开关量，if/else 分支
    _v = _get(values, "Prevent direct feedthrough")
    if _v is None:
        parts.append("Prevent direct feedthrough = off")
    elif _on(_v):
        parts.append("Prevent direct feedthrough = on")
    else:
        parts.append("Prevent direct feedthrough = off")
    # Remove delay length check in generated code：开关量，if/else 分支
    _v = _get(values, "Remove delay length check in generated code")
    if _v is None:
        parts.append("Remove delay length out-of-range check = off")
    elif _on(_v):
        parts.append("Remove delay length out-of-range check = on")
    else:
        parts.append("Remove delay length out-of-range check = off")
    # Diagnostic for delay length：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for delay length")
    if _v is None:
        parts.append("Diagnostic checks for delay length = None")
    elif _same(_v, "None"):
        parts.append("Diagnostic checks for delay length = None")
    elif _same(_v, "Warning"):
        parts.append("Diagnostic checks for delay length = Warning")
    elif _same(_v, "Error"):
        parts.append("Diagnostic checks for delay length = Error")
    else:
        parts.append("Diagnostic checks for delay length = " + _one(_v))
    # Show enable port：开关量，if/else 分支
    _v = _get(values, "Show enable port")
    if _v is None:
        parts.append("Create enable port = off")
    elif _on(_v):
        parts.append("Create enable port = on")
    else:
        parts.append("Create enable port = off")
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("External state reset = None")
    elif _same(_v, "None"):
        parts.append("External state reset = None")
    elif _same(_v, "Rising"):
        parts.append("External state reset = Rising")
    elif _same(_v, "Falling"):
        parts.append("External state reset = Falling")
    elif _same(_v, "Either"):
        parts.append("External state reset = Either")
    elif _same(_v, "Level"):
        parts.append("External state reset = Level")
    elif _same(_v, "Level hold"):
        parts.append("External state reset = Level hold")
    else:
        parts.append("External state reset = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Discrete interval between sample time hits = -1")
    else:
        parts.append("Discrete interval between sample time hits = " + _one(_v))
    # State name：选择量，按文档取值分支
    _v = _get(values, "State name")
    if _v is None:
        parts.append("Unique name for block state = ''")
    elif _same(_v, "''"):
        parts.append("Unique name for block state = ''")
    elif _same(_v, "alphanumeric string"):
        parts.append("Unique name for block state = alphanumeric string")
    else:
        parts.append("Unique name for block state = " + _one(_v))
    # State name must resolve to Simulink signal object：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("Require state name resolve to a signal object = off")
    elif _on(_v):
        parts.append("Require state name resolve to a signal object = on")
    else:
        parts.append("Require state name resolve to a signal object = off")

