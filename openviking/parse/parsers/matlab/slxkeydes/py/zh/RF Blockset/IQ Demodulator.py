# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Systems/IQ_Demodulator.md
"""块描述：IQ Demodulator（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IQ Demodulator"
TITLE = "IQ Demodulator"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Systems/IQ_Demodulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将射频信号转换为基带信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "IQ Demodulator 将射频信号转换为基带信号。I 表示信号的同相分量，Q 表示信号的正交相位分量。您可以使用 IQ Demodulator 设计直接变频接收机。 IQ Demodulator 模块封装图标是动态的，并指示所应用噪声参数的当前状态。有关详细信息，请参阅 IQ Demodulator Icons。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of conversion gain", "Source of conversion gain", "转换增益的源参数", "choice", "Available power gain"),
    ("Available power gain", "Available power gain", "输出 I 支路", "value", "I branch to input power 0 dB"),
    ("Open circuit voltage gain", "Open circuit voltage gain", "开路电压增益 0", "value", "dB"),
    ("Polynomial coefficients", "Polynomial coefficients", "用于指定电压增益的多项式系数", "value", "[0 1]"),
    ("Local oscillator frequency", "Local oscillator frequency", "本振", "value", "(LO) frequency 0 Hz"),
    ("Input impedance (Ohm)", "Input impedance (Ohm)", "IQ 解调器的输入阻抗", "value", "IQ demodulator 50"),
    ("Output impedance (Ohm)", "Output impedance (Ohm)", "IQ 解调器的输出阻抗", "value", "IQ demodulator 50"),
    ("Add Image Reject filter", "Add Image Reject filter", "镜像抑制", "choice", "(IR) filter parameters off"),
    ("Add Channel Select filters", "Add Channel Select filters", "通道选择", "choice", "(CS) filter parameters off"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "接地并隐藏电路端子", "toggle", "on"),
    ("Edit System", "Edit System", "断开 IQ 解调器模块链接，并用适当值替换内部变量 button", "action", None),
    ("I/Q gain mismatch", "I/Q gain mismatch", "I 与", "value", "Q branches 0 dB"),
    ("I/Q phase mismatch", "I/Q phase mismatch", "I 与", "value", "Q branches 0 degrees"),
    ("LO to RF isolation", "LO to RF isolation", "LO 电压与泄漏射频电压之间的幅度比 inf", "value", "RF voltage inf dB"),
    ("Noise figure (dB)", "Noise figure (dB)", "输出与输入之间的信噪比", "value", "(SNR) between outputs and input 0"),
    ("Add phase noise", "Add phase noise", "添加相位噪声", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声频率偏移", "value", "1"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "相位噪声电平", "value", "-Inf"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "自动估计冲激响应持续时间", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "冲激响应持续时间 1e-10", "value", "s"),
    ("Plot phase noise characteristics", "Plot phase noise characteristics", "相位噪声幅值响应 button", "action", None),
    ("Nonlinear polynomial type", "Nonlinear polynomial type", "多项式非线性", "choice", "Even and odd order"),
    ("Intercept points convention", "Intercept points convention", "截点约定", "choice", "Input"),
    ("IP2", "IP2", "二阶截点 inf", "value", "dBm"),
    ("IP3", "IP3", "三阶截点 inf", "value", "dBm"),
    ("1-dB gain compression power", "1-dB gain compression power", "1-dB gain compression power inf", "value", "dBm"),
    ("Output saturation power", "Output saturation power", "Output saturation power inf", "value", "dBm"),
    ("Gain compression at saturation", "Gain compression at saturation", "Gain compression at saturation inf", "value", "dBm"),
    ("Design method", "Design method", "仿真类型", "choice", "Ideal"),
    ("Filter type", "Filter type", "滤波器类型", "choice", "Lowpass"),
    ("Implementation", "Implementation", "实现 LC", "choice", "Tee"),
    ("Passband edge frequency", "Passband edge frequency", "通带边缘频率 2", "value", "GHz"),
    ("Implement using filter order", "Implement using filter order", "使用滤波器阶数实现", "toggle", "on"),
    ("Filter order", "Filter order", "滤波器阶数", "value", "3"),
    ("Passband frequency", "Passband frequency", "低通和高通滤波器的通带频率 scalar", "value", None),
    ("Passband frequencies", "Passband frequencies", "带通滤波器的通带频率", "value", "[2 3] GHz"),
    ("Passband attenuation (dB)", "Passband attenuation (dB)", "通带衰减", "value", "10*log10(2)"),
    ("Stopband frequencies", "Stopband frequencies", "带阻滤波器的阻带频率", "value", "[2.1 2.9] GHz"),
    ("Stopband edge frequencies", "Stopband edge frequencies", "理想带阻滤波器的阻带边缘频率", "value", "[2.1 2.9] GHz"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "阻带衰减", "value", "40"),
    ("Source impedance (Ohm)", "Source impedance (Ohm)", "输入源电阻", "value", "50"),
    ("Load impedance (Ohm)", "Load impedance (Ohm)", "输出负载电阻", "value", "50"),
    ("Export", "Export", "将滤波器设计保存到文件 button", "action", None),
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
    # Source of conversion gain：选择量，按文档取值分支
    _v = _get(values, "Source of conversion gain")
    if _v is None:
        parts.append("转换增益的源参数 = Available power gain")
    elif _same(_v, "Available power gain"):
        parts.append("转换增益的源参数 = Available power gain")
    elif _same(_v, "Open circuit voltage gain"):
        parts.append("转换增益的源参数 = Open circuit voltage gain")
    elif _same(_v, "Polynomial coefficients"):
        parts.append("转换增益的源参数 = Polynomial coefficients")
    else:
        parts.append("转换增益的源参数 = " + _one(_v))
    # Available power gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Available power gain")
    if _v in (None, ''):
        parts.append("输出 I 支路 = SSB 功率与输入功率之比 0 dB")
    else:
        parts.append("输出 I 支路 = " + _one(_v))
    # Open circuit voltage gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage gain")
    if _v in (None, ''):
        parts.append("开路电压增益 0 = dB")
    else:
        parts.append("开路电压增益 0 = " + _one(_v))
    # Polynomial coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Polynomial coefficients")
    if _v in (None, ''):
        parts.append("用于指定电压增益的多项式系数 = [0 1]")
    else:
        parts.append("用于指定电压增益的多项式系数 = " + _one(_v))
    # Local oscillator frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Local oscillator frequency")
    if _v in (None, ''):
        parts.append("本振 = (LO) 频率 0 Hz")
    else:
        parts.append("本振 = " + _one(_v))
    # Input impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input impedance (Ohm)")
    if _v in (None, ''):
        parts.append("IQ 解调器的输入阻抗 = 50")
    else:
        parts.append("IQ 解调器的输入阻抗 = " + _one(_v))
    # Output impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output impedance (Ohm)")
    if _v in (None, ''):
        parts.append("IQ 解调器的输出阻抗 = 50")
    else:
        parts.append("IQ 解调器的输出阻抗 = " + _one(_v))
    # Add Image Reject filter：选择量，按文档取值分支
    _v = _get(values, "Add Image Reject filter")
    if _v is None:
        parts.append("镜像抑制 = (IR) 滤波器参数 off")
    elif _same(_v, "(IR) filter parameters off"):
        parts.append("镜像抑制 = (IR) 滤波器参数 off")
    elif _same(_v, "on"):
        parts.append("镜像抑制 = on")
    else:
        parts.append("镜像抑制 = " + _one(_v))
    # Add Channel Select filters：选择量，按文档取值分支
    _v = _get(values, "Add Channel Select filters")
    if _v is None:
        parts.append("通道选择 = (CS) 滤波器参数 off")
    elif _same(_v, "(CS) filter parameters off"):
        parts.append("通道选择 = (CS) 滤波器参数 off")
    elif _same(_v, "on"):
        parts.append("通道选择 = on")
    else:
        parts.append("通道选择 = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("接地并隐藏电路端子 = 开")
    elif _on(_v):
        parts.append("接地并隐藏电路端子 = 开")
    else:
        parts.append("接地并隐藏电路端子 = 关")
    # Edit System：按钮型，只有帮助说明
    parts.append("断开 IQ 解调器模块链接，并用适当值替换内部变量")
    # I/Q gain mismatch：要填值或数据，取实例值或占位符
    _v = _get(values, "I/Q gain mismatch")
    if _v in (None, ''):
        parts.append("I 与 = Q 支路之间的增益差 0 dB")
    else:
        parts.append("I 与 = " + _one(_v))
    # I/Q phase mismatch：要填值或数据，取实例值或占位符
    _v = _get(values, "I/Q phase mismatch")
    if _v in (None, ''):
        parts.append("I 与 = Q 支路之间的相位差 0 degrees")
    else:
        parts.append("I 与 = " + _one(_v))
    # LO to RF isolation：要填值或数据，取实例值或占位符
    _v = _get(values, "LO to RF isolation")
    if _v in (None, ''):
        parts.append("LO 电压与泄漏射频电压之间的幅度比 inf = dB")
    else:
        parts.append("LO 电压与泄漏射频电压之间的幅度比 inf = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("输出与输入之间的信噪比 = (SNR) 0")
    else:
        parts.append("输出与输入之间的信噪比 = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("添加相位噪声 = 关")
    elif _on(_v):
        parts.append("添加相位噪声 = 开")
    else:
        parts.append("添加相位噪声 = 关")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("相位噪声频率偏移 = 1")
    else:
        parts.append("相位噪声频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("相位噪声电平 = -Inf")
    else:
        parts.append("相位噪声电平 = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("自动估计冲激响应持续时间 = 开")
    elif _on(_v):
        parts.append("自动估计冲激响应持续时间 = 开")
    else:
        parts.append("自动估计冲激响应持续时间 = 关")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("冲激响应持续时间 1e-10 = s")
    else:
        parts.append("冲激响应持续时间 1e-10 = " + _one(_v))
    # Plot phase noise characteristics：按钮型，只有帮助说明
    parts.append("相位噪声幅值响应")
    # Nonlinear polynomial type：选择量，按文档取值分支
    _v = _get(values, "Nonlinear polynomial type")
    if _v is None:
        parts.append("多项式非线性 = Even and odd order")
    elif _same(_v, "Even and odd order"):
        parts.append("多项式非线性 = Even and odd order")
    elif _same(_v, "Odd order"):
        parts.append("多项式非线性 = Odd order")
    else:
        parts.append("多项式非线性 = " + _one(_v))
    # Intercept points convention：选择量，按文档取值分支
    _v = _get(values, "Intercept points convention")
    if _v is None:
        parts.append("截点约定 = Input")
    elif _same(_v, "Input"):
        parts.append("截点约定 = Input")
    elif _same(_v, "Output"):
        parts.append("截点约定 = Output")
    else:
        parts.append("截点约定 = " + _one(_v))
    # IP2：要填值或数据，取实例值或占位符
    _v = _get(values, "IP2")
    if _v in (None, ''):
        parts.append("二阶截点 inf = dBm")
    else:
        parts.append("二阶截点 inf = " + _one(_v))
    # IP3：要填值或数据，取实例值或占位符
    _v = _get(values, "IP3")
    if _v in (None, ''):
        parts.append("三阶截点 inf = dBm")
    else:
        parts.append("三阶截点 inf = " + _one(_v))
    # 1-dB gain compression power：要填值或数据，取实例值或占位符
    _v = _get(values, "1-dB gain compression power")
    if _v in (None, ''):
        parts.append("1-dB gain compression power inf = dBm")
    else:
        parts.append("1-dB gain compression power inf = " + _one(_v))
    # Output saturation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation power")
    if _v in (None, ''):
        parts.append("Output saturation power inf = dBm")
    else:
        parts.append("Output saturation power inf = " + _one(_v))
    # Gain compression at saturation：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain compression at saturation")
    if _v in (None, ''):
        parts.append("Gain compression at saturation inf = dBm")
    else:
        parts.append("Gain compression at saturation inf = " + _one(_v))
    # Design method：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("仿真类型 = Ideal")
    elif _same(_v, "Ideal"):
        parts.append("仿真类型 = Ideal")
    elif _same(_v, "Butterworth"):
        parts.append("仿真类型 = Butterworth")
    elif _same(_v, "Chebyshev"):
        parts.append("仿真类型 = Chebyshev")
    else:
        parts.append("仿真类型 = " + _one(_v))
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("滤波器类型 = Lowpass")
    elif _same(_v, "Lowpass"):
        parts.append("滤波器类型 = Lowpass")
    elif _same(_v, "Highpass"):
        parts.append("滤波器类型 = Highpass")
    elif _same(_v, "Bandpass"):
        parts.append("滤波器类型 = Bandpass")
    elif _same(_v, "Bandstop"):
        parts.append("滤波器类型 = Bandstop")
    else:
        parts.append("滤波器类型 = " + _one(_v))
    # Implementation：选择量，按文档取值分支
    _v = _get(values, "Implementation")
    if _v is None:
        parts.append("实现 LC = Tee")
    elif _same(_v, "Tee"):
        parts.append("实现 LC = Tee")
    elif _same(_v, "LC Pi"):
        parts.append("实现 LC = LC Pi")
    elif _same(_v, "Transfer function"):
        parts.append("实现 LC = Transfer function")
    elif _same(_v, "Constant per carrier"):
        parts.append("实现 LC = Constant per carrier")
    elif _same(_v, "Frequency Domain"):
        parts.append("实现 LC = Frequency Domain")
    else:
        parts.append("实现 LC = " + _one(_v))
    # Passband edge frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband edge frequency")
    if _v in (None, ''):
        parts.append("通带边缘频率 2 = GHz")
    else:
        parts.append("通带边缘频率 2 = " + _one(_v))
    # Implement using filter order：开关量，if/else 分支
    _v = _get(values, "Implement using filter order")
    if _v is None:
        parts.append("使用滤波器阶数实现 = 开")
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
    # Passband frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband frequency")
    if _v not in (None, ''):
        parts.append("低通和高通滤波器的通带频率 scalar = " + _one(_v))
    # Passband frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband frequencies")
    if _v in (None, ''):
        parts.append("带通滤波器的通带频率 = [2 3] GHz")
    else:
        parts.append("带通滤波器的通带频率 = " + _one(_v))
    # Passband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband attenuation (dB)")
    if _v in (None, ''):
        parts.append("通带衰减 = 10*log10(2)")
    else:
        parts.append("通带衰减 = " + _one(_v))
    # Stopband frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband frequencies")
    if _v in (None, ''):
        parts.append("带阻滤波器的阻带频率 = [2.1 2.9] GHz")
    else:
        parts.append("带阻滤波器的阻带频率 = " + _one(_v))
    # Stopband edge frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband edge frequencies")
    if _v in (None, ''):
        parts.append("理想带阻滤波器的阻带边缘频率 = [2.1 2.9] GHz")
    else:
        parts.append("理想带阻滤波器的阻带边缘频率 = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("阻带衰减 = 40")
    else:
        parts.append("阻带衰减 = " + _one(_v))
    # Source impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source impedance (Ohm)")
    if _v in (None, ''):
        parts.append("输入源电阻 = 50")
    else:
        parts.append("输入源电阻 = " + _one(_v))
    # Load impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Load impedance (Ohm)")
    if _v in (None, ''):
        parts.append("输出负载电阻 = 50")
    else:
        parts.append("输出负载电阻 = " + _one(_v))
    # Export：按钮型，只有帮助说明
    parts.append("将滤波器设计保存到文件")

