# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SoC Blockset/Memory/Memory_Channel.md
"""块描述：Memory Channel（SoC Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Channel"
TITLE = "Memory Channel"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "SoC Blockset/Memory/Memory_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过内存通道流式传输数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Memory Channel 模块通过外部存储器流式传输数据。 概念上，它建模一个算法与另一个算法之间通过共享内存进行的数据传输。算法可以是硬件逻辑（HW）、处理器模型或 I/O 设备。写入方算法从 Memory Controller 模块请求访问内存。授予访问权限后，写入方算法写入内存缓冲区。在模型中，数据存储被建模为通道中的缓冲区。部署到硬件时，数据被路由到外部共享内存。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("wrData", "input", "写入器数据总线信号 scalar | vector | matrix"),
    ("wrCtrlIn", "input", "写入器输入控制信号 bus"),
    ("rdCtrlIn", "input", "读取器输入控制信号 bus"),
    ("rdDone", "input", "完成读取的通知消息 scalar"),
    ("wrBurstDone", "input", "来自内存控制器的写入器控制输入 scalar"),
    ("rdBurstDone", "input", "来自内存控制器的读取器控制输入 scalar"),
    ("rdData", "output", "输出数据信号至数据消费方 scalar | vector | matrix"),
    ("rdEvent", "output", "任务读取事件信号 scalar"),
    ("wrEvent", "output", "任务写入事件信号 scalar"),
    ("wrDone", "output", "内存中已释放缓冲区的通知 scalar"),
    ("rdCtrlOut", "output", "从内存通道到数据消费方的读取器控制信号 bus"),
    ("wrCtrlOut", "output", "从内存通道到数据生产方的写入器控制信号 bus"),
    ("wrBurstReq", "output", "写入突发请求 scalar"),
    ("rdBurstReq", "output", "读取突发请求 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Hardware board", "Hardware board", "查看或修改当前硬件设置 Read-only: name of selected hardware board", "value", None),
    ("Show implementation info", "Show implementation info", "查看通道信息 Read-only: text window", "value", None),
    ("Enable memory simulation", "Enable memory simulation", "控制内存仿真精度", "toggle", "on"),
    ("Channel type", "Channel type", "选择通道协议 AXI4-Stream", "choice", "FIFO"),
    ("Region size (bytes)", "Region size (bytes)", "为区域分配的内存大小，以字节为单位 Read-only: calculated", "value", None),
    ("Buffer size (bytes)", "Buffer size (bytes)", "缓冲区大小，以字节为单位", "value", "1024"),
    ("Number of buffers", "Number of buffers", "区域中的缓冲区数量", "value", "8"),
    ("Burst length", "Burst length", "存储器事务的突发长度", "value", "1"),
    ("Use hardware board settings", "Use hardware board settings", "使用配置参数中的 Hardware Implementation 设置", "toggle", "on"),
    ("Reader/Writer use same values", "Reader/Writer use same values", "读取器和写入器使用相同的值", "toggle", "on"),
    ("FIFO depth (number of bursts)", "FIFO depth (number of bursts)", "数据", "value", "FIFO for data 12"),
    ("Almost full depth", "Almost full depth", "断言背压时的", "value", "FIFO when backpressure is asserted 8"),
    ("Clock frequency (MHz)", "Clock frequency (MHz)", "主数据通路的互连频率 100", "value", None),
    ("Data width (bits)", "Data width (bits)", "主数据通路的数据宽度", "value", "64"),
    ("Dimensions", "Dimensions", "输入数据信号的维度", "value", None),
    ("Data type", "Data type", "写入器数据的数据类型", "value", "double"),
    ("Sample time", "Sample time", "采样时间间隔", "value", "1"),
    ("Enable sample packing (last signal dimension as channel)", "Enable sample packing (last signal dimension as channel)", "在信号的最后一维打包数据", "toggle", "off"),
    ("Output data signal matches input", "Output data signal matches input", "读取器和写入器使用相同的值", "toggle", "on"),
    ("Inherit sample time offset", "Inherit sample time offset", "使读取端继承写入端的采样时间", "toggle", "on"),
    ("Use pixel clock sample times", "Use pixel clock sample times", "使用像素时钟采样时间", "toggle", "on"),
    ("Frame size", "Frame size", "帧尺寸 480p SDTV", "choice", "(720x480p)"),
    ("Launch performance plots", "Launch performance plots", "显示性能指标 button", "action", None),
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
        parts.append("查看或修改当前硬件设置 Read-only: name of selected hardware board = " + _one(_v))
    # Show implementation info：要填值或数据，取实例值或占位符
    _v = _get(values, "Show implementation info")
    if _v not in (None, ''):
        parts.append("查看通道信息 Read-only: text window = " + _one(_v))
    # Enable memory simulation：开关量，if/else 分支
    _v = _get(values, "Enable memory simulation")
    if _v is None:
        parts.append("控制内存仿真精度 = 开")
    elif _on(_v):
        parts.append("控制内存仿真精度 = 开")
    else:
        parts.append("控制内存仿真精度 = 关")
    # Channel type：选择量，按文档取值分支
    _v = _get(values, "Channel type")
    if _v is None:
        parts.append("选择通道协议 AXI4-Stream = FIFO")
    elif _same(_v, "FIFO"):
        parts.append("选择通道协议 AXI4-Stream = FIFO")
    elif _same(_v, "AXI4-Stream to Software via DMA"):
        parts.append("选择通道协议 AXI4-Stream = AXI4-Stream to Software via DMA")
    elif _same(_v, "Software to AXI4-Stream via DMA"):
        parts.append("选择通道协议 AXI4-Stream = Software to AXI4-Stream via DMA")
    elif _same(_v, "AXI4-Stream Video FIFO"):
        parts.append("选择通道协议 AXI4-Stream = AXI4-Stream Video FIFO")
    elif _same(_v, "AXI4-Stream Video Frame Buffer"):
        parts.append("选择通道协议 AXI4-Stream = AXI4-Stream Video Frame Buffer")
    elif _same(_v, "AXI4 Random Access"):
        parts.append("选择通道协议 AXI4-Stream = AXI4 Random Access")
    else:
        parts.append("选择通道协议 AXI4-Stream = " + _one(_v))
    # Region size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Region size (bytes)")
    if _v not in (None, ''):
        parts.append("为区域分配的内存大小，以字节为单位 Read-only: calculated = " + _one(_v))
    # Buffer size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size (bytes)")
    if _v in (None, ''):
        parts.append("缓冲区大小，以字节为单位 = 1024")
    else:
        parts.append("缓冲区大小，以字节为单位 = " + _one(_v))
    # Number of buffers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of buffers")
    if _v in (None, ''):
        parts.append("区域中的缓冲区数量 = 8")
    else:
        parts.append("区域中的缓冲区数量 = " + _one(_v))
    # Burst length：要填值或数据，取实例值或占位符
    _v = _get(values, "Burst length")
    if _v in (None, ''):
        parts.append("存储器事务的突发长度 = 1")
    else:
        parts.append("存储器事务的突发长度 = " + _one(_v))
    # Use hardware board settings：开关量，if/else 分支
    _v = _get(values, "Use hardware board settings")
    if _v is None:
        parts.append("使用配置参数中的 Hardware Implementation 设置 = 开")
    elif _on(_v):
        parts.append("使用配置参数中的 Hardware Implementation 设置 = 开")
    else:
        parts.append("使用配置参数中的 Hardware Implementation 设置 = 关")
    # Reader/Writer use same values：开关量，if/else 分支
    _v = _get(values, "Reader/Writer use same values")
    if _v is None:
        parts.append("读取器和写入器使用相同的值 = 开")
    elif _on(_v):
        parts.append("读取器和写入器使用相同的值 = 开")
    else:
        parts.append("读取器和写入器使用相同的值 = 关")
    # FIFO depth (number of bursts)：要填值或数据，取实例值或占位符
    _v = _get(values, "FIFO depth (number of bursts)")
    if _v in (None, ''):
        parts.append("数据 = FIFO 的深度 12")
    else:
        parts.append("数据 = " + _one(_v))
    # Almost full depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Almost full depth")
    if _v in (None, ''):
        parts.append("断言背压时的 = FIFO 深度 8")
    else:
        parts.append("断言背压时的 = " + _one(_v))
    # Clock frequency (MHz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock frequency (MHz)")
    if _v not in (None, ''):
        parts.append("主数据通路的互连频率 100 = " + _one(_v))
    # Data width (bits)：要填值或数据，取实例值或占位符
    _v = _get(values, "Data width (bits)")
    if _v in (None, ''):
        parts.append("主数据通路的数据宽度 = 64")
    else:
        parts.append("主数据通路的数据宽度 = " + _one(_v))
    # Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions")
    if _v not in (None, ''):
        parts.append("输入数据信号的维度 = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("写入器数据的数据类型 = double")
    else:
        parts.append("写入器数据的数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间间隔 = 1")
    else:
        parts.append("采样时间间隔 = " + _one(_v))
    # Enable sample packing (last signal dimension as channel)：开关量，if/else 分支
    _v = _get(values, "Enable sample packing (last signal dimension as channel)")
    if _v is None:
        parts.append("在信号的最后一维打包数据 = 关")
    elif _on(_v):
        parts.append("在信号的最后一维打包数据 = 开")
    else:
        parts.append("在信号的最后一维打包数据 = 关")
    # Output data signal matches input：开关量，if/else 分支
    _v = _get(values, "Output data signal matches input")
    if _v is None:
        parts.append("读取器和写入器使用相同的值 = 开")
    elif _on(_v):
        parts.append("读取器和写入器使用相同的值 = 开")
    else:
        parts.append("读取器和写入器使用相同的值 = 关")
    # Inherit sample time offset：开关量，if/else 分支
    _v = _get(values, "Inherit sample time offset")
    if _v is None:
        parts.append("使读取端继承写入端的采样时间 = 开")
    elif _on(_v):
        parts.append("使读取端继承写入端的采样时间 = 开")
    else:
        parts.append("使读取端继承写入端的采样时间 = 关")
    # Use pixel clock sample times：开关量，if/else 分支
    _v = _get(values, "Use pixel clock sample times")
    if _v is None:
        parts.append("使用像素时钟采样时间 = 开")
    elif _on(_v):
        parts.append("使用像素时钟采样时间 = 开")
    else:
        parts.append("使用像素时钟采样时间 = 关")
    # Frame size：选择量，按文档取值分支
    _v = _get(values, "Frame size")
    if _v is None:
        parts.append("帧尺寸 480p SDTV = (720x480p)")
    elif _same(_v, "(720x480p)"):
        parts.append("帧尺寸 480p SDTV = (720x480p)")
    else:
        parts.append("帧尺寸 480p SDTV = " + _one(_v))
    # Launch performance plots：按钮型，只有帮助说明
    parts.append("显示性能指标")

