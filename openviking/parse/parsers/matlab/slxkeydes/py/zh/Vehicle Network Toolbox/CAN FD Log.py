# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Network Toolbox/CAN FD Communication/CAN_FD_Log.md
"""块描述：CAN FD Log（Vehicle Network Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CAN FD Log"
TITLE = "CAN FD Log"
TOOLBOX = "Vehicle Network Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Network Toolbox/CAN FD Communication/CAN_FD_Log.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "记录收到的 CAN FD 报文"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CAN FD Log 模块将来自 CAN 网络的 CAN FD 报文或发送到模块输入端口的报文记录到 .mat 文件。您可以将保存的报文加载到 MATLAB® 中以进行进一步分析，或者加载到另一个 Simulink® 模型中。 配置 CAN FD Log 模块以从 Simulink 输入端口进行记录。有关详细信息，请参阅记录和回放 CAN 报文。 CAN FD Log 模块会在指定的文件名后追加当前日期和时间，从而为重复创建唯一的日志文件。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("CAN Msg", "input", "要记录的 CAN FD 报文 CAN_FD_MESSAGE_BUS"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "文件名", "日志文件位置和名称", "choice", "untitled.mat"),
    ("Variable name", "变量名称", "日志文件中 CAN", "choice", "FD messages in log file ans"),
    ("Maximum number of messages to log", "要记录的最大报文数", "限制报文数量", "choice", "10000"),
    ("Log messages from", "记录来自以下位置的报文", "报文来源 CAN FD", "choice", "Bus"),
    ("Device", "设备", "CAN 设备和通道 列表选项", "value", None),
    ("Sample time", "采样时间", "仿真中的模块采样时间", "choice", "0.01"),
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
    # 文件名：选择量，按文档取值分支
    _v = _get(values, "File name")
    if _v is None:
        parts.append("日志文件位置和名称 = untitled.mat")
    elif _same(_v, "untitled.mat"):
        parts.append("日志文件位置和名称 = untitled.mat")
    elif _same(_v, "file name"):
        parts.append("日志文件位置和名称 = 文件名")
    else:
        parts.append("日志文件位置和名称 = " + _one(_v))
    # 变量名称：选择量，按文档取值分支
    _v = _get(values, "Variable name")
    if _v is None:
        parts.append("日志文件中 CAN = FD 报文的变量名称 ans")
    elif _same(_v, "FD messages in log file ans"):
        parts.append("日志文件中 CAN = FD 报文的变量名称 ans")
    elif _same(_v, "variable name"):
        parts.append("日志文件中 CAN = 变量名称")
    else:
        parts.append("日志文件中 CAN = " + _one(_v))
    # 要记录的最大报文数：选择量，按文档取值分支
    _v = _get(values, "Maximum number of messages to log")
    if _v is None:
        parts.append("限制报文数量 = 10000")
    elif _same(_v, "10000"):
        parts.append("限制报文数量 = 10000")
    elif _same(_v, "numeric"):
        parts.append("限制报文数量 = 数值")
    else:
        parts.append("限制报文数量 = " + _one(_v))
    # 记录来自以下位置的报文：选择量，按文档取值分支
    _v = _get(values, "Log messages from")
    if _v is None:
        parts.append("报文来源 CAN FD = Bus")
    elif _same(_v, "Bus"):
        parts.append("报文来源 CAN FD = Bus")
    elif _same(_v, "Input port"):
        parts.append("报文来源 CAN FD = Input port")
    else:
        parts.append("报文来源 CAN FD = " + _one(_v))
    # 设备：要填值或数据，取实例值或占位符
    _v = _get(values, "Device")
    if _v not in (None, ''):
        parts.append("CAN 设备和通道 列表选项 = " + _one(_v))
    # 采样时间：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("仿真中的模块采样时间 = 0.01")
    elif _same(_v, "0.01"):
        parts.append("仿真中的模块采样时间 = 0.01")
    elif _same(_v, "numeric"):
        parts.append("仿真中的模块采样时间 = 数值")
    else:
        parts.append("仿真中的模块采样时间 = " + _one(_v))

