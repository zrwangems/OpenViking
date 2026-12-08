# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/ADC/Architectures/Interleaved_ADC.md
"""块描述：Interleaved ADC（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interleaved ADC"
TITLE = "Interleaved ADC"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Architectures/Interleaved_ADC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "时间交织 ADC 模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Interleaved ADC 支持设计中的时间交织 ADC 模型。此模块与 SerDes Toolbox™ IBIS-AMI 模型兼容。您可以使用该模块在无限输入范围和位数上进行建模。此模块使用 Flash ADC 作为其内核。 交织 ADC 由一组并联的 ADC 内核组成。 在 start 端口上信号的上升沿，ADC 在当前内核上开始转换，并将输入开关切换到下一个内核。转换完成后，输出开关切换到相应内核。转换结果可在 digital 端口获得。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("analog", "input", "模拟输入信号 scalar"),
    ("start", "input", "用于启动转换的外部时钟 scalar | vector"),
    ("Offset calibration", "input", "模拟输入端的失调误差校准 scalar | vector"),
    ("Gain calibration", "input", "模拟输入端的增益误差校准 scalar | vector"),
    ("digital", "output", "转换后的数字输出信号 scalar | vector"),
    ("ready", "output", "确定模数转换是否完成 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of bits", "Number of bits", "所有", "value", "ADC cores 8"),
    ("Input range", "Input range", "ADC 动态范围", "value", "[-1 1]"),
    ("Linearly interpolate analog input to find sampled value", "Linearly interpolate analog input to find sampled value", "使用正弦转换启动信号的子样本插值", "toggle", "off"),
    ("Number of ADCs (N)", "Number of ADCs (N)", "要交织的", "value", "ADC cores to interleave 4"),
    ("Match output to input scale", "Match output to input scale", "从输入继承输出极性和数据类型", "toggle", "off"),
    ("Output polarity", "Output polarity", "定义 ADC 输出极性", "choice", "Auto"),
    ("Output data type", "Output data type", "定义", "choice", "ADC output data type double"),
    ("Convert the output to scalar", "Convert the output to scalar", "将输出转换为标量", "toggle", "on"),
    ("Sample time", "Sample time", "固定步长采样率", "value", "6.25e-12"),
    ("Simulate using", "Simulate using", "定义如何仿真 ADC", "choice", "Code generation"),
    ("Enable linearity impairments", "Enable linearity impairments", "在 ADC 仿真中启用线性度损伤", "toggle", "off"),
    ("Offset error", "Offset error", "按特定值移动量化步长 0", "value", "LSB"),
    ("Gain error", "Gain error", "ADC 转换曲线斜率的误差 0", "value", "LSB"),
    ("Enable timing impairments", "Enable timing impairments", "在 ADC 仿真中启用时序损伤", "toggle", "off"),
    ("Conversion delay (seconds)", "Conversion delay (seconds)", "ADC 延迟", "value", "ADC 0"),
    ("Enable offset calibration port", "Enable offset calibration port", "启用偏移校准端口", "toggle", "off"),
    ("Enable gain calibration port", "Enable gain calibration port", "启用增益校准端口", "toggle", "off"),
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
    # Number of bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits")
    if _v in (None, ''):
        parts.append("所有 = ADC 内核的物理输出位数 8")
    else:
        parts.append("所有 = " + _one(_v))
    # Input range：要填值或数据，取实例值或占位符
    _v = _get(values, "Input range")
    if _v in (None, ''):
        parts.append("ADC 动态范围 = [-1 1]")
    else:
        parts.append("ADC 动态范围 = " + _one(_v))
    # Linearly interpolate analog input to find sampled value：开关量，if/else 分支
    _v = _get(values, "Linearly interpolate analog input to find sampled value")
    if _v is None:
        parts.append("使用正弦转换启动信号的子样本插值 = 关")
    elif _on(_v):
        parts.append("使用正弦转换启动信号的子样本插值 = 开")
    else:
        parts.append("使用正弦转换启动信号的子样本插值 = 关")
    # Number of ADCs (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of ADCs (N)")
    if _v in (None, ''):
        parts.append("要交织的 = ADC 内核数 4")
    else:
        parts.append("要交织的 = " + _one(_v))
    # Match output to input scale：开关量，if/else 分支
    _v = _get(values, "Match output to input scale")
    if _v is None:
        parts.append("从输入继承输出极性和数据类型 = 关")
    elif _on(_v):
        parts.append("从输入继承输出极性和数据类型 = 开")
    else:
        parts.append("从输入继承输出极性和数据类型 = 关")
    # Output polarity：选择量，按文档取值分支
    _v = _get(values, "Output polarity")
    if _v is None:
        parts.append("定义 ADC 输出极性 = Auto")
    elif _same(_v, "Auto"):
        parts.append("定义 ADC 输出极性 = Auto")
    elif _same(_v, "Bipolar"):
        parts.append("定义 ADC 输出极性 = Bipolar")
    elif _same(_v, "Unipolar"):
        parts.append("定义 ADC 输出极性 = Unipolar")
    else:
        parts.append("定义 ADC 输出极性 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("定义 = ADC 输出数据类型 double")
    elif _same(_v, "ADC output data type double"):
        parts.append("定义 = ADC 输出数据类型 double")
    elif _same(_v, "single"):
        parts.append("定义 = single")
    elif _same(_v, "(u)int8"):
        parts.append("定义 = (u)int8")
    elif _same(_v, "(u)int16"):
        parts.append("定义 = (u)int16")
    elif _same(_v, "(u)int32"):
        parts.append("定义 = (u)int32")
    elif _same(_v, "fixdt(OutputPolarity,NBits)"):
        parts.append("定义 = fixdt(OutputPolarity,NBits)")
    else:
        parts.append("定义 = " + _one(_v))
    # Convert the output to scalar：开关量，if/else 分支
    _v = _get(values, "Convert the output to scalar")
    if _v is None:
        parts.append("将输出转换为标量 = 开")
    elif _on(_v):
        parts.append("将输出转换为标量 = 开")
    else:
        parts.append("将输出转换为标量 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("固定步长采样率 = 6.25e-12")
    else:
        parts.append("固定步长采样率 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("定义如何仿真 ADC = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("定义如何仿真 ADC = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("定义如何仿真 ADC = Interpreted execution")
    else:
        parts.append("定义如何仿真 ADC = " + _one(_v))
    # Enable linearity impairments：开关量，if/else 分支
    _v = _get(values, "Enable linearity impairments")
    if _v is None:
        parts.append("在 ADC 仿真中启用线性度损伤 = 关")
    elif _on(_v):
        parts.append("在 ADC 仿真中启用线性度损伤 = 开")
    else:
        parts.append("在 ADC 仿真中启用线性度损伤 = 关")
    # Offset error：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset error")
    if _v in (None, ''):
        parts.append("按特定值移动量化步长 0 = LSB")
    else:
        parts.append("按特定值移动量化步长 0 = " + _one(_v))
    # Gain error：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain error")
    if _v in (None, ''):
        parts.append("ADC 转换曲线斜率的误差 0 = LSB")
    else:
        parts.append("ADC 转换曲线斜率的误差 0 = " + _one(_v))
    # Enable timing impairments：开关量，if/else 分支
    _v = _get(values, "Enable timing impairments")
    if _v is None:
        parts.append("在 ADC 仿真中启用时序损伤 = 关")
    elif _on(_v):
        parts.append("在 ADC 仿真中启用时序损伤 = 开")
    else:
        parts.append("在 ADC 仿真中启用时序损伤 = 关")
    # Conversion delay (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conversion delay (seconds)")
    if _v in (None, ''):
        parts.append("ADC 延迟 = 0")
    else:
        parts.append("ADC 延迟 = " + _one(_v))
    # Enable offset calibration port：开关量，if/else 分支
    _v = _get(values, "Enable offset calibration port")
    if _v is None:
        parts.append("启用偏移校准端口 = 关")
    elif _on(_v):
        parts.append("启用偏移校准端口 = 开")
    else:
        parts.append("启用偏移校准端口 = 关")
    # Enable gain calibration port：开关量，if/else 分支
    _v = _get(values, "Enable gain calibration port")
    if _v is None:
        parts.append("启用增益校准端口 = 关")
    elif _on(_v):
        parts.append("启用增益校准端口 = 开")
    else:
        parts.append("启用增益校准端口 = 关")

