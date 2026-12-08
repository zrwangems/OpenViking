# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Sensors/BME280.md
"""块描述：matlabshared.sensors.simulink.BME280Block（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "matlabshared.sensors.simulink.BME280Block"
TITLE = "BME280"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Sensors/BME280.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure barometric air pressure, relative humidity, and temperature from BME280 sensor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The BME280 block outputs the values of barometric air pressure and relative humidity as measured by the BME280 sensor connected to C2000 board. The block also outputs the temperature as read by the BME280 sensor."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pressure", "output", "Barometric air pressure measured by BME280 sensor scalar"),
    ("Temperature", "output", "Temperature measured by BME280 sensor scalar"),
    ("Humidity", "output", "Relative humidity measured by BME280 sensor scalar"),
    ("Status", "output", "Status of read values 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("I2C module", "I2C module", "Module for communication I2C_A", "value", None),
    ("I2C address", "I2C address", "I2C address of", "choice", "BME280 sensor 0x77"),
    ("Pressure (Pa)", "Pressure (Pa)", "Set output port for reading pressure", "toggle", "on"),
    ("Temperature (℃)", "Temperature (℃)", "Set output port for reading temperature", "toggle", "on"),
    ("Humidity (%)", "Humidity (%)", "Set output port for reading humidity", "toggle", "on"),
    ("Status", "Status", "Set output port for obtaining status of values read", "toggle", "off"),
    ("Filter coefficient", "Filter coefficient", "Filter coefficient for", "choice", "IIR filter 0"),
    ("Stand by time", "Stand by time", "Standby time to read values", "value", "0.5"),
    ("Pressure oversampling factor", "Pressure oversampling factor", "Oversampling factor for the measured pressure value", "choice", "1"),
    ("Humidity oversampling factor", "Humidity oversampling factor", "Oversampling factor for the measured humidity value", "choice", "1"),
    ("Temperature oversampling factor", "Temperature oversampling factor", "Oversampling factor for the measured humidity value", "choice", "1"),
    ("Data type", "Data type", "Output data type for values from", "choice", "BME280 sensor single"),
    ("Sample time", "Sample time", "Time interval to read data", "value", "-1"),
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
        parts.append("Module for communication I2C_A = " + _one(_v))
    # I2C address：选择量，按文档取值分支
    _v = _get(values, "I2C address")
    if _v is None:
        parts.append("I2C address of = BME280 sensor 0x77")
    elif _same(_v, "BME280 sensor 0x77"):
        parts.append("I2C address of = BME280 sensor 0x77")
    elif _same(_v, "0x76"):
        parts.append("I2C address of = 0x76")
    else:
        parts.append("I2C address of = " + _one(_v))
    # Pressure (Pa)：开关量，if/else 分支
    _v = _get(values, "Pressure (Pa)")
    if _v is None:
        parts.append("Set output port for reading pressure = on")
    elif _on(_v):
        parts.append("Set output port for reading pressure = on")
    else:
        parts.append("Set output port for reading pressure = off")
    # Temperature (℃)：开关量，if/else 分支
    _v = _get(values, "Temperature (℃)")
    if _v is None:
        parts.append("Set output port for reading temperature = on")
    elif _on(_v):
        parts.append("Set output port for reading temperature = on")
    else:
        parts.append("Set output port for reading temperature = off")
    # Humidity (%)：开关量，if/else 分支
    _v = _get(values, "Humidity (%)")
    if _v is None:
        parts.append("Set output port for reading humidity = on")
    elif _on(_v):
        parts.append("Set output port for reading humidity = on")
    else:
        parts.append("Set output port for reading humidity = off")
    # Status：开关量，if/else 分支
    _v = _get(values, "Status")
    if _v is None:
        parts.append("Set output port for obtaining status of values read = off")
    elif _on(_v):
        parts.append("Set output port for obtaining status of values read = on")
    else:
        parts.append("Set output port for obtaining status of values read = off")
    # Filter coefficient：选择量，按文档取值分支
    _v = _get(values, "Filter coefficient")
    if _v is None:
        parts.append("Filter coefficient for = IIR filter 0")
    elif _same(_v, "IIR filter 0"):
        parts.append("Filter coefficient for = IIR filter 0")
    elif _same(_v, "2"):
        parts.append("Filter coefficient for = 2")
    elif _same(_v, "4"):
        parts.append("Filter coefficient for = 4")
    elif _same(_v, "8"):
        parts.append("Filter coefficient for = 8")
    elif _same(_v, "16"):
        parts.append("Filter coefficient for = 16")
    else:
        parts.append("Filter coefficient for = " + _one(_v))
    # Stand by time：要填值或数据，取实例值或占位符
    _v = _get(values, "Stand by time")
    if _v in (None, ''):
        parts.append("Standby time to read values = 0.5")
    else:
        parts.append("Standby time to read values = " + _one(_v))
    # Pressure oversampling factor：选择量，按文档取值分支
    _v = _get(values, "Pressure oversampling factor")
    if _v is None:
        parts.append("Oversampling factor for the measured pressure value = 1")
    elif _same(_v, "1"):
        parts.append("Oversampling factor for the measured pressure value = 1")
    elif _same(_v, "2"):
        parts.append("Oversampling factor for the measured pressure value = 2")
    elif _same(_v, "4"):
        parts.append("Oversampling factor for the measured pressure value = 4")
    elif _same(_v, "8"):
        parts.append("Oversampling factor for the measured pressure value = 8")
    elif _same(_v, "16"):
        parts.append("Oversampling factor for the measured pressure value = 16")
    else:
        parts.append("Oversampling factor for the measured pressure value = " + _one(_v))
    # Humidity oversampling factor：选择量，按文档取值分支
    _v = _get(values, "Humidity oversampling factor")
    if _v is None:
        parts.append("Oversampling factor for the measured humidity value = 1")
    elif _same(_v, "1"):
        parts.append("Oversampling factor for the measured humidity value = 1")
    elif _same(_v, "2"):
        parts.append("Oversampling factor for the measured humidity value = 2")
    elif _same(_v, "4"):
        parts.append("Oversampling factor for the measured humidity value = 4")
    elif _same(_v, "8"):
        parts.append("Oversampling factor for the measured humidity value = 8")
    elif _same(_v, "16"):
        parts.append("Oversampling factor for the measured humidity value = 16")
    else:
        parts.append("Oversampling factor for the measured humidity value = " + _one(_v))
    # Temperature oversampling factor：选择量，按文档取值分支
    _v = _get(values, "Temperature oversampling factor")
    if _v is None:
        parts.append("Oversampling factor for the measured humidity value = 1")
    elif _same(_v, "1"):
        parts.append("Oversampling factor for the measured humidity value = 1")
    elif _same(_v, "2"):
        parts.append("Oversampling factor for the measured humidity value = 2")
    elif _same(_v, "4"):
        parts.append("Oversampling factor for the measured humidity value = 4")
    elif _same(_v, "8"):
        parts.append("Oversampling factor for the measured humidity value = 8")
    elif _same(_v, "16"):
        parts.append("Oversampling factor for the measured humidity value = 16")
    else:
        parts.append("Oversampling factor for the measured humidity value = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Output data type for values from = BME280 sensor single")
    elif _same(_v, "BME280 sensor single"):
        parts.append("Output data type for values from = BME280 sensor single")
    elif _same(_v, "double"):
        parts.append("Output data type for values from = double")
    else:
        parts.append("Output data type for values from = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Time interval to read data = -1")
    else:
        parts.append("Time interval to read data = " + _one(_v))

