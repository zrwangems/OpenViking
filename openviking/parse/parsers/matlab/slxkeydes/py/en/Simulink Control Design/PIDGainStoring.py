# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Autotuning/PID_Gains_Store_and_Update.md
"""块描述：PIDGainStoring（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PIDGainStoring"
TITLE = "PID Gains Store and Update"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/PID_Gains_Store_and_Update.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Store and update tuned PID gains tuned using Closed-Loop PID Autotuner"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PID Gains Store and Update block lets you write the gains obtained from the Closed-Loop PID Autotuner block to a memory location or route them as a signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("tuned Gains", "input", "Tuned PID gains bus"),
    ("scheduling Variable", "input", "Scheduling variable scalar"),
    ("Breakpoints", "input", "Breakpoint data vector"),
    ("Update Trigger", "input", "Trigger control signal scalar"),
    ("PID Gains Out", "output", "PID gain array bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Controller type", "Controller type", "PID controller type", "value", "P"),
    ("Use for gain scheduling", "Use for gain scheduling", "Enable block for gain scheduling", "toggle", "on"),
    ("Save breakpoints in gain array", "Save breakpoints in gain array", "Save breakpoints along with PID gains", "toggle", "off"),
    ("Breakpoints", "Breakpoints", "Gain scheduling breakpoints", "value", "[1 2 3]"),
    ("Number of breakpoints", "Number of breakpoints", "Number of breakpoints", "value", "3"),
    ("Use external signal", "Use external signal", "Specify breakpoints from input port", "toggle", "off"),
    ("Gain index tolerance", "Gain index tolerance", "Gain index tolerance", "value", "1e-3"),
    ("Method of storing gains", "Method of storing gains", "Method of storing gains", "choice", "Data store memory"),
    ("P Gain Parameter Name", "P Gain Parameter Name", "Proportional gain data name", "choice", "PGain"),
    ("P Gain initial conditions", "P Gain initial conditions", "Proportional gain initial value", "value", "0"),
    ("I Gain Parameter Name", "I Gain Parameter Name", "Integral gain data name", "choice", "IGain"),
    ("I Gain initial conditions", "I Gain initial conditions", "Integral gain initial value", "value", "0"),
    ("D Gain Parameter Name", "D Gain Parameter Name", "Derivative gain data name", "choice", "DGain"),
    ("D Gain initial conditions", "D Gain initial conditions", "Derivative gain initial value", "value", "0"),
    ("N Gain Parameter Name", "N Gain Parameter Name", "Filter gain data name", "choice", "NGain"),
    ("N Gain initial conditions", "N Gain initial conditions", "Filter gain initial value", "value", "100"),
    ("Method to trigger gain update", "Method to trigger gain update", "Update trigger method Detect change in", "choice", "PID gains"),
    ("Number of samples to delay update", "Number of samples to delay update", "Number of samples to delay update", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Sample time", "value", "-1"),
    ("Data Type", "Data Type", "Floating point precision", "choice", "Double"),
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
    # Controller type：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller type")
    if _v in (None, ''):
        parts.append("PID controller type = P")
    else:
        parts.append("PID controller type = " + _one(_v))
    # Use for gain scheduling：开关量，if/else 分支
    _v = _get(values, "Use for gain scheduling")
    if _v is None:
        parts.append("Enable block for gain scheduling = on")
    elif _on(_v):
        parts.append("Enable block for gain scheduling = on")
    else:
        parts.append("Enable block for gain scheduling = off")
    # Save breakpoints in gain array：开关量，if/else 分支
    _v = _get(values, "Save breakpoints in gain array")
    if _v is None:
        parts.append("Save breakpoints along with PID gains = off")
    elif _on(_v):
        parts.append("Save breakpoints along with PID gains = on")
    else:
        parts.append("Save breakpoints along with PID gains = off")
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("Gain scheduling breakpoints = [1 2 3]")
    else:
        parts.append("Gain scheduling breakpoints = " + _one(_v))
    # Number of breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of breakpoints")
    if _v in (None, ''):
        parts.append("Number of breakpoints = 3")
    else:
        parts.append("Number of breakpoints = " + _one(_v))
    # Use external signal：开关量，if/else 分支
    _v = _get(values, "Use external signal")
    if _v is None:
        parts.append("Specify breakpoints from input port = off")
    elif _on(_v):
        parts.append("Specify breakpoints from input port = on")
    else:
        parts.append("Specify breakpoints from input port = off")
    # Gain index tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain index tolerance")
    if _v in (None, ''):
        parts.append("Gain index tolerance = 1e-3")
    else:
        parts.append("Gain index tolerance = " + _one(_v))
    # Method of storing gains：选择量，按文档取值分支
    _v = _get(values, "Method of storing gains")
    if _v is None:
        parts.append("Method of storing gains = Data store memory")
    elif _same(_v, "Data store memory"):
        parts.append("Method of storing gains = Data store memory")
    elif _same(_v, "Goto/from"):
        parts.append("Method of storing gains = Goto/from")
    elif _same(_v, "Output from block"):
        parts.append("Method of storing gains = Output from block")
    else:
        parts.append("Method of storing gains = " + _one(_v))
    # P Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "P Gain Parameter Name")
    if _v is None:
        parts.append("Proportional gain data name = PGain")
    elif _same(_v, "PGain"):
        parts.append("Proportional gain data name = PGain")
    elif _same(_v, "string"):
        parts.append("Proportional gain data name = string")
    else:
        parts.append("Proportional gain data name = " + _one(_v))
    # P Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "P Gain initial conditions")
    if _v in (None, ''):
        parts.append("Proportional gain initial value = 0")
    else:
        parts.append("Proportional gain initial value = " + _one(_v))
    # I Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "I Gain Parameter Name")
    if _v is None:
        parts.append("Integral gain data name = IGain")
    elif _same(_v, "IGain"):
        parts.append("Integral gain data name = IGain")
    elif _same(_v, "string"):
        parts.append("Integral gain data name = string")
    else:
        parts.append("Integral gain data name = " + _one(_v))
    # I Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "I Gain initial conditions")
    if _v in (None, ''):
        parts.append("Integral gain initial value = 0")
    else:
        parts.append("Integral gain initial value = " + _one(_v))
    # D Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "D Gain Parameter Name")
    if _v is None:
        parts.append("Derivative gain data name = DGain")
    elif _same(_v, "DGain"):
        parts.append("Derivative gain data name = DGain")
    elif _same(_v, "string"):
        parts.append("Derivative gain data name = string")
    else:
        parts.append("Derivative gain data name = " + _one(_v))
    # D Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "D Gain initial conditions")
    if _v in (None, ''):
        parts.append("Derivative gain initial value = 0")
    else:
        parts.append("Derivative gain initial value = " + _one(_v))
    # N Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "N Gain Parameter Name")
    if _v is None:
        parts.append("Filter gain data name = NGain")
    elif _same(_v, "NGain"):
        parts.append("Filter gain data name = NGain")
    elif _same(_v, "string"):
        parts.append("Filter gain data name = string")
    else:
        parts.append("Filter gain data name = " + _one(_v))
    # N Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "N Gain initial conditions")
    if _v in (None, ''):
        parts.append("Filter gain initial value = 100")
    else:
        parts.append("Filter gain initial value = " + _one(_v))
    # Method to trigger gain update：选择量，按文档取值分支
    _v = _get(values, "Method to trigger gain update")
    if _v is None:
        parts.append("Update trigger method Detect change in = PID gains")
    elif _same(_v, "PID gains"):
        parts.append("Update trigger method Detect change in = PID gains")
    elif _same(_v, "External trigger"):
        parts.append("Update trigger method Detect change in = External trigger")
    else:
        parts.append("Update trigger method Detect change in = " + _one(_v))
    # Number of samples to delay update：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to delay update")
    if _v in (None, ''):
        parts.append("Number of samples to delay update = 1")
    else:
        parts.append("Number of samples to delay update = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("Floating point precision = Double")
    elif _same(_v, "Double"):
        parts.append("Floating point precision = Double")
    elif _same(_v, "Single"):
        parts.append("Floating point precision = Single")
    else:
        parts.append("Floating point precision = " + _one(_v))

