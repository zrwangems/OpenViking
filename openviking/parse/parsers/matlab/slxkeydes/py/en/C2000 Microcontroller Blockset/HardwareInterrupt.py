# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/F29H85x/Hardware_Interrupt.md
"""块描述：HardwareInterrupt（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "HardwareInterrupt"
TITLE = "Hardware Interrupt"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F29H85x/Hardware_Interrupt.md",
    "C2000 Microcontroller Blockset/Scheduling/Hardware_Interrupt.md",
    "SoC Blockset/Processor Task Execution/Hardware_Interrupt.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Trigger downstream function-call subsystems from interrupt service routine"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Hardware Interrupt block to create an interrupt service routine (ISR) automatically in the generated code of your model to react to the events selected."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("name Event", "output", "Generate interrupt request Scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Interrupt group", "Interrupt group", "Select a peripheral ISR External interrupts", "choice", "(EXTI)"),
    ("Interrupt name", "Interrupt name", "Select ISR", "choice", "EXTI0_IRQHandler"),
    ("Interrupt number", "Interrupt number", "Position of", "choice", "ISR in interrupt table 21"),
    ("Events to serve", "Events to serve", "Select events EXTI0", "choice", "Event"),
    ("Simulink task priority", "Simulink task priority", "Set priority of selected", "value", "ISR 30"),
    ("Run interrupt service routine as atomic unit", "Run interrupt service routine as atomic unit", "Select to disable interrupt preemption", "toggle", "off"),
    ("Clear status after servicing each event", "Clear status after servicing each event", "Select to clear interrupt status flags", "toggle", "off"),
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
    # Interrupt group：选择量，按文档取值分支
    _v = _get(values, "Interrupt group")
    if _v is None:
        parts.append("Select a peripheral ISR External interrupts = (EXTI)")
    elif _same(_v, "(EXTI)"):
        parts.append("Select a peripheral ISR External interrupts = (EXTI)")
    elif _same(_v, "Analog to digital converter (ADC)"):
        parts.append("Select a peripheral ISR External interrupts = Analog to digital converter (ADC)")
    elif _same(_v, "Pulse width modulation (PWM)"):
        parts.append("Select a peripheral ISR External interrupts = Pulse width modulation (PWM)")
    elif _same(_v, "Direct memory access (DMA)"):
        parts.append("Select a peripheral ISR External interrupts = Direct memory access (DMA)")
    else:
        parts.append("Select a peripheral ISR External interrupts = " + _one(_v))
    # Interrupt name：选择量，按文档取值分支
    _v = _get(values, "Interrupt name")
    if _v is None:
        parts.append("Select ISR = EXTI0_IRQHandler")
    elif _same(_v, "EXTI0_IRQHandler"):
        parts.append("Select ISR = EXTI0_IRQHandler")
    elif _same(_v, "ADC_IRQHandler"):
        parts.append("Select ISR = ADC_IRQHandler")
    elif _same(_v, "TIM1_BRK_TIM9_IRQHandler"):
        parts.append("Select ISR = TIM1_BRK_TIM9_IRQHandler")
    elif _same(_v, "DMA0_Stream0_IRQHandler"):
        parts.append("Select ISR = DMA0_Stream0_IRQHandler")
    else:
        parts.append("Select ISR = " + _one(_v))
    # Interrupt number：选择量，按文档取值分支
    _v = _get(values, "Interrupt number")
    if _v is None:
        parts.append("Position of = ISR in interrupt table 21")
    elif _same(_v, "ISR in interrupt table 21"):
        parts.append("Position of = ISR in interrupt table 21")
    elif _same(_v, "33"):
        parts.append("Position of = 33")
    elif _same(_v, "71"):
        parts.append("Position of = 71")
    else:
        parts.append("Position of = " + _one(_v))
    # Events to serve：选择量，按文档取值分支
    _v = _get(values, "Events to serve")
    if _v is None:
        parts.append("Select events EXTI0 = Event")
    elif _same(_v, "Event"):
        parts.append("Select events EXTI0 = Event")
    elif _same(_v, "ADC1 OVR"):
        parts.append("Select events EXTI0 = ADC1 OVR")
    elif _same(_v, "Stream0 TC"):
        parts.append("Select events EXTI0 = Stream0 TC")
    else:
        parts.append("Select events EXTI0 = " + _one(_v))
    # Simulink task priority：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulink task priority")
    if _v in (None, ''):
        parts.append("Set priority of selected = ISR 30")
    else:
        parts.append("Set priority of selected = " + _one(_v))
    # Run interrupt service routine as atomic unit：开关量，if/else 分支
    _v = _get(values, "Run interrupt service routine as atomic unit")
    if _v is None:
        parts.append("Select to disable interrupt preemption = off")
    elif _on(_v):
        parts.append("Select to disable interrupt preemption = on")
    else:
        parts.append("Select to disable interrupt preemption = off")
    # Clear status after servicing each event：开关量，if/else 分支
    _v = _get(values, "Clear status after servicing each event")
    if _v is None:
        parts.append("Select to clear interrupt status flags = off")
    elif _on(_v):
        parts.append("Select to clear interrupt status flags = on")
    else:
        parts.append("Select to clear interrupt status flags = off")

