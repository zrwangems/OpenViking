# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Instrument Control Toolbox/UDP_Receive.md
"""块描述：instrument.system.UDPReceive（Instrument Control Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "instrument.system.UDPReceive"
TITLE = "UDP Receive"
TOOLBOX = "Instrument Control Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Instrument Control Toolbox/UDP_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过 UDP 网络从指定的远程机器接收数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "UDP Receive 模块使用 UDP 协议配置并打开到指定远程地址的接口。配置和初始化在模型执行开始时只进行一次。该模块在模型运行期间以阻塞模式或非阻塞模式获取数据。 此模块没有输入端口。它有一个或两个输出端口，具体取决于您选择阻塞模式还是非阻塞模式。如果选择阻塞模式，该模块有一个输出端口 Data，对应于它接收的数据。如果未选择阻塞模式，该模块有两个输出端口：Data 和 Status。 此模块使用先进先出 (FIFO) 缓冲区来接收数据。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "接收的数据 vector | matrix | array"),
    ("Status", "output", "有新数据可用 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Local address", "Local address", "本地主机名或", "choice", "IP address 0.0.0.0"),
    ("Local port", "Local port", "用于绑定的本地主机端口", "choice", "-1"),
    ("Enable local port sharing", "Enable local port sharing", "允许其他 UDP 套接字绑定到同一本地端口", "toggle", "off"),
    ("Remote address", "Remote address", "远程主机名或地址", "choice", "localhost"),
    ("Remote port", "Remote port", "远程主机端口", "choice", "9090"),
    ("Verify address and port connectivity", "Verify address and port connectivity", "远程机器连接验证 button", "action", None),
    ("Output latest data", "Output latest data", "接收最新数据", "toggle", "off"),
    ("Data size", "Data size", "读取的值的数量", "value", "[1, 1]"),
    ("Source Data type", "Source Data type", "输出数据类型", "value", "uint8"),
    ("ASCII format string", "ASCII format string", "字符串数据的格式", "choice", "%f"),
    ("Terminator", "Terminator", "终止符", "choice", "LF"),
    ("Custom Terminator", "Custom Terminator", "自定义终止符 numeric", "value", None),
    ("Byte order", "Byte order", "字节顺序", "choice", "big-endian"),
    ("Enable blocking mode", "Enable blocking mode", "接收数据时仿真等待", "toggle", "on"),
    ("Timeout", "Timeout", "完成操作所允许的时间", "value", "10"),
    ("Block sample time", "Block sample time", "采样时间", "value", "0.01"),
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
    # Local address：选择量，按文档取值分支
    _v = _get(values, "Local address")
    if _v is None:
        parts.append("本地主机名或 = IP 地址 0.0.0.0")
    elif _same(_v, "IP address 0.0.0.0"):
        parts.append("本地主机名或 = IP 地址 0.0.0.0")
    elif _same(_v, "local host name or IP address"):
        parts.append("本地主机名或 = local host name or IP address")
    else:
        parts.append("本地主机名或 = " + _one(_v))
    # Local port：选择量，按文档取值分支
    _v = _get(values, "Local port")
    if _v is None:
        parts.append("用于绑定的本地主机端口 = -1")
    elif _same(_v, "-1"):
        parts.append("用于绑定的本地主机端口 = -1")
    elif _same(_v, "local host port"):
        parts.append("用于绑定的本地主机端口 = local host port")
    else:
        parts.append("用于绑定的本地主机端口 = " + _one(_v))
    # Enable local port sharing：开关量，if/else 分支
    _v = _get(values, "Enable local port sharing")
    if _v is None:
        parts.append("允许其他 UDP 套接字绑定到同一本地端口 = 关")
    elif _on(_v):
        parts.append("允许其他 UDP 套接字绑定到同一本地端口 = 开")
    else:
        parts.append("允许其他 UDP 套接字绑定到同一本地端口 = 关")
    # Remote address：选择量，按文档取值分支
    _v = _get(values, "Remote address")
    if _v is None:
        parts.append("远程主机名或地址 = localhost")
    elif _same(_v, "localhost"):
        parts.append("远程主机名或地址 = localhost")
    elif _same(_v, "remote host name or IP address"):
        parts.append("远程主机名或地址 = remote host name or IP address")
    else:
        parts.append("远程主机名或地址 = " + _one(_v))
    # Remote port：选择量，按文档取值分支
    _v = _get(values, "Remote port")
    if _v is None:
        parts.append("远程主机端口 = 9090")
    elif _same(_v, "9090"):
        parts.append("远程主机端口 = 9090")
    elif _same(_v, "remote host port"):
        parts.append("远程主机端口 = remote host port")
    else:
        parts.append("远程主机端口 = " + _one(_v))
    # Verify address and port connectivity：按钮型，只有帮助说明
    parts.append("远程机器连接验证")
    # Output latest data：开关量，if/else 分支
    _v = _get(values, "Output latest data")
    if _v is None:
        parts.append("接收最新数据 = 关")
    elif _on(_v):
        parts.append("接收最新数据 = 开")
    else:
        parts.append("接收最新数据 = 关")
    # Data size：要填值或数据，取实例值或占位符
    _v = _get(values, "Data size")
    if _v in (None, ''):
        parts.append("读取的值的数量 = [1, 1]")
    else:
        parts.append("读取的值的数量 = " + _one(_v))
    # Source Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Source Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = uint8")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # ASCII format string：选择量，按文档取值分支
    _v = _get(values, "ASCII format string")
    if _v is None:
        parts.append("字符串数据的格式 = %f")
    elif _same(_v, "%f"):
        parts.append("字符串数据的格式 = %f")
    elif _same(_v, "numeric conversion specifiers"):
        parts.append("字符串数据的格式 = numeric conversion specifiers")
    else:
        parts.append("字符串数据的格式 = " + _one(_v))
    # Terminator：选择量，按文档取值分支
    _v = _get(values, "Terminator")
    if _v is None:
        parts.append("终止符 = LF")
    elif _same(_v, "LF"):
        parts.append("终止符 = LF")
    elif _same(_v, "CR"):
        parts.append("终止符 = CR")
    elif _same(_v, "CR/LF"):
        parts.append("终止符 = CR/LF")
    elif _same(_v, "LF/CR"):
        parts.append("终止符 = LF/CR")
    elif _same(_v, "Custom terminator"):
        parts.append("终止符 = Custom terminator")
    else:
        parts.append("终止符 = " + _one(_v))
    # Custom Terminator：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom Terminator")
    if _v not in (None, ''):
        parts.append("自定义终止符 numeric = " + _one(_v))
    # Byte order：选择量，按文档取值分支
    _v = _get(values, "Byte order")
    if _v is None:
        parts.append("字节顺序 = big-endian")
    elif _same(_v, "big-endian"):
        parts.append("字节顺序 = big-endian")
    elif _same(_v, "little-endian"):
        parts.append("字节顺序 = little-endian")
    else:
        parts.append("字节顺序 = " + _one(_v))
    # Enable blocking mode：开关量，if/else 分支
    _v = _get(values, "Enable blocking mode")
    if _v is None:
        parts.append("接收数据时仿真等待 = 开")
    elif _on(_v):
        parts.append("接收数据时仿真等待 = 开")
    else:
        parts.append("接收数据时仿真等待 = 关")
    # Timeout：要填值或数据，取实例值或占位符
    _v = _get(values, "Timeout")
    if _v in (None, ''):
        parts.append("完成操作所允许的时间 = 10")
    else:
        parts.append("完成操作所允许的时间 = " + _one(_v))
    # Block sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Block sample time")
    if _v in (None, ''):
        parts.append("采样时间 = 0.01")
    else:
        parts.append("采样时间 = " + _one(_v))

