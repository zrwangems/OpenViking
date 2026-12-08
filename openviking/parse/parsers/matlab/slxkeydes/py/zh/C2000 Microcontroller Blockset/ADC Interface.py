# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Test Bench Blocks/ADC_Interface.md
"""块描述：ADC Interface（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ADC Interface"
TITLE = "ADC Interface"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Test Bench Blocks/ADC_Interface.md",
    "SoC Blockset/Peripherals/ADC_Interface.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将 ADC 输入引脚上的模拟信号转换为数字信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "ADC Interface 模块模拟硬件板的模数转换 (ADC)。输入模拟信号会被采样并转换为具有代表性的数字值。启动事件消息会通知模块对输入模拟电压信号进行采样。转换完成后，模块会发出模拟信号的数字表示形式，并向 Task Manager 模块发送事件。此时，连接的任务可以使用新的 ADC 样本执行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("start", "input", "启动模数转换 start an analog to digital conversion event"),
    ("analog", "input", "模拟电压信号 scalar"),
    ("digital", "output", "SoC 消息数据 scalar"),
    ("wd event", "output", "模拟看门狗任务事件信号 scalar"),
    ("event", "output", "任务事件信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Resolution (bits)", "Resolution (bits)", "数字测量值的分辨率", "choice", "12"),
    ("Voltage reference (V)", "Voltage reference (V)", "ADC 中的参考电压", "choice", "ADC 3"),
    ("Acquisition time (s)", "Acquisition time (s)", "ADC 捕获输入电压所需的时间", "value", "ADC to capture input voltage 320e-9"),
    ("Conversion time (s)", "Conversion time (s)", "将物理电压样本转换为数字值的时间", "value", "240e-9"),
    ("Charge/dischard time constant (s)", "Charge/dischard time constant (s)", "ADC 采集电路的充电或放电时间常数", "value", "ADC acquisition circuit 0"),
    ("Number of channel", "Number of channel", "多通道采样中使用的通道数", "value", "1"),
    ("Conversion type", "Conversion type", "多通道转换类型", "choice", "Sequential"),
    ("Enable interrupt", "Enable interrupt", "启用中断事件生成的选项", "choice", "enable"),
    ("Condition", "Condition", "触发中断的条件", "choice", "Acquisition time"),
    ("Enable analog watchdog", "Enable analog watchdog", "启用模拟看门狗中断事件生成的选项", "toggle", "off"),
    ("Lower threshold", "Lower threshold", "看门狗触发下限阈值", "value", "0.1"),
    ("Upper threshold", "Upper threshold", "看门狗触发上限阈值", "value", "2.9"),
    ("Interrupt latency (s)", "Interrupt latency (s)", "中断生成延迟", "value", "0"),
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
    # Resolution (bits)：选择量，按文档取值分支
    _v = _get(values, "Resolution (bits)")
    if _v is None:
        parts.append("数字测量值的分辨率 = 12")
    elif _same(_v, "12"):
        parts.append("数字测量值的分辨率 = 12")
    elif _same(_v, "16"):
        parts.append("数字测量值的分辨率 = 16")
    else:
        parts.append("数字测量值的分辨率 = " + _one(_v))
    # Voltage reference (V)：选择量，按文档取值分支
    _v = _get(values, "Voltage reference (V)")
    if _v is None:
        parts.append("ADC 中的参考电压 = 3")
    elif _same(_v, "ADC 3"):
        parts.append("ADC 中的参考电压 = 3")
    elif _same(_v, "3.3"):
        parts.append("ADC 中的参考电压 = 3.3")
    else:
        parts.append("ADC 中的参考电压 = " + _one(_v))
    # Acquisition time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Acquisition time (s)")
    if _v in (None, ''):
        parts.append("ADC 捕获输入电压所需的时间 = 320e-9")
    else:
        parts.append("ADC 捕获输入电压所需的时间 = " + _one(_v))
    # Conversion time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conversion time (s)")
    if _v in (None, ''):
        parts.append("将物理电压样本转换为数字值的时间 = 240e-9")
    else:
        parts.append("将物理电压样本转换为数字值的时间 = " + _one(_v))
    # Charge/dischard time constant (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Charge/dischard time constant (s)")
    if _v in (None, ''):
        parts.append("ADC 采集电路的充电或放电时间常数 = 0")
    else:
        parts.append("ADC 采集电路的充电或放电时间常数 = " + _one(_v))
    # Number of channel：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of channel")
    if _v in (None, ''):
        parts.append("多通道采样中使用的通道数 = 1")
    else:
        parts.append("多通道采样中使用的通道数 = " + _one(_v))
    # Conversion type：选择量，按文档取值分支
    _v = _get(values, "Conversion type")
    if _v is None:
        parts.append("多通道转换类型 = Sequential")
    elif _same(_v, "Sequential"):
        parts.append("多通道转换类型 = Sequential")
    elif _same(_v, "Simultaneous"):
        parts.append("多通道转换类型 = Simultaneous")
    elif _same(_v, "Oversampling"):
        parts.append("多通道转换类型 = Oversampling")
    else:
        parts.append("多通道转换类型 = " + _one(_v))
    # Enable interrupt：选择量，按文档取值分支
    _v = _get(values, "Enable interrupt")
    if _v is None:
        parts.append("启用中断事件生成的选项 = enable")
    elif _same(_v, "enable"):
        parts.append("启用中断事件生成的选项 = enable")
    elif _same(_v, "disable"):
        parts.append("启用中断事件生成的选项 = disable")
    else:
        parts.append("启用中断事件生成的选项 = " + _one(_v))
    # Condition：选择量，按文档取值分支
    _v = _get(values, "Condition")
    if _v is None:
        parts.append("触发中断的条件 = Acquisition time")
    elif _same(_v, "Acquisition time"):
        parts.append("触发中断的条件 = Acquisition time")
    elif _same(_v, "Acquisition + Conversion time"):
        parts.append("触发中断的条件 = Acquisition + Conversion time")
    else:
        parts.append("触发中断的条件 = " + _one(_v))
    # Enable analog watchdog：开关量，if/else 分支
    _v = _get(values, "Enable analog watchdog")
    if _v is None:
        parts.append("启用模拟看门狗中断事件生成的选项 = 关")
    elif _on(_v):
        parts.append("启用模拟看门狗中断事件生成的选项 = 开")
    else:
        parts.append("启用模拟看门狗中断事件生成的选项 = 关")
    # Lower threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower threshold")
    if _v in (None, ''):
        parts.append("看门狗触发下限阈值 = 0.1")
    else:
        parts.append("看门狗触发下限阈值 = " + _one(_v))
    # Upper threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper threshold")
    if _v in (None, ''):
        parts.append("看门狗触发上限阈值 = 2.9")
    else:
        parts.append("看门狗触发上限阈值 = " + _one(_v))
    # Interrupt latency (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interrupt latency (s)")
    if _v in (None, ''):
        parts.append("中断生成延迟 = 0")
    else:
        parts.append("中断生成延迟 = " + _one(_v))

