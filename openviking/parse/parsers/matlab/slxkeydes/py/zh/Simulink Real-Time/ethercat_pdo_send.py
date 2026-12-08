# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Real-Time/EtherCAT/EtherCAT_PDO_Transmit.md
"""块描述：ethercat_pdo_send（Simulink Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ethercat_pdo_send"
TITLE = "EtherCAT PDO Transmit"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Real-Time/EtherCAT/EtherCAT_PDO_Transmit.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将数据发送到由过程数据对象表示的从站设备"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "EtherCAT PDO Transmit 模块将计算得到的数据传输到 EtherCAT® 从站设备中的特定变量。 模块参数对话框包含两个部分：参数和信号信息。 指定 EtherCAT 网络和设备变量名称后： EtherCAT PDO Receive 模块封装会使用所选的信号名称进行更新、模块参数对话框中的信号信息会更新，以反映该设备变量。 注意 如果软件在解析 EtherCAT Init 模块中指定的配置文件时发生错误，此模块会显示错误消息。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("D", "input", "要传输到从站设备的数据 [double]"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Network Device Index", "Network Device Index", "EtherCAT 网络标识符", "choice", "0"),
    ("Signal name", "Signal name", "EtherCAT 设备变量名称 character vector", "value", None),
    ("Signal Offset", "Signal Offset", "信号数据在过程中的位置 Read-only: integer", "value", None),
    ("Signal Type", "Signal Type", "EtherCAT 数据的数据类型 Read-only: character vector", "value", None),
    ("Type Size (bits)", "Type Size (bits)", "EtherCAT 数据类型的大小 Read-only: integer", "value", None),
    ("Signal Dimension", "Signal Dimension", "信号的维度 Read-only: integer", "value", None),
    ("Sample Time", "Sample Time", "此模块的执行速率 Read-only: numeric", "value", None),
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
    # Network Device Index：选择量，按文档取值分支
    _v = _get(values, "Network Device Index")
    if _v is None:
        parts.append("EtherCAT 网络标识符 = 0")
    elif _same(_v, "0"):
        parts.append("EtherCAT 网络标识符 = 0")
    elif _same(_v, "0-15"):
        parts.append("EtherCAT 网络标识符 = 0-15")
    else:
        parts.append("EtherCAT 网络标识符 = " + _one(_v))
    # Signal name：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal name")
    if _v not in (None, ''):
        parts.append("EtherCAT 设备变量名称 character vector = " + _one(_v))
    # Signal Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal Offset")
    if _v not in (None, ''):
        parts.append("信号数据在过程中的位置 Read-only: integer = " + _one(_v))
    # Signal Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal Type")
    if _v not in (None, ''):
        parts.append("EtherCAT 数据的数据类型 Read-only: character vector = " + _one(_v))
    # Type Size (bits)：要填值或数据，取实例值或占位符
    _v = _get(values, "Type Size (bits)")
    if _v not in (None, ''):
        parts.append("EtherCAT 数据类型的大小 Read-only: integer = " + _one(_v))
    # Signal Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal Dimension")
    if _v not in (None, ''):
        parts.append("信号的维度 Read-only: integer = " + _one(_v))
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v not in (None, ''):
        parts.append("此模块的执行速率 Read-only: numeric = " + _one(_v))

