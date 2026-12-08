# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Sensor Decoders/Hall_Speed_and_Position.md
"""块描述：Hall Speed and Position（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Hall Speed and Position"
TITLE = "Hall Speed and Position"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensor Decoders/Hall_Speed_and_Position.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用霍尔传感器计算转子转速和估计转子位置"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Hall Speed and Position 模块通过跟踪霍尔状态的变化来计算转子的机械转速。该模块还通过使用方向、霍尔状态和外部计数器值输入来估计转子的电气位置。 该模块在控制器算法定义的固定时间间隔后周期性地执行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("HallVal", "input", "当前霍尔传感器输出状态 标量"),
    ("Cnt", "input", "外部计数器值 标量"),
    ("SpdCnt", "input", "霍尔状态更改时的计数 标量"),
    ("Dir", "input", "当前霍尔状态下的转子旋转方向 标量"),
    ("SpdVal", "input", "当前和先前霍尔状态与转速计算的有效性 标量"),
    ("HallChng", "input", "霍尔状态更改标志的值 标量"),
    ("θ e", "output", "转子的电气位置 标量"),
    ("⍵ m", "output", "转子的机械转速 标量"),
    ("HallChngRst", "output", "将霍尔状态更改标志重置为零 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Block output", "模块输出", "选择输出端口", "choice", "Speed and position"),
    ("Counter size", "计数器大小", "外部计数器寄存器的大小 32", "choice", "bits"),
    ("Counter clock frequency (Hz)", "计数器时钟频率(Hz)", "外部计数器的时钟频率", "value", "90e6"),
    ("Discrete step size (s)", "离散步长(秒)", "采样时间，在此采样时间过后模块将再次执行", "value", "50e-6"),
    ("Number of pole pairs", "极对数", "电机中可用的极对数", "value", "8"),
    ("Minimum detectable speed (RPM)", "最小可探测转速(RPM)", "模块可以检测到的最小转速", "value", "20"),
    ("Speed measurement interval", "转速测量间隔", "模块测量转速的时间间隔 每 180", "choice", "Degrees"),
    ("Speed unit", "转速单位", "转子角速度输出的单位", "choice", "Radians/sec"),
    ("Speed datatype", "转速数据类型", "转子角速度输出的数据类型", "choice", "single"),
    ("Expected hall sequence in positive direction", "预期正向霍尔序列", "指示正方向的序列", "choice", "ABC"),
    ("Sequence", "序列", "指示正方向的自定义序列", "value", "[5,4,6,2,3,1]"),
    ("Order of extrapolation of position", "位置外插阶数", "表示位置计算的精度", "choice", "Order"),
    ("Position unit", "位置单位", "角位置输出的单位", "choice", "Radians"),
    ("Position datatype", "位置数据类型", "角位置输出的数据类型", "choice", "single"),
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
    # 模块输出：选择量，按文档取值分支
    _v = _get(values, "Block output")
    if _v is None:
        parts.append("选择输出端口 = 转速和位置")
    elif _same(_v, "Speed and position"):
        parts.append("选择输出端口 = 转速和位置")
    elif _same(_v, "Speed"):
        parts.append("选择输出端口 = 转速")
    elif _same(_v, "Position"):
        parts.append("选择输出端口 = 位置")
    else:
        parts.append("选择输出端口 = " + _one(_v))
    # 计数器大小：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("外部计数器寄存器的大小 32 = 位")
    elif _same(_v, "bits"):
        parts.append("外部计数器寄存器的大小 32 = 位")
    elif _same(_v, "8 bits"):
        parts.append("外部计数器寄存器的大小 32 = 8 位")
    elif _same(_v, "16 bits"):
        parts.append("外部计数器寄存器的大小 32 = 16 位")
    else:
        parts.append("外部计数器寄存器的大小 32 = " + _one(_v))
    # 计数器时钟频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Counter clock frequency (Hz)")
    if _v in (None, ''):
        parts.append("外部计数器的时钟频率 = 90e6")
    else:
        parts.append("外部计数器的时钟频率 = " + _one(_v))
    # 离散步长(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("采样时间，在此采样时间过后模块将再次执行 = 50e-6")
    else:
        parts.append("采样时间，在此采样时间过后模块将再次执行 = " + _one(_v))
    # 极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("电机中可用的极对数 = 8")
    else:
        parts.append("电机中可用的极对数 = " + _one(_v))
    # 最小可探测转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum detectable speed (RPM)")
    if _v in (None, ''):
        parts.append("模块可以检测到的最小转速 = 20")
    else:
        parts.append("模块可以检测到的最小转速 = " + _one(_v))
    # 转速测量间隔：选择量，按文档取值分支
    _v = _get(values, "Speed measurement interval")
    if _v is None:
        parts.append("模块测量转速的时间间隔 每 180 = 度")
    elif _same(_v, "Degrees"):
        parts.append("模块测量转速的时间间隔 每 180 = 度")
    elif _same(_v, "Every 60 Degrees"):
        parts.append("模块测量转速的时间间隔 每 180 = 每 60 度")
    else:
        parts.append("模块测量转速的时间间隔 每 180 = " + _one(_v))
    # 转速单位：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("转子角速度输出的单位 = 弧度/秒")
    elif _same(_v, "Radians/sec"):
        parts.append("转子角速度输出的单位 = 弧度/秒")
    elif _same(_v, "Degrees/sec"):
        parts.append("转子角速度输出的单位 = 度/秒")
    elif _same(_v, "RPM"):
        parts.append("转子角速度输出的单位 = RPM")
    elif _same(_v, "Per unit"):
        parts.append("转子角速度输出的单位 = 标幺")
    else:
        parts.append("转子角速度输出的单位 = " + _one(_v))
    # 转速数据类型：选择量，按文档取值分支
    _v = _get(values, "Speed datatype")
    if _v is None:
        parts.append("转子角速度输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("转子角速度输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("转子角速度输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("转子角速度输出的数据类型 = 定点")
    else:
        parts.append("转子角速度输出的数据类型 = " + _one(_v))
    # 预期正向霍尔序列：选择量，按文档取值分支
    _v = _get(values, "Expected hall sequence in positive direction")
    if _v is None:
        parts.append("指示正方向的序列 = ABC")
    elif _same(_v, "ABC"):
        parts.append("指示正方向的序列 = ABC")
    elif _same(_v, "CBA"):
        parts.append("指示正方向的序列 = CBA")
    elif _same(_v, "Custom sequence"):
        parts.append("指示正方向的序列 = 自定义序列")
    else:
        parts.append("指示正方向的序列 = " + _one(_v))
    # 序列：要填值或数据，取实例值或占位符
    _v = _get(values, "Sequence")
    if _v in (None, ''):
        parts.append("指示正方向的自定义序列 = [5,4,6,2,3,1]")
    else:
        parts.append("指示正方向的自定义序列 = " + _one(_v))
    # 位置外插阶数：选择量，按文档取值分支
    _v = _get(values, "Order of extrapolation of position")
    if _v is None:
        parts.append("表示位置计算的精度 = 一阶")
    elif _same(_v, "Order"):
        parts.append("表示位置计算的精度 = 一阶")
    elif _same(_v, "2nd Order"):
        parts.append("表示位置计算的精度 = 二阶")
    else:
        parts.append("表示位置计算的精度 = " + _one(_v))
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("角位置输出的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("角位置输出的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("角位置输出的单位 = 度")
    elif _same(_v, "Per unit"):
        parts.append("角位置输出的单位 = 标幺")
    else:
        parts.append("角位置输出的单位 = " + _one(_v))
    # 位置数据类型：选择量，按文档取值分支
    _v = _get(values, "Position datatype")
    if _v is None:
        parts.append("角位置输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("角位置输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("角位置输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("角位置输出的数据类型 = 定点")
    else:
        parts.append("角位置输出的数据类型 = " + _one(_v))

