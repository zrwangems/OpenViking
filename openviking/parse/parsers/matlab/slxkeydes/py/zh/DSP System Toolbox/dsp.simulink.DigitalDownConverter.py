# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Digital_Down_Converter.md
"""块描述：dsp.simulink.DigitalDownConverter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.DigitalDownConverter"
TITLE = "Digital Down-Converter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Digital_Down_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将数字信号从中频 (IF) 频带转换到基带并对其进行抽取"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Digital Down-Converter (DDC) 模块将以中频 (IF) 为中心的数字化实信号转换为以零频率为中心的基带复信号。DDC 模块使用三级抽取滤波器的级联对下变频后的信号进行下采样。该模块根据您在模块对话框中设置的滤波器参数设计抽取滤波器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "数据输入 column vector | matrix"),
    ("Osc", "input", "振荡器信号 column vector | matrix"),
    ("Output 1", "output", "下变频并下采样后的信号 column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Decimation factor", "Decimation factor", "抽取因子", "value", "100"),
    ("Minimum order filter design", "Minimum order filter design", "设计最小阶滤波器", "toggle", "on"),
    ("Number of sections of CIC decimator", "Number of sections of CIC decimator", "CIC 抽取器中的节数", "value", "CIC decimator 3"),
    ("Order of third filter stage", "Order of third filter stage", "第三滤波器级的阶数", "value", "10"),
    ("Source of stopband frequency", "Source of stopband frequency", "阻带频率来源", "choice", "Auto"),
    ("Type of oscillator", "Type of oscillator", "振荡器类型", "choice", "Sine wave"),
    ("Center frequency of output signal", "Center frequency of output signal", "输出信号的中心频率", "value", "0.9333"),
    ("Order of CIC compensation filter stage", "Order of CIC compensation filter stage", "CIC 补偿滤波器级的阶数", "value", "CIC compensation filter stage 12"),
    ("Two-sided bandwidth of input signal", "Two-sided bandwidth of input signal", "输入信号的双侧带宽", "value", "0.0133"),
    ("Stopband frequency", "Stopband frequency", "阻带频率", "value", "0.01"),
    ("Passband ripple of cascade response (dB)", "Passband ripple of cascade response (dB)", "级联响应的通带波纹", "value", "0.1"),
    ("Stopband attenuation of cascade response (dB)", "Stopband attenuation of cascade response (dB)", "级联响应的阻带衰减", "value", "60"),
    ("Number of NCO accumulator bits", "Number of NCO accumulator bits", "NCO 累加器位数", "value", "NCO accumulator bits 16"),
    ("Number of NCO quantized accumulator bits", "Number of NCO quantized accumulator bits", "NCO 量化累加器位数", "value", "NCO quantized accumulator bits 12"),
    ("Dither control for NCO", "Dither control for NCO", "NCO 的抖动控制", "toggle", "on"),
    ("Number of NCO dither bits", "Number of NCO dither bits", "NCO 抖动位数", "value", "NCO dither bits 4"),
    ("Sample rate mode", "Sample rate mode", "用于指定输入采样率的模式 Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入信号的采样率", "value", "30e6"),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Stage input", "Stage input", "级输入", "choice", "Inherit: Same as input"),
    ("Output", "Output", "输出", "choice", "Inherit: Same as input"),
    ("Minimum", "Minimum", "Minimum", "value", "[]"),
    ("Maximum", "Maximum", "Maximum", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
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
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("抽取因子 = 100")
    else:
        parts.append("抽取因子 = " + _one(_v))
    # Minimum order filter design：开关量，if/else 分支
    _v = _get(values, "Minimum order filter design")
    if _v is None:
        parts.append("设计最小阶滤波器 = 开")
    elif _on(_v):
        parts.append("设计最小阶滤波器 = 开")
    else:
        parts.append("设计最小阶滤波器 = 关")
    # Number of sections of CIC decimator：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sections of CIC decimator")
    if _v in (None, ''):
        parts.append("CIC 抽取器中的节数 = 3")
    else:
        parts.append("CIC 抽取器中的节数 = " + _one(_v))
    # Order of third filter stage：要填值或数据，取实例值或占位符
    _v = _get(values, "Order of third filter stage")
    if _v in (None, ''):
        parts.append("第三滤波器级的阶数 = 10")
    else:
        parts.append("第三滤波器级的阶数 = " + _one(_v))
    # Source of stopband frequency：选择量，按文档取值分支
    _v = _get(values, "Source of stopband frequency")
    if _v is None:
        parts.append("阻带频率来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("阻带频率来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("阻带频率来源 = Property")
    else:
        parts.append("阻带频率来源 = " + _one(_v))
    # Type of oscillator：选择量，按文档取值分支
    _v = _get(values, "Type of oscillator")
    if _v is None:
        parts.append("振荡器类型 = Sine wave")
    elif _same(_v, "Sine wave"):
        parts.append("振荡器类型 = Sine wave")
    elif _same(_v, "NCO"):
        parts.append("振荡器类型 = NCO")
    elif _same(_v, "Input port"):
        parts.append("振荡器类型 = Input port")
    elif _same(_v, "None"):
        parts.append("振荡器类型 = None")
    else:
        parts.append("振荡器类型 = " + _one(_v))
    # Center frequency of output signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency of output signal")
    if _v in (None, ''):
        parts.append("输出信号的中心频率 = 0.9333")
    else:
        parts.append("输出信号的中心频率 = " + _one(_v))
    # Order of CIC compensation filter stage：要填值或数据，取实例值或占位符
    _v = _get(values, "Order of CIC compensation filter stage")
    if _v in (None, ''):
        parts.append("CIC 补偿滤波器级的阶数 = 12")
    else:
        parts.append("CIC 补偿滤波器级的阶数 = " + _one(_v))
    # Two-sided bandwidth of input signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Two-sided bandwidth of input signal")
    if _v in (None, ''):
        parts.append("输入信号的双侧带宽 = 0.0133")
    else:
        parts.append("输入信号的双侧带宽 = " + _one(_v))
    # Stopband frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband frequency")
    if _v in (None, ''):
        parts.append("阻带频率 = 0.01")
    else:
        parts.append("阻带频率 = " + _one(_v))
    # Passband ripple of cascade response (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband ripple of cascade response (dB)")
    if _v in (None, ''):
        parts.append("级联响应的通带波纹 = 0.1")
    else:
        parts.append("级联响应的通带波纹 = " + _one(_v))
    # Stopband attenuation of cascade response (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation of cascade response (dB)")
    if _v in (None, ''):
        parts.append("级联响应的阻带衰减 = 60")
    else:
        parts.append("级联响应的阻带衰减 = " + _one(_v))
    # Number of NCO accumulator bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of NCO accumulator bits")
    if _v in (None, ''):
        parts.append("NCO 累加器位数 = 16")
    else:
        parts.append("NCO 累加器位数 = " + _one(_v))
    # Number of NCO quantized accumulator bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of NCO quantized accumulator bits")
    if _v in (None, ''):
        parts.append("NCO 量化累加器位数 = 12")
    else:
        parts.append("NCO 量化累加器位数 = " + _one(_v))
    # Dither control for NCO：开关量，if/else 分支
    _v = _get(values, "Dither control for NCO")
    if _v is None:
        parts.append("NCO 的抖动控制 = 开")
    elif _on(_v):
        parts.append("NCO 的抖动控制 = 开")
    else:
        parts.append("NCO 的抖动控制 = 关")
    # Number of NCO dither bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of NCO dither bits")
    if _v in (None, ''):
        parts.append("NCO 抖动位数 = 4")
    else:
        parts.append("NCO 抖动位数 = " + _one(_v))
    # Sample rate mode：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Specify on dialog")
    elif _same(_v, "Inherit from input port"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Inherit from input port")
    else:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = " + _one(_v))
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入信号的采样率 = 30e6")
    else:
        parts.append("输入信号的采样率 = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))
    # Stage input：选择量，按文档取值分支
    _v = _get(values, "Stage input")
    if _v is None:
        parts.append("级输入 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("级输入 = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("级输入 = fixdt([],16,0)")
    else:
        parts.append("级输入 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("输出 = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("输出 = fixdt([],16,0)")
    else:
        parts.append("输出 = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum = []")
    else:
        parts.append("Minimum = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum = []")
    else:
        parts.append("Maximum = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")

