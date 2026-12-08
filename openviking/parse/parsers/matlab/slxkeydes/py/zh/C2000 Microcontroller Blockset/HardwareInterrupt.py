# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/F29H85x/Hardware_Interrupt.md
"""块描述：HardwareInterrupt（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "HardwareInterrupt"
TITLE = "Hardware Interrupt"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F29H85x/Hardware_Interrupt.md",
    "C2000 Microcontroller Blockset/Scheduling/Hardware_Interrupt.md",
    "SoC Blockset/Processor Task Execution/Hardware_Interrupt.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从中断服务例程触发下游函数调用子系统"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Hardware Interrupt 模块可在模型的生成代码中自动创建中断服务例程 (ISR)，以对所选事件作出反应。该 ISR 执行与该模块的事件端口关联的下游函数调用子系统。 与事件输出端口关联的函数调用子系统以与 ISR 优先级相同的优先级运行。 使用此模块可以： 创建 ISR、设置 ISR 优先级、启用或禁用中断抢占。 此模块仅为指定的 ISR 和所选事件生成代码。要更改配置、启用中断以及特定触发选项，请使用所选外设的设置。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("name Event", "output", "生成中断请求 Scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Interrupt group", "Interrupt group", "选择外设 ISR External interrupts", "choice", "(EXTI)"),
    ("Interrupt name", "Interrupt name", "选择 ISR", "choice", "EXTI0_IRQHandler"),
    ("Interrupt number", "Interrupt number", "ISR 在中断表中的位置", "choice", "ISR in interrupt table 21"),
    ("Events to serve", "Events to serve", "选择事件 EXTI0", "choice", "Event"),
    ("Simulink task priority", "Simulink task priority", "设置所选", "value", "ISR 30"),
    ("Run interrupt service routine as atomic unit", "Run interrupt service routine as atomic unit", "选择此项以禁用中断抢占", "toggle", "off"),
    ("Clear status after servicing each event", "Clear status after servicing each event", "选择此项以清除中断状态标志", "toggle", "off"),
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
        parts.append("选择外设 ISR External interrupts = (EXTI)")
    elif _same(_v, "(EXTI)"):
        parts.append("选择外设 ISR External interrupts = (EXTI)")
    elif _same(_v, "Analog to digital converter (ADC)"):
        parts.append("选择外设 ISR External interrupts = Analog to digital converter (ADC)")
    elif _same(_v, "Pulse width modulation (PWM)"):
        parts.append("选择外设 ISR External interrupts = Pulse width modulation (PWM)")
    elif _same(_v, "Direct memory access (DMA)"):
        parts.append("选择外设 ISR External interrupts = Direct memory access (DMA)")
    else:
        parts.append("选择外设 ISR External interrupts = " + _one(_v))
    # Interrupt name：选择量，按文档取值分支
    _v = _get(values, "Interrupt name")
    if _v is None:
        parts.append("选择 ISR = EXTI0_IRQHandler")
    elif _same(_v, "EXTI0_IRQHandler"):
        parts.append("选择 ISR = EXTI0_IRQHandler")
    elif _same(_v, "ADC_IRQHandler"):
        parts.append("选择 ISR = ADC_IRQHandler")
    elif _same(_v, "TIM1_BRK_TIM9_IRQHandler"):
        parts.append("选择 ISR = TIM1_BRK_TIM9_IRQHandler")
    elif _same(_v, "DMA0_Stream0_IRQHandler"):
        parts.append("选择 ISR = DMA0_Stream0_IRQHandler")
    else:
        parts.append("选择 ISR = " + _one(_v))
    # Interrupt number：选择量，按文档取值分支
    _v = _get(values, "Interrupt number")
    if _v is None:
        parts.append("ISR 在中断表中的位置 = 21")
    elif _same(_v, "ISR in interrupt table 21"):
        parts.append("ISR 在中断表中的位置 = 21")
    elif _same(_v, "33"):
        parts.append("ISR 在中断表中的位置 = 33")
    elif _same(_v, "71"):
        parts.append("ISR 在中断表中的位置 = 71")
    else:
        parts.append("ISR 在中断表中的位置 = " + _one(_v))
    # Events to serve：选择量，按文档取值分支
    _v = _get(values, "Events to serve")
    if _v is None:
        parts.append("选择事件 EXTI0 = Event")
    elif _same(_v, "Event"):
        parts.append("选择事件 EXTI0 = Event")
    elif _same(_v, "ADC1 OVR"):
        parts.append("选择事件 EXTI0 = ADC1 OVR")
    elif _same(_v, "Stream0 TC"):
        parts.append("选择事件 EXTI0 = Stream0 TC")
    else:
        parts.append("选择事件 EXTI0 = " + _one(_v))
    # Simulink task priority：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulink task priority")
    if _v in (None, ''):
        parts.append("设置所选 = ISR 的优先级 30")
    else:
        parts.append("设置所选 = " + _one(_v))
    # Run interrupt service routine as atomic unit：开关量，if/else 分支
    _v = _get(values, "Run interrupt service routine as atomic unit")
    if _v is None:
        parts.append("选择此项以禁用中断抢占 = 关")
    elif _on(_v):
        parts.append("选择此项以禁用中断抢占 = 开")
    else:
        parts.append("选择此项以禁用中断抢占 = 关")
    # Clear status after servicing each event：开关量，if/else 分支
    _v = _get(values, "Clear status after servicing each event")
    if _v is None:
        parts.append("选择此项以清除中断状态标志 = 关")
    elif _on(_v):
        parts.append("选择此项以清除中断状态标志 = 开")
    else:
        parts.append("选择此项以清除中断状态标志 = 关")

