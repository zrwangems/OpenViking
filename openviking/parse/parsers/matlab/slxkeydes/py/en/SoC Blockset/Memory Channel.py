# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SoC Blockset/Memory/Memory_Channel.md
"""块描述：Memory Channel（SoC Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Channel"
TITLE = "Memory Channel"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SoC Blockset/Memory/Memory_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Stream data through a memory channel"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Memory Channel block streams data through external memory. Conceptually, it models data transfer between one algorithm and another, through shared memory. The algorithm can be hardware logic (HW), a processor model, or I/O devices."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("wrData", "input", "Writer data bus signal scalar | vector | matrix"),
    ("wrCtrlIn", "input", "Writer input control signal bus"),
    ("rdCtrlIn", "input", "Reader input control signal bus"),
    ("rdDone", "input", "Notification message of completed read scalar"),
    ("wrBurstDone", "input", "Writer control input from memory controller scalar"),
    ("rdBurstDone", "input", "Reader control input from memory controller scalar"),
    ("rdData", "output", "Output data signal to data consumer scalar | vector | matrix"),
    ("rdEvent", "output", "Task read event signal scalar"),
    ("wrEvent", "output", "Task write event signal scalar"),
    ("wrDone", "output", "Notification of freed buffer in memory scalar"),
    ("rdCtrlOut", "output", "Reader control signal from memory channel to data consumer bus"),
    ("wrCtrlOut", "output", "Writer control signal from memory channel to data producer bus"),
    ("wrBurstReq", "output", "Write burst request scalar"),
    ("rdBurstReq", "output", "Read burst request scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Hardware board", "Hardware board", "View or modify current hardware settings Read-only: name of selected hardware board", "value", None),
    ("Show implementation info", "Show implementation info", "View channel information Read-only: text window", "value", None),
    ("Enable memory simulation", "Enable memory simulation", "Control memory simulation accuracy", "toggle", "on"),
    ("Channel type", "Channel type", "Choose channel protocol AXI4-Stream", "choice", "FIFO"),
    ("Region size (bytes)", "Region size (bytes)", "Size of memory allocated for region, in bytes Read-only: calculated", "value", None),
    ("Buffer size (bytes)", "Buffer size (bytes)", "Size of buffer, in bytes", "value", "1024"),
    ("Number of buffers", "Number of buffers", "Number of buffers in region", "value", "8"),
    ("Burst length", "Burst length", "Burst length for memory transactions", "value", "1"),
    ("Use hardware board settings", "Use hardware board settings", "Use the Hardware Implementation settings from the configuration parameters", "toggle", "on"),
    ("Reader/Writer use same values", "Reader/Writer use same values", "Reader and writer use the same values", "toggle", "on"),
    ("FIFO depth (number of bursts)", "FIFO depth (number of bursts)", "Depth of", "value", "FIFO for data 12"),
    ("Almost full depth", "Almost full depth", "Depth of", "value", "FIFO when backpressure is asserted 8"),
    ("Clock frequency (MHz)", "Clock frequency (MHz)", "Interconnect frequency of master datapath 100", "value", None),
    ("Data width (bits)", "Data width (bits)", "Data width of master datapath", "value", "64"),
    ("Dimensions", "Dimensions", "Dimensions of input data signal", "value", None),
    ("Data type", "Data type", "Data type of writer data", "value", "double"),
    ("Sample time", "Sample time", "Time interval of sampling", "value", "1"),
    ("Enable sample packing (last signal dimension as channel)", "Enable sample packing (last signal dimension as channel)", "Pack data on the last dimension of the signal", "toggle", "off"),
    ("Output data signal matches input", "Output data signal matches input", "Reader and writer use the same values", "toggle", "on"),
    ("Inherit sample time offset", "Inherit sample time offset", "Make reader inherit sample time from writer", "toggle", "on"),
    ("Use pixel clock sample times", "Use pixel clock sample times", "Use the pixel clock sample time", "toggle", "on"),
    ("Frame size", "Frame size", "Frame dimensions 480p SDTV", "choice", "(720x480p)"),
    ("Launch performance plots", "Launch performance plots", "Display performance metrics button", "action", None),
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
    # Hardware board：要填值或数据，取实例值或占位符
    _v = _get(values, "Hardware board")
    if _v not in (None, ''):
        parts.append("View or modify current hardware settings Read-only: name of selected hardware board = " + _one(_v))
    # Show implementation info：要填值或数据，取实例值或占位符
    _v = _get(values, "Show implementation info")
    if _v not in (None, ''):
        parts.append("View channel information Read-only: text window = " + _one(_v))
    # Enable memory simulation：开关量，if/else 分支
    _v = _get(values, "Enable memory simulation")
    if _v is None:
        parts.append("Control memory simulation accuracy = on")
    elif _on(_v):
        parts.append("Control memory simulation accuracy = on")
    else:
        parts.append("Control memory simulation accuracy = off")
    # Channel type：选择量，按文档取值分支
    _v = _get(values, "Channel type")
    if _v is None:
        parts.append("Choose channel protocol AXI4-Stream = FIFO")
    elif _same(_v, "FIFO"):
        parts.append("Choose channel protocol AXI4-Stream = FIFO")
    elif _same(_v, "AXI4-Stream to Software via DMA"):
        parts.append("Choose channel protocol AXI4-Stream = AXI4-Stream to Software via DMA")
    elif _same(_v, "Software to AXI4-Stream via DMA"):
        parts.append("Choose channel protocol AXI4-Stream = Software to AXI4-Stream via DMA")
    elif _same(_v, "AXI4-Stream Video FIFO"):
        parts.append("Choose channel protocol AXI4-Stream = AXI4-Stream Video FIFO")
    elif _same(_v, "AXI4-Stream Video Frame Buffer"):
        parts.append("Choose channel protocol AXI4-Stream = AXI4-Stream Video Frame Buffer")
    elif _same(_v, "AXI4 Random Access"):
        parts.append("Choose channel protocol AXI4-Stream = AXI4 Random Access")
    else:
        parts.append("Choose channel protocol AXI4-Stream = " + _one(_v))
    # Region size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Region size (bytes)")
    if _v not in (None, ''):
        parts.append("Size of memory allocated for region, in bytes Read-only: calculated = " + _one(_v))
    # Buffer size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size (bytes)")
    if _v in (None, ''):
        parts.append("Size of buffer, in bytes = 1024")
    else:
        parts.append("Size of buffer, in bytes = " + _one(_v))
    # Number of buffers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of buffers")
    if _v in (None, ''):
        parts.append("Number of buffers in region = 8")
    else:
        parts.append("Number of buffers in region = " + _one(_v))
    # Burst length：要填值或数据，取实例值或占位符
    _v = _get(values, "Burst length")
    if _v in (None, ''):
        parts.append("Burst length for memory transactions = 1")
    else:
        parts.append("Burst length for memory transactions = " + _one(_v))
    # Use hardware board settings：开关量，if/else 分支
    _v = _get(values, "Use hardware board settings")
    if _v is None:
        parts.append("Use the Hardware Implementation settings from the configuration parameters = on")
    elif _on(_v):
        parts.append("Use the Hardware Implementation settings from the configuration parameters = on")
    else:
        parts.append("Use the Hardware Implementation settings from the configuration parameters = off")
    # Reader/Writer use same values：开关量，if/else 分支
    _v = _get(values, "Reader/Writer use same values")
    if _v is None:
        parts.append("Reader and writer use the same values = on")
    elif _on(_v):
        parts.append("Reader and writer use the same values = on")
    else:
        parts.append("Reader and writer use the same values = off")
    # FIFO depth (number of bursts)：要填值或数据，取实例值或占位符
    _v = _get(values, "FIFO depth (number of bursts)")
    if _v in (None, ''):
        parts.append("Depth of = FIFO for data 12")
    else:
        parts.append("Depth of = " + _one(_v))
    # Almost full depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Almost full depth")
    if _v in (None, ''):
        parts.append("Depth of = FIFO when backpressure is asserted 8")
    else:
        parts.append("Depth of = " + _one(_v))
    # Clock frequency (MHz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock frequency (MHz)")
    if _v not in (None, ''):
        parts.append("Interconnect frequency of master datapath 100 = " + _one(_v))
    # Data width (bits)：要填值或数据，取实例值或占位符
    _v = _get(values, "Data width (bits)")
    if _v in (None, ''):
        parts.append("Data width of master datapath = 64")
    else:
        parts.append("Data width of master datapath = " + _one(_v))
    # Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions")
    if _v not in (None, ''):
        parts.append("Dimensions of input data signal = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Data type of writer data = double")
    else:
        parts.append("Data type of writer data = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Time interval of sampling = 1")
    else:
        parts.append("Time interval of sampling = " + _one(_v))
    # Enable sample packing (last signal dimension as channel)：开关量，if/else 分支
    _v = _get(values, "Enable sample packing (last signal dimension as channel)")
    if _v is None:
        parts.append("Pack data on the last dimension of the signal = off")
    elif _on(_v):
        parts.append("Pack data on the last dimension of the signal = on")
    else:
        parts.append("Pack data on the last dimension of the signal = off")
    # Output data signal matches input：开关量，if/else 分支
    _v = _get(values, "Output data signal matches input")
    if _v is None:
        parts.append("Reader and writer use the same values = on")
    elif _on(_v):
        parts.append("Reader and writer use the same values = on")
    else:
        parts.append("Reader and writer use the same values = off")
    # Inherit sample time offset：开关量，if/else 分支
    _v = _get(values, "Inherit sample time offset")
    if _v is None:
        parts.append("Make reader inherit sample time from writer = on")
    elif _on(_v):
        parts.append("Make reader inherit sample time from writer = on")
    else:
        parts.append("Make reader inherit sample time from writer = off")
    # Use pixel clock sample times：开关量，if/else 分支
    _v = _get(values, "Use pixel clock sample times")
    if _v is None:
        parts.append("Use the pixel clock sample time = on")
    elif _on(_v):
        parts.append("Use the pixel clock sample time = on")
    else:
        parts.append("Use the pixel clock sample time = off")
    # Frame size：选择量，按文档取值分支
    _v = _get(values, "Frame size")
    if _v is None:
        parts.append("Frame dimensions 480p SDTV = (720x480p)")
    elif _same(_v, "(720x480p)"):
        parts.append("Frame dimensions 480p SDTV = (720x480p)")
    else:
        parts.append("Frame dimensions 480p SDTV = " + _one(_v))
    # Launch performance plots：按钮型，只有帮助说明
    parts.append("Display performance metrics")

