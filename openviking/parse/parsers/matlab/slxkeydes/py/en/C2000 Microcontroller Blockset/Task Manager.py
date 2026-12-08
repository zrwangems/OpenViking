# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Scheduling/Task_Manager.md
"""块描述：Task Manager（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Task Manager"
TITLE = "Task Manager"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Scheduling/Task_Manager.md",
    "SoC Blockset/Processor Task Execution/Task_Manager.md",
    "C2000 Microcontroller Blockset/Scheduling/CLA_Task_Manager.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Create and manage task executions in Simulink model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Task Manager block simulates the execution of software tasks as they would be expected to behave on an SoC processor. With the Task Manager, you can add and remove tasks from your model that can either be timer-driven or event-driven."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Task1", "output", "Function-call from Task1 scalar"),
    ("Task1 Event", "input", "Message event notification scalar"),
    ("Task1 Dur", "input", "Task duration positive scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable task simulation", "Enable task simulation", "Enable simulation of task duration", "toggle", "on"),
    ("List of tasks", "List of tasks", "List of tasks Task1", "value", None),
    ("Add", "Add", "Add task button", "action", None),
    ("Delete", "Delete", "Delete existing task button", "action", None),
    ("Use Schedule Editor ordering", "Use Schedule Editor ordering", "Specify task priority using Schedule Editor tool", "toggle", "off"),
    ("Name", "Name", "Name of task", "value", "Task1"),
    ("Type", "Type", "Trigger type of task", "choice", "Timer-driven"),
    ("Period", "Period", "Timer period", "value", "0.1"),
    ("Core", "Core", "Processor core to execute task", "value", "0"),
    ("Priority", "Priority", "Priority of task in scheduler", "value", "10"),
    ("Drop tasks that overrun", "Drop tasks that overrun", "Drop tasks that overrun", "toggle", "off"),
    ("Play recorded task execution sequence", "Play recorded task execution sequence", "Enable playback from file", "toggle", "off"),
    ("Specify task duration via", "Specify task duration via", "Source of task execution time", "choice", "Dialog"),
    ("Percent", "Percent", "Likelihood of distribution", "value", "100"),
    ("Mean", "Mean", "Mean task duration in simulation", "value", "1e-06"),
    ("SD", "SD", "Standard deviation of task duration in simulation", "value", "0"),
    ("Min", "Min", "Lower limit of task duration", "value", "1e-06"),
    ("Max", "Max", "Upper limit of task duration", "value", "1e-06"),
    ("File name", "File name", "File containing diagnostic scheduling data filepath", "value", None),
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
    # Enable task simulation：开关量，if/else 分支
    _v = _get(values, "Enable task simulation")
    if _v is None:
        parts.append("Enable simulation of task duration = on")
    elif _on(_v):
        parts.append("Enable simulation of task duration = on")
    else:
        parts.append("Enable simulation of task duration = off")
    # List of tasks：要填值或数据，取实例值或占位符
    _v = _get(values, "List of tasks")
    if _v not in (None, ''):
        parts.append("List of tasks Task1 = " + _one(_v))
    # Add：按钮型，只有帮助说明
    parts.append("Add task")
    # Delete：按钮型，只有帮助说明
    parts.append("Delete existing task")
    # Use Schedule Editor ordering：开关量，if/else 分支
    _v = _get(values, "Use Schedule Editor ordering")
    if _v is None:
        parts.append("Specify task priority using Schedule Editor tool = off")
    elif _on(_v):
        parts.append("Specify task priority using Schedule Editor tool = on")
    else:
        parts.append("Specify task priority using Schedule Editor tool = off")
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Name of task = Task1")
    else:
        parts.append("Name of task = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Trigger type of task = Timer-driven")
    elif _same(_v, "Timer-driven"):
        parts.append("Trigger type of task = Timer-driven")
    elif _same(_v, "Event-driven"):
        parts.append("Trigger type of task = Event-driven")
    else:
        parts.append("Trigger type of task = " + _one(_v))
    # Period：要填值或数据，取实例值或占位符
    _v = _get(values, "Period")
    if _v in (None, ''):
        parts.append("Timer period = 0.1")
    else:
        parts.append("Timer period = " + _one(_v))
    # Core：要填值或数据，取实例值或占位符
    _v = _get(values, "Core")
    if _v in (None, ''):
        parts.append("Processor core to execute task = 0")
    else:
        parts.append("Processor core to execute task = " + _one(_v))
    # Priority：要填值或数据，取实例值或占位符
    _v = _get(values, "Priority")
    if _v in (None, ''):
        parts.append("Priority of task in scheduler = 10")
    else:
        parts.append("Priority of task in scheduler = " + _one(_v))
    # Drop tasks that overrun：开关量，if/else 分支
    _v = _get(values, "Drop tasks that overrun")
    if _v is None:
        parts.append("Drop tasks that overrun = off")
    elif _on(_v):
        parts.append("Drop tasks that overrun = on")
    else:
        parts.append("Drop tasks that overrun = off")
    # Play recorded task execution sequence：开关量，if/else 分支
    _v = _get(values, "Play recorded task execution sequence")
    if _v is None:
        parts.append("Enable playback from file = off")
    elif _on(_v):
        parts.append("Enable playback from file = on")
    else:
        parts.append("Enable playback from file = off")
    # Specify task duration via：选择量，按文档取值分支
    _v = _get(values, "Specify task duration via")
    if _v is None:
        parts.append("Source of task execution time = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of task execution time = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of task execution time = Input port")
    elif _same(_v, "Record task execution statistics"):
        parts.append("Source of task execution time = Record task execution statistics")
    else:
        parts.append("Source of task execution time = " + _one(_v))
    # Percent：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent")
    if _v in (None, ''):
        parts.append("Likelihood of distribution = 100")
    else:
        parts.append("Likelihood of distribution = " + _one(_v))
    # Mean：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean")
    if _v in (None, ''):
        parts.append("Mean task duration in simulation = 1e-06")
    else:
        parts.append("Mean task duration in simulation = " + _one(_v))
    # SD：要填值或数据，取实例值或占位符
    _v = _get(values, "SD")
    if _v in (None, ''):
        parts.append("Standard deviation of task duration in simulation = 0")
    else:
        parts.append("Standard deviation of task duration in simulation = " + _one(_v))
    # Min：要填值或数据，取实例值或占位符
    _v = _get(values, "Min")
    if _v in (None, ''):
        parts.append("Lower limit of task duration = 1e-06")
    else:
        parts.append("Lower limit of task duration = " + _one(_v))
    # Max：要填值或数据，取实例值或占位符
    _v = _get(values, "Max")
    if _v in (None, ''):
        parts.append("Upper limit of task duration = 1e-06")
    else:
        parts.append("Upper limit of task duration = " + _one(_v))
    # File name：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v not in (None, ''):
        parts.append("File containing diagnostic scheduling data filepath = " + _one(_v))

