# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SoC Blockset/Memory/AXI4_Video_Frame_Buffer.md
"""块描述：AXI4 Video Frame Buffer（SoC Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "AXI4 Video Frame Buffer"
TITLE = "AXI4 Video Frame Buffer"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SoC Blockset/Memory/AXI4_Video_Frame_Buffer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model connection between two hardware algorithms through external memory"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The AXI Video Frame Buffer block models a connection between two hardware algorithms through external memory, using full video frame buffers. The protocol is the MathWorks® streaming pixel protocol with back pressure."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("wrData", "input", "Writer data bus signal scalar | vector | matrix"),
    ("wrCtrlIn", "input", "Writer input control signal bus"),
    ("rdCtrlIn", "input", "Reader input control signal bus"),
    ("rdData", "output", "Output data signal to data consumer scalar | vector | matrix"),
    ("rdCtrlOut", "output", "Reader control signal from memory channel to data consumer bus"),
    ("wrCtrlOut", "output", "Writer control signal from memory channel to data producer bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Memory simulation", "Memory simulation", "Set simulation timing accuracy", "choice", "Burst accurate"),
    ("Memory selection", "Memory selection", "Choose between memory regions", "choice", "PS memory"),
    ("Region size (bytes)", "Region size (bytes)", "Size of the allocated memory region, in bytes Read-only: calculated", "value", None),
    ("Frame size", "Frame size", "Frame dimensions 1080p HDTV (1920x1080p)", "value", None),
    ("Number of Frames", "Number of Frames", "Number of buffers in region", "value", "3"),
    ("Burst length", "Burst length", "Burst length for memory transactions", "value", "256"),
    ("FIFO depth (number of bursts)", "FIFO depth (number of bursts)", "Depth of", "value", "FIFO for data 8"),
    ("FIFO almost-full depth (number of bursts)", "FIFO almost-full depth (number of bursts)", "Depth of", "value", "FIFO when backpressure is asserted 6"),
    ("Clock frequency (MHz)", "Clock frequency (MHz)", "Interconnect frequency of manager datapath 100", "value", None),
    ("Data width (bits)", "Data width (bits)", "Data width of manager datapath", "value", "64"),
    ("Dimensions", "Dimensions", "Dimensions of video data", "value", "[1 3]"),
    ("Data type", "Data type", "Data type of video pixel", "choice", "uint8"),
    ("Sample time", "Sample time", "Time interval of sampling", "value", "1"),
    ("Enable sample packing (last signal dimension as channel)", "Enable sample packing (last signal dimension as channel)", "Pack data on last dimension of signal", "toggle", "on"),
    ("Inherit sample time offset", "Inherit sample time offset", "Make reader inherit sample time from writer", "toggle", "on"),
    ("Use pixel clock sample times", "Use pixel clock sample times", "Use pixel clock sample time", "toggle", "off"),
    ("View performance plots", "View performance plots", "Display performance metrics button", "action", None),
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
    # Memory simulation：选择量，按文档取值分支
    _v = _get(values, "Memory simulation")
    if _v is None:
        parts.append("Set simulation timing accuracy = Burst accurate")
    elif _same(_v, "Burst accurate"):
        parts.append("Set simulation timing accuracy = Burst accurate")
    elif _same(_v, "Protocol accurate"):
        parts.append("Set simulation timing accuracy = Protocol accurate")
    elif _same(_v, "Behavioral"):
        parts.append("Set simulation timing accuracy = Behavioral")
    else:
        parts.append("Set simulation timing accuracy = " + _one(_v))
    # Memory selection：选择量，按文档取值分支
    _v = _get(values, "Memory selection")
    if _v is None:
        parts.append("Choose between memory regions = PS memory")
    elif _same(_v, "PS memory"):
        parts.append("Choose between memory regions = PS memory")
    elif _same(_v, "PL memory"):
        parts.append("Choose between memory regions = PL memory")
    else:
        parts.append("Choose between memory regions = " + _one(_v))
    # Region size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Region size (bytes)")
    if _v not in (None, ''):
        parts.append("Size of the allocated memory region, in bytes Read-only: calculated = " + _one(_v))
    # Frame size：要填值或数据，取实例值或占位符
    _v = _get(values, "Frame size")
    if _v not in (None, ''):
        parts.append("Frame dimensions 1080p HDTV (1920x1080p) = " + _one(_v))
    # Number of Frames：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Frames")
    if _v in (None, ''):
        parts.append("Number of buffers in region = 3")
    else:
        parts.append("Number of buffers in region = " + _one(_v))
    # Burst length：要填值或数据，取实例值或占位符
    _v = _get(values, "Burst length")
    if _v in (None, ''):
        parts.append("Burst length for memory transactions = 256")
    else:
        parts.append("Burst length for memory transactions = " + _one(_v))
    # FIFO depth (number of bursts)：要填值或数据，取实例值或占位符
    _v = _get(values, "FIFO depth (number of bursts)")
    if _v in (None, ''):
        parts.append("Depth of = FIFO for data 8")
    else:
        parts.append("Depth of = " + _one(_v))
    # FIFO almost-full depth (number of bursts)：要填值或数据，取实例值或占位符
    _v = _get(values, "FIFO almost-full depth (number of bursts)")
    if _v in (None, ''):
        parts.append("Depth of = FIFO when backpressure is asserted 6")
    else:
        parts.append("Depth of = " + _one(_v))
    # Clock frequency (MHz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock frequency (MHz)")
    if _v not in (None, ''):
        parts.append("Interconnect frequency of manager datapath 100 = " + _one(_v))
    # Data width (bits)：要填值或数据，取实例值或占位符
    _v = _get(values, "Data width (bits)")
    if _v in (None, ''):
        parts.append("Data width of manager datapath = 64")
    else:
        parts.append("Data width of manager datapath = " + _one(_v))
    # Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions")
    if _v in (None, ''):
        parts.append("Dimensions of video data = [1 3]")
    else:
        parts.append("Dimensions of video data = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Data type of video pixel = uint8")
    elif _same(_v, "uint8"):
        parts.append("Data type of video pixel = uint8")
    elif _same(_v, "uint16"):
        parts.append("Data type of video pixel = uint16")
    elif _same(_v, "uint32"):
        parts.append("Data type of video pixel = uint32")
    elif _same(_v, "uint64"):
        parts.append("Data type of video pixel = uint64")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Data type of video pixel = fixdt(1,16,0)")
    else:
        parts.append("Data type of video pixel = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Time interval of sampling = 1")
    else:
        parts.append("Time interval of sampling = " + _one(_v))
    # Enable sample packing (last signal dimension as channel)：开关量，if/else 分支
    _v = _get(values, "Enable sample packing (last signal dimension as channel)")
    if _v is None:
        parts.append("Pack data on last dimension of signal = on")
    elif _on(_v):
        parts.append("Pack data on last dimension of signal = on")
    else:
        parts.append("Pack data on last dimension of signal = off")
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
        parts.append("Use pixel clock sample time = off")
    elif _on(_v):
        parts.append("Use pixel clock sample time = on")
    else:
        parts.append("Use pixel clock sample time = off")
    # View performance plots：按钮型，只有帮助说明
    parts.append("Display performance metrics")

