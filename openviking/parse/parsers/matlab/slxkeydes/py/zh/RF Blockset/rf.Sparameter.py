# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Idealized Baseband/Sparameters.md
"""块描述：rf.Sparameter（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "rf.Sparameter"
TITLE = "Sparameters"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Idealized Baseband/Sparameters.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 Simulink 中对 RF 复基带 S 参数建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Idealized Baseband S-parameter 模块在 Simulink® 中对 RF 复基带 S 参数建模。您可以将 S 参数输入为 Touchstone 文件、 sparameters 对象或 rational 对象。如果 使用 Touchstone 文件或 sparameters 对象描述 S 参数， 软件会使用有理拟合来推导 rational 对象。您还可以 在时域或频域中对 S 参数数据建模，并绘制 S 参数 特性。"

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
    ("Data source", "Data source", "用于对 RF 复基带", "choice", "S-parameters file"),
    ("File", "File", "二端口", "value", "Touchstone data file unitygain.s2p"),
    ("Sparameter object", "Sparameter object", "使用 sparameters 对象作为数据源 sparameters('unitygain.s2p')", "value", None),
    ("Rational object", "Rational object", "使用 rational 对象作为数据源 rational('unitygain.s2p','TendsToZero',false)", "value", None),
    ("Carrier frequency (Hz)", "Carrier frequency (Hz)", "对", "value", "S-parameters are modeled 1000000000"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Modeling domain", "Modeling domain", "建模域 Time", "choice", "(Fixed step)"),
    ("Solver", "Solver", "时域求解器", "value", "NDF2"),
    ("Pole fitting options", "Pole fitting options", "Rational fit 拟合选项", "choice", "Share all poles"),
    ("Rational arguments", "Rational arguments", "用于控制拟合的有理拟合参数 （", "value", "'Tolerance',-40,'TendsToZero',false,'MaxPoles',48,'Qlimit',inf ）"),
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
    # Data source：选择量，按文档取值分支
    _v = _get(values, "Data source")
    if _v is None:
        parts.append("用于对 RF 复基带 = S 参数建模的数据源 file")
    elif _same(_v, "S-parameters file"):
        parts.append("用于对 RF 复基带 = S 参数建模的数据源 file")
    elif _same(_v, "sparameters"):
        parts.append("用于对 RF 复基带 = sparameters")
    elif _same(_v, "rational"):
        parts.append("用于对 RF 复基带 = rational")
    else:
        parts.append("用于对 RF 复基带 = " + _one(_v))
    # File：要填值或数据，取实例值或占位符
    _v = _get(values, "File")
    if _v in (None, ''):
        parts.append("二端口 = Touchstone 数据文件 unitygain.s2p")
    else:
        parts.append("二端口 = " + _one(_v))
    # Sparameter object：要填值或数据，取实例值或占位符
    _v = _get(values, "Sparameter object")
    if _v not in (None, ''):
        parts.append("使用 sparameters 对象作为数据源 sparameters('unitygain.s2p') = " + _one(_v))
    # Rational object：要填值或数据，取实例值或占位符
    _v = _get(values, "Rational object")
    if _v not in (None, ''):
        parts.append("使用 rational 对象作为数据源 rational('unitygain.s2p','TendsToZero',false) = " + _one(_v))
    # Carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("对 = S 参数建模时使用的载波频率 1000000000")
    else:
        parts.append("对 = " + _one(_v))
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
    # Pole fitting options：选择量，按文档取值分支
    _v = _get(values, "Pole fitting options")
    if _v is None:
        parts.append("Rational fit 拟合选项 = Share all poles")
    elif _same(_v, "Share all poles"):
        parts.append("Rational fit 拟合选项 = Share all poles")
    elif _same(_v, "Fit individually"):
        parts.append("Rational fit 拟合选项 = Fit individually")
    elif _same(_v, "Share poles by columns"):
        parts.append("Rational fit 拟合选项 = Share poles by columns")
    else:
        parts.append("Rational fit 拟合选项 = " + _one(_v))
    # Rational arguments：要填值或数据，取实例值或占位符
    _v = _get(values, "Rational arguments")
    if _v in (None, ''):
        parts.append("用于控制拟合的有理拟合参数 （ = 'Tolerance',-40,'TendsToZero',false,'MaxPoles',48,'Qlimit',inf ）")
    else:
        parts.append("用于控制拟合的有理拟合参数 （ = " + _one(_v))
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

