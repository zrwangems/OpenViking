# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Sensors/BME280.md
"""块描述：matlabshared.sensors.simulink.BME280Block（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.BME280Block"
TITLE = "BME280"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/BME280.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量 BME280 传感器的大气压、相对湿度和温度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "BME280 模块输出由连接到 C2000 板的 BME280 传感器测得的大气压和相对湿度值。该模块还输出 BME280 传感器读取的温度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pressure", "output", "BME280 传感器测得的大气压 scalar"),
    ("Temperature", "output", "BME280 传感器测得的温度 scalar"),
    ("Humidity", "output", "BME280 传感器测得的相对湿度 scalar"),
    ("Status", "output", "读取值的状态 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C module", "I2C module", "用于通信的模块 I2C_A", "value", None),
    ("I2C address", "I2C address", "BME280 传感器的", "choice", "BME280 sensor 0x77"),
    ("Pressure (Pa)", "Pressure (Pa)", "设置用于读取压力的输出端口", "toggle", "on"),
    ("Temperature (℃)", "Temperature (℃)", "设置用于读取温度的输出端口", "toggle", "on"),
    ("Humidity (%)", "Humidity (%)", "设置用于读取湿度的输出端口", "toggle", "on"),
    ("Status", "Status", "设置用于获取读取值状态的输出端口", "toggle", "off"),
    ("Filter coefficient", "Filter coefficient", "IIR 滤波器的滤波器系数", "choice", "IIR filter 0"),
    ("Stand by time", "Stand by time", "读取值的待机时间", "value", "0.5"),
    ("Pressure oversampling factor", "Pressure oversampling factor", "测得压力值的过采样因子", "choice", "1"),
    ("Humidity oversampling factor", "Humidity oversampling factor", "测得湿度值的过采样因子", "choice", "1"),
    ("Temperature oversampling factor", "Temperature oversampling factor", "测得湿度值的过采样因子", "choice", "1"),
    ("Data type", "Data type", "来自", "choice", "BME280 sensor single"),
    ("Sample time", "Sample time", "读取数据的时间间隔", "value", "-1"),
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
        parts.append("BME280 传感器的 = I2C 地址 0x77")
    elif _same(_v, "BME280 sensor 0x77"):
        parts.append("BME280 传感器的 = I2C 地址 0x77")
    elif _same(_v, "0x76"):
        parts.append("BME280 传感器的 = 0x76")
    else:
        parts.append("BME280 传感器的 = " + _one(_v))
    # Pressure (Pa)：开关量，if/else 分支
    _v = _get(values, "Pressure (Pa)")
    if _v is None:
        parts.append("设置用于读取压力的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取压力的输出端口 = 开")
    else:
        parts.append("设置用于读取压力的输出端口 = 关")
    # Temperature (℃)：开关量，if/else 分支
    _v = _get(values, "Temperature (℃)")
    if _v is None:
        parts.append("设置用于读取温度的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取温度的输出端口 = 开")
    else:
        parts.append("设置用于读取温度的输出端口 = 关")
    # Humidity (%)：开关量，if/else 分支
    _v = _get(values, "Humidity (%)")
    if _v is None:
        parts.append("设置用于读取湿度的输出端口 = 开")
    elif _on(_v):
        parts.append("设置用于读取湿度的输出端口 = 开")
    else:
        parts.append("设置用于读取湿度的输出端口 = 关")
    # Status：开关量，if/else 分支
    _v = _get(values, "Status")
    if _v is None:
        parts.append("设置用于获取读取值状态的输出端口 = 关")
    elif _on(_v):
        parts.append("设置用于获取读取值状态的输出端口 = 开")
    else:
        parts.append("设置用于获取读取值状态的输出端口 = 关")
    # Filter coefficient：选择量，按文档取值分支
    _v = _get(values, "Filter coefficient")
    if _v is None:
        parts.append("IIR 滤波器的滤波器系数 = 0")
    elif _same(_v, "IIR filter 0"):
        parts.append("IIR 滤波器的滤波器系数 = 0")
    elif _same(_v, "2"):
        parts.append("IIR 滤波器的滤波器系数 = 2")
    elif _same(_v, "4"):
        parts.append("IIR 滤波器的滤波器系数 = 4")
    elif _same(_v, "8"):
        parts.append("IIR 滤波器的滤波器系数 = 8")
    elif _same(_v, "16"):
        parts.append("IIR 滤波器的滤波器系数 = 16")
    else:
        parts.append("IIR 滤波器的滤波器系数 = " + _one(_v))
    # Stand by time：要填值或数据，取实例值或占位符
    _v = _get(values, "Stand by time")
    if _v in (None, ''):
        parts.append("读取值的待机时间 = 0.5")
    else:
        parts.append("读取值的待机时间 = " + _one(_v))
    # Pressure oversampling factor：选择量，按文档取值分支
    _v = _get(values, "Pressure oversampling factor")
    if _v is None:
        parts.append("测得压力值的过采样因子 = 1")
    elif _same(_v, "1"):
        parts.append("测得压力值的过采样因子 = 1")
    elif _same(_v, "2"):
        parts.append("测得压力值的过采样因子 = 2")
    elif _same(_v, "4"):
        parts.append("测得压力值的过采样因子 = 4")
    elif _same(_v, "8"):
        parts.append("测得压力值的过采样因子 = 8")
    elif _same(_v, "16"):
        parts.append("测得压力值的过采样因子 = 16")
    else:
        parts.append("测得压力值的过采样因子 = " + _one(_v))
    # Humidity oversampling factor：选择量，按文档取值分支
    _v = _get(values, "Humidity oversampling factor")
    if _v is None:
        parts.append("测得湿度值的过采样因子 = 1")
    elif _same(_v, "1"):
        parts.append("测得湿度值的过采样因子 = 1")
    elif _same(_v, "2"):
        parts.append("测得湿度值的过采样因子 = 2")
    elif _same(_v, "4"):
        parts.append("测得湿度值的过采样因子 = 4")
    elif _same(_v, "8"):
        parts.append("测得湿度值的过采样因子 = 8")
    elif _same(_v, "16"):
        parts.append("测得湿度值的过采样因子 = 16")
    else:
        parts.append("测得湿度值的过采样因子 = " + _one(_v))
    # Temperature oversampling factor：选择量，按文档取值分支
    _v = _get(values, "Temperature oversampling factor")
    if _v is None:
        parts.append("测得湿度值的过采样因子 = 1")
    elif _same(_v, "1"):
        parts.append("测得湿度值的过采样因子 = 1")
    elif _same(_v, "2"):
        parts.append("测得湿度值的过采样因子 = 2")
    elif _same(_v, "4"):
        parts.append("测得湿度值的过采样因子 = 4")
    elif _same(_v, "8"):
        parts.append("测得湿度值的过采样因子 = 8")
    elif _same(_v, "16"):
        parts.append("测得湿度值的过采样因子 = 16")
    else:
        parts.append("测得湿度值的过采样因子 = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("来自 = BME280 传感器的值的输出数据类型 single")
    elif _same(_v, "BME280 sensor single"):
        parts.append("来自 = BME280 传感器的值的输出数据类型 single")
    elif _same(_v, "double"):
        parts.append("来自 = double")
    else:
        parts.append("来自 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("读取数据的时间间隔 = -1")
    else:
        parts.append("读取数据的时间间隔 = " + _one(_v))

