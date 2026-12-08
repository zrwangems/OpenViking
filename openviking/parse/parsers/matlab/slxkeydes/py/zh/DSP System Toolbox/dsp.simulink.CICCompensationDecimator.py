# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Multirate Filters/CIC_Compensation_Decimator.md
"""块描述：dsp.simulink.CICCompensationDecimator（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.CICCompensationDecimator"
TITLE = "CIC Compensation Decimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Multirate Filters/CIC_Compensation_Decimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 FIR 抽取器补偿 CIC 滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CIC Compensation Decimator 模块使用 FIR 多相抽取器作为补偿滤波器。CIC 补偿抽取器是多速率 FIR 滤波器，可与 CIC 抽取器级联，以减轻 CIC 滤波器的缺点。 CIC 抽取滤波器用于需要高抽取率的领域。这些滤波器在 ASIC 和 FPGA 中很常见，因为它们不含任何乘法器。CIC 滤波器有两个缺点： CIC 滤波器的幅值响应会导致通带区域出现下垂。该幅值响应为：。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "数据输入 vector | matrix"),
    ("Output", "output", "滤波并下采样后的信号 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rate change factor", "Rate change factor", "CIC 滤波器的速率变更因子", "value", "CIC filter 2"),
    ("Number of sections", "Number of sections", "CIC 滤波器中的节数", "value", "CIC filter 2"),
    ("Differential delay", "Differential delay", "CIC 滤波器的差分延迟", "value", "CIC filter 1"),
    ("Decimation factor", "Decimation factor", "补偿滤波器的抽取因子", "value", "2"),
    ("Minimum order filter design", "Minimum order filter design", "设计最小阶数或指定阶数的补偿滤波器", "toggle", "on"),
    ("Filter order", "Filter order", "补偿滤波器的阶数", "value", "12"),
    ("Passband edge frequency (Hz)", "Passband edge frequency (Hz)", "补偿滤波器的通带边缘频率", "value", "100000"),
    ("Stopband edge frequency (Hz)", "Stopband edge frequency (Hz)", "补偿滤波器的阻带边缘频率", "value", "400000"),
    ("Passband ripple (dB)", "Passband ripple (dB)", "补偿滤波器的通带波纹", "value", "0.1"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "补偿滤波器的阻带衰减", "value", "60"),
    ("Sample rate mode", "Sample rate mode", "用于指定输入采样率的模式 Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入信号的采样率", "value", "1200000"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "允许固定大小输入信号的任意帧长度", "toggle", "off"),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Rounding mode", "Rounding mode", "输出定点运算的舍入模式", "value", "Floor"),
    ("Coefficients", "Coefficients", "系数的字长和小数长度", "choice", "fixdt(1,16)"),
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
    # Rate change factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate change factor")
    if _v in (None, ''):
        parts.append("CIC 滤波器的速率变更因子 = 2")
    else:
        parts.append("CIC 滤波器的速率变更因子 = " + _one(_v))
    # Number of sections：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sections")
    if _v in (None, ''):
        parts.append("CIC 滤波器中的节数 = 2")
    else:
        parts.append("CIC 滤波器中的节数 = " + _one(_v))
    # Differential delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential delay")
    if _v in (None, ''):
        parts.append("CIC 滤波器的差分延迟 = 1")
    else:
        parts.append("CIC 滤波器的差分延迟 = " + _one(_v))
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("补偿滤波器的抽取因子 = 2")
    else:
        parts.append("补偿滤波器的抽取因子 = " + _one(_v))
    # Minimum order filter design：开关量，if/else 分支
    _v = _get(values, "Minimum order filter design")
    if _v is None:
        parts.append("设计最小阶数或指定阶数的补偿滤波器 = 开")
    elif _on(_v):
        parts.append("设计最小阶数或指定阶数的补偿滤波器 = 开")
    else:
        parts.append("设计最小阶数或指定阶数的补偿滤波器 = 关")
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("补偿滤波器的阶数 = 12")
    else:
        parts.append("补偿滤波器的阶数 = " + _one(_v))
    # Passband edge frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband edge frequency (Hz)")
    if _v in (None, ''):
        parts.append("补偿滤波器的通带边缘频率 = 100000")
    else:
        parts.append("补偿滤波器的通带边缘频率 = " + _one(_v))
    # Stopband edge frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband edge frequency (Hz)")
    if _v in (None, ''):
        parts.append("补偿滤波器的阻带边缘频率 = 400000")
    else:
        parts.append("补偿滤波器的阻带边缘频率 = " + _one(_v))
    # Passband ripple (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband ripple (dB)")
    if _v in (None, ''):
        parts.append("补偿滤波器的通带波纹 = 0.1")
    else:
        parts.append("补偿滤波器的通带波纹 = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("补偿滤波器的阻带衰减 = 60")
    else:
        parts.append("补偿滤波器的阻带衰减 = " + _one(_v))
    # Sample rate mode：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Specify on dialog")
    elif _same(_v, "Inherit from input port"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Inherit from input port")
    else:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = " + _one(_v))
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入信号的采样率 = 1200000")
    else:
        parts.append("输入信号的采样率 = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    elif _on(_v):
        parts.append("允许固定大小输入信号的任意帧长度 = 开")
    else:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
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
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("输出定点运算的舍入模式 = Floor")
    else:
        parts.append("输出定点运算的舍入模式 = " + _one(_v))
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("系数的字长和小数长度 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("系数的字长和小数长度 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("系数的字长和小数长度 = fixdt(1,16,0)")
    else:
        parts.append("系数的字长和小数长度 = " + _one(_v))

