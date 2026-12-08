# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Network Toolbox/CAN FD Communication/CAN_FD_Configuration.md
"""块描述：CAN FD Configuration（Vehicle Network Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CAN FD Configuration"
TITLE = "CAN FD Configuration"
TOOLBOX = "Vehicle Network Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Network Toolbox/CAN FD Communication/CAN_FD_Configuration.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "配置指定 CAN FD 设备的参数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CAN FD Configuration 模块配置可用于传输和接收报文的 CAN FD 设备的参数。 在配置其他 CAN FD 模块之前，请先指定 CAN FD 设备的配置。 使用一个 CAN FD Configuration 模块对模型中发送和接收报文的每个设备进行配置。如果使用 CAN FD Receive 或 CAN FD Transmit 模块来接收和发送设备上的报文，则模型会检查对于指定设备是否存在对应的 CAN FD Configuration 模块。"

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
    ("Device", "设备", "CAN 设备和通道 列表选项", "value", None),
    ("Arbitration Bus speed", "仲裁总线速度", "仲裁比特率 数值", "value", None),
    ("Data Bus speed", "数据总线速度", "数据比特率 数值", "value", None),
    ("Bus frequency", "总线频率", "PEAK-System 总线速率 数值", "value", None),
    ("Arbitration/Data bit rate prescaler", "仲裁/数据比特率预分频器", "比特率预分频器 整数", "value", None),
    ("Synchronization jump width", "同步跳转宽度", "允许的最大时间调整量 整数", "value", None),
    ("Time segment 1", "时间段 1", "采样前的时间量子数量 整数", "value", None),
    ("Time segment 2", "时间段 2", "采样后的时间量子数量 整数", "value", None),
    ("Verify bit parameter settings validity", "验证位参数设置的有效性", "检查设置的有效性", "value", None),
    ("Acknowledge mode", "确认模式", "控制 CAN 总线上的通道活动", "choice", "Normal"),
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
    # 设备：要填值或数据，取实例值或占位符
    _v = _get(values, "Device")
    if _v not in (None, ''):
        parts.append("CAN 设备和通道 列表选项 = " + _one(_v))
    # 仲裁总线速度：要填值或数据，取实例值或占位符
    _v = _get(values, "Arbitration Bus speed")
    if _v not in (None, ''):
        parts.append("仲裁比特率 数值 = " + _one(_v))
    # 数据总线速度：要填值或数据，取实例值或占位符
    _v = _get(values, "Data Bus speed")
    if _v not in (None, ''):
        parts.append("数据比特率 数值 = " + _one(_v))
    # 总线频率：要填值或数据，取实例值或占位符
    _v = _get(values, "Bus frequency")
    if _v not in (None, ''):
        parts.append("PEAK-System 总线速率 数值 = " + _one(_v))
    # 仲裁/数据比特率预分频器：要填值或数据，取实例值或占位符
    _v = _get(values, "Arbitration/Data bit rate prescaler")
    if _v not in (None, ''):
        parts.append("比特率预分频器 整数 = " + _one(_v))
    # 同步跳转宽度：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization jump width")
    if _v not in (None, ''):
        parts.append("允许的最大时间调整量 整数 = " + _one(_v))
    # 时间段 1：要填值或数据，取实例值或占位符
    _v = _get(values, "Time segment 1")
    if _v not in (None, ''):
        parts.append("采样前的时间量子数量 整数 = " + _one(_v))
    # 时间段 2：要填值或数据，取实例值或占位符
    _v = _get(values, "Time segment 2")
    if _v not in (None, ''):
        parts.append("采样后的时间量子数量 整数 = " + _one(_v))
    # 验证位参数设置的有效性：要填值或数据，取实例值或占位符
    _v = _get(values, "Verify bit parameter settings validity")
    if _v not in (None, ''):
        parts.append("检查设置的有效性 = " + _one(_v))
    # 确认模式：选择量，按文档取值分支
    _v = _get(values, "Acknowledge mode")
    if _v is None:
        parts.append("控制 CAN 总线上的通道活动 = Normal")
    elif _same(_v, "Normal"):
        parts.append("控制 CAN 总线上的通道活动 = Normal")
    elif _same(_v, "Silent"):
        parts.append("控制 CAN 总线上的通道活动 = Silent")
    else:
        parts.append("控制 CAN 总线上的通道活动 = " + _one(_v))

