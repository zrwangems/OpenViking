# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/SPI_Receive.md
"""块描述：codertarget.tic2000.blocks.SPIRead（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.tic2000.blocks.SPIRead"
TITLE = "SPI Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C2803x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C280x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C281x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28p55x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/SPI_Receive.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/SPI_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过目标设备上的串行外设接口 (SPI) 接收数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SPI Receive 模块支持处理器与外部外设或其他控制器之间的同步串行外设输入/输出端口通信。该模块既可以运行在外设模式下，也可以运行在控制器模式下。在控制器模式下，SPISIMO 引脚发送数据，SPISOMI 引脚接收数据。选择控制器模式时，SPI 通过发送串行时钟信号 (SPICLK) 来启动数据传输，该信号用于整个串行通信链路。数据传输与此 SPICLK 同步，这使得控制器和外设能够同时发送和接收数据。时钟的最大频率是处理器时钟频率的四分之一。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Rx", "output", "SPI 接收数据 向量"),
    ("Status", "output", "SPI 接收状态 0 | 1 | 2"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("SPI module", "SPI 模块", "用于读取数据的 SPI 模块", "choice", "SPI_A"),
    ("Clock polarity", "时钟极性", "SPI 时钟极性", "choice", "Rising_edge"),
    ("Clock phase", "时钟相位", "SPI 时钟相位", "choice", "No_delay"),
    ("Output data length", "输出数据长度", "SPI 输出数据长度", "value", "1"),
    ("Enable blocking mode", "启用阻塞模式", "启用 SPI 阻塞模式", "toggle", "off"),
    ("Sample time", "采样时间", "SPI 采样时间选择", "value", "0.1"),
    ("Data bits", "数据位", "SPI 传输中的位数", "value", "SPI transfer 8"),
    ("Chip select calling method", "片选调用方法", "选择 SPI 外围设备的方法 由", "choice", "SPI peripheral"),
    ("Chip select pin polarity", "片选引脚极性", "SPI 外设选择引脚极性", "choice", "Active low"),
    ("Chip select pin", "片选引脚", "SPI 外设选择引脚", "value", "0"),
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
    # SPI 模块：选择量，按文档取值分支
    _v = _get(values, "SPI module")
    if _v is None:
        parts.append("用于读取数据的 SPI 模块 = SPI_A")
    elif _same(_v, "SPI_A"):
        parts.append("用于读取数据的 SPI 模块 = SPI_A")
    elif _same(_v, "SPI_B"):
        parts.append("用于读取数据的 SPI 模块 = SPI_B")
    elif _same(_v, "SPI_C"):
        parts.append("用于读取数据的 SPI 模块 = SPI_C")
    elif _same(_v, "SPI_D"):
        parts.append("用于读取数据的 SPI 模块 = SPI_D")
    else:
        parts.append("用于读取数据的 SPI 模块 = " + _one(_v))
    # 时钟极性：选择量，按文档取值分支
    _v = _get(values, "Clock polarity")
    if _v is None:
        parts.append("SPI 时钟极性 = Rising_edge")
    elif _same(_v, "Rising_edge"):
        parts.append("SPI 时钟极性 = Rising_edge")
    elif _same(_v, "Falling_edge"):
        parts.append("SPI 时钟极性 = Falling_edge")
    else:
        parts.append("SPI 时钟极性 = " + _one(_v))
    # 时钟相位：选择量，按文档取值分支
    _v = _get(values, "Clock phase")
    if _v is None:
        parts.append("SPI 时钟相位 = No_delay")
    elif _same(_v, "No_delay"):
        parts.append("SPI 时钟相位 = No_delay")
    elif _same(_v, "Delay_half_cycle"):
        parts.append("SPI 时钟相位 = Delay_half_cycle")
    else:
        parts.append("SPI 时钟相位 = " + _one(_v))
    # 输出数据长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data length")
    if _v in (None, ''):
        parts.append("SPI 输出数据长度 = 1")
    else:
        parts.append("SPI 输出数据长度 = " + _one(_v))
    # 启用阻塞模式：开关量，if/else 分支
    _v = _get(values, "Enable blocking mode")
    if _v is None:
        parts.append("启用 SPI 阻塞模式 = 关")
    elif _on(_v):
        parts.append("启用 SPI 阻塞模式 = 开")
    else:
        parts.append("启用 SPI 阻塞模式 = 关")
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("SPI 采样时间选择 = 0.1")
    else:
        parts.append("SPI 采样时间选择 = " + _one(_v))
    # 数据位：要填值或数据，取实例值或占位符
    _v = _get(values, "Data bits")
    if _v in (None, ''):
        parts.append("SPI 传输中的位数 = 8")
    else:
        parts.append("SPI 传输中的位数 = " + _one(_v))
    # 片选调用方法：选择量，按文档取值分支
    _v = _get(values, "Chip select calling method")
    if _v is None:
        parts.append("选择 SPI 外围设备的方法 由 = SPI 外设提供")
    elif _same(_v, "SPI peripheral"):
        parts.append("选择 SPI 外围设备的方法 由 = SPI 外设提供")
    elif _same(_v, "Explicit GPIO calls"):
        parts.append("选择 SPI 外围设备的方法 由 = 显式 GPIO 调用")
    else:
        parts.append("选择 SPI 外围设备的方法 由 = " + _one(_v))
    # 片选引脚极性：选择量，按文档取值分支
    _v = _get(values, "Chip select pin polarity")
    if _v is None:
        parts.append("SPI 外设选择引脚极性 = 低电平有效")
    elif _same(_v, "Active low"):
        parts.append("SPI 外设选择引脚极性 = 低电平有效")
    elif _same(_v, "Active high"):
        parts.append("SPI 外设选择引脚极性 = 高电平有效")
    else:
        parts.append("SPI 外设选择引脚极性 = " + _one(_v))
    # 片选引脚：要填值或数据，取实例值或占位符
    _v = _get(values, "Chip select pin")
    if _v in (None, ''):
        parts.append("SPI 外设选择引脚 = 0")
    else:
        parts.append("SPI 外设选择引脚 = " + _one(_v))

