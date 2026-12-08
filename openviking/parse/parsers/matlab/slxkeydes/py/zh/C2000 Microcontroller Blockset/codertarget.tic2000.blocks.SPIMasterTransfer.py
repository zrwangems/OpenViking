# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/SPI_Controller_Transfer.md
"""块描述：codertarget.tic2000.blocks.SPIMasterTransfer（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.tic2000.blocks.SPIMasterTransfer"
TITLE = "SPI Controller Transfer"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C2803x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C2805x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C2806x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C280x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C281x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C2833x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/C2834x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F280013x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F280015x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28002x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28003x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28004x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F2807x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F2837xD/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F2837xS/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28p55x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28p65x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/SPI_Controller_Transfer.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/SPI_Controller_Transfer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "向 SPI 外设写入数据和从 SPI 外设读取数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "C28x SPI Controller Transfer 模块通过串行外设接口 (SPI) 向外围设备写入数据和从外围设备读取数据。该模块以控制器模式运行。该模块输出一个与输入值大小和数据类型相同的数组。您可以将此块与 Byte Pack 和 Byte Unpack 模块一起使用，以进行异构数据类型传输。 注意 要使用同一个 SPI 模块与多个外设通信，请使用同一个模块的多个 SPI 模块实例，并为每个实例配置唯一的片选信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tx", "input", "写入 SPI 外围设备 (MOSI) 寄存器的数据 向量"),
    ("Rx", "output", "从 SPI 外围设备 (MISO) 寄存器读取的数据 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("SPI module", "SPI 模块", "SPI 模块用于写入和读取数据", "choice", "SPI_A"),
    ("Clock polarity", "时钟极性", "SPI 时钟极性", "choice", "Rising_edge"),
    ("Clock phase", "时钟相位", "SPI 时钟相位", "choice", "No_delay"),
    ("Enable register address", "启用寄存器地址", "启用 SPI 寄存器地址", "toggle", "on"),
    ("Register address", "寄存器地址", "SPI 寄存器地址", "value", "0"),
    ("Data bits", "数据位", "SPI 传输中的位数", "value", "SPI transfer 8"),
    ("Chip select calling method", "片选调用方法", "选择 SPI 外围设备的方法 由", "choice", "SPI peripheral"),
    ("Chip select pin polarity", "片选引脚极性", "SPI 外设选择引脚极性", "choice", "Active low"),
    ("Chip select pin", "片选引脚", "SPI 外设选择引脚", "value", "1"),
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
        parts.append("SPI 模块用于写入和读取数据 = SPI_A")
    elif _same(_v, "SPI_A"):
        parts.append("SPI 模块用于写入和读取数据 = SPI_A")
    elif _same(_v, "SPI_B"):
        parts.append("SPI 模块用于写入和读取数据 = SPI_B")
    elif _same(_v, "SPI_C"):
        parts.append("SPI 模块用于写入和读取数据 = SPI_C")
    elif _same(_v, "SPI_D"):
        parts.append("SPI 模块用于写入和读取数据 = SPI_D")
    else:
        parts.append("SPI 模块用于写入和读取数据 = " + _one(_v))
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
    # 启用寄存器地址：开关量，if/else 分支
    _v = _get(values, "Enable register address")
    if _v is None:
        parts.append("启用 SPI 寄存器地址 = 开")
    elif _on(_v):
        parts.append("启用 SPI 寄存器地址 = 开")
    else:
        parts.append("启用 SPI 寄存器地址 = 关")
    # 寄存器地址：要填值或数据，取实例值或占位符
    _v = _get(values, "Register address")
    if _v in (None, ''):
        parts.append("SPI 寄存器地址 = 0")
    else:
        parts.append("SPI 寄存器地址 = " + _one(_v))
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
        parts.append("SPI 外设选择引脚 = 1")
    else:
        parts.append("SPI 外设选择引脚 = " + _one(_v))

