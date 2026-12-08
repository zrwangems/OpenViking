# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Scheduling/Software_Trigger_CPU_CLA.md
"""块描述：Software Trigger CPU<->CLA（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Software Trigger CPU<->CLA"
TITLE = "Software Trigger CPU<->CLA"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Scheduling/Software_Trigger_CPU_CLA.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在处理器 (CPU) 与控制律加速器 (CLA) 之间触发软件事件"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Software Trigger CPU<->CLA 模块在受支持的 Texas Instruments® 硬件板上模拟处理器 (CPU) 与 CLA 之间软件事件的触发。将此模块用作 CPU 上的任务时，该模块会生成一个事件，以在连接的 CLA 单元上执行任务。将此模块用作 CLA 上的任务时，该模块会生成一个事件，以在连接的 CPU 上执行任务。使用此模块可管理 CPU 与 CLA 之间的通信和同步。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "事件触发信号 scalar"),
    ("event", "output", "任务事件信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Task number", "Task number", "任务标识号", "value", "1"),
    ("Trigger condition", "Trigger condition", "触发事件的条件", "choice", "Rising edge"),
    ("Trigger type", "Trigger type", "触发类型", "choice", "Trig"),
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
    # Task number：要填值或数据，取实例值或占位符
    _v = _get(values, "Task number")
    if _v in (None, ''):
        parts.append("任务标识号 = 1")
    else:
        parts.append("任务标识号 = " + _one(_v))
    # Trigger condition：选择量，按文档取值分支
    _v = _get(values, "Trigger condition")
    if _v is None:
        parts.append("触发事件的条件 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("触发事件的条件 = Rising edge")
    elif _same(_v, "Input high"):
        parts.append("触发事件的条件 = Input high")
    else:
        parts.append("触发事件的条件 = " + _one(_v))
    # Trigger type：选择量，按文档取值分支
    _v = _get(values, "Trigger type")
    if _v is None:
        parts.append("触发类型 = Trig")
    elif _same(_v, "Trig"):
        parts.append("触发类型 = Trig")
    elif _same(_v, "TrigAndWait(codegen)"):
        parts.append("触发类型 = TrigAndWait(codegen)")
    else:
        parts.append("触发类型 = " + _one(_v))

