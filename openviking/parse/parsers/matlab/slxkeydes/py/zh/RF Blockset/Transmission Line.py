# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Elements/Transmission_Line.md
"""块描述：Transmission Line（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Transmission Line"
TITLE = "Transmission Line"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/Transmission_Line.md",
    "RF Blockset/Equivalent Baseband/Transmission Lines/Transmission_Line.md",
    "Simscape/Electrical/Passive/Lines/Transmission_Line.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "传输线建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Transmission Line 模块对基于延迟的传输线、集总传输线和分布传输线进行建模。封装对话框选项会自动更改，以适应模型类型的选择。"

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
    ("Model type", "Model type", "传输线模型", "value", "Delay-based and lossless"),
    ("Transmission delay", "Transmission delay", "传输线中的延迟 4.7e-9", "value", "s"),
    ("Characteristic impedance", "Characteristic impedance", "传输线的阻抗 50", "value", "ohm"),
    ("Resistance per unit length", "Resistance per unit length", "传输线单位长度电阻 0.3", "value", "Ohm/m"),
    ("Number of segments", "Number of segments", "传输线中的段数", "value", "10"),
    ("Parameterization", "Parameterization", "用于对传输线中的段进行建模的参数类型", "choice", "By characterisitc impedance and capacitance"),
    ("Capacitance per unit length", "Capacitance per unit length", "传输线单位长度电容 94e-12", "value", "F/m"),
    ("Conductance per unit length", "Conductance per unit length", "传输线单位长度电导 5e-6", "value", "S/m"),
    ("Inductance per unit length", "Inductance per unit length", "传输线单位长度电感 235e-9", "value", "H/m"),
    ("Outer radius", "Outer radius", "同轴传输线的外半径 2.57", "value", "mm"),
    ("Inner radius", "Inner radius", "同轴传输线的内半径 2.57", "value", "mm"),
    ("Conductor width", "Conductor width", "导体的物理宽度 0.6", "value", "mm"),
    ("Slot width", "Slot width", "槽的物理宽度 0.2", "value", "mm"),
    ("Conductor backed", "Conductor backed", "无限大底部导体", "toggle", "off"),
    ("Structure", "Structure", "微带传输线的类型", "choice", "Standard"),
    ("Strip Width", "Strip Width", "微带传输线的宽度 0.6", "value", "mm"),
    ("Strip thickness", "Strip thickness", "导体的物理厚度 5", "value", "um"),
    ("Strip Height", "Strip Height", "微带传输线的条带高度 0.635", "value", "mm"),
    ("Wire radius", "Wire radius", "双线传输线导线的半径 0.67", "value", "mm"),
    ("Wire separation", "Wire separation", "双线传输线导线之间的物理距离 1.62", "value", "mm"),
    ("Plate width", "Plate width", "平行板传输线的宽度 5", "value", "mm"),
    ("Plate separation", "Plate separation", "分隔极板的电介质厚度 1", "value", "mm"),
    ("Phase velocity (m/s)", "Phase velocity (m/s)", "传输线上均匀平面波的传播速度", "value", "299792458"),
    ("Loss (dB/m)", "Loss (dB/m)", "信号沿传输线传播时的强度衰减", "value", "0"),
    ("Frequency", "Frequency", "建模频率 1e9", "value", "Hz"),
    ("Interpolation method", "Interpolation method", "用于计算建模频率处值的插值方法", "choice", "Linear"),
    ("Conductivity of conductor", "Conductivity of conductor", "导体电导率", "value", "inf"),
    ("Dielectric Thickness", "Dielectric Thickness", "导体所在电介质的厚度 0.635", "value", "mm"),
    ("Relative permeability of dielectric", "Relative permeability of dielectric", "电介质的相对磁导率", "value", "1"),
    ("Relative permittivity of dielectric", "Relative permittivity of dielectric", "电介质的相对介电常数", "value", "2.2"),
    ("Loss tangent of dielectric", "Loss tangent of dielectric", "电介质的损耗角正切", "value", "0"),
    ("Line length", "Line length", "传输线的物理长度 1", "value", "cm"),
    ("Stub mode", "Stub mode", "短截线类型", "choice", "Not a stub"),
    ("Termination of stub", "Termination of stub", "短截线的终端类型", "choice", "Open"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "RF 电路端子接地", "toggle", "on"),
    ("Modeling Options", "Modeling Options", "用于对 S 参数建模的选项", "choice", "Frequency domain"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "自动计算冲激响应持续时间", "toggle", "off"),
    ("Impulse response duration", "Impulse response duration", "手动指定冲激响应持续时间 0", "value", "s"),
    ("Fitting options", "Fitting options", "rationalfit 的拟合选项", "choice", "Share all poles"),
    ("Relative error desired (dB)", "Relative error desired (dB)", "rational 拟合输出中可接受的相对误差", "value", "-40"),
    ("Rational fitting results", "Rational fitting results", "rationalfit 计算的值 read-only", "value", None),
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
    # Model type：要填值或数据，取实例值或占位符
    _v = _get(values, "Model type")
    if _v in (None, ''):
        parts.append("传输线模型 = Delay-based and lossless")
    else:
        parts.append("传输线模型 = " + _one(_v))
    # Transmission delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission delay")
    if _v in (None, ''):
        parts.append("传输线中的延迟 4.7e-9 = s")
    else:
        parts.append("传输线中的延迟 4.7e-9 = " + _one(_v))
    # Characteristic impedance：要填值或数据，取实例值或占位符
    _v = _get(values, "Characteristic impedance")
    if _v in (None, ''):
        parts.append("传输线的阻抗 50 = ohm")
    else:
        parts.append("传输线的阻抗 50 = " + _one(_v))
    # Resistance per unit length：要填值或数据，取实例值或占位符
    _v = _get(values, "Resistance per unit length")
    if _v in (None, ''):
        parts.append("传输线单位长度电阻 0.3 = Ohm/m")
    else:
        parts.append("传输线单位长度电阻 0.3 = " + _one(_v))
    # Number of segments：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of segments")
    if _v in (None, ''):
        parts.append("传输线中的段数 = 10")
    else:
        parts.append("传输线中的段数 = " + _one(_v))
    # Parameterization：选择量，按文档取值分支
    _v = _get(values, "Parameterization")
    if _v is None:
        parts.append("用于对传输线中的段进行建模的参数类型 = By characterisitc impedance and capacitance")
    elif _same(_v, "By characterisitc impedance and capacitance"):
        parts.append("用于对传输线中的段进行建模的参数类型 = By characterisitc impedance and capacitance")
    elif _same(_v, "By inductance and capacitance"):
        parts.append("用于对传输线中的段进行建模的参数类型 = By inductance and capacitance")
    else:
        parts.append("用于对传输线中的段进行建模的参数类型 = " + _one(_v))
    # Capacitance per unit length：要填值或数据，取实例值或占位符
    _v = _get(values, "Capacitance per unit length")
    if _v in (None, ''):
        parts.append("传输线单位长度电容 94e-12 = F/m")
    else:
        parts.append("传输线单位长度电容 94e-12 = " + _one(_v))
    # Conductance per unit length：要填值或数据，取实例值或占位符
    _v = _get(values, "Conductance per unit length")
    if _v in (None, ''):
        parts.append("传输线单位长度电导 5e-6 = S/m")
    else:
        parts.append("传输线单位长度电导 5e-6 = " + _one(_v))
    # Inductance per unit length：要填值或数据，取实例值或占位符
    _v = _get(values, "Inductance per unit length")
    if _v in (None, ''):
        parts.append("传输线单位长度电感 235e-9 = H/m")
    else:
        parts.append("传输线单位长度电感 235e-9 = " + _one(_v))
    # Outer radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Outer radius")
    if _v in (None, ''):
        parts.append("同轴传输线的外半径 2.57 = mm")
    else:
        parts.append("同轴传输线的外半径 2.57 = " + _one(_v))
    # Inner radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Inner radius")
    if _v in (None, ''):
        parts.append("同轴传输线的内半径 2.57 = mm")
    else:
        parts.append("同轴传输线的内半径 2.57 = " + _one(_v))
    # Conductor width：要填值或数据，取实例值或占位符
    _v = _get(values, "Conductor width")
    if _v in (None, ''):
        parts.append("导体的物理宽度 0.6 = mm")
    else:
        parts.append("导体的物理宽度 0.6 = " + _one(_v))
    # Slot width：要填值或数据，取实例值或占位符
    _v = _get(values, "Slot width")
    if _v in (None, ''):
        parts.append("槽的物理宽度 0.2 = mm")
    else:
        parts.append("槽的物理宽度 0.2 = " + _one(_v))
    # Conductor backed：开关量，if/else 分支
    _v = _get(values, "Conductor backed")
    if _v is None:
        parts.append("无限大底部导体 = 关")
    elif _on(_v):
        parts.append("无限大底部导体 = 开")
    else:
        parts.append("无限大底部导体 = 关")
    # Structure：选择量，按文档取值分支
    _v = _get(values, "Structure")
    if _v is None:
        parts.append("微带传输线的类型 = Standard")
    elif _same(_v, "Standard"):
        parts.append("微带传输线的类型 = Standard")
    elif _same(_v, "Embedded"):
        parts.append("微带传输线的类型 = Embedded")
    elif _same(_v, "Inverted"):
        parts.append("微带传输线的类型 = Inverted")
    elif _same(_v, "Suspended"):
        parts.append("微带传输线的类型 = Suspended")
    else:
        parts.append("微带传输线的类型 = " + _one(_v))
    # Strip Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Strip Width")
    if _v in (None, ''):
        parts.append("微带传输线的宽度 0.6 = mm")
    else:
        parts.append("微带传输线的宽度 0.6 = " + _one(_v))
    # Strip thickness：要填值或数据，取实例值或占位符
    _v = _get(values, "Strip thickness")
    if _v in (None, ''):
        parts.append("导体的物理厚度 5 = um")
    else:
        parts.append("导体的物理厚度 5 = " + _one(_v))
    # Strip Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Strip Height")
    if _v in (None, ''):
        parts.append("微带传输线的条带高度 0.635 = mm")
    else:
        parts.append("微带传输线的条带高度 0.635 = " + _one(_v))
    # Wire radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Wire radius")
    if _v in (None, ''):
        parts.append("双线传输线导线的半径 0.67 = mm")
    else:
        parts.append("双线传输线导线的半径 0.67 = " + _one(_v))
    # Wire separation：要填值或数据，取实例值或占位符
    _v = _get(values, "Wire separation")
    if _v in (None, ''):
        parts.append("双线传输线导线之间的物理距离 1.62 = mm")
    else:
        parts.append("双线传输线导线之间的物理距离 1.62 = " + _one(_v))
    # Plate width：要填值或数据，取实例值或占位符
    _v = _get(values, "Plate width")
    if _v in (None, ''):
        parts.append("平行板传输线的宽度 5 = mm")
    else:
        parts.append("平行板传输线的宽度 5 = " + _one(_v))
    # Plate separation：要填值或数据，取实例值或占位符
    _v = _get(values, "Plate separation")
    if _v in (None, ''):
        parts.append("分隔极板的电介质厚度 1 = mm")
    else:
        parts.append("分隔极板的电介质厚度 1 = " + _one(_v))
    # Phase velocity (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase velocity (m/s)")
    if _v in (None, ''):
        parts.append("传输线上均匀平面波的传播速度 = 299792458")
    else:
        parts.append("传输线上均匀平面波的传播速度 = " + _one(_v))
    # Loss (dB/m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss (dB/m)")
    if _v in (None, ''):
        parts.append("信号沿传输线传播时的强度衰减 = 0")
    else:
        parts.append("信号沿传输线传播时的强度衰减 = " + _one(_v))
    # Frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency")
    if _v in (None, ''):
        parts.append("建模频率 1e9 = Hz")
    else:
        parts.append("建模频率 1e9 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("用于计算建模频率处值的插值方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("用于计算建模频率处值的插值方法 = Linear")
    elif _same(_v, "Spline"):
        parts.append("用于计算建模频率处值的插值方法 = Spline")
    elif _same(_v, "Cubic"):
        parts.append("用于计算建模频率处值的插值方法 = Cubic")
    else:
        parts.append("用于计算建模频率处值的插值方法 = " + _one(_v))
    # Conductivity of conductor：要填值或数据，取实例值或占位符
    _v = _get(values, "Conductivity of conductor")
    if _v in (None, ''):
        parts.append("导体电导率 = inf")
    else:
        parts.append("导体电导率 = " + _one(_v))
    # Dielectric Thickness：要填值或数据，取实例值或占位符
    _v = _get(values, "Dielectric Thickness")
    if _v in (None, ''):
        parts.append("导体所在电介质的厚度 0.635 = mm")
    else:
        parts.append("导体所在电介质的厚度 0.635 = " + _one(_v))
    # Relative permeability of dielectric：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative permeability of dielectric")
    if _v in (None, ''):
        parts.append("电介质的相对磁导率 = 1")
    else:
        parts.append("电介质的相对磁导率 = " + _one(_v))
    # Relative permittivity of dielectric：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative permittivity of dielectric")
    if _v in (None, ''):
        parts.append("电介质的相对介电常数 = 2.2")
    else:
        parts.append("电介质的相对介电常数 = " + _one(_v))
    # Loss tangent of dielectric：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss tangent of dielectric")
    if _v in (None, ''):
        parts.append("电介质的损耗角正切 = 0")
    else:
        parts.append("电介质的损耗角正切 = " + _one(_v))
    # Line length：要填值或数据，取实例值或占位符
    _v = _get(values, "Line length")
    if _v in (None, ''):
        parts.append("传输线的物理长度 1 = cm")
    else:
        parts.append("传输线的物理长度 1 = " + _one(_v))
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
        parts.append("短截线的终端类型 = Open")
    elif _same(_v, "Open"):
        parts.append("短截线的终端类型 = Open")
    elif _same(_v, "Short"):
        parts.append("短截线的终端类型 = Short")
    else:
        parts.append("短截线的终端类型 = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 开")
    elif _on(_v):
        parts.append("RF 电路端子接地 = 开")
    else:
        parts.append("RF 电路端子接地 = 关")
    # Modeling Options：选择量，按文档取值分支
    _v = _get(values, "Modeling Options")
    if _v is None:
        parts.append("用于对 S 参数建模的选项 = Frequency domain")
    elif _same(_v, "Frequency domain"):
        parts.append("用于对 S 参数建模的选项 = Frequency domain")
    elif _same(_v, "Time domain"):
        parts.append("用于对 S 参数建模的选项 = Time domain")
    else:
        parts.append("用于对 S 参数建模的选项 = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("自动计算冲激响应持续时间 = 关")
    elif _on(_v):
        parts.append("自动计算冲激响应持续时间 = 开")
    else:
        parts.append("自动计算冲激响应持续时间 = 关")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("手动指定冲激响应持续时间 0 = s")
    else:
        parts.append("手动指定冲激响应持续时间 0 = " + _one(_v))
    # Fitting options：选择量，按文档取值分支
    _v = _get(values, "Fitting options")
    if _v is None:
        parts.append("rationalfit 的拟合选项 = Share all poles")
    elif _same(_v, "Share all poles"):
        parts.append("rationalfit 的拟合选项 = Share all poles")
    elif _same(_v, "Share poles by columns"):
        parts.append("rationalfit 的拟合选项 = Share poles by columns")
    elif _same(_v, "Fit individually"):
        parts.append("rationalfit 的拟合选项 = Fit individually")
    else:
        parts.append("rationalfit 的拟合选项 = " + _one(_v))
    # Relative error desired (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative error desired (dB)")
    if _v in (None, ''):
        parts.append("rational 拟合输出中可接受的相对误差 = -40")
    else:
        parts.append("rational 拟合输出中可接受的相对误差 = " + _one(_v))
    # Rational fitting results：要填值或数据，取实例值或占位符
    _v = _get(values, "Rational fitting results")
    if _v not in (None, ''):
        parts.append("rationalfit 计算的值 read-only = " + _one(_v))

