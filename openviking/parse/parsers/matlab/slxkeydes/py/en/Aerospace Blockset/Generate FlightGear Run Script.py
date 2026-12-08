# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Flight Simulator Interfaces/Generate_Run_Script.md
"""块描述：Generate FlightGear Run Script（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Generate FlightGear Run Script"
TITLE = "Generate Run Script"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Flight Simulator Interfaces/Generate_Run_Script.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate FlightGear run script on current platform"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Generate Run Script block generates a customized FlightGear run script on the current platform. To generate the run script, fill in the required information in the Parameters fields, then click Generate Script."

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
    ("Select target architecture", "Select target architecture", "Target platform to run script", "choice", "Default"),
    ("Select FlightGear data flow", "Select FlightGear data flow", "FlightGear data flow", "choice", "Send"),
    ("FlightGear geometry model name", "FlightGear geometry model name", "Folder containing FlightGear geometry HL20", "value", None),
    ("Airport ID", "Airport ID", "ID of supported airport KSFO", "value", None),
    ("Runway ID", "Runway ID", "ID of supported runway 10L", "value", None),
    ("Initial altitude (ft)*", "Initial altitude (ft)*", "Initial aircraft altitude", "choice", "7224"),
    ("Initial heading (deg)*", "Initial heading (deg)*", "Initial aircraft heading", "choice", "113"),
    ("Offset distance (miles)*", "Offset distance (miles)*", "Offset distance", "choice", "4.72"),
    ("Offset azimuth (deg)*", "Offset azimuth (deg)*", "Aircraft offset azimuth", "choice", "0"),
    ("Install FlightGear scenery during simulation (requires Internet connection)", "Install FlightGear scenery during simulation (requires Internet connection)", "Install FlightGear scenery", "toggle", "off"),
    ("Disable FlightGear shader options", "Disable FlightGear shader options", "Disable FlightGear shader", "toggle", "off"),
    ("Destination/Origin IP address", "Destination/Origin IP address", "Network IP address of machine running MATLAB 127.0.0.1", "value", None),
    ("Destination port", "Destination port", "Destination port of FlightGear machine 5502", "value", None),
    ("Origin port", "Origin port", "Origin port of FlightGear machine 5505", "value", None),
    ("Network IP address", "Network IP address", "Network IP address of FlightGear machine 127.0.0.1", "value", None),
    ("Output file name", "Output file name", "Output file runfg.bat", "value", None),
    ("FlightGear base directory", "FlightGear base directory", "FlightGear base directory C:\\Program Files\\FlightGear", "value", None),
    ("Generate Script", "Generate Script", "Generate Script button button", "action", None),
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
    # Select target architecture：选择量，按文档取值分支
    _v = _get(values, "Select target architecture")
    if _v is None:
        parts.append("Target platform to run script = Default")
    elif _same(_v, "Default"):
        parts.append("Target platform to run script = Default")
    elif _same(_v, "Win64"):
        parts.append("Target platform to run script = Win64")
    elif _same(_v, "Linux"):
        parts.append("Target platform to run script = Linux")
    elif _same(_v, "Mac"):
        parts.append("Target platform to run script = Mac")
    else:
        parts.append("Target platform to run script = " + _one(_v))
    # Select FlightGear data flow：选择量，按文档取值分支
    _v = _get(values, "Select FlightGear data flow")
    if _v is None:
        parts.append("FlightGear data flow = Send")
    elif _same(_v, "Send"):
        parts.append("FlightGear data flow = Send")
    elif _same(_v, "Receive"):
        parts.append("FlightGear data flow = Receive")
    elif _same(_v, "Send-Receive"):
        parts.append("FlightGear data flow = Send-Receive")
    else:
        parts.append("FlightGear data flow = " + _one(_v))
    # FlightGear geometry model name：要填值或数据，取实例值或占位符
    _v = _get(values, "FlightGear geometry model name")
    if _v not in (None, ''):
        parts.append("Folder containing FlightGear geometry HL20 = " + _one(_v))
    # Airport ID：要填值或数据，取实例值或占位符
    _v = _get(values, "Airport ID")
    if _v not in (None, ''):
        parts.append("ID of supported airport KSFO = " + _one(_v))
    # Runway ID：要填值或数据，取实例值或占位符
    _v = _get(values, "Runway ID")
    if _v not in (None, ''):
        parts.append("ID of supported runway 10L = " + _one(_v))
    # Initial altitude (ft)*：选择量，按文档取值分支
    _v = _get(values, "Initial altitude (ft)*")
    if _v is None:
        parts.append("Initial aircraft altitude = 7224")
    elif _same(_v, "7224"):
        parts.append("Initial aircraft altitude = 7224")
    elif _same(_v, "numeric"):
        parts.append("Initial aircraft altitude = numeric")
    else:
        parts.append("Initial aircraft altitude = " + _one(_v))
    # Initial heading (deg)*：选择量，按文档取值分支
    _v = _get(values, "Initial heading (deg)*")
    if _v is None:
        parts.append("Initial aircraft heading = 113")
    elif _same(_v, "113"):
        parts.append("Initial aircraft heading = 113")
    elif _same(_v, "numeric"):
        parts.append("Initial aircraft heading = numeric")
    else:
        parts.append("Initial aircraft heading = " + _one(_v))
    # Offset distance (miles)*：选择量，按文档取值分支
    _v = _get(values, "Offset distance (miles)*")
    if _v is None:
        parts.append("Offset distance = 4.72")
    elif _same(_v, "4.72"):
        parts.append("Offset distance = 4.72")
    elif _same(_v, "numeric"):
        parts.append("Offset distance = numeric")
    else:
        parts.append("Offset distance = " + _one(_v))
    # Offset azimuth (deg)*：选择量，按文档取值分支
    _v = _get(values, "Offset azimuth (deg)*")
    if _v is None:
        parts.append("Aircraft offset azimuth = 0")
    elif _same(_v, "0"):
        parts.append("Aircraft offset azimuth = 0")
    elif _same(_v, "numeric"):
        parts.append("Aircraft offset azimuth = numeric")
    else:
        parts.append("Aircraft offset azimuth = " + _one(_v))
    # Install FlightGear scenery during simulation (requires Internet connection)：开关量，if/else 分支
    _v = _get(values, "Install FlightGear scenery during simulation (requires Internet connection)")
    if _v is None:
        parts.append("Install FlightGear scenery = off")
    elif _on(_v):
        parts.append("Install FlightGear scenery = on")
    else:
        parts.append("Install FlightGear scenery = off")
    # Disable FlightGear shader options：开关量，if/else 分支
    _v = _get(values, "Disable FlightGear shader options")
    if _v is None:
        parts.append("Disable FlightGear shader = off")
    elif _on(_v):
        parts.append("Disable FlightGear shader = on")
    else:
        parts.append("Disable FlightGear shader = off")
    # Destination/Origin IP address：要填值或数据，取实例值或占位符
    _v = _get(values, "Destination/Origin IP address")
    if _v not in (None, ''):
        parts.append("Network IP address of machine running MATLAB 127.0.0.1 = " + _one(_v))
    # Destination port：要填值或数据，取实例值或占位符
    _v = _get(values, "Destination port")
    if _v not in (None, ''):
        parts.append("Destination port of FlightGear machine 5502 = " + _one(_v))
    # Origin port：要填值或数据，取实例值或占位符
    _v = _get(values, "Origin port")
    if _v not in (None, ''):
        parts.append("Origin port of FlightGear machine 5505 = " + _one(_v))
    # Network IP address：要填值或数据，取实例值或占位符
    _v = _get(values, "Network IP address")
    if _v not in (None, ''):
        parts.append("Network IP address of FlightGear machine 127.0.0.1 = " + _one(_v))
    # Output file name：要填值或数据，取实例值或占位符
    _v = _get(values, "Output file name")
    if _v not in (None, ''):
        parts.append("Output file runfg.bat = " + _one(_v))
    # FlightGear base directory：要填值或数据，取实例值或占位符
    _v = _get(values, "FlightGear base directory")
    if _v not in (None, ''):
        parts.append("FlightGear base directory C:\\Program Files\\FlightGear = " + _one(_v))
    # Generate Script：按钮型，只有帮助说明
    parts.append("Generate Script button")

