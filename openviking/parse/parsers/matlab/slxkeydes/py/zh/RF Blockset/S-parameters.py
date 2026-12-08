# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Elements/S_parameters.md
"""块描述：S-parameters（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "S-parameters"
TITLE = "S-parameters"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/S_parameters.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对 S 参数网络进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "S-parameters 模块在 RF Blockset™ 电路包络仿真环境中对由 S-parameters 定义的网络进行建模。该器件最多可具有 65 个端口。有关 RF 仿真的介绍，请参阅示例 Simulate High Frequency Components。 该模块通过将有理函数拟合到指定数据，在 RF Blockset 环境中对 S-parameter 数据建模。"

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
    ("Data source", "Data source", "数据源", "choice", "Data file"),
    ("Data file", "Data file", "网络参数数据文件的名称", "value", "simrfV2_unitygain.s2p"),
    ("Network-parameter object", "Network-parameter object", "网络参数对象作为数据源", "toggle", "off"),
    ("Network parameter type", "Network parameter type", "网络参数类型", "choice", "S-parameters"),
    ("Network-parameters", "Network-parameters", "网络参数值", "value", "[0 0;1 0]"),
    ("Frequency (dB)", "Frequency (dB)", "网络参数的频率 1e9", "value", "Hz"),
    ("Reference Impedance(Ohm)", "Reference Impedance(Ohm)", "网络参数的参考阻抗", "value", "50"),
    ("Use rational object", "Use rational object", "有理对象作为数据源", "toggle", "off"),
    ("Residues", "Residues", "按有理模型顺序排列的留数", "value", "0"),
    ("Poles", "Poles", "按有理模型顺序排列的留数", "value", "0"),
    ("Direct feedthrough", "Direct feedthrough", "直接馈通 （0 0:1", "value", "0）"),
    ("Simulate noise", "Simulate noise", "仿真热噪声波", "toggle", "off"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "RF 电路端子接地", "toggle", "on"),
    ("Modeling options", "Modeling options", "对 S 参数建模", "choice", "Time domain"),
    ("Fitting options", "Fitting options", "Rational fit 拟合选项", "choice", "Fit individually"),
    ("Relative error desired (dB)", "Relative error desired (dB)", "有理拟合可接受的相对误差", "value", "-40"),
    ("Maximum number of poles", "Maximum number of poles", "最大极点数", "value", "48"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "自动计算冲激响应", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "冲激响应持续时间", "value", "1e-10"),
    ("Use only S-parameter magnitude with appropriate delay", "Use only S-parameter magnitude with appropriate delay", "仅使用具有适当延迟的 S 参数幅值", "toggle", "off"),
    ("Source of frequency data", "Source of frequency data", "频率数据源", "choice", "Extracted from data source"),
    ("Frequency data", "Frequency data", "频率数据范围", "value", "[1e9:1e6:3e9] Hz"),
    ("Plot type", "Plot type", "数据绘图类型", "choice", "X-Y plane"),
    ("Parameter 1", "Parameter 1", "要绘制的 S 参数类型", "choice", "S11"),
    ("Parameter 2", "Parameter 2", "要绘制的 S 参数类型", "choice", "None"),
    ("Format1", "Format1", "绘图格式 Magnitude", "choice", "(decibels)"),
    ("Format2", "Format2", "绘图格式 Magnitude", "choice", "(decibels)"),
    ("Y-axis scale", "Y-axis scale", "Y 轴刻度", "choice", "Linear"),
    ("X-axis scale", "X-axis scale", "X 轴刻度", "choice", "Linear"),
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
    # Data source：选择量，按文档取值分支
    _v = _get(values, "Data source")
    if _v is None:
        parts.append("数据源 = Data file")
    elif _same(_v, "Data file"):
        parts.append("数据源 = Data file")
    elif _same(_v, "Network-parameters"):
        parts.append("数据源 = Network-parameters")
    elif _same(_v, "Rational model"):
        parts.append("数据源 = Rational model")
    else:
        parts.append("数据源 = " + _one(_v))
    # Data file：要填值或数据，取实例值或占位符
    _v = _get(values, "Data file")
    if _v in (None, ''):
        parts.append("网络参数数据文件的名称 = simrfV2_unitygain.s2p")
    else:
        parts.append("网络参数数据文件的名称 = " + _one(_v))
    # Network-parameter object：开关量，if/else 分支
    _v = _get(values, "Network-parameter object")
    if _v is None:
        parts.append("网络参数对象作为数据源 = 关")
    elif _on(_v):
        parts.append("网络参数对象作为数据源 = 开")
    else:
        parts.append("网络参数对象作为数据源 = 关")
    # Network parameter type：选择量，按文档取值分支
    _v = _get(values, "Network parameter type")
    if _v is None:
        parts.append("网络参数类型 = S-parameters")
    elif _same(_v, "S-parameters"):
        parts.append("网络参数类型 = S-parameters")
    elif _same(_v, "Y-parameters"):
        parts.append("网络参数类型 = Y-parameters")
    elif _same(_v, "Z-parameters"):
        parts.append("网络参数类型 = Z-parameters")
    else:
        parts.append("网络参数类型 = " + _one(_v))
    # Network-parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Network-parameters")
    if _v in (None, ''):
        parts.append("网络参数值 = [0 0;1 0]")
    else:
        parts.append("网络参数值 = " + _one(_v))
    # Frequency (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (dB)")
    if _v in (None, ''):
        parts.append("网络参数的频率 1e9 = Hz")
    else:
        parts.append("网络参数的频率 1e9 = " + _one(_v))
    # Reference Impedance(Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference Impedance(Ohm)")
    if _v in (None, ''):
        parts.append("网络参数的参考阻抗 = 50")
    else:
        parts.append("网络参数的参考阻抗 = " + _one(_v))
    # Use rational object：开关量，if/else 分支
    _v = _get(values, "Use rational object")
    if _v is None:
        parts.append("有理对象作为数据源 = 关")
    elif _on(_v):
        parts.append("有理对象作为数据源 = 开")
    else:
        parts.append("有理对象作为数据源 = 关")
    # Residues：要填值或数据，取实例值或占位符
    _v = _get(values, "Residues")
    if _v in (None, ''):
        parts.append("按有理模型顺序排列的留数 = 0")
    else:
        parts.append("按有理模型顺序排列的留数 = " + _one(_v))
    # Poles：要填值或数据，取实例值或占位符
    _v = _get(values, "Poles")
    if _v in (None, ''):
        parts.append("按有理模型顺序排列的留数 = 0")
    else:
        parts.append("按有理模型顺序排列的留数 = " + _one(_v))
    # Direct feedthrough：要填值或数据，取实例值或占位符
    _v = _get(values, "Direct feedthrough")
    if _v in (None, ''):
        parts.append("直接馈通 （0 0:1 = 0）")
    else:
        parts.append("直接馈通 （0 0:1 = " + _one(_v))
    # Simulate noise：开关量，if/else 分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("仿真热噪声波 = 关")
    elif _on(_v):
        parts.append("仿真热噪声波 = 开")
    else:
        parts.append("仿真热噪声波 = 关")
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 开")
    elif _on(_v):
        parts.append("RF 电路端子接地 = 开")
    else:
        parts.append("RF 电路端子接地 = 关")
    # Modeling options：选择量，按文档取值分支
    _v = _get(values, "Modeling options")
    if _v is None:
        parts.append("对 S 参数建模 = Time domain")
    elif _same(_v, "Time domain"):
        parts.append("对 S 参数建模 = Time domain")
    elif _same(_v, "Frequency domain"):
        parts.append("对 S 参数建模 = Frequency domain")
    else:
        parts.append("对 S 参数建模 = " + _one(_v))
    # Fitting options：选择量，按文档取值分支
    _v = _get(values, "Fitting options")
    if _v is None:
        parts.append("Rational fit 拟合选项 = Fit individually")
    elif _same(_v, "Fit individually"):
        parts.append("Rational fit 拟合选项 = Fit individually")
    elif _same(_v, "Share poles by column"):
        parts.append("Rational fit 拟合选项 = Share poles by column")
    elif _same(_v, "Share all poles"):
        parts.append("Rational fit 拟合选项 = Share all poles")
    else:
        parts.append("Rational fit 拟合选项 = " + _one(_v))
    # Relative error desired (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative error desired (dB)")
    if _v in (None, ''):
        parts.append("有理拟合可接受的相对误差 = -40")
    else:
        parts.append("有理拟合可接受的相对误差 = " + _one(_v))
    # Maximum number of poles：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of poles")
    if _v in (None, ''):
        parts.append("最大极点数 = 48")
    else:
        parts.append("最大极点数 = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("自动计算冲激响应 = 开")
    elif _on(_v):
        parts.append("自动计算冲激响应 = 开")
    else:
        parts.append("自动计算冲激响应 = 关")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("冲激响应持续时间 = 1e-10")
    else:
        parts.append("冲激响应持续时间 = " + _one(_v))
    # Use only S-parameter magnitude with appropriate delay：开关量，if/else 分支
    _v = _get(values, "Use only S-parameter magnitude with appropriate delay")
    if _v is None:
        parts.append("仅使用具有适当延迟的 S 参数幅值 = 关")
    elif _on(_v):
        parts.append("仅使用具有适当延迟的 S 参数幅值 = 开")
    else:
        parts.append("仅使用具有适当延迟的 S 参数幅值 = 关")
    # Source of frequency data：选择量，按文档取值分支
    _v = _get(values, "Source of frequency data")
    if _v is None:
        parts.append("频率数据源 = Extracted from data source")
    elif _same(_v, "Extracted from data source"):
        parts.append("频率数据源 = Extracted from data source")
    elif _same(_v, "User-defined"):
        parts.append("频率数据源 = User-defined")
    else:
        parts.append("频率数据源 = " + _one(_v))
    # Frequency data：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency data")
    if _v in (None, ''):
        parts.append("频率数据范围 = [1e9:1e6:3e9] Hz")
    else:
        parts.append("频率数据范围 = " + _one(_v))
    # Plot type：选择量，按文档取值分支
    _v = _get(values, "Plot type")
    if _v is None:
        parts.append("数据绘图类型 = X-Y plane")
    elif _same(_v, "X-Y plane"):
        parts.append("数据绘图类型 = X-Y plane")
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
    # Parameter 1：选择量，按文档取值分支
    _v = _get(values, "Parameter 1")
    if _v is None:
        parts.append("要绘制的 S 参数类型 = S11")
    elif _same(_v, "S11"):
        parts.append("要绘制的 S 参数类型 = S11")
    elif _same(_v, "SNN"):
        parts.append("要绘制的 S 参数类型 = SNN")
    else:
        parts.append("要绘制的 S 参数类型 = " + _one(_v))
    # Parameter 2：选择量，按文档取值分支
    _v = _get(values, "Parameter 2")
    if _v is None:
        parts.append("要绘制的 S 参数类型 = None")
    elif _same(_v, "None"):
        parts.append("要绘制的 S 参数类型 = None")
    elif _same(_v, "SNN"):
        parts.append("要绘制的 S 参数类型 = SNN")
    else:
        parts.append("要绘制的 S 参数类型 = " + _one(_v))
    # Format1：选择量，按文档取值分支
    _v = _get(values, "Format1")
    if _v is None:
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "Angle(degrees)"):
        parts.append("绘图格式 Magnitude = Angle(degrees)")
    elif _same(_v, "Real"):
        parts.append("绘图格式 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("绘图格式 Magnitude = Imaginary")
    else:
        parts.append("绘图格式 Magnitude = " + _one(_v))
    # Format2：选择量，按文档取值分支
    _v = _get(values, "Format2")
    if _v is None:
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("绘图格式 Magnitude = (decibels)")
    elif _same(_v, "Angle(degrees)"):
        parts.append("绘图格式 Magnitude = Angle(degrees)")
    elif _same(_v, "Real"):
        parts.append("绘图格式 Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("绘图格式 Magnitude = Imaginary")
    else:
        parts.append("绘图格式 Magnitude = " + _one(_v))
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
    # Plot：按钮型，只有帮助说明
    parts.append("绘制指定数据")

