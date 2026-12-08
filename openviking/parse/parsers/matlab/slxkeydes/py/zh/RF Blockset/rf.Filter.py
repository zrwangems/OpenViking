# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Idealized Baseband/Filter.md
"""块描述：rf.Filter（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "rf.Filter"
TITLE = "Filter"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Idealized Baseband/Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 Simulink 中对 RF 复基带信号进行滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Idealized Baseband Filter 模块在 Simulink 中对 RF 复基带信号进行滤波。您可以使用 Butterworth、Chebyshev 或逆 Chebyshev 设计方法来设计滤波器。您还可以在时域或频域中对滤波器建模，并绘制滤波器特性。 要设计具有阻抗失配的 RF 滤波器，请使用 Circuit Envelope Filter 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "时变输入信号 real scalar | real column | complex scalar | complex column"),
    ("Port_1", "output", "时变输出信号 complex scalar | complex column"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Design method", "Design method", "滤波器设计方法", "choice", "Butterworth"),
    ("Filter type", "Filter type", "滤波器响应类型", "choice", "Lowpass"),
    ("Implement using filter order", "Implement using filter order", "使用滤波器阶数实现", "toggle", "off"),
    ("Filter order", "Filter order", "滤波器阶数", "value", "3"),
    ("Passband frequency (Hz)", "Passband frequency (Hz)", "通带频率", "value", "1e9"),
    ("Passband attenuation (dB)", "Passband attenuation (dB)", "通带衰减", "value", "10*log10(2)"),
    ("Stopband frequencies (Hz)", "Stopband frequencies (Hz)", "带阻滤波器的阻带频率", "value", "2000000000"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "阻带衰减", "value", "40"),
    ("RF frequency (Hz)", "RF frequency (Hz)", "信号带宽中心", "value", "1000000000"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Modeling domain", "Modeling domain", "建模域 Time", "choice", "(Fixed step)"),
    ("Solver", "Solver", "时域求解器", "value", "NDF2"),
    ("FIR filter length", "FIR filter length", "一维数字滤波器的滤波器长度", "value", "128"),
    ("First plot type", "First plot type", "绘图类型", "choice", "S21"),
    ("Impulse response arguments", "Impulse response arguments", "绘制冲激响应的输入参数", "value", "[ 1e-11, 1e4]"),
    ("Step response arguments", "Step response arguments", "绘制阶跃响应的输入参数", "value", "[ 1e-11, 1e4, 1e-10 ]"),
    ("First plot y-axis units", "First plot y-axis units", "第一个图的 Y 轴单位 Magnitude", "choice", "(dB)"),
    ("Second Plot type", "Second Plot type", "第二个图的绘图类型", "choice", "None"),
    ("Second plot y-axis units", "Second plot y-axis units", "第二个图的 Y 轴单位 Magnitude", "choice", "(dB)"),
    ("X-axis frequency points (Hz)", "X-axis frequency points (Hz)", "用于绘制", "value", "S-parameter data logspace(8,10,2001)"),
    ("X-axis scale", "X-axis scale", "线性或对数 X 轴刻度", "choice", "Linear"),
    ("Y-axis scale", "Y-axis scale", "线性或对数 Y 轴刻度", "choice", "Linear"),
    ("Plot Sparameter characteristics", "Plot Sparameter characteristics", "绘制 S 参数数据 button", "action", None),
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
    # Design method：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("滤波器设计方法 = Butterworth")
    elif _same(_v, "Butterworth"):
        parts.append("滤波器设计方法 = Butterworth")
    elif _same(_v, "Chebyshev"):
        parts.append("滤波器设计方法 = Chebyshev")
    elif _same(_v, "Inverse Chebyshev"):
        parts.append("滤波器设计方法 = Inverse Chebyshev")
    else:
        parts.append("滤波器设计方法 = " + _one(_v))
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("滤波器响应类型 = Lowpass")
    elif _same(_v, "Lowpass"):
        parts.append("滤波器响应类型 = Lowpass")
    elif _same(_v, "Highpass"):
        parts.append("滤波器响应类型 = Highpass")
    elif _same(_v, "Bandpass"):
        parts.append("滤波器响应类型 = Bandpass")
    elif _same(_v, "Bandstop"):
        parts.append("滤波器响应类型 = Bandstop")
    else:
        parts.append("滤波器响应类型 = " + _one(_v))
    # Implement using filter order：开关量，if/else 分支
    _v = _get(values, "Implement using filter order")
    if _v is None:
        parts.append("使用滤波器阶数实现 = 关")
    elif _on(_v):
        parts.append("使用滤波器阶数实现 = 开")
    else:
        parts.append("使用滤波器阶数实现 = 关")
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("滤波器阶数 = 3")
    else:
        parts.append("滤波器阶数 = " + _one(_v))
    # Passband frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband frequency (Hz)")
    if _v in (None, ''):
        parts.append("通带频率 = 1e9")
    else:
        parts.append("通带频率 = " + _one(_v))
    # Passband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband attenuation (dB)")
    if _v in (None, ''):
        parts.append("通带衰减 = 10*log10(2)")
    else:
        parts.append("通带衰减 = " + _one(_v))
    # Stopband frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband frequencies (Hz)")
    if _v in (None, ''):
        parts.append("带阻滤波器的阻带频率 = 2000000000")
    else:
        parts.append("带阻滤波器的阻带频率 = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("阻带衰减 = 40")
    else:
        parts.append("阻带衰减 = " + _one(_v))
    # RF frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "RF frequency (Hz)")
    if _v in (None, ''):
        parts.append("信号带宽中心 = 1000000000")
    else:
        parts.append("信号带宽中心 = " + _one(_v))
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
    # Modeling domain：选择量，按文档取值分支
    _v = _get(values, "Modeling domain")
    if _v is None:
        parts.append("建模域 Time = (Fixed step)")
    elif _same(_v, "(Fixed step)"):
        parts.append("建模域 Time = (Fixed step)")
    elif _same(_v, "Time (Continuous)"):
        parts.append("建模域 Time = Time (Continuous)")
    elif _same(_v, "Frequency (Digital filter)"):
        parts.append("建模域 Time = Frequency (Digital filter)")
    else:
        parts.append("建模域 Time = " + _one(_v))
    # Solver：要填值或数据，取实例值或占位符
    _v = _get(values, "Solver")
    if _v in (None, ''):
        parts.append("时域求解器 = NDF2")
    else:
        parts.append("时域求解器 = " + _one(_v))
    # FIR filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "FIR filter length")
    if _v in (None, ''):
        parts.append("一维数字滤波器的滤波器长度 = 128")
    else:
        parts.append("一维数字滤波器的滤波器长度 = " + _one(_v))
    # First plot type：选择量，按文档取值分支
    _v = _get(values, "First plot type")
    if _v is None:
        parts.append("绘图类型 = S21")
    elif _same(_v, "S21"):
        parts.append("绘图类型 = S21")
    elif _same(_v, "Phase delay"):
        parts.append("绘图类型 = Phase delay")
    elif _same(_v, "Group delay"):
        parts.append("绘图类型 = Group delay")
    elif _same(_v, "Impulse response"):
        parts.append("绘图类型 = Impulse response")
    elif _same(_v, "Step response"):
        parts.append("绘图类型 = Step response")
    else:
        parts.append("绘图类型 = " + _one(_v))
    # Impulse response arguments：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response arguments")
    if _v in (None, ''):
        parts.append("绘制冲激响应的输入参数 = [ 1e-11, 1e4]")
    else:
        parts.append("绘制冲激响应的输入参数 = " + _one(_v))
    # Step response arguments：要填值或数据，取实例值或占位符
    _v = _get(values, "Step response arguments")
    if _v in (None, ''):
        parts.append("绘制阶跃响应的输入参数 = [ 1e-11, 1e4, 1e-10 ]")
    else:
        parts.append("绘制阶跃响应的输入参数 = " + _one(_v))
    # First plot y-axis units：选择量，按文档取值分支
    _v = _get(values, "First plot y-axis units")
    if _v is None:
        parts.append("第一个图的 Y 轴单位 Magnitude = (dB)")
    elif _same(_v, "(dB)"):
        parts.append("第一个图的 Y 轴单位 Magnitude = (dB)")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("第一个图的 Y 轴单位 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle (degrees)"):
        parts.append("第一个图的 Y 轴单位 Magnitude = Angle (degrees)")
    elif _same(_v, "Real"):
        parts.append("第一个图的 Y 轴单位 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("第一个图的 Y 轴单位 Magnitude = Imaginary")
    else:
        parts.append("第一个图的 Y 轴单位 Magnitude = " + _one(_v))
    # Second Plot type：选择量，按文档取值分支
    _v = _get(values, "Second Plot type")
    if _v is None:
        parts.append("第二个图的绘图类型 = None")
    elif _same(_v, "None"):
        parts.append("第二个图的绘图类型 = None")
    elif _same(_v, "S21"):
        parts.append("第二个图的绘图类型 = S21")
    elif _same(_v, "Phase delay"):
        parts.append("第二个图的绘图类型 = Phase delay")
    elif _same(_v, "Group delay"):
        parts.append("第二个图的绘图类型 = Group delay")
    elif _same(_v, "Impulse response"):
        parts.append("第二个图的绘图类型 = Impulse response")
    elif _same(_v, "Step response"):
        parts.append("第二个图的绘图类型 = Step response")
    else:
        parts.append("第二个图的绘图类型 = " + _one(_v))
    # Second plot y-axis units：选择量，按文档取值分支
    _v = _get(values, "Second plot y-axis units")
    if _v is None:
        parts.append("第二个图的 Y 轴单位 Magnitude = (dB)")
    elif _same(_v, "(dB)"):
        parts.append("第二个图的 Y 轴单位 Magnitude = (dB)")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("第二个图的 Y 轴单位 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle (degrees)"):
        parts.append("第二个图的 Y 轴单位 Magnitude = Angle (degrees)")
    elif _same(_v, "Real"):
        parts.append("第二个图的 Y 轴单位 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("第二个图的 Y 轴单位 Magnitude = Imaginary")
    else:
        parts.append("第二个图的 Y 轴单位 Magnitude = " + _one(_v))
    # X-axis frequency points (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "X-axis frequency points (Hz)")
    if _v in (None, ''):
        parts.append("用于绘制 = S 参数数据的频率点 logspace(8,10,2001)")
    else:
        parts.append("用于绘制 = " + _one(_v))
    # X-axis scale：选择量，按文档取值分支
    _v = _get(values, "X-axis scale")
    if _v is None:
        parts.append("线性或对数 X 轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("线性或对数 X 轴刻度 = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("线性或对数 X 轴刻度 = Logarithmic")
    else:
        parts.append("线性或对数 X 轴刻度 = " + _one(_v))
    # Y-axis scale：选择量，按文档取值分支
    _v = _get(values, "Y-axis scale")
    if _v is None:
        parts.append("线性或对数 Y 轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("线性或对数 Y 轴刻度 = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("线性或对数 Y 轴刻度 = Logarithmic")
    else:
        parts.append("线性或对数 Y 轴刻度 = " + _one(_v))
    # Plot Sparameter characteristics：按钮型，只有帮助说明
    parts.append("绘制 S 参数数据")

