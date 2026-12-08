# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Protection and Diagnostics/Protection_Relay.md
"""块描述：Protection Relay（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Protection Relay"
TITLE = "Protection Relay"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Protection and Diagnostics/Protection_Relay.md",
    "Motor Control Blockset/Protection and Diagnostics/Protection_Relay.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现具有确定最短时间 (DMT) 跳闸特性的保护中继设备"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Protection Relay 模块使用参考限值、反馈和重置输入信号，为硬件和电机实现具有确定最短时间 (DMT) 跳闸特性的保护中继设备。发生故障时，该模块会生成锁存故障信号，您可以用它来保护硬件和电机。您可以使用外部重置信号重置故障锁存。 有关该模块使用的算法的更多详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I max", "input", "电流上限 标量"),
    ("I fb", "input", "反馈环中的实际电流 标量"),
    ("⍵ m max", "input", "超速保护的转子转速限值 标量"),
    ("⍵ m fb", "input", "实际转子转速 标量"),
    ("V max", "input", "过压保护的电压上限 标量"),
    ("V min", "input", "欠压保护的电压下限 标量"),
    ("V fb", "input", "反馈环上的实际电压 标量"),
    ("Reset", "input", "外部重置脉冲 标量"),
    ("y", "output", "锁存的故障信号 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select Protection", "选择保护类型", "保护中继的类型", "choice", "Overcurrent"),
    ("Maximum count input type", "最大计数输入类型", "最大计数的输入方法", "choice", "Specify via dialog"),
    ("Maximum count", "最大计数", "计数器限值", "value", "100"),
    ("Samples for debounce filter", "去抖滤波器采样数", "去抖采样数", "value", "3"),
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
    # 选择保护类型：选择量，按文档取值分支
    _v = _get(values, "Select Protection")
    if _v is None:
        parts.append("保护中继的类型 = 过电流")
    elif _same(_v, "Overcurrent"):
        parts.append("保护中继的类型 = 过电流")
    elif _same(_v, "Overspeed"):
        parts.append("保护中继的类型 = 超速")
    elif _same(_v, "Overvoltage"):
        parts.append("保护中继的类型 = 过压")
    elif _same(_v, "Undervoltage"):
        parts.append("保护中继的类型 = 欠压")
    else:
        parts.append("保护中继的类型 = " + _one(_v))
    # 最大计数输入类型：选择量，按文档取值分支
    _v = _get(values, "Maximum count input type")
    if _v is None:
        parts.append("最大计数的输入方法 = 通过对话框指定")
    elif _same(_v, "Specify via dialog"):
        parts.append("最大计数的输入方法 = 通过对话框指定")
    elif _same(_v, "Input port"):
        parts.append("最大计数的输入方法 = 输入端口")
    else:
        parts.append("最大计数的输入方法 = " + _one(_v))
    # 最大计数：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum count")
    if _v in (None, ''):
        parts.append("计数器限值 = 100")
    else:
        parts.append("计数器限值 = " + _one(_v))
    # 去抖滤波器采样数：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples for debounce filter")
    if _v in (None, ''):
        parts.append("去抖采样数 = 3")
    else:
        parts.append("去抖采样数 = " + _one(_v))

