# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Instrument Control Toolbox/Query_Instrument.md
"""块描述：queryinstrument（Instrument Control Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "queryinstrument"
TITLE = "Query Instrument"
TOOLBOX = "Instrument Control Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Instrument Control Toolbox/Query_Instrument.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "与 VISA 资源通信"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "VISA 模块与 VISA 资源进行通信。根据配置，可以使用此模块发送或接收数据，以及查询 VISA 资源。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "要发送的数据 vector | matrix | array"),
    ("Data", "output", "接收的数据 vector | matrix | array"),
    ("Status", "output", "仪器状态 1 | 0"),
    ("Instrument error", "output", "来自仪器的错误消息 string"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Block sample time", "Block sample time", "采样之间的时间间隔", "choice", "-1"),
    ("Resource name", "Resource name", "VISA 资源名称 available VISA resources", "value", None),
    ("Vendor", "Vendor", "仪器制造商 Read-only: instrument manufacturer name", "value", None),
    ("Model", "Model", "仪器型号 Read-only: instrument model name", "value", None),
    ("Serial Number", "Serial Number", "与仪器关联的唯一序列号 Read-only: instrument serial number", "value", None),
    ("VISA resource type", "VISA resource type", "要配置的 VISA 资源类型 TCP/IP", "choice", "Socket"),
    ("Board index", "Board index", "要连接到的板索引 positive integer", "value", None),
    ("IP address", "IP address", "要连接到的 IP 地址 IP address", "value", None),
    ("Port number", "Port number", "用于连接的端口号", "value", "4880"),
    ("Device ID", "Device ID", "要连接到的设备 ID positive integer", "value", None),
    ("EOI Mode", "EOI Mode", "EOI 模式", "toggle", "on"),
    ("Byte order", "Byte order", "字节顺序", "choice", "little-endian"),
    ("Read terminator", "Read terminator", "用于读取数据的终止符字符", "choice", "off"),
    ("Write terminator", "Write terminator", "用于写入数据的终止符字符", "choice", "LF"),
    ("Data bits", "Data bits", "表示一个字符数据的位数", "choice", "8"),
    ("Parity", "Parity", "奇偶校验位类型", "choice", "none"),
    ("Stop bits", "Stop bits", "指示字符结束的位模式", "value", "1"),
    ("Flow control", "Flow control", "管理数据传输速率的模式", "choice", "none"),
    ("Baud rate", "Baud rate", "通信速度", "value", "9600"),
    ("Timeout", "Timeout", "完成操作所允许的时间", "choice", "10"),
    ("Instrument identification command", "Instrument identification command", "要发送到仪器的", "choice", "*IDN?"),
    ("Validate and test connection", "Validate and test connection", "VISA 资源连接验证 button", "action", None),
    ("Response", "Response", "仪器查询响应 Read-only: string scalar", "value", None),
    ("Initialization commands", "Initialization commands", "要发送到仪器的", "choice", "*RST;*CLS"),
    ("MATLAB Code", "MATLAB Code", "要发送到仪器的 MATLAB ® 代码 MATLAB code", "value", None),
    ("Instrument error check command", "Instrument error check command", "要发送到仪器的 SCPI 命令", "choice", "SYSTem:ERRor?"),
    ("Upload initialization commands and check instrument error status", "Upload initialization commands and check instrument error status", "初始化及错误检查命令上传 button", "action", None),
    ("Instrument status", "Instrument status", "仪器初始化响应 Read-only: string scalar", "value", None),
    ("SCPI Command", "SCPI Command", "要发送到仪器的 SCPI 命令 SCPI command", "value", None),
    ("Binary command", "Binary command", "要发送到仪器的二进制命令 binary values", "value", None),
    ("Binblock data", "Binblock data", "要发送到仪器的 Binblock 命令 binblock values", "value", None),
    ("Data type", "Data type", "每个值的大小和格式", "value", "uint8"),
    ("Command header", "Command header", "随输入端口数据一起发送的 SCPI 命令标头 SCPI command", "value", None),
    ("Numeric format", "Numeric format", "数值数据的格式 Integer, signed", "value", "(%d)"),
    ("Enter numeric format", "Enter numeric format", "数值数据的自定义格式", "choice", "%2f"),
    ("delimiter", "delimiter", "分隔字符 ,", "value", None),
    ("Determine data size automatically", "Determine data size automatically", "允许模块自动检测数据大小", "toggle", "on"),
    ("Data size", "Data size", "读取的值的数量", "value", "[1,1]"),
    ("Action when error occurs", "Action when error occurs", "仪器出错时要执行的操作", "choice", "Stop simulation"),
    ("Check instrument error", "Check instrument error", "输出错误消息", "toggle", "off"),
    ("Error check command", "Error check command", "要发送到仪器的 SCPI 命令", "choice", "SYSTem:ERRor?"),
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
    # Block sample time：选择量，按文档取值分支
    _v = _get(values, "Block sample time")
    if _v is None:
        parts.append("采样之间的时间间隔 = -1")
    elif _same(_v, "-1"):
        parts.append("采样之间的时间间隔 = -1")
    elif _same(_v, "numeric"):
        parts.append("采样之间的时间间隔 = numeric")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # Resource name：要填值或数据，取实例值或占位符
    _v = _get(values, "Resource name")
    if _v not in (None, ''):
        parts.append("VISA 资源名称 available VISA resources = " + _one(_v))
    # Vendor：要填值或数据，取实例值或占位符
    _v = _get(values, "Vendor")
    if _v not in (None, ''):
        parts.append("仪器制造商 Read-only: instrument manufacturer name = " + _one(_v))
    # Model：要填值或数据，取实例值或占位符
    _v = _get(values, "Model")
    if _v not in (None, ''):
        parts.append("仪器型号 Read-only: instrument model name = " + _one(_v))
    # Serial Number：要填值或数据，取实例值或占位符
    _v = _get(values, "Serial Number")
    if _v not in (None, ''):
        parts.append("与仪器关联的唯一序列号 Read-only: instrument serial number = " + _one(_v))
    # VISA resource type：选择量，按文档取值分支
    _v = _get(values, "VISA resource type")
    if _v is None:
        parts.append("要配置的 VISA 资源类型 TCP/IP = Socket")
    elif _same(_v, "Socket"):
        parts.append("要配置的 VISA 资源类型 TCP/IP = Socket")
    elif _same(_v, "TCP/IP HiSLIP"):
        parts.append("要配置的 VISA 资源类型 TCP/IP = TCP/IP HiSLIP")
    elif _same(_v, "TCP/IP VXI-11"):
        parts.append("要配置的 VISA 资源类型 TCP/IP = TCP/IP VXI-11")
    else:
        parts.append("要配置的 VISA 资源类型 TCP/IP = " + _one(_v))
    # Board index：要填值或数据，取实例值或占位符
    _v = _get(values, "Board index")
    if _v not in (None, ''):
        parts.append("要连接到的板索引 positive integer = " + _one(_v))
    # IP address：要填值或数据，取实例值或占位符
    _v = _get(values, "IP address")
    if _v not in (None, ''):
        parts.append("要连接到的 IP 地址 IP address = " + _one(_v))
    # Port number：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number")
    if _v in (None, ''):
        parts.append("用于连接的端口号 = 4880")
    else:
        parts.append("用于连接的端口号 = " + _one(_v))
    # Device ID：要填值或数据，取实例值或占位符
    _v = _get(values, "Device ID")
    if _v not in (None, ''):
        parts.append("要连接到的设备 ID positive integer = " + _one(_v))
    # EOI Mode：开关量，if/else 分支
    _v = _get(values, "EOI Mode")
    if _v is None:
        parts.append("EOI 模式 = 开")
    elif _on(_v):
        parts.append("EOI 模式 = 开")
    else:
        parts.append("EOI 模式 = 关")
    # Byte order：选择量，按文档取值分支
    _v = _get(values, "Byte order")
    if _v is None:
        parts.append("字节顺序 = little-endian")
    elif _same(_v, "little-endian"):
        parts.append("字节顺序 = little-endian")
    elif _same(_v, "big-endian"):
        parts.append("字节顺序 = big-endian")
    else:
        parts.append("字节顺序 = " + _one(_v))
    # Read terminator：选择量，按文档取值分支
    _v = _get(values, "Read terminator")
    if _v is None:
        parts.append("用于读取数据的终止符字符 = off")
    elif _same(_v, "off"):
        parts.append("用于读取数据的终止符字符 = off")
    elif _same(_v, "LF"):
        parts.append("用于读取数据的终止符字符 = LF")
    elif _same(_v, "CR"):
        parts.append("用于读取数据的终止符字符 = CR")
    elif _same(_v, "CR/LF"):
        parts.append("用于读取数据的终止符字符 = CR/LF")
    elif _same(_v, "0 to 255"):
        parts.append("用于读取数据的终止符字符 = 0 to 255")
    else:
        parts.append("用于读取数据的终止符字符 = " + _one(_v))
    # Write terminator：选择量，按文档取值分支
    _v = _get(values, "Write terminator")
    if _v is None:
        parts.append("用于写入数据的终止符字符 = LF")
    elif _same(_v, "LF"):
        parts.append("用于写入数据的终止符字符 = LF")
    elif _same(_v, "CR"):
        parts.append("用于写入数据的终止符字符 = CR")
    elif _same(_v, "CR/LF"):
        parts.append("用于写入数据的终止符字符 = CR/LF")
    elif _same(_v, "0 to 255"):
        parts.append("用于写入数据的终止符字符 = 0 to 255")
    else:
        parts.append("用于写入数据的终止符字符 = " + _one(_v))
    # Data bits：选择量，按文档取值分支
    _v = _get(values, "Data bits")
    if _v is None:
        parts.append("表示一个字符数据的位数 = 8")
    elif _same(_v, "8"):
        parts.append("表示一个字符数据的位数 = 8")
    elif _same(_v, "5"):
        parts.append("表示一个字符数据的位数 = 5")
    elif _same(_v, "6"):
        parts.append("表示一个字符数据的位数 = 6")
    elif _same(_v, "7"):
        parts.append("表示一个字符数据的位数 = 7")
    else:
        parts.append("表示一个字符数据的位数 = " + _one(_v))
    # Parity：选择量，按文档取值分支
    _v = _get(values, "Parity")
    if _v is None:
        parts.append("奇偶校验位类型 = none")
    elif _same(_v, "none"):
        parts.append("奇偶校验位类型 = none")
    elif _same(_v, "even"):
        parts.append("奇偶校验位类型 = even")
    elif _same(_v, "odd"):
        parts.append("奇偶校验位类型 = odd")
    else:
        parts.append("奇偶校验位类型 = " + _one(_v))
    # Stop bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Stop bits")
    if _v in (None, ''):
        parts.append("指示字符结束的位模式 = 1")
    else:
        parts.append("指示字符结束的位模式 = " + _one(_v))
    # Flow control：选择量，按文档取值分支
    _v = _get(values, "Flow control")
    if _v is None:
        parts.append("管理数据传输速率的模式 = none")
    elif _same(_v, "none"):
        parts.append("管理数据传输速率的模式 = none")
    elif _same(_v, "hardware"):
        parts.append("管理数据传输速率的模式 = hardware")
    elif _same(_v, "software"):
        parts.append("管理数据传输速率的模式 = software")
    else:
        parts.append("管理数据传输速率的模式 = " + _one(_v))
    # Baud rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Baud rate")
    if _v in (None, ''):
        parts.append("通信速度 = 9600")
    else:
        parts.append("通信速度 = " + _one(_v))
    # Timeout：选择量，按文档取值分支
    _v = _get(values, "Timeout")
    if _v is None:
        parts.append("完成操作所允许的时间 = 10")
    elif _same(_v, "10"):
        parts.append("完成操作所允许的时间 = 10")
    elif _same(_v, "numeric"):
        parts.append("完成操作所允许的时间 = numeric")
    else:
        parts.append("完成操作所允许的时间 = " + _one(_v))
    # Instrument identification command：选择量，按文档取值分支
    _v = _get(values, "Instrument identification command")
    if _v is None:
        parts.append("要发送到仪器的 = SCPI 命令 *IDN?")
    elif _same(_v, "*IDN?"):
        parts.append("要发送到仪器的 = SCPI 命令 *IDN?")
    elif _same(_v, "SCPI command"):
        parts.append("要发送到仪器的 = SCPI command")
    else:
        parts.append("要发送到仪器的 = " + _one(_v))
    # Validate and test connection：按钮型，只有帮助说明
    parts.append("VISA 资源连接验证")
    # Response：要填值或数据，取实例值或占位符
    _v = _get(values, "Response")
    if _v not in (None, ''):
        parts.append("仪器查询响应 Read-only: string scalar = " + _one(_v))
    # Initialization commands：选择量，按文档取值分支
    _v = _get(values, "Initialization commands")
    if _v is None:
        parts.append("要发送到仪器的 = SCPI 命令 *RST;*CLS")
    elif _same(_v, "*RST;*CLS"):
        parts.append("要发送到仪器的 = SCPI 命令 *RST;*CLS")
    elif _same(_v, "SCPI command"):
        parts.append("要发送到仪器的 = SCPI command")
    else:
        parts.append("要发送到仪器的 = " + _one(_v))
    # MATLAB Code：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB Code")
    if _v not in (None, ''):
        parts.append("要发送到仪器的 MATLAB ® 代码 MATLAB code = " + _one(_v))
    # Instrument error check command：选择量，按文档取值分支
    _v = _get(values, "Instrument error check command")
    if _v is None:
        parts.append("要发送到仪器的 SCPI 命令 = SYSTem:ERRor?")
    elif _same(_v, "SYSTem:ERRor?"):
        parts.append("要发送到仪器的 SCPI 命令 = SYSTem:ERRor?")
    elif _same(_v, "SCPI command"):
        parts.append("要发送到仪器的 SCPI 命令 = SCPI command")
    else:
        parts.append("要发送到仪器的 SCPI 命令 = " + _one(_v))
    # Upload initialization commands and check instrument error status：按钮型，只有帮助说明
    parts.append("初始化及错误检查命令上传")
    # Instrument status：要填值或数据，取实例值或占位符
    _v = _get(values, "Instrument status")
    if _v not in (None, ''):
        parts.append("仪器初始化响应 Read-only: string scalar = " + _one(_v))
    # SCPI Command：要填值或数据，取实例值或占位符
    _v = _get(values, "SCPI Command")
    if _v not in (None, ''):
        parts.append("要发送到仪器的 SCPI 命令 SCPI command = " + _one(_v))
    # Binary command：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary command")
    if _v not in (None, ''):
        parts.append("要发送到仪器的二进制命令 binary values = " + _one(_v))
    # Binblock data：要填值或数据，取实例值或占位符
    _v = _get(values, "Binblock data")
    if _v not in (None, ''):
        parts.append("要发送到仪器的 Binblock 命令 binblock values = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("每个值的大小和格式 = uint8")
    else:
        parts.append("每个值的大小和格式 = " + _one(_v))
    # Command header：要填值或数据，取实例值或占位符
    _v = _get(values, "Command header")
    if _v not in (None, ''):
        parts.append("随输入端口数据一起发送的 SCPI 命令标头 SCPI command = " + _one(_v))
    # Numeric format：要填值或数据，取实例值或占位符
    _v = _get(values, "Numeric format")
    if _v in (None, ''):
        parts.append("数值数据的格式 Integer, signed = (%d)")
    else:
        parts.append("数值数据的格式 Integer, signed = " + _one(_v))
    # Enter numeric format：选择量，按文档取值分支
    _v = _get(values, "Enter numeric format")
    if _v is None:
        parts.append("数值数据的自定义格式 = %2f")
    elif _same(_v, "%2f"):
        parts.append("数值数据的自定义格式 = %2f")
    elif _same(_v, "numeric formats"):
        parts.append("数值数据的自定义格式 = numeric formats")
    else:
        parts.append("数值数据的自定义格式 = " + _one(_v))
    # delimiter：要填值或数据，取实例值或占位符
    _v = _get(values, "delimiter")
    if _v not in (None, ''):
        parts.append("分隔字符 , = " + _one(_v))
    # Determine data size automatically：开关量，if/else 分支
    _v = _get(values, "Determine data size automatically")
    if _v is None:
        parts.append("允许模块自动检测数据大小 = 开")
    elif _on(_v):
        parts.append("允许模块自动检测数据大小 = 开")
    else:
        parts.append("允许模块自动检测数据大小 = 关")
    # Data size：要填值或数据，取实例值或占位符
    _v = _get(values, "Data size")
    if _v in (None, ''):
        parts.append("读取的值的数量 = [1,1]")
    else:
        parts.append("读取的值的数量 = " + _one(_v))
    # Action when error occurs：选择量，按文档取值分支
    _v = _get(values, "Action when error occurs")
    if _v is None:
        parts.append("仪器出错时要执行的操作 = Stop simulation")
    elif _same(_v, "Stop simulation"):
        parts.append("仪器出错时要执行的操作 = Stop simulation")
    elif _same(_v, "Continue simulation"):
        parts.append("仪器出错时要执行的操作 = Continue simulation")
    else:
        parts.append("仪器出错时要执行的操作 = " + _one(_v))
    # Check instrument error：开关量，if/else 分支
    _v = _get(values, "Check instrument error")
    if _v is None:
        parts.append("输出错误消息 = 关")
    elif _on(_v):
        parts.append("输出错误消息 = 开")
    else:
        parts.append("输出错误消息 = 关")
    # Error check command：选择量，按文档取值分支
    _v = _get(values, "Error check command")
    if _v is None:
        parts.append("要发送到仪器的 SCPI 命令 = SYSTem:ERRor?")
    elif _same(_v, "SYSTem:ERRor?"):
        parts.append("要发送到仪器的 SCPI 命令 = SYSTem:ERRor?")
    elif _same(_v, "SCPI command"):
        parts.append("要发送到仪器的 SCPI 命令 = SCPI command")
    else:
        parts.append("要发送到仪器的 SCPI 命令 = " + _one(_v))

