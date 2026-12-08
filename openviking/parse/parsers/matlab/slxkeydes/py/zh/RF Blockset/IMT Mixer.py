# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Elements/IMT_Mixer.md
"""块描述：IMT Mixer（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IMT Mixer"
TITLE = "IMT Mixer"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/IMT_Mixer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用互调表 (IMT) 对混频器建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 IMT Mixer 执行互调表中定义的频率变换（参见 [[1]](imtmixer.html#mw_b0ab514f-9b2c-4938-a51d-37be286f8835)、[[2]](imtmixer.html#mw_e560670f-5f7b-4912-b2ee-d05eef4bbb80)、[[3]](imtmixer.html#mw_ef92074b-a997-451a-9b5f-c38dbee776c0) 和 [[4]](imtmixer.html#mw_c0…"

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
    ("Carrier frequency (Hz)", "Carrier frequency (Hz)", "载波频率", "value", "1e9"),
    ("Local oscillator frequency (Hz)", "Local oscillator frequency (Hz)", "本振", "value", "(LO) frequency 0.9e9"),
    ("Reference input power (dBm)", "Reference input power (dBm)", "参考输入功率", "value", "-10"),
    ("Nominal output power (dbm)", "Nominal output power (dbm)", "标称本振功率", "value", "LO power -20"),
    ("Use data file", "Use data file", "指定要使用的数据文件", "toggle", "off"),
    ("Data file", "Data file", "数据文件 samplespur1.s2d", "value", None),
    ("Input impedance (Ohm)", "Input impedance (Ohm)", "混频器的输入阻抗", "value", "50"),
    ("Output impedance (Ohm)", "Output impedance (Ohm)", "混频器的输出阻抗", "value", "50"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "将 RF 负电路端子接地", "toggle", "on"),
    ("IMT table", "IMT table", "IMT 杂散可视化", "value", "[99 99 99; 99 0 99; 99 99 99]"),
    ("Output signal power (dBm)", "Output signal power (dBm)", "期望输出单音的信号功率", "value", "0"),
    ("Mixer type", "Mixer type", "混频器类型", "choice", "Upconverter"),
    ("Plot", "Plot", "使用指定的信号功率和混频器类型可视化 IMT 表值 button", "action", None),
    ("Simulate noise", "Simulate noise", "模拟器件噪声或相位噪声", "toggle", "on"),
    ("Noise type", "Noise type", "噪声类型", "choice", "Noise figure"),
    ("Noise distribution", "Noise distribution", "噪声分布", "choice", "White"),
    ("Noise figure (dB)", "Noise figure (dB)", "噪声系数", "value", "0"),
    ("Frequencies (Hz)", "Frequencies (Hz)", "频率数据", "value", "0"),
    ("Minimum noise figure (dB)", "Minimum noise figure (dB)", "最小噪声系数", "value", "0"),
    ("Optimal reflection coefficient", "Optimal reflection coefficient", "最佳反射系数", "value", "0"),
    ("Equivalent normalized noise resistance", "Equivalent normalized noise resistance", "等效归一化噪声电阻", "value", "0"),
    ("Add LO phase noise", "Add LO phase noise", "添加相位噪声", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声频率偏移", "value", "1"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "相位噪声电平", "value", "-Inf"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "自动估计冲激响应持续时间", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "冲激响应持续时间 1e-10", "value", "s"),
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
    # Carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("载波频率 = 1e9")
    else:
        parts.append("载波频率 = " + _one(_v))
    # Local oscillator frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Local oscillator frequency (Hz)")
    if _v in (None, ''):
        parts.append("本振 = (LO) 频率 0.9e9")
    else:
        parts.append("本振 = " + _one(_v))
    # Reference input power (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference input power (dBm)")
    if _v in (None, ''):
        parts.append("参考输入功率 = -10")
    else:
        parts.append("参考输入功率 = " + _one(_v))
    # Nominal output power (dbm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal output power (dbm)")
    if _v in (None, ''):
        parts.append("标称本振功率 = -20")
    else:
        parts.append("标称本振功率 = " + _one(_v))
    # Use data file：开关量，if/else 分支
    _v = _get(values, "Use data file")
    if _v is None:
        parts.append("指定要使用的数据文件 = 关")
    elif _on(_v):
        parts.append("指定要使用的数据文件 = 开")
    else:
        parts.append("指定要使用的数据文件 = 关")
    # Data file：要填值或数据，取实例值或占位符
    _v = _get(values, "Data file")
    if _v not in (None, ''):
        parts.append("数据文件 samplespur1.s2d = " + _one(_v))
    # Input impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input impedance (Ohm)")
    if _v in (None, ''):
        parts.append("混频器的输入阻抗 = 50")
    else:
        parts.append("混频器的输入阻抗 = " + _one(_v))
    # Output impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output impedance (Ohm)")
    if _v in (None, ''):
        parts.append("混频器的输出阻抗 = 50")
    else:
        parts.append("混频器的输出阻抗 = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("将 RF 负电路端子接地 = 开")
    elif _on(_v):
        parts.append("将 RF 负电路端子接地 = 开")
    else:
        parts.append("将 RF 负电路端子接地 = 关")
    # IMT table：要填值或数据，取实例值或占位符
    _v = _get(values, "IMT table")
    if _v in (None, ''):
        parts.append("IMT 杂散可视化 = [99 99 99; 99 0 99; 99 99 99]")
    else:
        parts.append("IMT 杂散可视化 = " + _one(_v))
    # Output signal power (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output signal power (dBm)")
    if _v in (None, ''):
        parts.append("期望输出单音的信号功率 = 0")
    else:
        parts.append("期望输出单音的信号功率 = " + _one(_v))
    # Mixer type：选择量，按文档取值分支
    _v = _get(values, "Mixer type")
    if _v is None:
        parts.append("混频器类型 = Upconverter")
    elif _same(_v, "Upconverter"):
        parts.append("混频器类型 = Upconverter")
    elif _same(_v, "Downconverter"):
        parts.append("混频器类型 = Downconverter")
    else:
        parts.append("混频器类型 = " + _one(_v))
    # Plot：按钮型，只有帮助说明
    parts.append("使用指定的信号功率和混频器类型可视化 IMT 表值")
    # Simulate noise：开关量，if/else 分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("模拟器件噪声或相位噪声 = 开")
    elif _on(_v):
        parts.append("模拟器件噪声或相位噪声 = 开")
    else:
        parts.append("模拟器件噪声或相位噪声 = 关")
    # Noise type：选择量，按文档取值分支
    _v = _get(values, "Noise type")
    if _v is None:
        parts.append("噪声类型 = Noise figure")
    elif _same(_v, "Noise figure"):
        parts.append("噪声类型 = Noise figure")
    elif _same(_v, "Spot noise data"):
        parts.append("噪声类型 = Spot noise data")
    else:
        parts.append("噪声类型 = " + _one(_v))
    # Noise distribution：选择量，按文档取值分支
    _v = _get(values, "Noise distribution")
    if _v is None:
        parts.append("噪声分布 = White")
    elif _same(_v, "White"):
        parts.append("噪声分布 = White")
    elif _same(_v, "Piece-wise linear"):
        parts.append("噪声分布 = Piece-wise linear")
    elif _same(_v, "Colored"):
        parts.append("噪声分布 = Colored")
    else:
        parts.append("噪声分布 = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("噪声系数 = 0")
    else:
        parts.append("噪声系数 = " + _one(_v))
    # Frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies (Hz)")
    if _v in (None, ''):
        parts.append("频率数据 = 0")
    else:
        parts.append("频率数据 = " + _one(_v))
    # Minimum noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum noise figure (dB)")
    if _v in (None, ''):
        parts.append("最小噪声系数 = 0")
    else:
        parts.append("最小噪声系数 = " + _one(_v))
    # Optimal reflection coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal reflection coefficient")
    if _v in (None, ''):
        parts.append("最佳反射系数 = 0")
    else:
        parts.append("最佳反射系数 = " + _one(_v))
    # Equivalent normalized noise resistance：要填值或数据，取实例值或占位符
    _v = _get(values, "Equivalent normalized noise resistance")
    if _v in (None, ''):
        parts.append("等效归一化噪声电阻 = 0")
    else:
        parts.append("等效归一化噪声电阻 = " + _one(_v))
    # Add LO phase noise：开关量，if/else 分支
    _v = _get(values, "Add LO phase noise")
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

