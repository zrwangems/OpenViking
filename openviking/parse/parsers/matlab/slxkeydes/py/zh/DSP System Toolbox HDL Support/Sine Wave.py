# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox HDL Support/Sources/Sine_Wave.md
"""块描述：Sine Wave（DSP System Toolbox HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sine Wave"
TITLE = "Sine Wave"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Sources/Sine_Wave.md",
    "DSP System Toolbox/Sources/Sine_Wave.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成连续或离散正弦波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sine Wave 模块生成多通道实数或复数正弦信号，每个输出通道具有独立的幅值、频率和相位。该模块支持浮点数据类型和有符号定点数据类型。 当您将 Output complexity 参数设置为 Real 时，模块生成实数正弦信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "正弦信号 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Amplitude", "Amplitude", "正弦波的幅值", "value", "1"),
    ("Frequency (Hz)", "Frequency (Hz)", "每个正弦波的频率", "value", "100"),
    ("Phase offset (rad)", "Phase offset (rad)", "相位偏移", "value", "0"),
    ("Sample mode", "Sample mode", "连续或离散采样模式", "choice", "Discrete"),
    ("Output complexity", "Output complexity", "实数或复数波形", "choice", "Real"),
    ("Computation method", "Computation method", "计算离散时间正弦波的方法", "choice", "Trigonometric fcn"),
    ("Optimize table for", "Optimize table for", "针对速度或内存进行优化", "choice", "Speed"),
    ("Sample time", "Sample time", "采样周期", "value", "1/1000"),
    ("Samples per frame", "Samples per frame", "Samples per frame", "value", "1"),
    ("Resetting states when re-enabled", "Resetting states when re-enabled", "使能子系统内部的状态行为", "choice", "Restart at time zero"),
    ("Output data type", "Output data type", "输出数据类型", "choice", "double"),
    ("Mode", "Mode", "数据类型模式", "value", "Built in"),
    ("Signedness", "Signedness", "定点数据的有符号性 Signed", "value", None),
    ("Scaling", "Scaling", "定点数据的定标方法", "choice", "Best precision"),
    ("Word length", "Word length", "存放量化整数的字的位数", "value", "16"),
    ("Fraction length", "Fraction length", "定点数据类型的小数长度", "value", "0"),
    ("Data type override", "Data type override", "数据类型覆盖模式", "choice", "Inherit"),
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
    # Amplitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude")
    if _v in (None, ''):
        parts.append("正弦波的幅值 = 1")
    else:
        parts.append("正弦波的幅值 = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("每个正弦波的频率 = 100")
    else:
        parts.append("每个正弦波的频率 = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("相位偏移 = 0")
    else:
        parts.append("相位偏移 = " + _one(_v))
    # Sample mode：选择量，按文档取值分支
    _v = _get(values, "Sample mode")
    if _v is None:
        parts.append("连续或离散采样模式 = Discrete")
    elif _same(_v, "Discrete"):
        parts.append("连续或离散采样模式 = Discrete")
    elif _same(_v, "Continuous"):
        parts.append("连续或离散采样模式 = Continuous")
    else:
        parts.append("连续或离散采样模式 = " + _one(_v))
    # Output complexity：选择量，按文档取值分支
    _v = _get(values, "Output complexity")
    if _v is None:
        parts.append("实数或复数波形 = Real")
    elif _same(_v, "Real"):
        parts.append("实数或复数波形 = Real")
    elif _same(_v, "Complex"):
        parts.append("实数或复数波形 = Complex")
    else:
        parts.append("实数或复数波形 = " + _one(_v))
    # Computation method：选择量，按文档取值分支
    _v = _get(values, "Computation method")
    if _v is None:
        parts.append("计算离散时间正弦波的方法 = Trigonometric fcn")
    elif _same(_v, "Trigonometric fcn"):
        parts.append("计算离散时间正弦波的方法 = Trigonometric fcn")
    elif _same(_v, "Table lookup"):
        parts.append("计算离散时间正弦波的方法 = Table lookup")
    elif _same(_v, "Differential"):
        parts.append("计算离散时间正弦波的方法 = Differential")
    else:
        parts.append("计算离散时间正弦波的方法 = " + _one(_v))
    # Optimize table for：选择量，按文档取值分支
    _v = _get(values, "Optimize table for")
    if _v is None:
        parts.append("针对速度或内存进行优化 = Speed")
    elif _same(_v, "Speed"):
        parts.append("针对速度或内存进行优化 = Speed")
    elif _same(_v, "Memory"):
        parts.append("针对速度或内存进行优化 = Memory")
    else:
        parts.append("针对速度或内存进行优化 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样周期 = 1/1000")
    else:
        parts.append("采样周期 = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("Samples per frame = 1")
    else:
        parts.append("Samples per frame = " + _one(_v))
    # Resetting states when re-enabled：选择量，按文档取值分支
    _v = _get(values, "Resetting states when re-enabled")
    if _v is None:
        parts.append("使能子系统内部的状态行为 = Restart at time zero")
    elif _same(_v, "Restart at time zero"):
        parts.append("使能子系统内部的状态行为 = Restart at time zero")
    elif _same(_v, "Catch up to simulation time"):
        parts.append("使能子系统内部的状态行为 = Catch up to simulation time")
    else:
        parts.append("使能子系统内部的状态行为 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("输出数据类型 = double")
    elif _same(_v, "double"):
        parts.append("输出数据类型 = double")
    elif _same(_v, "single"):
        parts.append("输出数据类型 = single")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("输出数据类型 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("输出数据类型 = fixdt(1,16,0)")
    elif _same(_v, "Inherit:Inherit via back propagation"):
        parts.append("输出数据类型 = Inherit:Inherit via back propagation")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("数据类型模式 = Built in")
    else:
        parts.append("数据类型模式 = " + _one(_v))
    # Signedness：要填值或数据，取实例值或占位符
    _v = _get(values, "Signedness")
    if _v not in (None, ''):
        parts.append("定点数据的有符号性 Signed = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("定点数据的定标方法 = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("定点数据的定标方法 = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("定点数据的定标方法 = Binary point")
    else:
        parts.append("定点数据的定标方法 = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存放量化整数的字的位数 = 16")
    else:
        parts.append("存放量化整数的字的位数 = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("定点数据类型的小数长度 = 0")
    else:
        parts.append("定点数据类型的小数长度 = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("数据类型覆盖模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("数据类型覆盖模式 = Inherit")
    elif _same(_v, "Off"):
        parts.append("数据类型覆盖模式 = Off")
    else:
        parts.append("数据类型覆盖模式 = " + _one(_v))

