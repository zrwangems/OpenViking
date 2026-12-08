# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2803x/AnalogIO_Output.md
"""块描述：C2802x/03x/06x AnalogIO Output（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C2802x/03x/06x AnalogIO Output"
TITLE = "AnalogIO Output"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2803x/AnalogIO_Output.md",
    "C2000 Microcontroller Blockset/C2806x/AnalogIO_Output.md",
    "C2000 Microcontroller Blockset/C2802x/AnalogIO_Output.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为 F2803x 和 F2806x 处理器捕获正常或高分辨率模式下的脉冲宽度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用高分辨率捕获 (HRCAP) 模块捕获正常或高分辨率模式下的脉冲宽度，并执行常规和高分辨率增量时间测量。该模块为 F2803x 和 F2806x 处理器使用 HRCAP 类型 0 模块。 Note 对于 TI F28002x、F28003x、F28004x、F2838x、F28P55x 和 F28P65x 处理器，可以使用 eCAP 模块启用高分辨率模式（HRCAP 模式）。有关更多信息，请参阅 C28x eCAP 该模块可在正常或高分辨率模式下运行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Rise[0,1]", "output", "输出捕获值 vector"),
    ("Fall[0,1]", "output", "输出捕获值 vector"),
    ("CounterOverflow", "output", "溢出状态 scalar"),
    ("Period", "output", "输出捕获数据 scalar"),
    ("On", "output", "输出捕获数据 scalar"),
    ("Off", "output", "输出捕获数据 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("HRCAP module", "HRCAP module", "选择 HRCAP 模块", "choice", "HRCAP1"),
    ("HRCAP mode", "HRCAP mode", "选择 HRCAP 模式", "choice", "Normal"),
    ("HRCAP clock", "HRCAP clock", "选择 HRCAP 时钟", "choice", "SYSCLKOUT"),
    ("Enable rising edge interrupt", "Enable rising edge interrupt", "检测到上升沿时使能中断", "toggle", "on"),
    ("Enable falling edge interrupt", "Enable falling edge interrupt", "检测到下降沿时使能中断", "toggle", "on"),
    ("Enable counter overflow interrupt", "Enable counter overflow interrupt", "检测到计数器溢出时使能中断", "toggle", "off"),
    ("Output type", "Output type", "选择输出数据类型", "choice", "HRCAPCLK cycles"),
    ("Enable counter overflow output", "Enable counter overflow output", "选择以捕获 HCCOUNTER 溢出", "toggle", "off"),
    ("HRCAP output", "HRCAP output", "高分辨率 HRCAP 输出", "choice", "Period only"),
    ("Sample time", "Sample time", "模块从 HRCAP 读取数据的频率 0.1", "value", None),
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
    # HRCAP module：选择量，按文档取值分支
    _v = _get(values, "HRCAP module")
    if _v is None:
        parts.append("选择 HRCAP 模块 = HRCAP1")
    elif _same(_v, "HRCAP1"):
        parts.append("选择 HRCAP 模块 = HRCAP1")
    elif _same(_v, "HRCAP2"):
        parts.append("选择 HRCAP 模块 = HRCAP2")
    elif _same(_v, "HRCAP3"):
        parts.append("选择 HRCAP 模块 = HRCAP3")
    elif _same(_v, "HRCAP4"):
        parts.append("选择 HRCAP 模块 = HRCAP4")
    else:
        parts.append("选择 HRCAP 模块 = " + _one(_v))
    # HRCAP mode：选择量，按文档取值分支
    _v = _get(values, "HRCAP mode")
    if _v is None:
        parts.append("选择 HRCAP 模式 = Normal")
    elif _same(_v, "Normal"):
        parts.append("选择 HRCAP 模式 = Normal")
    elif _same(_v, "High resolution"):
        parts.append("选择 HRCAP 模式 = High resolution")
    else:
        parts.append("选择 HRCAP 模式 = " + _one(_v))
    # HRCAP clock：选择量，按文档取值分支
    _v = _get(values, "HRCAP clock")
    if _v is None:
        parts.append("选择 HRCAP 时钟 = SYSCLKOUT")
    elif _same(_v, "SYSCLKOUT"):
        parts.append("选择 HRCAP 时钟 = SYSCLKOUT")
    elif _same(_v, "PLL clock"):
        parts.append("选择 HRCAP 时钟 = PLL clock")
    else:
        parts.append("选择 HRCAP 时钟 = " + _one(_v))
    # Enable rising edge interrupt：开关量，if/else 分支
    _v = _get(values, "Enable rising edge interrupt")
    if _v is None:
        parts.append("检测到上升沿时使能中断 = 开")
    elif _on(_v):
        parts.append("检测到上升沿时使能中断 = 开")
    else:
        parts.append("检测到上升沿时使能中断 = 关")
    # Enable falling edge interrupt：开关量，if/else 分支
    _v = _get(values, "Enable falling edge interrupt")
    if _v is None:
        parts.append("检测到下降沿时使能中断 = 开")
    elif _on(_v):
        parts.append("检测到下降沿时使能中断 = 开")
    else:
        parts.append("检测到下降沿时使能中断 = 关")
    # Enable counter overflow interrupt：开关量，if/else 分支
    _v = _get(values, "Enable counter overflow interrupt")
    if _v is None:
        parts.append("检测到计数器溢出时使能中断 = 关")
    elif _on(_v):
        parts.append("检测到计数器溢出时使能中断 = 开")
    else:
        parts.append("检测到计数器溢出时使能中断 = 关")
    # Output type：选择量，按文档取值分支
    _v = _get(values, "Output type")
    if _v is None:
        parts.append("选择输出数据类型 = HRCAPCLK cycles")
    elif _same(_v, "HRCAPCLK cycles"):
        parts.append("选择输出数据类型 = HRCAPCLK cycles")
    elif _same(_v, "Microseconds"):
        parts.append("选择输出数据类型 = Microseconds")
    elif _same(_v, "uint32"):
        parts.append("选择输出数据类型 = uint32")
    elif _same(_v, "fixdt(0,16,16)"):
        parts.append("选择输出数据类型 = fixdt(0,16,16)")
    else:
        parts.append("选择输出数据类型 = " + _one(_v))
    # Enable counter overflow output：开关量，if/else 分支
    _v = _get(values, "Enable counter overflow output")
    if _v is None:
        parts.append("选择以捕获 HCCOUNTER 溢出 = 关")
    elif _on(_v):
        parts.append("选择以捕获 HCCOUNTER 溢出 = 开")
    else:
        parts.append("选择以捕获 HCCOUNTER 溢出 = 关")
    # HRCAP output：选择量，按文档取值分支
    _v = _get(values, "HRCAP output")
    if _v is None:
        parts.append("高分辨率 HRCAP 输出 = Period only")
    elif _same(_v, "Period only"):
        parts.append("高分辨率 HRCAP 输出 = Period only")
    elif _same(_v, "ON time only"):
        parts.append("高分辨率 HRCAP 输出 = ON time only")
    elif _same(_v, "Off time only"):
        parts.append("高分辨率 HRCAP 输出 = Off time only")
    elif _same(_v, "On and Off time"):
        parts.append("高分辨率 HRCAP 输出 = On and Off time")
    elif _same(_v, "All above(Period, On time, Off time )"):
        parts.append("高分辨率 HRCAP 输出 = All above(Period, On time, Off time )")
    else:
        parts.append("高分辨率 HRCAP 输出 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("模块从 HRCAP 读取数据的频率 0.1 = " + _one(_v))

