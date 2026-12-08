# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Equivalent Baseband/Transmission Lines/RLCG_Transmission_Line.md
"""块描述：RLCG Transmission Line（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RLCG Transmission Line"
TITLE = "RLCG Transmission Line"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Equivalent Baseband/Transmission Lines/RLCG_Transmission_Line.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对 RLCG 传输线建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "RLCG Transmission Line 模块按照模块对话框中所述，以其随频率变化的电阻、电感、电容和电导对 RLCG 传输线进行建模。该传输线可以是有损或无损的，并被当作二端口线性网络处理。 其中 z′ = z + Δ*z*。 要了解如何使用 RLCG Transmission Line 模块创建基带等效模型，请参阅 Create Complex Baseband-Equivalent Model。"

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
    ("Resistance per length (ohms/m)", "Resistance per length (ohms/m)", "RLGC 传输线的电阻", "value", "RLGC transmission lines 0"),
    ("Inductance per length (H/m)", "Inductance per length (H/m)", "RLGC 传输线的电感", "value", "RLGC transmission lines 0"),
    ("Capacitance per length (F/m)", "Capacitance per length (F/m)", "RLGC 传输线的电容 0", "value", None),
    ("Conductance per length(S/m)", "Conductance per length(S/m)", "RLGC 传输线的电导", "value", "RLGC transmission lines 0"),
    ("Frequency (Hz)", "Frequency (Hz)", "RLGC 传输线的工作频率 1e-9", "value", None),
    ("Interpolation method", "Interpolation method", "对网络参数进行插值的方法", "choice", "Linear"),
    ("Transmission line length (m)", "Transmission line length (m)", "传输线的物理长度", "value", "0.01"),
    ("Stub mode", "Stub mode", "短截线类型", "choice", "Not a stub"),
    ("Termination of stub", "Termination of stub", "短截线端接", "choice", "Open"),
    ("Source of frequency data", "Source of frequency data", "频率数据源 User-specified", "value", None),
    ("Frequency data (Hz)", "Frequency data (Hz)", "频率数据范围", "value", "[1e9:1e6:3e9]"),
    ("Reference impedance (ohms)", "Reference impedance (ohms)", "参考阻抗", "value", "50"),
    ("Plot type", "Plot type", "数据绘图类型", "choice", "X-Y plane"),
    ("Y parameter1", "Y parameter1", "要绘制的参数类型", "value", "S11"),
    ("Y parameter2", "Y parameter2", "要绘制的参数类型", "value", "S11"),
    ("Y format1", "Y format1", "绘图格式 Magnitude", "choice", "(decibels)"),
    ("Y format2", "Y format2", "绘图格式 Magnitude", "choice", "(decibels)"),
    ("X parameter", "X parameter", "频率图 Freq", "value", None),
    ("X format", "X format", "频率图格式", "choice", "Hz"),
    ("Y scale", "Y scale", "Y 轴刻度", "choice", "Linear"),
    ("X scale", "X scale", "X 轴刻度", "choice", "Linear"),
    ("Plot", "Plot", "绘制指定数据 button", "action", None),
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
    # Resistance per length (ohms/m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resistance per length (ohms/m)")
    if _v in (None, ''):
        parts.append("RLGC 传输线的电阻 = 0")
    else:
        parts.append("RLGC 传输线的电阻 = " + _one(_v))
    # Inductance per length (H/m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inductance per length (H/m)")
    if _v in (None, ''):
        parts.append("RLGC 传输线的电感 = 0")
    else:
        parts.append("RLGC 传输线的电感 = " + _one(_v))
    # Capacitance per length (F/m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Capacitance per length (F/m)")
    if _v not in (None, ''):
        parts.append("RLGC 传输线的电容 0 = " + _one(_v))
    # Conductance per length(S/m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conductance per length(S/m)")
    if _v in (None, ''):
        parts.append("RLGC 传输线的电导 = 0")
    else:
        parts.append("RLGC 传输线的电导 = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v not in (None, ''):
        parts.append("RLGC 传输线的工作频率 1e-9 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("对网络参数进行插值的方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("对网络参数进行插值的方法 = Linear")
    elif _same(_v, "Spline"):
        parts.append("对网络参数进行插值的方法 = Spline")
    elif _same(_v, "Cubic"):
        parts.append("对网络参数进行插值的方法 = Cubic")
    else:
        parts.append("对网络参数进行插值的方法 = " + _one(_v))
    # Transmission line length (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission line length (m)")
    if _v in (None, ''):
        parts.append("传输线的物理长度 = 0.01")
    else:
        parts.append("传输线的物理长度 = " + _one(_v))
    # Stub mode：选择量，按文档取值分支
    _v = _get(values, "Stub mode")
    if _v is None:
        parts.append("短截线类型 = Not a stub")
    elif _same(_v, "Not a stub"):
        parts.append("短截线类型 = Not a stub")
    elif _same(_v, "Shunt"):
        parts.append("短截线类型 = Shunt")
    elif _same(_v, "Series"):
        parts.append("短截线类型 = Series")
    else:
        parts.append("短截线类型 = " + _one(_v))
    # Termination of stub：选择量，按文档取值分支
    _v = _get(values, "Termination of stub")
    if _v is None:
        parts.append("短截线端接 = Open")
    elif _same(_v, "Open"):
        parts.append("短截线端接 = Open")
    elif _same(_v, "Short"):
        parts.append("短截线端接 = Short")
    else:
        parts.append("短截线端接 = " + _one(_v))
    # Source of frequency data：要填值或数据，取实例值或占位符
    _v = _get(values, "Source of frequency data")
    if _v not in (None, ''):
        parts.append("频率数据源 User-specified = " + _one(_v))
    # Frequency data (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency data (Hz)")
    if _v in (None, ''):
        parts.append("频率数据范围 = [1e9:1e6:3e9]")
    else:
        parts.append("频率数据范围 = " + _one(_v))
    # Reference impedance (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference impedance (ohms)")
    if _v in (None, ''):
        parts.append("参考阻抗 = 50")
    else:
        parts.append("参考阻抗 = " + _one(_v))
    # Plot type：选择量，按文档取值分支
    _v = _get(values, "Plot type")
    if _v is None:
        parts.append("数据绘图类型 = X-Y plane")
    elif _same(_v, "X-Y plane"):
        parts.append("数据绘图类型 = X-Y plane")
    elif _same(_v, "Composite data"):
        parts.append("数据绘图类型 = Composite data")
    elif _same(_v, "Polar plane"):
        parts.append("数据绘图类型 = Polar plane")
    elif _same(_v, "Z Smith chart"):
        parts.append("数据绘图类型 = Z Smith chart")
    elif _same(_v, "Y Smith chart"):
        parts.append("数据绘图类型 = Y Smith chart")
    elif _same(_v, "ZY Smith chart"):
        parts.append("数据绘图类型 = ZY Smith chart")
    else:
        parts.append("数据绘图类型 = " + _one(_v))
    # Y parameter1：要填值或数据，取实例值或占位符
    _v = _get(values, "Y parameter1")
    if _v in (None, ''):
        parts.append("要绘制的参数类型 = S11")
    else:
        parts.append("要绘制的参数类型 = " + _one(_v))
    # Y parameter2：要填值或数据，取实例值或占位符
    _v = _get(values, "Y parameter2")
    if _v in (None, ''):
        parts.append("要绘制的参数类型 = S11")
    else:
        parts.append("要绘制的参数类型 = " + _one(_v))
    # Y format1：选择量，按文档取值分支
    _v = _get(values, "Y format1")
    if _v is None:
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "Mag"):
        parts.append("绘图格式 Magnitude = Mag")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("绘图格式 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle"):
        parts.append("绘图格式 Magnitude = Angle")
    elif _same(_v, "Real"):
        parts.append("绘图格式 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("绘图格式 Magnitude = Imaginary")
    else:
        parts.append("绘图格式 Magnitude = " + _one(_v))
    # Y format2：选择量，按文档取值分支
    _v = _get(values, "Y format2")
    if _v is None:
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "Mag"):
        parts.append("绘图格式 Magnitude = Mag")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("绘图格式 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle"):
        parts.append("绘图格式 Magnitude = Angle")
    elif _same(_v, "Real"):
        parts.append("绘图格式 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("绘图格式 Magnitude = Imaginary")
    else:
        parts.append("绘图格式 Magnitude = " + _one(_v))
    # X parameter：要填值或数据，取实例值或占位符
    _v = _get(values, "X parameter")
    if _v not in (None, ''):
        parts.append("频率图 Freq = " + _one(_v))
    # X format：选择量，按文档取值分支
    _v = _get(values, "X format")
    if _v is None:
        parts.append("频率图格式 = Hz")
    elif _same(_v, "Hz"):
        parts.append("频率图格式 = Hz")
    elif _same(_v, "Auto"):
        parts.append("频率图格式 = Auto")
    elif _same(_v, "kHz"):
        parts.append("频率图格式 = kHz")
    elif _same(_v, "MHz"):
        parts.append("频率图格式 = MHz")
    elif _same(_v, "GHz"):
        parts.append("频率图格式 = GHz")
    elif _same(_v, "THz"):
        parts.append("频率图格式 = THz")
    else:
        parts.append("频率图格式 = " + _one(_v))
    # Y scale：选择量，按文档取值分支
    _v = _get(values, "Y scale")
    if _v is None:
        parts.append("Y 轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("Y 轴刻度 = Linear")
    elif _same(_v, "Log"):
        parts.append("Y 轴刻度 = Log")
    else:
        parts.append("Y 轴刻度 = " + _one(_v))
    # X scale：选择量，按文档取值分支
    _v = _get(values, "X scale")
    if _v is None:
        parts.append("X 轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("X 轴刻度 = Linear")
    elif _same(_v, "Log"):
        parts.append("X 轴刻度 = Log")
    else:
        parts.append("X 轴刻度 = " + _one(_v))
    # Plot：按钮型，只有帮助说明
    parts.append("绘制指定数据")

