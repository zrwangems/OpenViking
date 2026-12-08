# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Embedded Coder/Embedded Targets/Host Communication/Serial_Configuration.md
"""块描述：system.SerialConfiguration（Embedded Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "system.SerialConfiguration"
TITLE = "Serial Configuration"
TOOLBOX = "Embedded Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Embedded Coder/Embedded Targets/Host Communication/Serial_Configuration.md",
    "Instrument Control Toolbox/Serial_Configuration.md",
    "C2000 Microcontroller Blockset/Host Communication/Serial_Configuration.md",
    "Motor Control Blockset/Protection and Diagnostics/Host_Serial_Setup.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将各个信号打包成 CAN 消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CAN Pack 模块在仿真期间按指定间隔将信号数据加载到 CAN 消息中。 要使用此模块，必须拥有 Simulink® 软件的许可证。 CAN Pack 模块支持： Simulink 加速模式和快速加速模式。您可以加速 Simulink 模型的执行。有关详细信息，请参阅 Acceleration、模型引用。您的模型可以将其他 Simulink 模型作为模块化组件包含在内。有关详细信息，请参阅 Model References。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "input", "CAN 消息信号输入 single | double | int8 | int16 | int32 | int64 | uint8 | uint16 | uint32 | uint64 | boolean"),
    ("CAN Msg ID", "input", "CAN 消息标识符 single | double | int8 | int16 | int32 | int64 | uint8 | uint16 | uint32 | uint64"),
    ("CAN Msg", "output", "CAN 消息输出 CAN_MESSAGE | CAN_MESSAGE_BUS"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data input as", "Data input as", "选择数据信号 raw", "choice", "data"),
    ("Database file", "Database file", "ARXML 或 CAN 数据库文件 character vector", "value", None),
    ("Message list", "Message list", "CAN 消息列表 array of character vectors", "value", None),
    ("Name", "Name", "CAN 消息名称 CAN", "value", "Msg"),
    ("Identifier type", "Identifier type", "CAN 标识符类型 Standard", "choice", "(11-bit identifier)"),
    ("CAN Identifier", "CAN Identifier", "CAN 消息", "choice", "ID 0"),
    ("Specify CAN identifier from input port", "Specify CAN identifier from input port", "CAN 消息 ID 值", "toggle", "off"),
    ("Length (bytes)", "Length (bytes)", "CAN 消息长度", "choice", "8"),
    ("Remote frame", "Remote frame", "CAN 消息作为远程帧", "toggle", "off"),
    ("Output as bus", "Output as bus", "CAN 消息作为总线", "toggle", "off"),
    ("Add signal", "Add signal", "添加 CAN 信号", "value", None),
    ("Delete signal", "Delete signal", "移除 CAN 信号", "value", None),
    ("Signals", "Signals", "Signals 表 table", "value", None),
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
    # Data input as：选择量，按文档取值分支
    _v = _get(values, "Data input as")
    if _v is None:
        parts.append("选择数据信号 raw = data")
    elif _same(_v, "data"):
        parts.append("选择数据信号 raw = data")
    elif _same(_v, "manually specified signals"):
        parts.append("选择数据信号 raw = manually specified signals")
    elif _same(_v, "CANdb specified signals"):
        parts.append("选择数据信号 raw = CANdb specified signals")
    elif _same(_v, "ARXML specified signals"):
        parts.append("选择数据信号 raw = ARXML specified signals")
    else:
        parts.append("选择数据信号 raw = " + _one(_v))
    # Database file：要填值或数据，取实例值或占位符
    _v = _get(values, "Database file")
    if _v not in (None, ''):
        parts.append("ARXML 或 CAN 数据库文件 character vector = " + _one(_v))
    # Message list：要填值或数据，取实例值或占位符
    _v = _get(values, "Message list")
    if _v not in (None, ''):
        parts.append("CAN 消息列表 array of character vectors = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("CAN 消息名称 CAN = Msg")
    else:
        parts.append("CAN 消息名称 CAN = " + _one(_v))
    # Identifier type：选择量，按文档取值分支
    _v = _get(values, "Identifier type")
    if _v is None:
        parts.append("CAN 标识符类型 Standard = (11-bit identifier)")
    elif _same(_v, "(11-bit identifier)"):
        parts.append("CAN 标识符类型 Standard = (11-bit identifier)")
    elif _same(_v, "Extended (29-bit identifier)"):
        parts.append("CAN 标识符类型 Standard = Extended (29-bit identifier)")
    else:
        parts.append("CAN 标识符类型 Standard = " + _one(_v))
    # CAN Identifier：选择量，按文档取值分支
    _v = _get(values, "CAN Identifier")
    if _v is None:
        parts.append("CAN 消息 = ID 0")
    elif _same(_v, "ID 0"):
        parts.append("CAN 消息 = ID 0")
    elif _same(_v, "0 to 536870911"):
        parts.append("CAN 消息 = 0 to 536870911")
    else:
        parts.append("CAN 消息 = " + _one(_v))
    # Specify CAN identifier from input port：开关量，if/else 分支
    _v = _get(values, "Specify CAN identifier from input port")
    if _v is None:
        parts.append("CAN 消息 ID 值 = 关")
    elif _on(_v):
        parts.append("CAN 消息 ID 值 = 开")
    else:
        parts.append("CAN 消息 ID 值 = 关")
    # Length (bytes)：选择量，按文档取值分支
    _v = _get(values, "Length (bytes)")
    if _v is None:
        parts.append("CAN 消息长度 = 8")
    elif _same(_v, "8"):
        parts.append("CAN 消息长度 = 8")
    elif _same(_v, "0 to 8"):
        parts.append("CAN 消息长度 = 0 to 8")
    else:
        parts.append("CAN 消息长度 = " + _one(_v))
    # Remote frame：开关量，if/else 分支
    _v = _get(values, "Remote frame")
    if _v is None:
        parts.append("CAN 消息作为远程帧 = 关")
    elif _on(_v):
        parts.append("CAN 消息作为远程帧 = 开")
    else:
        parts.append("CAN 消息作为远程帧 = 关")
    # Output as bus：开关量，if/else 分支
    _v = _get(values, "Output as bus")
    if _v is None:
        parts.append("CAN 消息作为总线 = 关")
    elif _on(_v):
        parts.append("CAN 消息作为总线 = 开")
    else:
        parts.append("CAN 消息作为总线 = 关")
    # Add signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Add signal")
    if _v not in (None, ''):
        parts.append("添加 CAN 信号 = " + _one(_v))
    # Delete signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Delete signal")
    if _v not in (None, ''):
        parts.append("移除 CAN 信号 = " + _one(_v))
    # Signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Signals")
    if _v not in (None, ''):
        parts.append("Signals 表 table = " + _one(_v))

