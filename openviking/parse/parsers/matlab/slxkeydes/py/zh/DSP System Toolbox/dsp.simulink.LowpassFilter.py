# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Designs/Lowpass_Filter.md
"""块描述：dsp.simulink.LowpassFilter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.LowpassFilter"
TITLE = "Lowpass Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Designs/Lowpass_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "设计 FIR 或 IIR 低通滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Lowpass Filter 模块使用由模块参数指定的滤波器设计，随时间对输入信号的每个通道独立进行滤波。您可以使用滤波器类型参数控制该模块是实现 IIR 还是 FIR 低通滤波器。您可以以 Hz 为单位或以归一化频率单位 *(自 R2023a 起)*指定通带和阻带边缘频率。 此模块支持 ARM® Cortex® 代码生成。在某些条件下，此模块还支持 SIMD 代码生成。有关详细信息，请参阅代码生成。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "要滤波的输入信号 列向量 | 矩阵"),
    ("Port_1", "output", "滤波后的信号 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter type", "滤波器类型", "FIR 或 IIR 滤波器", "choice", "FIR"),
    ("Design minimum order filter", "设计最小阶滤波器", "设计具有最小阶的滤波器", "toggle", "on"),
    ("Filter order", "滤波器阶数", "低通滤波器的阶数", "value", "50"),
    ("Passband edge frequency (Hz)", "通带边缘频率(Hz)", "通带边缘频率", "value", "8e3"),
    ("Stopband edge frequency (Hz)", "阻带边缘频率(Hz)", "阻带边缘频率", "value", "12e3"),
    ("Maximum passband ripple (dB)", "最大通带波纹(dB)", "最大通带波纹", "value", "0.1"),
    ("Minimum stopband attenuation (dB)", "最小阻带衰减(dB)", "最小阻带衰减", "value", "80"),
    ("Sample rate mode", "采样率模式", "用于指定输入采样率的模式 使用归一化频率(0 到", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "输入采样率(Hz)", "输入采样率", "value", "44100"),
    ("View Filter Response", "查看滤波器响应", "打开滤波器可视化工具 button", "action", None),
    ("Simulate using", "仿真方式", "要运行的仿真的类型", "choice", "Interpreted execution"),
    ("Rounding mode", "舍入模式", "舍入方法", "value", "Floor"),
    ("Coefficients", "系数", "系数数据类型", "choice", "fixdt(1,16)"),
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
    # 滤波器类型：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("FIR 或 IIR 滤波器 = FIR")
    elif _same(_v, "FIR"):
        parts.append("FIR 或 IIR 滤波器 = FIR")
    elif _same(_v, "IIR"):
        parts.append("FIR 或 IIR 滤波器 = IIR")
    else:
        parts.append("FIR 或 IIR 滤波器 = " + _one(_v))
    # 设计最小阶滤波器：开关量，if/else 分支
    _v = _get(values, "Design minimum order filter")
    if _v is None:
        parts.append("设计具有最小阶的滤波器 = 开")
    elif _on(_v):
        parts.append("设计具有最小阶的滤波器 = 开")
    else:
        parts.append("设计具有最小阶的滤波器 = 关")
    # 滤波器阶数：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("低通滤波器的阶数 = 50")
    else:
        parts.append("低通滤波器的阶数 = " + _one(_v))
    # 通带边缘频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband edge frequency (Hz)")
    if _v in (None, ''):
        parts.append("通带边缘频率 = 8e3")
    else:
        parts.append("通带边缘频率 = " + _one(_v))
    # 阻带边缘频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband edge frequency (Hz)")
    if _v in (None, ''):
        parts.append("阻带边缘频率 = 12e3")
    else:
        parts.append("阻带边缘频率 = " + _one(_v))
    # 最大通带波纹(dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum passband ripple (dB)")
    if _v in (None, ''):
        parts.append("最大通带波纹 = 0.1")
    else:
        parts.append("最大通带波纹 = " + _one(_v))
    # 最小阻带衰减(dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("最小阻带衰减 = 80")
    else:
        parts.append("最小阻带衰减 = " + _one(_v))
    # 采样率模式：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("用于指定输入采样率的模式 使用归一化频率(0 到 = 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("用于指定输入采样率的模式 使用归一化频率(0 到 = 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("用于指定输入采样率的模式 使用归一化频率(0 到 = 在对话框上指定")
    elif _same(_v, "Inherit from input port"):
        parts.append("用于指定输入采样率的模式 使用归一化频率(0 到 = 从输入端口继承")
    else:
        parts.append("用于指定输入采样率的模式 使用归一化频率(0 到 = " + _one(_v))
    # 输入采样率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入采样率 = 44100")
    else:
        parts.append("输入采样率 = " + _one(_v))
    # 查看滤波器响应：按钮型，只有帮助说明
    parts.append("打开滤波器可视化工具")
    # 仿真方式：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真的类型 = 解释执行")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真的类型 = 解释执行")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真的类型 = 代码生成")
    else:
        parts.append("要运行的仿真的类型 = " + _one(_v))
    # 舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("舍入方法 = 向下")
    else:
        parts.append("舍入方法 = " + _one(_v))
    # 系数：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("系数数据类型 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("系数数据类型 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("系数数据类型 = fixdt(1,16,0)")
    else:
        parts.append("系数数据类型 = " + _one(_v))

