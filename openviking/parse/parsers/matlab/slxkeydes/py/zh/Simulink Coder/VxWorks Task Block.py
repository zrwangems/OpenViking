# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Coder/Asynchronous/Interrupt Templates/Task_Sync.md
"""块描述：VxWorks Task Block（Simulink Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VxWorks Task Block"
TITLE = "Task Sync"
TOOLBOX = "Simulink Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Coder/Asynchronous/Interrupt Templates/Task_Sync.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过生成示例 RTOS（VxWorks）任务来运行下游函数调用子系统或 Stateflow 图的代码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Task Sync 模块会生成一个示例 RTOS (VxWorks) 任务，该任务调用函数调用子系统或 Stateflow® 图。通常，将 Task Sync 模块放在 Async Interrupt 模块与函数调用子系统模块或 Stateflow 图之间。或者，也可以将 Task Sync 模块连接到 Stateflow 图的输出端口，该图有一个事件 Output to Simulink，其配置为函数调用。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "来自中断模块的调用 call"),
    ("Output", "", "对函数调用子系统的调用 call"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Task name (10 characters or less)", "Task name (10 characters or less)", "任务函数名称", "value", "Task0"),
    ("Simulink task priority (0–255)", "Simulink task priority (0–255)", "RTOS 任务优先级", "value", "50"),
    ("Stack size (bytes)", "Stack size (bytes)", "任务堆栈的最大大小", "value", "1024"),
    ("Synchronize the data transfer of this task with the caller task", "Synchronize the data transfer of this task with the caller task", "选择同步", "toggle", "off"),
    ("Timer resolution (seconds)", "Timer resolution (seconds)", "模块计时器的分辨率 1/60", "value", None),
    ("Timer size", "Timer size", "用于存储时钟节拍的位数", "choice", "32bits"),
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
    # Task name (10 characters or less)：要填值或数据，取实例值或占位符
    _v = _get(values, "Task name (10 characters or less)")
    if _v in (None, ''):
        parts.append("任务函数名称 = Task0")
    else:
        parts.append("任务函数名称 = " + _one(_v))
    # Simulink task priority (0–255)：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulink task priority (0–255)")
    if _v in (None, ''):
        parts.append("RTOS 任务优先级 = 50")
    else:
        parts.append("RTOS 任务优先级 = " + _one(_v))
    # Stack size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stack size (bytes)")
    if _v in (None, ''):
        parts.append("任务堆栈的最大大小 = 1024")
    else:
        parts.append("任务堆栈的最大大小 = " + _one(_v))
    # Synchronize the data transfer of this task with the caller task：开关量，if/else 分支
    _v = _get(values, "Synchronize the data transfer of this task with the caller task")
    if _v is None:
        parts.append("选择同步 = 关")
    elif _on(_v):
        parts.append("选择同步 = 开")
    else:
        parts.append("选择同步 = 关")
    # Timer resolution (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Timer resolution (seconds)")
    if _v not in (None, ''):
        parts.append("模块计时器的分辨率 1/60 = " + _one(_v))
    # Timer size：选择量，按文档取值分支
    _v = _get(values, "Timer size")
    if _v is None:
        parts.append("用于存储时钟节拍的位数 = 32bits")
    elif _same(_v, "32bits"):
        parts.append("用于存储时钟节拍的位数 = 32bits")
    elif _same(_v, "16bits"):
        parts.append("用于存储时钟节拍的位数 = 16bits")
    elif _same(_v, "8bits"):
        parts.append("用于存储时钟节拍的位数 = 8bits")
    elif _same(_v, "auto"):
        parts.append("用于存储时钟节拍的位数 = auto")
    else:
        parts.append("用于存储时钟节拍的位数 = " + _one(_v))

