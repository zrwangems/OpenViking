# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Sensor Decoders/Speed_Measurement.md
"""块描述：Speed Measurement（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Speed Measurement"
TITLE = "Speed Measurement"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Sensor Decoders/Speed_Measurement.md",
    "Motor Control Blockset/Sensor Decoders/Speed_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据转子的角位置计算转速"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Speed Measurement 模块通过计算角位置相对于时间的变化，根据转子的角位置计算角速度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("θ", "input", "转子的角位置 标量"),
    ("Ts", "input", "采样时间，在此采样时间过后模块将再次执行 标量"),
    ("⍵", "output", "转子角速度 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Position unit", "位置单位", "角位置的单位", "choice", "Radians"),
    ("Position scaling datatype", "位置换算数据类型", "映射输入位置的范围", "choice", "uint32"),
    ("Speed calculation criteria", "转速计算准则", "转速计算的方法", "choice", "Maximum application speed"),
    ("Discrete step size (s)", "离散步长(秒)", "采样时间，在此采样时间过后模块将再次执行", "value", "100e-6"),
    ("Maximum application speed (RPM)", "最大应用转速(RPM)", "最大可测量转子转速", "value", "1000"),
    ("Speed Resolution (RPM)", "转速分辨率(RPM)", "最小可探测转速", "value", "5e-6"),
    ("Delays for speed calculation (number of samples)", "转速计算的延迟(采样数)", "测量的角位置采样数 299 或", "value", "28"),
    ("Maximum measurable speed (RPM)", "最大可测量转速(RPM)", "最大可测量转速 1000 或 10344.8276 或", "value", "10713.2857"),
    ("Measurable speed resolution (RPM)", "可测量转速分辨率(RPM)", "用于转速计算的最小转速分辨率 4.6566e-07 或", "value", "4.9892e-06"),
    ("Speed unit", "转速单位", "角速度输出的单位", "choice", "RPM"),
    ("Per unit speed (RPM)", "标幺转速(RPM)", "以标幺为单位计算的转速 (RPM) 1000", "value", None),
    ("Speed data type", "转速数据类型", "角速度输出的数据类型", "choice", "single"),
    ("Use input port for Discrete step size", "使用输入端口设置离散步长", "通过输入端口指定采样步长", "toggle", "off"),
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
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("角位置的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("角位置的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("角位置的单位 = 度")
    elif _same(_v, "Per unit"):
        parts.append("角位置的单位 = 标幺")
    else:
        parts.append("角位置的单位 = " + _one(_v))
    # 位置换算数据类型：选择量，按文档取值分支
    _v = _get(values, "Position scaling datatype")
    if _v is None:
        parts.append("映射输入位置的范围 = uint32")
    elif _same(_v, "uint32"):
        parts.append("映射输入位置的范围 = uint32")
    elif _same(_v, "uint16"):
        parts.append("映射输入位置的范围 = uint16")
    elif _same(_v, "uint64"):
        parts.append("映射输入位置的范围 = uint64")
    else:
        parts.append("映射输入位置的范围 = " + _one(_v))
    # 转速计算准则：选择量，按文档取值分支
    _v = _get(values, "Speed calculation criteria")
    if _v is None:
        parts.append("转速计算的方法 = 最大应用转速")
    elif _same(_v, "Maximum application speed"):
        parts.append("转速计算的方法 = 最大应用转速")
    elif _same(_v, "Speed resolution"):
        parts.append("转速计算的方法 = 转速分辨率")
    elif _same(_v, "Time interval for speed calculation"):
        parts.append("转速计算的方法 = 转速计算的时间间隔")
    else:
        parts.append("转速计算的方法 = " + _one(_v))
    # 离散步长(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("采样时间，在此采样时间过后模块将再次执行 = 100e-6")
    else:
        parts.append("采样时间，在此采样时间过后模块将再次执行 = " + _one(_v))
    # 最大应用转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application speed (RPM)")
    if _v in (None, ''):
        parts.append("最大可测量转子转速 = 1000")
    else:
        parts.append("最大可测量转子转速 = " + _one(_v))
    # 转速分辨率(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed Resolution (RPM)")
    if _v in (None, ''):
        parts.append("最小可探测转速 = 5e-6")
    else:
        parts.append("最小可探测转速 = " + _one(_v))
    # 转速计算的延迟(采样数)：要填值或数据，取实例值或占位符
    _v = _get(values, "Delays for speed calculation (number of samples)")
    if _v in (None, ''):
        parts.append("测量的角位置采样数 299 或 = 28")
    else:
        parts.append("测量的角位置采样数 299 或 = " + _one(_v))
    # 最大可测量转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum measurable speed (RPM)")
    if _v in (None, ''):
        parts.append("最大可测量转速 1000 或 10344.8276 或 = 10713.2857")
    else:
        parts.append("最大可测量转速 1000 或 10344.8276 或 = " + _one(_v))
    # 可测量转速分辨率(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurable speed resolution (RPM)")
    if _v in (None, ''):
        parts.append("用于转速计算的最小转速分辨率 4.6566e-07 或 = 4.9892e-06")
    else:
        parts.append("用于转速计算的最小转速分辨率 4.6566e-07 或 = " + _one(_v))
    # 转速单位：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("角速度输出的单位 = RPM")
    elif _same(_v, "RPM"):
        parts.append("角速度输出的单位 = RPM")
    elif _same(_v, "Degrees/Sec"):
        parts.append("角速度输出的单位 = 度/秒")
    elif _same(_v, "Radians/Sec"):
        parts.append("角速度输出的单位 = 弧度/秒")
    elif _same(_v, "Per unit based on maximum measurable speed"):
        parts.append("角速度输出的单位 = 基于最大可测量转速的标幺")
    elif _same(_v, "Per unit based on dialog"):
        parts.append("角速度输出的单位 = 基于对话框的标幺")
    else:
        parts.append("角速度输出的单位 = " + _one(_v))
    # 标幺转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit speed (RPM)")
    if _v not in (None, ''):
        parts.append("以标幺为单位计算的转速 (RPM) 1000 = " + _one(_v))
    # 转速数据类型：选择量，按文档取值分支
    _v = _get(values, "Speed data type")
    if _v is None:
        parts.append("角速度输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("角速度输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("角速度输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("角速度输出的数据类型 = 定点")
    else:
        parts.append("角速度输出的数据类型 = " + _one(_v))
    # 使用输入端口设置离散步长：开关量，if/else 分支
    _v = _get(values, "Use input port for Discrete step size")
    if _v is None:
        parts.append("通过输入端口指定采样步长 = 关")
    elif _on(_v):
        parts.append("通过输入端口指定采样步长 = 开")
    else:
        parts.append("通过输入端口指定采样步长 = 关")

