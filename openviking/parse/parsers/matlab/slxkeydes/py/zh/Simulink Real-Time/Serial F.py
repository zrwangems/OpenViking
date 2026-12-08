# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Real-Time/RS232/Mainboard/Legacy_Serial_F.md
"""块描述：Serial F（Simulink Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Serial F"
TITLE = "Legacy Serial F"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Real-Time/RS232/Mainboard/Legacy_Serial_F.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过主板底板串口使用 FIFO 发送和接收数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Send/Receive FIFO 模块配置串行接口以发送和接收字符流和二进制流。它像 Send/Receive 模块一样发送输入数据，但通过先进先出 (FIFO) 输出传播接收到的数据。 包含 Send/Receive FIFO 模块和 FIFO Read 模块的模型提供与 Send/Receive 模块相同的功能。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("XMT", "input", "要发送的数据向量 vector"),
    ("FIFO", "output", "通过串口接收的数据的 FIFO serialfifoptr"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Serial port", "Serial port", "正在访问的端口 Legacy Serial", "choice", "Port 1"),
    ("Baud rate", "Baud rate", "用于传输数据的波特率", "value", "115200"),
    ("Data bits", "Data bits", "每个字符的位数", "choice", "8"),
    ("Stop bits", "Stop bits", "端口的停止位数", "choice", "1"),
    ("Parity", "Parity", "用于校验数据传输的奇偶校验", "choice", "None"),
    ("Enable auto RTS/CTS", "Enable auto RTS/CTS", "启用 RTS/CTS 握手", "toggle", "off"),
    ("Port to modify", "Port to modify", "正在访问的端口", "choice", "1"),
    ("Receive FIFO size", "Receive FIFO size", "FIFO 大小（字节） 1024", "value", None),
    ("Transmit data type", "Transmit data type", "发送器的数据类型 count+32 bit", "choice", "int"),
    ("Sample Time", "Sample Time", "采样时间", "choice", "-1"),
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
    # Serial port：选择量，按文档取值分支
    _v = _get(values, "Serial port")
    if _v is None:
        parts.append("正在访问的端口 Legacy Serial = Port 1")
    elif _same(_v, "Port 1"):
        parts.append("正在访问的端口 Legacy Serial = Port 1")
    elif _same(_v, "Legacy Serial Port 8"):
        parts.append("正在访问的端口 Legacy Serial = Legacy Serial Port 8")
    elif _same(_v, "USB Serial Port 1"):
        parts.append("正在访问的端口 Legacy Serial = USB Serial Port 1")
    elif _same(_v, "USB Serial Port 8"):
        parts.append("正在访问的端口 Legacy Serial = USB Serial Port 8")
    else:
        parts.append("正在访问的端口 Legacy Serial = " + _one(_v))
    # Baud rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Baud rate")
    if _v in (None, ''):
        parts.append("用于传输数据的波特率 = 115200")
    else:
        parts.append("用于传输数据的波特率 = " + _one(_v))
    # Data bits：选择量，按文档取值分支
    _v = _get(values, "Data bits")
    if _v is None:
        parts.append("每个字符的位数 = 8")
    elif _same(_v, "8"):
        parts.append("每个字符的位数 = 8")
    elif _same(_v, "7"):
        parts.append("每个字符的位数 = 7")
    elif _same(_v, "6"):
        parts.append("每个字符的位数 = 6")
    elif _same(_v, "5"):
        parts.append("每个字符的位数 = 5")
    else:
        parts.append("每个字符的位数 = " + _one(_v))
    # Stop bits：选择量，按文档取值分支
    _v = _get(values, "Stop bits")
    if _v is None:
        parts.append("端口的停止位数 = 1")
    elif _same(_v, "1"):
        parts.append("端口的停止位数 = 1")
    elif _same(_v, "2"):
        parts.append("端口的停止位数 = 2")
    else:
        parts.append("端口的停止位数 = " + _one(_v))
    # Parity：选择量，按文档取值分支
    _v = _get(values, "Parity")
    if _v is None:
        parts.append("用于校验数据传输的奇偶校验 = None")
    elif _same(_v, "None"):
        parts.append("用于校验数据传输的奇偶校验 = None")
    elif _same(_v, "Even"):
        parts.append("用于校验数据传输的奇偶校验 = Even")
    elif _same(_v, "Odd"):
        parts.append("用于校验数据传输的奇偶校验 = Odd")
    elif _same(_v, "Mark"):
        parts.append("用于校验数据传输的奇偶校验 = Mark")
    elif _same(_v, "Space"):
        parts.append("用于校验数据传输的奇偶校验 = Space")
    else:
        parts.append("用于校验数据传输的奇偶校验 = " + _one(_v))
    # Enable auto RTS/CTS：开关量，if/else 分支
    _v = _get(values, "Enable auto RTS/CTS")
    if _v is None:
        parts.append("启用 RTS/CTS 握手 = 关")
    elif _on(_v):
        parts.append("启用 RTS/CTS 握手 = 开")
    else:
        parts.append("启用 RTS/CTS 握手 = 关")
    # Port to modify：选择量，按文档取值分支
    _v = _get(values, "Port to modify")
    if _v is None:
        parts.append("正在访问的端口 = 1")
    elif _same(_v, "1"):
        parts.append("正在访问的端口 = 1")
    elif _same(_v, "2"):
        parts.append("正在访问的端口 = 2")
    else:
        parts.append("正在访问的端口 = " + _one(_v))
    # Receive FIFO size：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive FIFO size")
    if _v not in (None, ''):
        parts.append("FIFO 大小（字节） 1024 = " + _one(_v))
    # Transmit data type：选择量，按文档取值分支
    _v = _get(values, "Transmit data type")
    if _v is None:
        parts.append("发送器的数据类型 count+32 bit = int")
    elif _same(_v, "int"):
        parts.append("发送器的数据类型 count+32 bit = int")
    elif _same(_v, "count+32 bit uint"):
        parts.append("发送器的数据类型 count+32 bit = count+32 bit uint")
    elif _same(_v, "count+16 bit int"):
        parts.append("发送器的数据类型 count+32 bit = count+16 bit int")
    elif _same(_v, "count+16 bit uint"):
        parts.append("发送器的数据类型 count+32 bit = count+16 bit uint")
    elif _same(_v, "8 bit int null terminated"):
        parts.append("发送器的数据类型 count+32 bit = 8 bit int null terminated")
    elif _same(_v, "8 bit uint null terminated"):
        parts.append("发送器的数据类型 count+32 bit = 8 bit uint null terminated")
    else:
        parts.append("发送器的数据类型 count+32 bit = " + _one(_v))
    # Sample Time：选择量，按文档取值分支
    _v = _get(values, "Sample Time")
    if _v is None:
        parts.append("采样时间 = -1")
    elif _same(_v, "-1"):
        parts.append("采样时间 = -1")
    elif _same(_v, "numeric"):
        parts.append("采样时间 = numeric")
    else:
        parts.append("采样时间 = " + _one(_v))

