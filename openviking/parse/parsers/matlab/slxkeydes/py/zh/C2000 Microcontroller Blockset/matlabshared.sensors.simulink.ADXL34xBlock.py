# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Sensors/ADXL34x.md
"""块描述：matlabshared.sensors.simulink.ADXL34xBlock（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.ADXL34xBlock"
TITLE = "ADXL34x"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/ADXL34x.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量 ADXL34x 系列加速度计沿各轴的线性加速度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "ADXL34x Accelerometer 模块读取来自 ADXL34x 系列加速度计（ADXL343、ADXL344、ADXL345 和 ADXL346）的数据，并使用 C2000 板。 您可以使用此模块测量沿 X、Y 和 Z 轴的线性加速度。该模块还提供启用数据就绪中断的选项。 该模块将加速度输出为 1×3 数组。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Acceleration", "output", "ADXL34x 传感器测得的线性加速度 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C module", "I2C module", "用于通信的模块 I2C_A", "value", None),
    ("I2C address", "I2C address", "ADXL34x 传感器的", "choice", "ADXL34x sensor 0x53"),
    ("Data type", "Data type", "ADXL34x 传感器值的输出数据类型", "choice", "ADXL34x sensor single"),
    ("Sample time", "Sample time", "读取数据的时间间隔", "value", "-1"),
    ("Accelerometer range", "Accelerometer range", "测量线性加速度的满量程", "choice", "±4g"),
    ("Accelerometer output data rate", "Accelerometer output data rate", "加速度计数据的采样速率 12.5", "value", "Hz"),
    ("Enable data ready interrupt", "Enable data ready interrupt", "数据就绪时启用中断", "toggle", "off"),
    ("Interrupt generate pin", "Interrupt generate pin", "用于生成数据就绪中断的引脚", "choice", "INT1"),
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
    # I2C module：要填值或数据，取实例值或占位符
    _v = _get(values, "I2C module")
    if _v not in (None, ''):
        parts.append("用于通信的模块 I2C_A = " + _one(_v))
    # I2C address：选择量，按文档取值分支
    _v = _get(values, "I2C address")
    if _v is None:
        parts.append("ADXL34x 传感器的 = I2C 地址 0x53")
    elif _same(_v, "ADXL34x sensor 0x53"):
        parts.append("ADXL34x 传感器的 = I2C 地址 0x53")
    elif _same(_v, "0x1D"):
        parts.append("ADXL34x 传感器的 = 0x1D")
    else:
        parts.append("ADXL34x 传感器的 = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("ADXL34x 传感器值的输出数据类型 = single")
    elif _same(_v, "ADXL34x sensor single"):
        parts.append("ADXL34x 传感器值的输出数据类型 = single")
    elif _same(_v, "double"):
        parts.append("ADXL34x 传感器值的输出数据类型 = double")
    else:
        parts.append("ADXL34x 传感器值的输出数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("读取数据的时间间隔 = -1")
    else:
        parts.append("读取数据的时间间隔 = " + _one(_v))
    # Accelerometer range：选择量，按文档取值分支
    _v = _get(values, "Accelerometer range")
    if _v is None:
        parts.append("测量线性加速度的满量程 = ±4g")
    elif _same(_v, "±4g"):
        parts.append("测量线性加速度的满量程 = ±4g")
    elif _same(_v, "±2g"):
        parts.append("测量线性加速度的满量程 = ±2g")
    elif _same(_v, "±8g"):
        parts.append("测量线性加速度的满量程 = ±8g")
    elif _same(_v, "±16g"):
        parts.append("测量线性加速度的满量程 = ±16g")
    else:
        parts.append("测量线性加速度的满量程 = " + _one(_v))
    # Accelerometer output data rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Accelerometer output data rate")
    if _v in (None, ''):
        parts.append("加速度计数据的采样速率 12.5 = Hz")
    else:
        parts.append("加速度计数据的采样速率 12.5 = " + _one(_v))
    # Enable data ready interrupt：开关量，if/else 分支
    _v = _get(values, "Enable data ready interrupt")
    if _v is None:
        parts.append("数据就绪时启用中断 = 关")
    elif _on(_v):
        parts.append("数据就绪时启用中断 = 开")
    else:
        parts.append("数据就绪时启用中断 = 关")
    # Interrupt generate pin：选择量，按文档取值分支
    _v = _get(values, "Interrupt generate pin")
    if _v is None:
        parts.append("用于生成数据就绪中断的引脚 = INT1")
    elif _same(_v, "INT1"):
        parts.append("用于生成数据就绪中断的引脚 = INT1")
    elif _same(_v, "INT2"):
        parts.append("用于生成数据就绪中断的引脚 = INT2")
    else:
        parts.append("用于生成数据就绪中断的引脚 = " + _one(_v))

