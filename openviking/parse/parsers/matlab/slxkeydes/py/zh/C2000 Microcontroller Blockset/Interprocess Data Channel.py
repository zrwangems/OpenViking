# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Test Bench Blocks/Interprocess_Data_Channel.md
"""块描述：Interprocess Data Channel（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interprocess Data Channel"
TITLE = "Interprocess Data Channel"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Test Bench Blocks/Interprocess_Data_Channel.md",
    "SoC Blockset/Processor Interconnect/Interprocess_Data_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对两个处理器之间的处理器间数据通道进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Interprocess Data Channel 模块模拟多处理器或由 OS 管理的 SoC 硬件板系列中可用的处理器间数据通道。该模块提供用于两个处理器之间异步数据传输的通道。此图显示了处理器间数据连接的概括视图。 注意 如果使用多处理器建模方法，并通过 Task Manager 用单个模型触发多个核，请使用 Interprocess Data Read 和 Interprocess Data Write 模块在核之间发送和接收数据。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("datain", "input", "输入数据消息 scalar"),
    ("dataout", "output", "输出数据消息 scalar"),
    ("overwritten", "output", "输出覆盖通知信号 scalar"),
    ("used", "output", "输出正在使用的缓冲区数量 scalar"),
    ("event", "output", "任务事件信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Circular FIFO depth", "Circular FIFO depth", "存储缓冲区数量", "value", "1"),
    ("Propagation delay", "Propagation delay", "数据通过通道的传播延迟", "choice", "1e-6"),
    ("Show event port", "Show event port", "启用任务事件端口的选项", "toggle", "off"),
    ("Show number of used circular FIFO", "Show number of used circular FIFO", "启用循环 FIFO 计数端口的选项", "toggle", "off"),
    ("Show when circular FIFO is overwritten", "Show when circular FIFO is overwritten", "启用显示循环 FIFO 覆盖的端口", "toggle", "off"),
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
    # Circular FIFO depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Circular FIFO depth")
    if _v in (None, ''):
        parts.append("存储缓冲区数量 = 1")
    else:
        parts.append("存储缓冲区数量 = " + _one(_v))
    # Propagation delay：选择量，按文档取值分支
    _v = _get(values, "Propagation delay")
    if _v is None:
        parts.append("数据通过通道的传播延迟 = 1e-6")
    elif _same(_v, "1e-6"):
        parts.append("数据通过通道的传播延迟 = 1e-6")
    elif _same(_v, "non-negative number"):
        parts.append("数据通过通道的传播延迟 = non-negative number")
    else:
        parts.append("数据通过通道的传播延迟 = " + _one(_v))
    # Show event port：开关量，if/else 分支
    _v = _get(values, "Show event port")
    if _v is None:
        parts.append("启用任务事件端口的选项 = 关")
    elif _on(_v):
        parts.append("启用任务事件端口的选项 = 开")
    else:
        parts.append("启用任务事件端口的选项 = 关")
    # Show number of used circular FIFO：开关量，if/else 分支
    _v = _get(values, "Show number of used circular FIFO")
    if _v is None:
        parts.append("启用循环 FIFO 计数端口的选项 = 关")
    elif _on(_v):
        parts.append("启用循环 FIFO 计数端口的选项 = 开")
    else:
        parts.append("启用循环 FIFO 计数端口的选项 = 关")
    # Show when circular FIFO is overwritten：开关量，if/else 分支
    _v = _get(values, "Show when circular FIFO is overwritten")
    if _v is None:
        parts.append("启用显示循环 FIFO 覆盖的端口 = 关")
    elif _on(_v):
        parts.append("启用显示循环 FIFO 覆盖的端口 = 开")
    else:
        parts.append("启用显示循环 FIFO 覆盖的端口 = 关")

