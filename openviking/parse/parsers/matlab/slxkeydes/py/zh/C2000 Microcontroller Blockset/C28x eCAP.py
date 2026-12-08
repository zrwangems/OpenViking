# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/eCAP.md
"""块描述：C28x eCAP（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x eCAP"
TITLE = "eCAP"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/eCAP.md",
    "C2000 Microcontroller Blockset/C2803x/eCAP.md",
    "C2000 Microcontroller Blockset/C2805x/eCAP.md",
    "C2000 Microcontroller Blockset/C2806x/eCAP.md",
    "C2000 Microcontroller Blockset/C280x/eCAP.md",
    "C2000 Microcontroller Blockset/C2833x/eCAP.md",
    "C2000 Microcontroller Blockset/C2834x/eCAP.md",
    "C2000 Microcontroller Blockset/F280013x/eCAP.md",
    "C2000 Microcontroller Blockset/F280015x/eCAP.md",
    "C2000 Microcontroller Blockset/F28002x/eCAP.md",
    "C2000 Microcontroller Blockset/F28003x/eCAP.md",
    "C2000 Microcontroller Blockset/F28004x/eCAP.md",
    "C2000 Microcontroller Blockset/F2807x/eCAP.md",
    "C2000 Microcontroller Blockset/F2837xD/eCAP.md",
    "C2000 Microcontroller Blockset/F2837xS/eCAP.md",
    "C2000 Microcontroller Blockset/F28p55x/eCAP.md",
    "C2000 Microcontroller Blockset/F28p65x/eCAP.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/eCAP.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/eCAP.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/eCAP.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在捕获输入引脚上接收并记录跳变，或配置辅助脉冲宽度调制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "eCAP 模块捕获重要外部事件的时序，例如旋转机械速度测量中的霍尔传感器信号。当不用于捕获模式时，该模块可用于 APWM 模式，即单通道非对称脉冲宽度调制器 (APWM)。对于每个捕获引脚，您可以在模型中添加一个 eCAP 模块。不能将同一个 eCAP 引脚分配给模型中的两个 eCAP 模块。eCAP 和 APWM 模式使用相同的引脚。在 eCAP 模式下，这些引脚用作输入以捕获跳变。在 APWM 模式下，这些引脚用于输出 PWM 波形。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SI", "input", "来自软件的同步输入 scalar"),
    ("RA", "input", "单次捕获序列 scalar"),
    ("T", "input", "APWM 周期 scalar"),
    ("W", "input", "APWM 宽度 scalar"),
    ("TS", "output", "输出捕获事件的时间戳 vector"),
    ("CF", "output", "捕获事件的状态 vector"),
    ("OF", "output", "溢出状态 scalar"),
    ("Scale factor", "output", "HRCLK 周期的缩放因子 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operating mode", "Operating mode", "选择 eCAP 或", "choice", "APWM mode eCAP"),
    ("eCAPx pin", "eCAPx pin", "选择捕获单元引脚", "value", "eCAP1"),
    ("Counter phase offset value (0 ~ 4294967295)", "Counter phase offset value (0 ~ 4294967295)", "事件捕获的时基", "value", "0"),
    ("Enable counter Sync-In mode", "Enable counter Sync-In mode", "启用 TSCTR 计数器从 CTRPHS 寄存器加载", "toggle", "off"),
    ("Enable software-forced counter synchronizing input", "Enable software-forced counter synchronizing input", "同步一个或多个 eCAP 时基", "toggle", "off"),
    ("Sync output selection", "Sync output selection", "将 eCAP 计数器与其他 eCAP 计数器同步", "choice", "Disabled"),
    ("Sample time", "Sample time", "模块读取输入引脚值的频率 0.001", "value", None),
    ("Event prescaler (integer from 0 to 31)", "Event prescaler (integer from 0 to 31)", "以 2 的倍数对输入信号进行预分频", "value", "0"),
    ("Enable high resolution capture", "Enable high resolution capture", "选择此项可启用高分辨率捕获或 HRCAP 模式", "toggle", "off"),
    ("Enable continuous calibration mode", "Enable continuous calibration mode", "选择此项可启用连续校准模式", "toggle", "off"),
    ("Calibration period in seconds", "Calibration period in seconds", "指定校准周期", "choice", "0.0016"),
    ("Select mode control", "Select mode control", "捕获模式", "choice", "Continuous"),
    ("Enable One-Shot rearming control via input port", "Enable One-Shot rearming control via input port", "重新触发单次捕获序列", "toggle", "off"),
    ("Stop value after", "Stop value after", "捕获停止前发生的捕获事件数 Capture", "choice", "Event 1"),
    ("Enable reset counter after capture event # time-stamp", "Enable reset counter after capture event # time-stamp", "捕获事件后复位计数器", "toggle", "off"),
    ("Select capture event # polarity", "Select capture event # polarity", "在上升沿或下降沿启动捕获事件 Rising", "choice", "Edge"),
    ("Output type", "Output type", "选择 eCAP 的输出类型", "choice", "HRCLK/SYSCLK cycles"),
    ("Time-Stamp counter data type", "Time-Stamp counter data type", "计数器的数据类型", "value", "uint32"),
    ("Enable capture event status flag output", "Enable capture event status flag output", "输出捕获事件状态", "toggle", "off"),
    ("Capture flag data type", "Capture flag data type", "输出端口", "value", "CF uint32"),
    ("Enable overflow status flag output", "Enable overflow status flag output", "输出 FIFO 缓冲区各元素的状态", "toggle", "off"),
    ("Overflow flag data type", "Overflow flag data type", "输出端口", "value", "OF uint32"),
    ("Waveform period units", "Waveform period units", "测量波形周期的单位", "choice", "Seconds"),
    ("Waveform period source", "Waveform period source", "获取波形周期值的来源", "choice", "Specify via dialog"),
    ("Waveform period", "Waveform period", "PWM 波形的周期 0.001", "value", None),
    ("Duty cycle units", "Duty cycle units", "测量占空比的单位", "choice", "Percentages"),
    ("Duty cycle source", "Duty cycle source", "获取 PWM 波形占空比的来源", "choice", "Specify via dialog"),
    ("Duty cycle", "Duty cycle", "PWM 波形脉冲持续时间与 PWM 波形周期之比 50", "value", None),
    ("Output polarity select", "Output polarity select", "设置输出的有效电平 Active", "choice", "High"),
    ("Post interrupt on capture event #", "Post interrupt on capture event #", "将中断源设置为捕获事件", "toggle", "off"),
    ("Post interrupt on counter overflow", "Post interrupt on counter overflow", "在计数器溢出时触发中断", "toggle", "off"),
    ("Post interrupt on counter equal period match", "Post interrupt on counter equal period match", "当计数器等于周期寄存器时发送中断", "toggle", "off"),
    ("Post interrupt on counter equal compare match", "Post interrupt on counter equal compare match", "当计数器等于比较寄存器时发送中断", "toggle", "off"),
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
    # Operating mode：选择量，按文档取值分支
    _v = _get(values, "Operating mode")
    if _v is None:
        parts.append("选择 eCAP 或 = APWM 模式 eCAP")
    elif _same(_v, "APWM mode eCAP"):
        parts.append("选择 eCAP 或 = APWM 模式 eCAP")
    elif _same(_v, "APWM"):
        parts.append("选择 eCAP 或 = APWM")
    else:
        parts.append("选择 eCAP 或 = " + _one(_v))
    # eCAPx pin：要填值或数据，取实例值或占位符
    _v = _get(values, "eCAPx pin")
    if _v in (None, ''):
        parts.append("选择捕获单元引脚 = eCAP1")
    else:
        parts.append("选择捕获单元引脚 = " + _one(_v))
    # Counter phase offset value (0 ~ 4294967295)：要填值或数据，取实例值或占位符
    _v = _get(values, "Counter phase offset value (0 ~ 4294967295)")
    if _v in (None, ''):
        parts.append("事件捕获的时基 = 0")
    else:
        parts.append("事件捕获的时基 = " + _one(_v))
    # Enable counter Sync-In mode：开关量，if/else 分支
    _v = _get(values, "Enable counter Sync-In mode")
    if _v is None:
        parts.append("启用 TSCTR 计数器从 CTRPHS 寄存器加载 = 关")
    elif _on(_v):
        parts.append("启用 TSCTR 计数器从 CTRPHS 寄存器加载 = 开")
    else:
        parts.append("启用 TSCTR 计数器从 CTRPHS 寄存器加载 = 关")
    # Enable software-forced counter synchronizing input：开关量，if/else 分支
    _v = _get(values, "Enable software-forced counter synchronizing input")
    if _v is None:
        parts.append("同步一个或多个 eCAP 时基 = 关")
    elif _on(_v):
        parts.append("同步一个或多个 eCAP 时基 = 开")
    else:
        parts.append("同步一个或多个 eCAP 时基 = 关")
    # Sync output selection：选择量，按文档取值分支
    _v = _get(values, "Sync output selection")
    if _v is None:
        parts.append("将 eCAP 计数器与其他 eCAP 计数器同步 = Disabled")
    elif _same(_v, "Disabled"):
        parts.append("将 eCAP 计数器与其他 eCAP 计数器同步 = Disabled")
    elif _same(_v, "Pass through"):
        parts.append("将 eCAP 计数器与其他 eCAP 计数器同步 = Pass through")
    elif _same(_v, "CTR=PRD"):
        parts.append("将 eCAP 计数器与其他 eCAP 计数器同步 = CTR=PRD")
    else:
        parts.append("将 eCAP 计数器与其他 eCAP 计数器同步 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("模块读取输入引脚值的频率 0.001 = " + _one(_v))
    # Event prescaler (integer from 0 to 31)：要填值或数据，取实例值或占位符
    _v = _get(values, "Event prescaler (integer from 0 to 31)")
    if _v in (None, ''):
        parts.append("以 2 的倍数对输入信号进行预分频 = 0")
    else:
        parts.append("以 2 的倍数对输入信号进行预分频 = " + _one(_v))
    # Enable high resolution capture：开关量，if/else 分支
    _v = _get(values, "Enable high resolution capture")
    if _v is None:
        parts.append("选择此项可启用高分辨率捕获或 HRCAP 模式 = 关")
    elif _on(_v):
        parts.append("选择此项可启用高分辨率捕获或 HRCAP 模式 = 开")
    else:
        parts.append("选择此项可启用高分辨率捕获或 HRCAP 模式 = 关")
    # Enable continuous calibration mode：开关量，if/else 分支
    _v = _get(values, "Enable continuous calibration mode")
    if _v is None:
        parts.append("选择此项可启用连续校准模式 = 关")
    elif _on(_v):
        parts.append("选择此项可启用连续校准模式 = 开")
    else:
        parts.append("选择此项可启用连续校准模式 = 关")
    # Calibration period in seconds：选择量，按文档取值分支
    _v = _get(values, "Calibration period in seconds")
    if _v is None:
        parts.append("指定校准周期 = 0.0016")
    elif _same(_v, "0.0016"):
        parts.append("指定校准周期 = 0.0016")
    elif _same(_v, "on"):
        parts.append("指定校准周期 = on")
    else:
        parts.append("指定校准周期 = " + _one(_v))
    # Select mode control：选择量，按文档取值分支
    _v = _get(values, "Select mode control")
    if _v is None:
        parts.append("捕获模式 = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("捕获模式 = Continuous")
    elif _same(_v, "One-Shot"):
        parts.append("捕获模式 = One-Shot")
    else:
        parts.append("捕获模式 = " + _one(_v))
    # Enable One-Shot rearming control via input port：开关量，if/else 分支
    _v = _get(values, "Enable One-Shot rearming control via input port")
    if _v is None:
        parts.append("重新触发单次捕获序列 = 关")
    elif _on(_v):
        parts.append("重新触发单次捕获序列 = 开")
    else:
        parts.append("重新触发单次捕获序列 = 关")
    # Stop value after：选择量，按文档取值分支
    _v = _get(values, "Stop value after")
    if _v is None:
        parts.append("捕获停止前发生的捕获事件数 Capture = Event 1")
    elif _same(_v, "Event 1"):
        parts.append("捕获停止前发生的捕获事件数 Capture = Event 1")
    elif _same(_v, "Capture Event 2"):
        parts.append("捕获停止前发生的捕获事件数 Capture = Capture Event 2")
    elif _same(_v, "Capture Event 3"):
        parts.append("捕获停止前发生的捕获事件数 Capture = Capture Event 3")
    elif _same(_v, "Capture Event 4"):
        parts.append("捕获停止前发生的捕获事件数 Capture = Capture Event 4")
    else:
        parts.append("捕获停止前发生的捕获事件数 Capture = " + _one(_v))
    # Enable reset counter after capture event # time-stamp：开关量，if/else 分支
    _v = _get(values, "Enable reset counter after capture event # time-stamp")
    if _v is None:
        parts.append("捕获事件后复位计数器 = 关")
    elif _on(_v):
        parts.append("捕获事件后复位计数器 = 开")
    else:
        parts.append("捕获事件后复位计数器 = 关")
    # Select capture event # polarity：选择量，按文档取值分支
    _v = _get(values, "Select capture event # polarity")
    if _v is None:
        parts.append("在上升沿或下降沿启动捕获事件 Rising = Edge")
    elif _same(_v, "Edge"):
        parts.append("在上升沿或下降沿启动捕获事件 Rising = Edge")
    elif _same(_v, "Falling Edge"):
        parts.append("在上升沿或下降沿启动捕获事件 Rising = Falling Edge")
    else:
        parts.append("在上升沿或下降沿启动捕获事件 Rising = " + _one(_v))
    # Output type：选择量，按文档取值分支
    _v = _get(values, "Output type")
    if _v is None:
        parts.append("选择 eCAP 的输出类型 = HRCLK/SYSCLK cycles")
    elif _same(_v, "HRCLK/SYSCLK cycles"):
        parts.append("选择 eCAP 的输出类型 = HRCLK/SYSCLK cycles")
    elif _same(_v, "Microseconds"):
        parts.append("选择 eCAP 的输出类型 = Microseconds")
    else:
        parts.append("选择 eCAP 的输出类型 = " + _one(_v))
    # Time-Stamp counter data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Time-Stamp counter data type")
    if _v in (None, ''):
        parts.append("计数器的数据类型 = uint32")
    else:
        parts.append("计数器的数据类型 = " + _one(_v))
    # Enable capture event status flag output：开关量，if/else 分支
    _v = _get(values, "Enable capture event status flag output")
    if _v is None:
        parts.append("输出捕获事件状态 = 关")
    elif _on(_v):
        parts.append("输出捕获事件状态 = 开")
    else:
        parts.append("输出捕获事件状态 = 关")
    # Capture flag data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Capture flag data type")
    if _v in (None, ''):
        parts.append("输出端口 = CF 的数据类型 uint32")
    else:
        parts.append("输出端口 = " + _one(_v))
    # Enable overflow status flag output：开关量，if/else 分支
    _v = _get(values, "Enable overflow status flag output")
    if _v is None:
        parts.append("输出 FIFO 缓冲区各元素的状态 = 关")
    elif _on(_v):
        parts.append("输出 FIFO 缓冲区各元素的状态 = 开")
    else:
        parts.append("输出 FIFO 缓冲区各元素的状态 = 关")
    # Overflow flag data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Overflow flag data type")
    if _v in (None, ''):
        parts.append("输出端口 = OF 的数据类型 uint32")
    else:
        parts.append("输出端口 = " + _one(_v))
    # Waveform period units：选择量，按文档取值分支
    _v = _get(values, "Waveform period units")
    if _v is None:
        parts.append("测量波形周期的单位 = Seconds")
    elif _same(_v, "Seconds"):
        parts.append("测量波形周期的单位 = Seconds")
    elif _same(_v, "Clock cycles"):
        parts.append("测量波形周期的单位 = Clock cycles")
    else:
        parts.append("测量波形周期的单位 = " + _one(_v))
    # Waveform period source：选择量，按文档取值分支
    _v = _get(values, "Waveform period source")
    if _v is None:
        parts.append("获取波形周期值的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("获取波形周期值的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("获取波形周期值的来源 = Input port")
    else:
        parts.append("获取波形周期值的来源 = " + _one(_v))
    # Waveform period：要填值或数据，取实例值或占位符
    _v = _get(values, "Waveform period")
    if _v not in (None, ''):
        parts.append("PWM 波形的周期 0.001 = " + _one(_v))
    # Duty cycle units：选择量，按文档取值分支
    _v = _get(values, "Duty cycle units")
    if _v is None:
        parts.append("测量占空比的单位 = Percentages")
    elif _same(_v, "Percentages"):
        parts.append("测量占空比的单位 = Percentages")
    elif _same(_v, "Clock cycles"):
        parts.append("测量占空比的单位 = Clock cycles")
    else:
        parts.append("测量占空比的单位 = " + _one(_v))
    # Duty cycle source：选择量，按文档取值分支
    _v = _get(values, "Duty cycle source")
    if _v is None:
        parts.append("获取 PWM 波形占空比的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("获取 PWM 波形占空比的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("获取 PWM 波形占空比的来源 = Input port")
    else:
        parts.append("获取 PWM 波形占空比的来源 = " + _one(_v))
    # Duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle")
    if _v not in (None, ''):
        parts.append("PWM 波形脉冲持续时间与 PWM 波形周期之比 50 = " + _one(_v))
    # Output polarity select：选择量，按文档取值分支
    _v = _get(values, "Output polarity select")
    if _v is None:
        parts.append("设置输出的有效电平 Active = High")
    elif _same(_v, "High"):
        parts.append("设置输出的有效电平 Active = High")
    elif _same(_v, "Active Low"):
        parts.append("设置输出的有效电平 Active = Active Low")
    else:
        parts.append("设置输出的有效电平 Active = " + _one(_v))
    # Post interrupt on capture event #：开关量，if/else 分支
    _v = _get(values, "Post interrupt on capture event #")
    if _v is None:
        parts.append("将中断源设置为捕获事件 = 关")
    elif _on(_v):
        parts.append("将中断源设置为捕获事件 = 开")
    else:
        parts.append("将中断源设置为捕获事件 = 关")
    # Post interrupt on counter overflow：开关量，if/else 分支
    _v = _get(values, "Post interrupt on counter overflow")
    if _v is None:
        parts.append("在计数器溢出时触发中断 = 关")
    elif _on(_v):
        parts.append("在计数器溢出时触发中断 = 开")
    else:
        parts.append("在计数器溢出时触发中断 = 关")
    # Post interrupt on counter equal period match：开关量，if/else 分支
    _v = _get(values, "Post interrupt on counter equal period match")
    if _v is None:
        parts.append("当计数器等于周期寄存器时发送中断 = 关")
    elif _on(_v):
        parts.append("当计数器等于周期寄存器时发送中断 = 开")
    else:
        parts.append("当计数器等于周期寄存器时发送中断 = 关")
    # Post interrupt on counter equal compare match：开关量，if/else 分支
    _v = _get(values, "Post interrupt on counter equal compare match")
    if _v is None:
        parts.append("当计数器等于比较寄存器时发送中断 = 关")
    elif _on(_v):
        parts.append("当计数器等于比较寄存器时发送中断 = 开")
    else:
        parts.append("当计数器等于比较寄存器时发送中断 = 关")

