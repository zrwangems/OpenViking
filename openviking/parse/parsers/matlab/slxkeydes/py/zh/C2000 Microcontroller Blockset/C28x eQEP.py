# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2803x/eQEP.md
"""块描述：C28x eQEP（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x eQEP"
TITLE = "eQEP"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2803x/eQEP.md",
    "C2000 Microcontroller Blockset/C2805x/eQEP.md",
    "C2000 Microcontroller Blockset/C2806x/eQEP.md",
    "C2000 Microcontroller Blockset/C280x/eQEP.md",
    "C2000 Microcontroller Blockset/C2833x/eQEP.md",
    "C2000 Microcontroller Blockset/C2834x/eQEP.md",
    "C2000 Microcontroller Blockset/F280013x/eQEP.md",
    "C2000 Microcontroller Blockset/F280015x/eQEP.md",
    "C2000 Microcontroller Blockset/F28002x/eQEP.md",
    "C2000 Microcontroller Blockset/F28003x/eQEP.md",
    "C2000 Microcontroller Blockset/F28004x/eQEP.md",
    "C2000 Microcontroller Blockset/F2807x/eQEP.md",
    "C2000 Microcontroller Blockset/F2837xD/eQEP.md",
    "C2000 Microcontroller Blockset/F2837xS/eQEP.md",
    "C2000 Microcontroller Blockset/F28p55x/eQEP.md",
    "C2000 Microcontroller Blockset/F28p65x/eQEP.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/eQEP.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/eQEP.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/eQEP.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于推导位置、方向和速度的正交编码器脉冲模块"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "增强型正交编码器脉冲 (eQEP) 模块与线性或旋转增量编码器配合使用，以从旋转电机获取位置、方向和速度信息。 eQEP 外设模块的输入包括 QEPA、QEPB、QEPI（索引）和 QEPS（选通）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("swi", "input", "动态更新位置计数器的初始化值 scalar"),
    ("cmp", "input", "用于比较位置的值 scalar"),
    ("iel", "input", "软件索引标记 scalar"),
    ("qposcnt", "output", "位置计数器信号 scalar"),
    ("pcef", "output", "发生错误时的位置计数器错误标志 scalar"),
    ("qdf", "output", "正交模块的方向标志 scalar"),
    ("qctmr", "output", "捕获定时器信号 scalar"),
    ("qcprd", "output", "捕获周期信号 scalar"),
    ("coef", "output", "eQEP 溢出错误标志 scalar"),
    ("cdef", "output", "方向变化错误标志 scalar"),
    ("qctmrlat", "output", "捕获定时器锁存值 scalar"),
    ("qcprdlat", "output", "捕获定时器周期锁存值 scalar"),
    ("qposlat", "output", "位置计数器锁存值 scalar"),
    ("qposilat", "output", "在索引事件时锁存位置计数器 scalar"),
    ("qposslat", "output", "在选通事件时锁存位置计数器 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "Module", "用于获取位置、方向和速度的 eQEP 模块", "choice", "eQEP1"),
    ("Position counter mode", "Position counter mode", "与 eQEP 外设输入编码方式相匹配的模式", "choice", "Quadrature-count"),
    ("Positive rotation", "Positive rotation", "旋转方向", "choice", "Clockwise"),
    ("External clock rate", "External clock rate", "测量分辨率 2x", "choice", "resolution: Count the rising/falling edge"),
    ("Quadrature direction flag output port", "Quadrature direction flag output port", "创建方向标志端口", "toggle", "off"),
    ("Invert input QEPxX polarity", "Invert input QEPxX polarity", "反转 eQEP 输入的极性", "toggle", "off"),
    ("Index pulse gating option", "Index pulse gating option", "使能索引脉冲由选通输入进行门控", "toggle", "off"),
    ("Sample time", "Sample time", "模块读取位置计数器的频率", "value", "0.0001"),
    ("Output position counter", "Output position counter", "输出位置计数器信号", "toggle", "on"),
    ("Maximum position counter value (0~4294967295)", "Maximum position counter value (0~4294967295)", "指定位置计数器最大值", "value", "4294967295"),
    ("Enable set to init value on index event", "Enable set to init value on index event", "使能设置位置计数器初始化值的选项", "toggle", "off"),
    ("Set to init value on index event", "Set to init value on index event", "位置计数器的初始化值", "choice", "Rising edge"),
    ("Enable set to init value on strobe event", "Enable set to init value on strobe event", "使能设置位置计数器初始化值的选项", "toggle", "off"),
    ("Set to init value on strobe event", "Set to init value on strobe event", "设置位置计数器的初始化值", "choice", "Rising edge"),
    ("Enable software initialization", "Enable software initialization", "使能设置位置计数器初始化值的选项", "toggle", "off"),
    ("Software initialization source", "Software initialization source", "指定位置计数器的初始化源", "choice", "Input port"),
    ("Initialization value (0~4294967295)", "Initialization value (0~4294967295)", "位置计数器的初始化值", "value", "2147483648"),
    ("Position counter reset mode", "Position counter reset mode", "复位位置计数器", "choice", "Reset on an index event"),
    ("Output position counter error flag", "Output position counter error flag", "发生错误时输出位置计数器错误标志", "toggle", "off"),
    ("Output latch position counter on index event", "Output latch position counter on index event", "在索引事件时锁存位置计数器", "toggle", "off"),
    ("Index event latch of position counter", "Index event latch of position counter", "将位置计数器配置为在事件发生时锁存", "choice", "Rising edge"),
    ("Output latch position counter on strobe event", "Output latch position counter on strobe event", "在选通事件时锁存位置计数器", "toggle", "off"),
    ("Strobe event of latched position counter", "Strobe event of latched position counter", "将位置计数器配置为在选通事件时锁存", "choice", "Rising edge"),
    ("Enable QEP capture", "Enable QEP capture", "启用边沿捕获单元", "toggle", "off"),
    ("Output capture timer", "Output capture timer", "输出捕获定时器", "toggle", "off"),
    ("Output capture period timer", "Output capture period timer", "输出捕获周期", "toggle", "off"),
    ("eQEP capture timer prescaler", "eQEP capture timer prescaler", "对捕获定时器时钟频率进行预分频", "value", "128"),
    ("Unit position event prescaler", "Unit position event prescaler", "对正交时钟进行预分频", "value", "128"),
    ("Enable and output overflow error flag", "Enable and output overflow error flag", "捕获定时器溢出时输出溢出错误标志", "toggle", "off"),
    ("Enable and output direction change error flag", "Enable and output direction change error flag", "输出方向变化错误标志", "toggle", "off"),
    ("Capture timer and position", "Capture timer and position", "QEP 捕获锁存模式", "choice", "On position counter read"),
    ("Unit timer period (0~4294967295)", "Unit timer period (0~4294967295)", "设置单位定时器周期", "choice", "100000000"),
    ("Output capture timer latched value", "Output capture timer latched value", "输出捕获定时器锁存值", "toggle", "off"),
    ("Output capture timer period latched value", "Output capture timer period latched value", "输出捕获定时器周期锁存值", "toggle", "off"),
    ("Output position counter latched value", "Output position counter latched value", "输出位置计数器锁存值", "toggle", "off"),
    ("Enable position-compare sync signal output", "Enable position-compare sync signal output", "启用位置比较同步信号输出", "toggle", "off"),
    ("Sync output pin selection", "Sync output pin selection", "用于同步信号的 GPIO 引脚", "choice", "Index pin is used for sync output"),
    ("Compare value source", "Compare value source", "位置比较值的来源", "choice", "Specify via dialog"),
    ("Position compare shadow load mode", "Position compare shadow load mode", "用于生成位置比较同步信号的影子模式 Load on", "choice", "QPOSCNT=0"),
    ("Position compare value (0~4294967295)", "Position compare value (0~4294967295)", "用于比较位置的值", "choice", "4294967295"),
    ("Sync output pulse width (1~4096)", "Sync output pulse width (1~4096)", "位置比较同步输出信号的脉冲宽度", "choice", "1"),
    ("Polarity of sync output", "Polarity of sync output", "同步输出的极性", "choice", "Active high"),
    ("Watchdog timer enable", "Watchdog timer enable", "启用看门狗超时标志", "toggle", "off"),
    ("Watchdog timer", "Watchdog timer", "看门狗定时器的超时值", "choice", "65535"),
    ("Position counter error interrupt enable", "Position counter error interrupt enable", "启用位置计数器错误中断", "toggle", "off"),
    ("Quadrature phase error interrupt enable", "Quadrature phase error interrupt enable", "启用正交相位错误中断", "toggle", "off"),
    ("Quadrature direction change interrupt enable", "Quadrature direction change interrupt enable", "启用正交方向改变中断", "toggle", "off"),
    ("Watchdog timeout interrupt enable", "Watchdog timeout interrupt enable", "启用看门狗超时中断", "toggle", "off"),
    ("Position counter underflow interrupt enable", "Position counter underflow interrupt enable", "启用位置计数器下溢中断", "toggle", "off"),
    ("Position counter overflow interrupt enable", "Position counter overflow interrupt enable", "启用位置计数器溢出中断", "toggle", "off"),
    ("Position-compare ready interrupt enable", "Position-compare ready interrupt enable", "启用位置比较就绪中断", "toggle", "off"),
    ("Position-compare match interrupt enable", "Position-compare match interrupt enable", "启用位置比较匹配中断", "toggle", "off"),
    ("Strobe event latch interrupt enable", "Strobe event latch interrupt enable", "启用选通事件锁存中断", "toggle", "off"),
    ("Index event latch interrupt enable", "Index event latch interrupt enable", "启用索引事件锁存中断", "toggle", "off"),
    ("Unit timeout interrupt enable", "Unit timeout interrupt enable", "启用单元超时中断", "toggle", "off"),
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
    # Module：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("用于获取位置、方向和速度的 eQEP 模块 = eQEP1")
    elif _same(_v, "eQEP1"):
        parts.append("用于获取位置、方向和速度的 eQEP 模块 = eQEP1")
    elif _same(_v, "eQEP2"):
        parts.append("用于获取位置、方向和速度的 eQEP 模块 = eQEP2")
    elif _same(_v, "eQEP3"):
        parts.append("用于获取位置、方向和速度的 eQEP 模块 = eQEP3")
    else:
        parts.append("用于获取位置、方向和速度的 eQEP 模块 = " + _one(_v))
    # Position counter mode：选择量，按文档取值分支
    _v = _get(values, "Position counter mode")
    if _v is None:
        parts.append("与 eQEP 外设输入编码方式相匹配的模式 = Quadrature-count")
    elif _same(_v, "Quadrature-count"):
        parts.append("与 eQEP 外设输入编码方式相匹配的模式 = Quadrature-count")
    elif _same(_v, "Direction-count"):
        parts.append("与 eQEP 外设输入编码方式相匹配的模式 = Direction-count")
    elif _same(_v, "Up-count"):
        parts.append("与 eQEP 外设输入编码方式相匹配的模式 = Up-count")
    elif _same(_v, "Down-count"):
        parts.append("与 eQEP 外设输入编码方式相匹配的模式 = Down-count")
    else:
        parts.append("与 eQEP 外设输入编码方式相匹配的模式 = " + _one(_v))
    # Positive rotation：选择量，按文档取值分支
    _v = _get(values, "Positive rotation")
    if _v is None:
        parts.append("旋转方向 = Clockwise")
    elif _same(_v, "Clockwise"):
        parts.append("旋转方向 = Clockwise")
    elif _same(_v, "Counterclockwise"):
        parts.append("旋转方向 = Counterclockwise")
    else:
        parts.append("旋转方向 = " + _one(_v))
    # External clock rate：选择量，按文档取值分支
    _v = _get(values, "External clock rate")
    if _v is None:
        parts.append("测量分辨率 2x = resolution: Count the rising/falling edge")
    elif _same(_v, "resolution: Count the rising/falling edge"):
        parts.append("测量分辨率 2x = resolution: Count the rising/falling edge")
    elif _same(_v, "1x resolution: Count the rising edge only"):
        parts.append("测量分辨率 2x = 1x resolution: Count the rising edge only")
    else:
        parts.append("测量分辨率 2x = " + _one(_v))
    # Quadrature direction flag output port：开关量，if/else 分支
    _v = _get(values, "Quadrature direction flag output port")
    if _v is None:
        parts.append("创建方向标志端口 = 关")
    elif _on(_v):
        parts.append("创建方向标志端口 = 开")
    else:
        parts.append("创建方向标志端口 = 关")
    # Invert input QEPxX polarity：开关量，if/else 分支
    _v = _get(values, "Invert input QEPxX polarity")
    if _v is None:
        parts.append("反转 eQEP 输入的极性 = 关")
    elif _on(_v):
        parts.append("反转 eQEP 输入的极性 = 开")
    else:
        parts.append("反转 eQEP 输入的极性 = 关")
    # Index pulse gating option：开关量，if/else 分支
    _v = _get(values, "Index pulse gating option")
    if _v is None:
        parts.append("使能索引脉冲由选通输入进行门控 = 关")
    elif _on(_v):
        parts.append("使能索引脉冲由选通输入进行门控 = 开")
    else:
        parts.append("使能索引脉冲由选通输入进行门控 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("模块读取位置计数器的频率 = 0.0001")
    else:
        parts.append("模块读取位置计数器的频率 = " + _one(_v))
    # Output position counter：开关量，if/else 分支
    _v = _get(values, "Output position counter")
    if _v is None:
        parts.append("输出位置计数器信号 = 开")
    elif _on(_v):
        parts.append("输出位置计数器信号 = 开")
    else:
        parts.append("输出位置计数器信号 = 关")
    # Maximum position counter value (0~4294967295)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum position counter value (0~4294967295)")
    if _v in (None, ''):
        parts.append("指定位置计数器最大值 = 4294967295")
    else:
        parts.append("指定位置计数器最大值 = " + _one(_v))
    # Enable set to init value on index event：开关量，if/else 分支
    _v = _get(values, "Enable set to init value on index event")
    if _v is None:
        parts.append("使能设置位置计数器初始化值的选项 = 关")
    elif _on(_v):
        parts.append("使能设置位置计数器初始化值的选项 = 开")
    else:
        parts.append("使能设置位置计数器初始化值的选项 = 关")
    # Set to init value on index event：选择量，按文档取值分支
    _v = _get(values, "Set to init value on index event")
    if _v is None:
        parts.append("位置计数器的初始化值 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("位置计数器的初始化值 = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("位置计数器的初始化值 = Falling edge")
    else:
        parts.append("位置计数器的初始化值 = " + _one(_v))
    # Enable set to init value on strobe event：开关量，if/else 分支
    _v = _get(values, "Enable set to init value on strobe event")
    if _v is None:
        parts.append("使能设置位置计数器初始化值的选项 = 关")
    elif _on(_v):
        parts.append("使能设置位置计数器初始化值的选项 = 开")
    else:
        parts.append("使能设置位置计数器初始化值的选项 = 关")
    # Set to init value on strobe event：选择量，按文档取值分支
    _v = _get(values, "Set to init value on strobe event")
    if _v is None:
        parts.append("设置位置计数器的初始化值 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("设置位置计数器的初始化值 = Rising edge")
    elif _same(_v, "Depending on direction"):
        parts.append("设置位置计数器的初始化值 = Depending on direction")
    else:
        parts.append("设置位置计数器的初始化值 = " + _one(_v))
    # Enable software initialization：开关量，if/else 分支
    _v = _get(values, "Enable software initialization")
    if _v is None:
        parts.append("使能设置位置计数器初始化值的选项 = 关")
    elif _on(_v):
        parts.append("使能设置位置计数器初始化值的选项 = 开")
    else:
        parts.append("使能设置位置计数器初始化值的选项 = 关")
    # Software initialization source：选择量，按文档取值分支
    _v = _get(values, "Software initialization source")
    if _v is None:
        parts.append("指定位置计数器的初始化源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("指定位置计数器的初始化源 = Input port")
    elif _same(_v, "Set to init value at start up"):
        parts.append("指定位置计数器的初始化源 = Set to init value at start up")
    else:
        parts.append("指定位置计数器的初始化源 = " + _one(_v))
    # Initialization value (0~4294967295)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization value (0~4294967295)")
    if _v in (None, ''):
        parts.append("位置计数器的初始化值 = 2147483648")
    else:
        parts.append("位置计数器的初始化值 = " + _one(_v))
    # Position counter reset mode：选择量，按文档取值分支
    _v = _get(values, "Position counter reset mode")
    if _v is None:
        parts.append("复位位置计数器 = Reset on an index event")
    elif _same(_v, "Reset on an index event"):
        parts.append("复位位置计数器 = Reset on an index event")
    elif _same(_v, "Reset on the maximum position"):
        parts.append("复位位置计数器 = Reset on the maximum position")
    elif _same(_v, "Reset on the first index event"):
        parts.append("复位位置计数器 = Reset on the first index event")
    elif _same(_v, "Reset on a time unit event"):
        parts.append("复位位置计数器 = Reset on a time unit event")
    else:
        parts.append("复位位置计数器 = " + _one(_v))
    # Output position counter error flag：开关量，if/else 分支
    _v = _get(values, "Output position counter error flag")
    if _v is None:
        parts.append("发生错误时输出位置计数器错误标志 = 关")
    elif _on(_v):
        parts.append("发生错误时输出位置计数器错误标志 = 开")
    else:
        parts.append("发生错误时输出位置计数器错误标志 = 关")
    # Output latch position counter on index event：开关量，if/else 分支
    _v = _get(values, "Output latch position counter on index event")
    if _v is None:
        parts.append("在索引事件时锁存位置计数器 = 关")
    elif _on(_v):
        parts.append("在索引事件时锁存位置计数器 = 开")
    else:
        parts.append("在索引事件时锁存位置计数器 = 关")
    # Index event latch of position counter：选择量，按文档取值分支
    _v = _get(values, "Index event latch of position counter")
    if _v is None:
        parts.append("将位置计数器配置为在事件发生时锁存 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("将位置计数器配置为在事件发生时锁存 = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("将位置计数器配置为在事件发生时锁存 = Falling edge")
    elif _same(_v, "Software index marker via input port"):
        parts.append("将位置计数器配置为在事件发生时锁存 = Software index marker via input port")
    else:
        parts.append("将位置计数器配置为在事件发生时锁存 = " + _one(_v))
    # Output latch position counter on strobe event：开关量，if/else 分支
    _v = _get(values, "Output latch position counter on strobe event")
    if _v is None:
        parts.append("在选通事件时锁存位置计数器 = 关")
    elif _on(_v):
        parts.append("在选通事件时锁存位置计数器 = 开")
    else:
        parts.append("在选通事件时锁存位置计数器 = 关")
    # Strobe event of latched position counter：选择量，按文档取值分支
    _v = _get(values, "Strobe event of latched position counter")
    if _v is None:
        parts.append("将位置计数器配置为在选通事件时锁存 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("将位置计数器配置为在选通事件时锁存 = Rising edge")
    elif _same(_v, "Depending on direction"):
        parts.append("将位置计数器配置为在选通事件时锁存 = Depending on direction")
    else:
        parts.append("将位置计数器配置为在选通事件时锁存 = " + _one(_v))
    # Enable QEP capture：开关量，if/else 分支
    _v = _get(values, "Enable QEP capture")
    if _v is None:
        parts.append("启用边沿捕获单元 = 关")
    elif _on(_v):
        parts.append("启用边沿捕获单元 = 开")
    else:
        parts.append("启用边沿捕获单元 = 关")
    # Output capture timer：开关量，if/else 分支
    _v = _get(values, "Output capture timer")
    if _v is None:
        parts.append("输出捕获定时器 = 关")
    elif _on(_v):
        parts.append("输出捕获定时器 = 开")
    else:
        parts.append("输出捕获定时器 = 关")
    # Output capture period timer：开关量，if/else 分支
    _v = _get(values, "Output capture period timer")
    if _v is None:
        parts.append("输出捕获周期 = 关")
    elif _on(_v):
        parts.append("输出捕获周期 = 开")
    else:
        parts.append("输出捕获周期 = 关")
    # eQEP capture timer prescaler：要填值或数据，取实例值或占位符
    _v = _get(values, "eQEP capture timer prescaler")
    if _v in (None, ''):
        parts.append("对捕获定时器时钟频率进行预分频 = 128")
    else:
        parts.append("对捕获定时器时钟频率进行预分频 = " + _one(_v))
    # Unit position event prescaler：要填值或数据，取实例值或占位符
    _v = _get(values, "Unit position event prescaler")
    if _v in (None, ''):
        parts.append("对正交时钟进行预分频 = 128")
    else:
        parts.append("对正交时钟进行预分频 = " + _one(_v))
    # Enable and output overflow error flag：开关量，if/else 分支
    _v = _get(values, "Enable and output overflow error flag")
    if _v is None:
        parts.append("捕获定时器溢出时输出溢出错误标志 = 关")
    elif _on(_v):
        parts.append("捕获定时器溢出时输出溢出错误标志 = 开")
    else:
        parts.append("捕获定时器溢出时输出溢出错误标志 = 关")
    # Enable and output direction change error flag：开关量，if/else 分支
    _v = _get(values, "Enable and output direction change error flag")
    if _v is None:
        parts.append("输出方向变化错误标志 = 关")
    elif _on(_v):
        parts.append("输出方向变化错误标志 = 开")
    else:
        parts.append("输出方向变化错误标志 = 关")
    # Capture timer and position：选择量，按文档取值分支
    _v = _get(values, "Capture timer and position")
    if _v is None:
        parts.append("QEP 捕获锁存模式 = On position counter read")
    elif _same(_v, "On position counter read"):
        parts.append("QEP 捕获锁存模式 = On position counter read")
    elif _same(_v, "On unit time-out event"):
        parts.append("QEP 捕获锁存模式 = On unit time-out event")
    else:
        parts.append("QEP 捕获锁存模式 = " + _one(_v))
    # Unit timer period (0~4294967295)：选择量，按文档取值分支
    _v = _get(values, "Unit timer period (0~4294967295)")
    if _v is None:
        parts.append("设置单位定时器周期 = 100000000")
    elif _same(_v, "100000000"):
        parts.append("设置单位定时器周期 = 100000000")
    elif _same(_v, "value in the range [0, 4,294,967,295]"):
        parts.append("设置单位定时器周期 = value in the range [0, 4,294,967,295]")
    else:
        parts.append("设置单位定时器周期 = " + _one(_v))
    # Output capture timer latched value：开关量，if/else 分支
    _v = _get(values, "Output capture timer latched value")
    if _v is None:
        parts.append("输出捕获定时器锁存值 = 关")
    elif _on(_v):
        parts.append("输出捕获定时器锁存值 = 开")
    else:
        parts.append("输出捕获定时器锁存值 = 关")
    # Output capture timer period latched value：开关量，if/else 分支
    _v = _get(values, "Output capture timer period latched value")
    if _v is None:
        parts.append("输出捕获定时器周期锁存值 = 关")
    elif _on(_v):
        parts.append("输出捕获定时器周期锁存值 = 开")
    else:
        parts.append("输出捕获定时器周期锁存值 = 关")
    # Output position counter latched value：开关量，if/else 分支
    _v = _get(values, "Output position counter latched value")
    if _v is None:
        parts.append("输出位置计数器锁存值 = 关")
    elif _on(_v):
        parts.append("输出位置计数器锁存值 = 开")
    else:
        parts.append("输出位置计数器锁存值 = 关")
    # Enable position-compare sync signal output：开关量，if/else 分支
    _v = _get(values, "Enable position-compare sync signal output")
    if _v is None:
        parts.append("启用位置比较同步信号输出 = 关")
    elif _on(_v):
        parts.append("启用位置比较同步信号输出 = 开")
    else:
        parts.append("启用位置比较同步信号输出 = 关")
    # Sync output pin selection：选择量，按文档取值分支
    _v = _get(values, "Sync output pin selection")
    if _v is None:
        parts.append("用于同步信号的 GPIO 引脚 = Index pin is used for sync output")
    elif _same(_v, "Index pin is used for sync output"):
        parts.append("用于同步信号的 GPIO 引脚 = Index pin is used for sync output")
    elif _same(_v, "Strobe pin is used for sync output"):
        parts.append("用于同步信号的 GPIO 引脚 = Strobe pin is used for sync output")
    else:
        parts.append("用于同步信号的 GPIO 引脚 = " + _one(_v))
    # Compare value source：选择量，按文档取值分支
    _v = _get(values, "Compare value source")
    if _v is None:
        parts.append("位置比较值的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("位置比较值的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("位置比较值的来源 = Input port")
    else:
        parts.append("位置比较值的来源 = " + _one(_v))
    # Position compare shadow load mode：选择量，按文档取值分支
    _v = _get(values, "Position compare shadow load mode")
    if _v is None:
        parts.append("用于生成位置比较同步信号的影子模式 Load on = QPOSCNT=0")
    elif _same(_v, "QPOSCNT=0"):
        parts.append("用于生成位置比较同步信号的影子模式 Load on = QPOSCNT=0")
    elif _same(_v, "Shadow disabled(load immediate)"):
        parts.append("用于生成位置比较同步信号的影子模式 Load on = Shadow disabled(load immediate)")
    elif _same(_v, "Load on QPOSCNT=QPOSCMP"):
        parts.append("用于生成位置比较同步信号的影子模式 Load on = Load on QPOSCNT=QPOSCMP")
    else:
        parts.append("用于生成位置比较同步信号的影子模式 Load on = " + _one(_v))
    # Position compare value (0~4294967295)：选择量，按文档取值分支
    _v = _get(values, "Position compare value (0~4294967295)")
    if _v is None:
        parts.append("用于比较位置的值 = 4294967295")
    elif _same(_v, "4294967295"):
        parts.append("用于比较位置的值 = 4294967295")
    elif _same(_v, "value in the range [0, 4,294,967,295]"):
        parts.append("用于比较位置的值 = value in the range [0, 4,294,967,295]")
    else:
        parts.append("用于比较位置的值 = " + _one(_v))
    # Sync output pulse width (1~4096)：选择量，按文档取值分支
    _v = _get(values, "Sync output pulse width (1~4096)")
    if _v is None:
        parts.append("位置比较同步输出信号的脉冲宽度 = 1")
    elif _same(_v, "1"):
        parts.append("位置比较同步输出信号的脉冲宽度 = 1")
    elif _same(_v, "value in the range [0, 4,096]"):
        parts.append("位置比较同步输出信号的脉冲宽度 = value in the range [0, 4,096]")
    else:
        parts.append("位置比较同步输出信号的脉冲宽度 = " + _one(_v))
    # Polarity of sync output：选择量，按文档取值分支
    _v = _get(values, "Polarity of sync output")
    if _v is None:
        parts.append("同步输出的极性 = Active high")
    elif _same(_v, "Active high"):
        parts.append("同步输出的极性 = Active high")
    elif _same(_v, "Active low"):
        parts.append("同步输出的极性 = Active low")
    else:
        parts.append("同步输出的极性 = " + _one(_v))
    # Watchdog timer enable：开关量，if/else 分支
    _v = _get(values, "Watchdog timer enable")
    if _v is None:
        parts.append("启用看门狗超时标志 = 关")
    elif _on(_v):
        parts.append("启用看门狗超时标志 = 开")
    else:
        parts.append("启用看门狗超时标志 = 关")
    # Watchdog timer：选择量，按文档取值分支
    _v = _get(values, "Watchdog timer")
    if _v is None:
        parts.append("看门狗定时器的超时值 = 65535")
    elif _same(_v, "65535"):
        parts.append("看门狗定时器的超时值 = 65535")
    elif _same(_v, "value in the range [0, 65,535]"):
        parts.append("看门狗定时器的超时值 = value in the range [0, 65,535]")
    else:
        parts.append("看门狗定时器的超时值 = " + _one(_v))
    # Position counter error interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position counter error interrupt enable")
    if _v is None:
        parts.append("启用位置计数器错误中断 = 关")
    elif _on(_v):
        parts.append("启用位置计数器错误中断 = 开")
    else:
        parts.append("启用位置计数器错误中断 = 关")
    # Quadrature phase error interrupt enable：开关量，if/else 分支
    _v = _get(values, "Quadrature phase error interrupt enable")
    if _v is None:
        parts.append("启用正交相位错误中断 = 关")
    elif _on(_v):
        parts.append("启用正交相位错误中断 = 开")
    else:
        parts.append("启用正交相位错误中断 = 关")
    # Quadrature direction change interrupt enable：开关量，if/else 分支
    _v = _get(values, "Quadrature direction change interrupt enable")
    if _v is None:
        parts.append("启用正交方向改变中断 = 关")
    elif _on(_v):
        parts.append("启用正交方向改变中断 = 开")
    else:
        parts.append("启用正交方向改变中断 = 关")
    # Watchdog timeout interrupt enable：开关量，if/else 分支
    _v = _get(values, "Watchdog timeout interrupt enable")
    if _v is None:
        parts.append("启用看门狗超时中断 = 关")
    elif _on(_v):
        parts.append("启用看门狗超时中断 = 开")
    else:
        parts.append("启用看门狗超时中断 = 关")
    # Position counter underflow interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position counter underflow interrupt enable")
    if _v is None:
        parts.append("启用位置计数器下溢中断 = 关")
    elif _on(_v):
        parts.append("启用位置计数器下溢中断 = 开")
    else:
        parts.append("启用位置计数器下溢中断 = 关")
    # Position counter overflow interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position counter overflow interrupt enable")
    if _v is None:
        parts.append("启用位置计数器溢出中断 = 关")
    elif _on(_v):
        parts.append("启用位置计数器溢出中断 = 开")
    else:
        parts.append("启用位置计数器溢出中断 = 关")
    # Position-compare ready interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position-compare ready interrupt enable")
    if _v is None:
        parts.append("启用位置比较就绪中断 = 关")
    elif _on(_v):
        parts.append("启用位置比较就绪中断 = 开")
    else:
        parts.append("启用位置比较就绪中断 = 关")
    # Position-compare match interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position-compare match interrupt enable")
    if _v is None:
        parts.append("启用位置比较匹配中断 = 关")
    elif _on(_v):
        parts.append("启用位置比较匹配中断 = 开")
    else:
        parts.append("启用位置比较匹配中断 = 关")
    # Strobe event latch interrupt enable：开关量，if/else 分支
    _v = _get(values, "Strobe event latch interrupt enable")
    if _v is None:
        parts.append("启用选通事件锁存中断 = 关")
    elif _on(_v):
        parts.append("启用选通事件锁存中断 = 开")
    else:
        parts.append("启用选通事件锁存中断 = 关")
    # Index event latch interrupt enable：开关量，if/else 分支
    _v = _get(values, "Index event latch interrupt enable")
    if _v is None:
        parts.append("启用索引事件锁存中断 = 关")
    elif _on(_v):
        parts.append("启用索引事件锁存中断 = 开")
    else:
        parts.append("启用索引事件锁存中断 = 关")
    # Unit timeout interrupt enable：开关量，if/else 分支
    _v = _get(values, "Unit timeout interrupt enable")
    if _v is None:
        parts.append("启用单元超时中断 = 关")
    elif _on(_v):
        parts.append("启用单元超时中断 = 开")
    else:
        parts.append("启用单元超时中断 = 关")

