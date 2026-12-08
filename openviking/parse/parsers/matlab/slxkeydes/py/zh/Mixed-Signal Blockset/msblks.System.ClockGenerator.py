# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Clock_Generator.md
"""块描述：msblks.System.ClockGenerator（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "msblks.System.ClockGenerator"
TITLE = "Clock Generator"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Clock_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成具有一个或多个相位的时钟信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Clock Generator 模块生成具有多个输出相位并包含详细相位噪声建模的时钟信号。两个输出端口处的信号共同为每个相位对输出时钟信号进行建模。这些信号是：clock 端口处的饱和时钟信号，以及 clockTime 端口处的时钟跳变时间。 您可以使用该模块对使用压控振荡器 (VCO) 的任何时钟恢复环路进行建模。该模块始终提供噪声基底低于 –150 dBC/Hz 的时钟时间。您还可以使用该模块包含与物理模型匹配的相位噪声。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("vctrl", "input", "用于控制输出频率的电压 scalar | vector"),
    ("ReferenceOffset", "input", "参考频率偏移 scalar"),
    ("PhaseOffset", "input", "占空比相位偏移 scalar"),
    ("clock0", "output", "饱和输出时钟信号，以标量形式返回。每个输出相位都有一个 clock 输出端口。 clock0 是端口的默认名称。端口名称 clock 后面的非负标量指示时钟相位。例如，clock1 表示相位 1 的饱和输出时钟信号。 输出是方波，其幅值由 Output amplitude 参数定义。 scalar"),
    ("clockTime0", "output", "上次时钟跳变时的仿真时间，以标量形式返回。每个输出相位都有一个 clockTime 输出端口。 clockTime0 是端口的默认名称。端口名称 clockTime 后面的非负标量指示时钟相位。例如，clockTime1 表示相位 1 的时钟跳变时间。 scalar"),
    ("Phase", "output", "基频时钟的最近时钟相位，以标量形式返回。 scalar"),
    ("clockValid", "output", "变步长离散采样时钟，指定为标量。clockValid 端口处信号的边沿采样时间与时钟时间信号中的值完全匹配。 scalar"),
    ("clockTime", "output", "最近一次时钟变化的绝对时钟时间 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify using", "Specify using", "定义时钟生成器的控制灵敏度", "choice", "Voltage sensitivity"),
    ("Voltage sensitivity (Hz/V)", "Voltage sensitivity (Hz/V)", "输出频率变化的度量", "value", "100e6"),
    ("Free running frequency (Hz)", "Free running frequency (Hz)", "无控制电压时的输出频率", "value", "10e9"),
    ("Control voltage (V)", "Control voltage (V)", "控制电压值", "value", "[-5 0 5]"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "时钟发生器输出频率值", "value", "[9.9e9 10e9 10.5e9]"),
    ("Output amplitude (V)", "Output amplitude (V)", "时钟发生器输出电压的最大幅度", "value", "1"),
    ("Phase unit", "Phase unit", "输出相位和占空比的单位", "choice", "Degrees"),
    ("Output phase", "Output phase", "输出时钟信号的相位", "value", "[0]"),
    ("Output duty cycle", "Output duty cycle", "输出时钟信号的占空比", "value", "[180]"),
    ("PhaseOffsetPort", "PhaseOffsetPort", "通过输入端口定义占空比相位偏移", "toggle", "on"),
    ("Phase offset (symbol time)", "Phase offset (symbol time)", "占空比相位偏移", "value", "0"),
    ("ReferenceOffsetPort", "ReferenceOffsetPort", "通过输入端口定义参考频率偏移", "toggle", "on"),
    ("Reference clock frequency offset (ppm)", "Reference clock frequency offset (ppm)", "标称输出频率的偏移因子", "value", "0"),
    ("Simulate using", "Simulate using", "选择仿真模式", "choice", "Code generation"),
    ("Add phase noise", "Add phase noise", "将相位噪声作为频率的函数添加", "toggle", "on"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "指定相位噪声相对于载波频率的频率偏移", "value", "[30e3 100e3 1e6 3e6 10e6]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "在相对于载波的相位噪声频率偏移处指定的相位噪声功率", "value", "[-56 -106 -132 -143 -152]"),
    ("Estimate phase noise parameters", "Estimate phase noise parameters", "根据测得的相位噪声数据估计相位噪声参数 button", "action", None),
    ("Period jitter (S)", "Period jitter (S)", "周期抖动的标准差", "value", "1.7e-15"),
    ("Flicker corner frequency (Hz)", "Flicker corner frequency (Hz)", "闪烁噪声的转角频率", "value", "0"),
    ("Customize flicker exponent (Advanced feature)", "Customize flicker exponent (Advanced feature)", "自定义闪烁噪声功率谱分布", "toggle", "off"),
    ("Flicker exponent", "Flicker exponent", "闪烁噪声功率指数", "value", "1.0"),
    ("Plot fit", "Plot fit", "绘制拟合的相位噪声分布 button", "action", None),
    ("Symbol time (s)", "Symbol time (s)", "单个符号持续时间", "value", "100e-12"),
    ("Sample interval (s)", "Sample interval (s)", "波形的均匀时间步长", "value", "6.25e-12"),
    ("Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "调制方案", "choice", "2"),
    ("Input waveform type", "Input waveform type", "输入波形类型", "choice", "Sample"),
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
    # Specify using：选择量，按文档取值分支
    _v = _get(values, "Specify using")
    if _v is None:
        parts.append("定义时钟生成器的控制灵敏度 = Voltage sensitivity")
    elif _same(_v, "Voltage sensitivity"):
        parts.append("定义时钟生成器的控制灵敏度 = Voltage sensitivity")
    elif _same(_v, "Output frequency vs. control voltage"):
        parts.append("定义时钟生成器的控制灵敏度 = Output frequency vs. control voltage")
    elif _same(_v, "Period offset"):
        parts.append("定义时钟生成器的控制灵敏度 = Period offset")
    else:
        parts.append("定义时钟生成器的控制灵敏度 = " + _one(_v))
    # Voltage sensitivity (Hz/V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sensitivity (Hz/V)")
    if _v in (None, ''):
        parts.append("输出频率变化的度量 = 100e6")
    else:
        parts.append("输出频率变化的度量 = " + _one(_v))
    # Free running frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Free running frequency (Hz)")
    if _v in (None, ''):
        parts.append("无控制电压时的输出频率 = 10e9")
    else:
        parts.append("无控制电压时的输出频率 = " + _one(_v))
    # Control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control voltage (V)")
    if _v in (None, ''):
        parts.append("控制电压值 = [-5 0 5]")
    else:
        parts.append("控制电压值 = " + _one(_v))
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("时钟发生器输出频率值 = [9.9e9 10e9 10.5e9]")
    else:
        parts.append("时钟发生器输出频率值 = " + _one(_v))
    # Output amplitude (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output amplitude (V)")
    if _v in (None, ''):
        parts.append("时钟发生器输出电压的最大幅度 = 1")
    else:
        parts.append("时钟发生器输出电压的最大幅度 = " + _one(_v))
    # Phase unit：选择量，按文档取值分支
    _v = _get(values, "Phase unit")
    if _v is None:
        parts.append("输出相位和占空比的单位 = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("输出相位和占空比的单位 = Degrees")
    elif _same(_v, "Fraction of a clock cycle"):
        parts.append("输出相位和占空比的单位 = Fraction of a clock cycle")
    else:
        parts.append("输出相位和占空比的单位 = " + _one(_v))
    # Output phase：要填值或数据，取实例值或占位符
    _v = _get(values, "Output phase")
    if _v in (None, ''):
        parts.append("输出时钟信号的相位 = [0]")
    else:
        parts.append("输出时钟信号的相位 = " + _one(_v))
    # Output duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Output duty cycle")
    if _v in (None, ''):
        parts.append("输出时钟信号的占空比 = [180]")
    else:
        parts.append("输出时钟信号的占空比 = " + _one(_v))
    # PhaseOffsetPort：开关量，if/else 分支
    _v = _get(values, "PhaseOffsetPort")
    if _v is None:
        parts.append("通过输入端口定义占空比相位偏移 = 开")
    elif _on(_v):
        parts.append("通过输入端口定义占空比相位偏移 = 开")
    else:
        parts.append("通过输入端口定义占空比相位偏移 = 关")
    # Phase offset (symbol time)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (symbol time)")
    if _v in (None, ''):
        parts.append("占空比相位偏移 = 0")
    else:
        parts.append("占空比相位偏移 = " + _one(_v))
    # ReferenceOffsetPort：开关量，if/else 分支
    _v = _get(values, "ReferenceOffsetPort")
    if _v is None:
        parts.append("通过输入端口定义参考频率偏移 = 开")
    elif _on(_v):
        parts.append("通过输入端口定义参考频率偏移 = 开")
    else:
        parts.append("通过输入端口定义参考频率偏移 = 关")
    # Reference clock frequency offset (ppm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference clock frequency offset (ppm)")
    if _v in (None, ''):
        parts.append("标称输出频率的偏移因子 = 0")
    else:
        parts.append("标称输出频率的偏移因子 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("选择仿真模式 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("选择仿真模式 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("选择仿真模式 = Interpreted execution")
    else:
        parts.append("选择仿真模式 = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("将相位噪声作为频率的函数添加 = 开")
    elif _on(_v):
        parts.append("将相位噪声作为频率的函数添加 = 开")
    else:
        parts.append("将相位噪声作为频率的函数添加 = 关")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("指定相位噪声相对于载波频率的频率偏移 = [30e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("指定相位噪声相对于载波频率的频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("在相对于载波的相位噪声频率偏移处指定的相位噪声功率 = [-56 -106 -132 -143 -152]")
    else:
        parts.append("在相对于载波的相位噪声频率偏移处指定的相位噪声功率 = " + _one(_v))
    # Estimate phase noise parameters：按钮型，只有帮助说明
    parts.append("根据测得的相位噪声数据估计相位噪声参数")
    # Period jitter (S)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period jitter (S)")
    if _v in (None, ''):
        parts.append("周期抖动的标准差 = 1.7e-15")
    else:
        parts.append("周期抖动的标准差 = " + _one(_v))
    # Flicker corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("闪烁噪声的转角频率 = 0")
    else:
        parts.append("闪烁噪声的转角频率 = " + _one(_v))
    # Customize flicker exponent (Advanced feature)：开关量，if/else 分支
    _v = _get(values, "Customize flicker exponent (Advanced feature)")
    if _v is None:
        parts.append("自定义闪烁噪声功率谱分布 = 关")
    elif _on(_v):
        parts.append("自定义闪烁噪声功率谱分布 = 开")
    else:
        parts.append("自定义闪烁噪声功率谱分布 = 关")
    # Flicker exponent：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker exponent")
    if _v in (None, ''):
        parts.append("闪烁噪声功率指数 = 1.0")
    else:
        parts.append("闪烁噪声功率指数 = " + _one(_v))
    # Plot fit：按钮型，只有帮助说明
    parts.append("绘制拟合的相位噪声分布")
    # Symbol time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol time (s)")
    if _v in (None, ''):
        parts.append("单个符号持续时间 = 100e-12")
    else:
        parts.append("单个符号持续时间 = " + _one(_v))
    # Sample interval (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample interval (s)")
    if _v in (None, ''):
        parts.append("波形的均匀时间步长 = 6.25e-12")
    else:
        parts.append("波形的均匀时间步长 = " + _one(_v))
    # Modulation (2:NRZ, 3:PAM3, 4:PAM4)：选择量，按文档取值分支
    _v = _get(values, "Modulation (2:NRZ, 3:PAM3, 4:PAM4)")
    if _v is None:
        parts.append("调制方案 = 2")
    elif _same(_v, "2"):
        parts.append("调制方案 = 2")
    elif _same(_v, "3"):
        parts.append("调制方案 = 3")
    elif _same(_v, "4"):
        parts.append("调制方案 = 4")
    else:
        parts.append("调制方案 = " + _one(_v))
    # Input waveform type：选择量，按文档取值分支
    _v = _get(values, "Input waveform type")
    if _v is None:
        parts.append("输入波形类型 = Sample")
    elif _same(_v, "Sample"):
        parts.append("输入波形类型 = Sample")
    elif _same(_v, "Impulse"):
        parts.append("输入波形类型 = Impulse")
    else:
        parts.append("输入波形类型 = " + _one(_v))

