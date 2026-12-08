# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Elements/Filter.md
"""块描述：Filter（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Filter"
TITLE = "Filter"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对 RF 滤波器建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Filter 模块对四种设计的 RF 滤波器建模： Butterworth — Butterworth 滤波器的幅值响应在通带内最大平坦，并且整体单调。这种平滑性以滚降陡度降低为代价、Chebyshev — Chebyshev I 型滤波器在通带内具有等幅波纹，在阻带内单调、Inverse Chebyshev — Chebyshev II 型滤波器在阻带内具有等幅波纹，在通带内单调、Ideal — 理想滤波器完美允许通带内的频率通过，并完全抑制阻带内的频率。"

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
    ("Design method", "Design method", "仿真类型", "choice", "Butterworth"),
    ("Filter type", "Filter type", "滤波器类型", "choice", "Lowpass"),
    ("Implementation", "Implementation", "实现 LC", "choice", "Tee"),
    ("Passband edge frequency", "Passband edge frequency", "通带边缘频率 1", "value", "GHz"),
    ("Implement using filter order", "Implement using filter order", "使用滤波器阶数实现", "toggle", "off"),
    ("Filter order", "Filter order", "滤波器阶数", "value", "3"),
    ("Passband frequency", "Passband frequency", "低通和高通滤波器的通带频率 scalar", "value", None),
    ("Passband frequencies", "Passband frequencies", "带通滤波器的通带频率", "value", "[2 3] GHz"),
    ("Passband attenuation (dB)", "Passband attenuation (dB)", "通带衰减", "value", "10*log10(2)"),
    ("Stopband frequencies", "Stopband frequencies", "带阻滤波器的阻带频率", "value", "[2.1 2.9] GHz"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "阻带衰减", "value", "40"),
    ("Source impedance (Ohm)", "Source impedance (Ohm)", "输入源电阻", "value", "50"),
    ("Load impedance (Ohm)", "Load impedance (Ohm)", "输出负载电阻", "value", "50"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "RF 电路端子接地", "toggle", "on"),
    ("Export", "Export", "将滤波器设计保存到文件 button", "action", None),
    ("Parameter 1", "Parameter 1", "y 轴上的绘图类型", "choice", "Voltage transfer"),
    ("Parameter 2", "Parameter 2", "绘图类型", "choice", "None"),
    ("Format 1", "Format 1", "y 轴缩放 Magnitude", "choice", "(decibels)"),
    ("Format 2", "Format 2", "y 轴缩放 Magnitude", "choice", "(decibels)"),
    ("Frequency points", "Frequency points", "在 x 轴上绘制的频率点 logspace(0,10,101)", "value", "Hz"),
    ("X-axis scale", "X-axis scale", "X 轴刻度", "choice", "Linear"),
    ("Y-axis scale", "Y-axis scale", "Y 轴刻度", "choice", "Linear"),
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
        parts.append("仿真类型 = Butterworth")
    elif _same(_v, "Butterworth"):
        parts.append("仿真类型 = Butterworth")
    elif _same(_v, "Chebyshev"):
        parts.append("仿真类型 = Chebyshev")
    elif _same(_v, "Inverse Chebyshev"):
        parts.append("仿真类型 = Inverse Chebyshev")
    elif _same(_v, "Ideal"):
        parts.append("仿真类型 = Ideal")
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
        parts.append("通带边缘频率 1 = GHz")
    else:
        parts.append("通带边缘频率 1 = " + _one(_v))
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
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 开")
    elif _on(_v):
        parts.append("RF 电路端子接地 = 开")
    else:
        parts.append("RF 电路端子接地 = 关")
    # Export：按钮型，只有帮助说明
    parts.append("将滤波器设计保存到文件")
    # Parameter 1：选择量，按文档取值分支
    _v = _get(values, "Parameter 1")
    if _v is None:
        parts.append("y 轴上的绘图类型 = Voltage transfer")
    elif _same(_v, "Voltage transfer"):
        parts.append("y 轴上的绘图类型 = Voltage transfer")
    elif _same(_v, "Phase delay"):
        parts.append("y 轴上的绘图类型 = Phase delay")
    elif _same(_v, "Group delay"):
        parts.append("y 轴上的绘图类型 = Group delay")
    else:
        parts.append("y 轴上的绘图类型 = " + _one(_v))
    # Parameter 2：选择量，按文档取值分支
    _v = _get(values, "Parameter 2")
    if _v is None:
        parts.append("绘图类型 = None")
    elif _same(_v, "None"):
        parts.append("绘图类型 = None")
    elif _same(_v, "Voltage transfer"):
        parts.append("绘图类型 = Voltage transfer")
    elif _same(_v, "Phase delay"):
        parts.append("绘图类型 = Phase delay")
    elif _same(_v, "Group delay"):
        parts.append("绘图类型 = Group delay")
    else:
        parts.append("绘图类型 = " + _one(_v))
    # Format 1：选择量，按文档取值分支
    _v = _get(values, "Format 1")
    if _v is None:
        parts.append("y 轴缩放 Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("y 轴缩放 Magnitude = (decibels)")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("y 轴缩放 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle (degrees)"):
        parts.append("y 轴缩放 Magnitude = Angle (degrees)")
    elif _same(_v, "Real"):
        parts.append("y 轴缩放 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("y 轴缩放 Magnitude = Imaginary")
    else:
        parts.append("y 轴缩放 Magnitude = " + _one(_v))
    # Format 2：选择量，按文档取值分支
    _v = _get(values, "Format 2")
    if _v is None:
        parts.append("y 轴缩放 Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("y 轴缩放 Magnitude = (decibels)")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("y 轴缩放 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle (degrees)"):
        parts.append("y 轴缩放 Magnitude = Angle (degrees)")
    elif _same(_v, "Real"):
        parts.append("y 轴缩放 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("y 轴缩放 Magnitude = Imaginary")
    else:
        parts.append("y 轴缩放 Magnitude = " + _one(_v))
    # Frequency points：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency points")
    if _v in (None, ''):
        parts.append("在 x 轴上绘制的频率点 logspace(0,10,101) = Hz")
    else:
        parts.append("在 x 轴上绘制的频率点 logspace(0,10,101) = " + _one(_v))
    # X-axis scale：选择量，按文档取值分支
    _v = _get(values, "X-axis scale")
    if _v is None:
        parts.append("X 轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("X 轴刻度 = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("X 轴刻度 = Logarithmic")
    else:
        parts.append("X 轴刻度 = " + _one(_v))
    # Y-axis scale：选择量，按文档取值分支
    _v = _get(values, "Y-axis scale")
    if _v is None:
        parts.append("Y 轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("Y 轴刻度 = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("Y 轴刻度 = Logarithmic")
    else:
        parts.append("Y 轴刻度 = " + _one(_v))

