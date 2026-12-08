# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Equivalent Baseband/Mixers/General_Mixer.md
"""块描述：General Mixer（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "General Mixer"
TITLE = "General Mixer"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Equivalent Baseband/Mixers/General_Mixer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对由 rfdata 对象描述的混频器和本振进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "General Mixer 模块对由 RF Toolbox™ 数据（rfdata.data）对象描述的混频器进行建模。"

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
    ("Data source", "Data source", "描述混频器行为的数据源", "choice", "Data file"),
    ("Data file", "Data file", "包含混频器数据的文件名", "value", "default.s2d"),
    ("RFDATA object", "RFDATA object", "包含混频器数据的", "choice", "'default.s2p')"),
    ("Interpolation method", "Interpolation method", "对网络参数进行插值的方法", "choice", "Linear"),
    ("Mixer Type", "Mixer Type", "混频器类型", "choice", "Downconverter"),
    ("LO frequency (Hz)", "LO frequency (Hz)", "本振频率", "value", "0.9e9"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声频率偏移", "value", "[0.1 1 10 100]*1e3"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "相位噪声电平", "value", "[-70 -120 -140 -150]"),
    ("Noise type", "Noise type", "噪声数据类型", "choice", "Noise figure"),
    ("Noise figure (dB)", "Noise figure (dB)", "输入端可用信噪比与输出端可用信噪比之比", "value", "0"),
    ("Minimum noise figure", "Minimum noise figure", "输入端可用信噪比与输出端可用信噪比的最小比值", "value", "0"),
    ("Optimal reflection coefficient", "Optimal reflection coefficient", "最佳源阻抗", "value", "1+0i"),
    ("Equivalent normalized noise resistance", "Equivalent normalized noise resistance", "用于进行噪声测量的归一化电阻值", "value", "1"),
    ("Noise factor", "Noise factor", "输入端可用信噪功率与输出端可用信噪功率之比", "value", "1"),
    ("Noise temperature (K)", "Noise temperature (K)", "产生与混频器相同噪声量的等效温度", "value", "0"),
    ("Frequency (Hz)", "Frequency (Hz)", "用于表示噪声数据的频率域", "value", "2.0e9"),
    ("IP3 type", "IP3 type", "三阶截获点类型", "choice", "OIP3"),
    ("IP3 (dBm)", "IP3 (dBm)", "IP3 值", "value", "inf"),
    ("1dB gain compression power (dBm)", "1dB gain compression power (dBm)", "增益下降 1 dB 时的输出功率值", "value", "inf"),
    ("Output saturation power (dBm)", "Output saturation power (dBm)", "混频器完全饱和时产生的输出功率值", "value", "inf"),
    ("Gain compression at saturation (dB)", "Gain compression at saturation (dB)", "增益下降值", "value", "3"),
    ("Source of frequency data", "Source of frequency data", "频率数据源", "choice", "Extracted from data source"),
    ("Frequency data (Hz)", "Frequency data (Hz)", "频率数据范围", "value", "[1e9:1e8:2.9e9]"),
    ("Source of input power data", "Source of input power data", "输入功率数据源 Extracted from data source", "value", None),
    ("Input power data (dBm)", "Input power data (dBm)", "输入功率数据", "value", "[0:19]"),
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
    # Data source：选择量，按文档取值分支
    _v = _get(values, "Data source")
    if _v is None:
        parts.append("描述混频器行为的数据源 = Data file")
    elif _same(_v, "Data file"):
        parts.append("描述混频器行为的数据源 = Data file")
    elif _same(_v, "RFDATA object"):
        parts.append("描述混频器行为的数据源 = RFDATA object")
    else:
        parts.append("描述混频器行为的数据源 = " + _one(_v))
    # Data file：要填值或数据，取实例值或占位符
    _v = _get(values, "Data file")
    if _v in (None, ''):
        parts.append("包含混频器数据的文件名 = default.s2d")
    else:
        parts.append("包含混频器数据的文件名 = " + _one(_v))
    # RFDATA object：选择量，按文档取值分支
    _v = _get(values, "RFDATA object")
    if _v is None:
        parts.append("包含混频器数据的 = RF 数据对象 read(rfdata.data, 'default.s2p')")
    elif _same(_v, "'default.s2p')"):
        parts.append("包含混频器数据的 = RF 数据对象 read(rfdata.data, 'default.s2p')")
    elif _same(_v, "rfdata.data object"):
        parts.append("包含混频器数据的 = rfdata.data object")
    else:
        parts.append("包含混频器数据的 = " + _one(_v))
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
    # Mixer Type：选择量，按文档取值分支
    _v = _get(values, "Mixer Type")
    if _v is None:
        parts.append("混频器类型 = Downconverter")
    elif _same(_v, "Downconverter"):
        parts.append("混频器类型 = Downconverter")
    elif _same(_v, "Upconverter"):
        parts.append("混频器类型 = Upconverter")
    else:
        parts.append("混频器类型 = " + _one(_v))
    # LO frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "LO frequency (Hz)")
    if _v in (None, ''):
        parts.append("本振频率 = 0.9e9")
    else:
        parts.append("本振频率 = " + _one(_v))
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("相位噪声频率偏移 = [0.1 1 10 100]*1e3")
    else:
        parts.append("相位噪声频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("相位噪声电平 = [-70 -120 -140 -150]")
    else:
        parts.append("相位噪声电平 = " + _one(_v))
    # Noise type：选择量，按文档取值分支
    _v = _get(values, "Noise type")
    if _v is None:
        parts.append("噪声数据类型 = Noise figure")
    elif _same(_v, "Noise figure"):
        parts.append("噪声数据类型 = Noise figure")
    elif _same(_v, "Spot noise data"):
        parts.append("噪声数据类型 = Spot noise data")
    elif _same(_v, "Noise factor"):
        parts.append("噪声数据类型 = Noise factor")
    elif _same(_v, "Noise temperature"):
        parts.append("噪声数据类型 = Noise temperature")
    else:
        parts.append("噪声数据类型 = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("输入端可用信噪比与输出端可用信噪比之比 = 0")
    else:
        parts.append("输入端可用信噪比与输出端可用信噪比之比 = " + _one(_v))
    # Minimum noise figure：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum noise figure")
    if _v in (None, ''):
        parts.append("输入端可用信噪比与输出端可用信噪比的最小比值 = 0")
    else:
        parts.append("输入端可用信噪比与输出端可用信噪比的最小比值 = " + _one(_v))
    # Optimal reflection coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal reflection coefficient")
    if _v in (None, ''):
        parts.append("最佳源阻抗 = 1+0i")
    else:
        parts.append("最佳源阻抗 = " + _one(_v))
    # Equivalent normalized noise resistance：要填值或数据，取实例值或占位符
    _v = _get(values, "Equivalent normalized noise resistance")
    if _v in (None, ''):
        parts.append("用于进行噪声测量的归一化电阻值 = 1")
    else:
        parts.append("用于进行噪声测量的归一化电阻值 = " + _one(_v))
    # Noise factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise factor")
    if _v in (None, ''):
        parts.append("输入端可用信噪功率与输出端可用信噪功率之比 = 1")
    else:
        parts.append("输入端可用信噪功率与输出端可用信噪功率之比 = " + _one(_v))
    # Noise temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise temperature (K)")
    if _v in (None, ''):
        parts.append("产生与混频器相同噪声量的等效温度 = 0")
    else:
        parts.append("产生与混频器相同噪声量的等效温度 = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("用于表示噪声数据的频率域 = 2.0e9")
    else:
        parts.append("用于表示噪声数据的频率域 = " + _one(_v))
    # IP3 type：选择量，按文档取值分支
    _v = _get(values, "IP3 type")
    if _v is None:
        parts.append("三阶截获点类型 = OIP3")
    elif _same(_v, "OIP3"):
        parts.append("三阶截获点类型 = OIP3")
    elif _same(_v, "IIP3"):
        parts.append("三阶截获点类型 = IIP3")
    else:
        parts.append("三阶截获点类型 = " + _one(_v))
    # IP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IP3 (dBm)")
    if _v in (None, ''):
        parts.append("IP3 值 = inf")
    else:
        parts.append("IP3 值 = " + _one(_v))
    # 1dB gain compression power (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "1dB gain compression power (dBm)")
    if _v in (None, ''):
        parts.append("增益下降 1 dB 时的输出功率值 = inf")
    else:
        parts.append("增益下降 1 dB 时的输出功率值 = " + _one(_v))
    # Output saturation power (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation power (dBm)")
    if _v in (None, ''):
        parts.append("混频器完全饱和时产生的输出功率值 = inf")
    else:
        parts.append("混频器完全饱和时产生的输出功率值 = " + _one(_v))
    # Gain compression at saturation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain compression at saturation (dB)")
    if _v in (None, ''):
        parts.append("增益下降值 = 3")
    else:
        parts.append("增益下降值 = " + _one(_v))
    # Source of frequency data：选择量，按文档取值分支
    _v = _get(values, "Source of frequency data")
    if _v is None:
        parts.append("频率数据源 = Extracted from data source")
    elif _same(_v, "Extracted from data source"):
        parts.append("频率数据源 = Extracted from data source")
    elif _same(_v, "User-specified"):
        parts.append("频率数据源 = User-specified")
    else:
        parts.append("频率数据源 = " + _one(_v))
    # Frequency data (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency data (Hz)")
    if _v in (None, ''):
        parts.append("频率数据范围 = [1e9:1e8:2.9e9]")
    else:
        parts.append("频率数据范围 = " + _one(_v))
    # Source of input power data：要填值或数据，取实例值或占位符
    _v = _get(values, "Source of input power data")
    if _v not in (None, ''):
        parts.append("输入功率数据源 Extracted from data source = " + _one(_v))
    # Input power data (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input power data (dBm)")
    if _v in (None, ''):
        parts.append("输入功率数据 = [0:19]")
    else:
        parts.append("输入功率数据 = " + _one(_v))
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
    elif _same(_v, "Magnitude (linear)"):
        parts.append("绘图格式 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle(degrees)"):
        parts.append("绘图格式 Magnitude = Angle(degrees)")
    elif _same(_v, "Angle(radians)"):
        parts.append("绘图格式 Magnitude = Angle(radians)")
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
    elif _same(_v, "Magnitude (linear)"):
        parts.append("绘图格式 Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle(degrees)"):
        parts.append("绘图格式 Magnitude = Angle(degrees)")
    elif _same(_v, "Angle(radians)"):
        parts.append("绘图格式 Magnitude = Angle(radians)")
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

