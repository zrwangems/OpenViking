# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Battery/BMS/Protection/Battery_Cell_Contact_Monitoring.md
"""块描述：Battery Cell Contact Monitoring（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Battery Cell Contact Monitoring"
TITLE = "Battery Cell Contact Monitoring"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Battery/BMS/Protection/Battery_Cell_Contact_Monitoring.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "电池单体接触监测"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Battery Cell Contact Monitoring 模块监测电池各单体之间的接触状态。单体接触监测算法对于电池系统的安全性、性能和可靠性至关重要，尤其是在具有许多单体的电池包中。 此模块首先检查并联组件中的单体接触损失症状。如果模块检测到症状，并且该症状持续的时间长于 Qualification time (s) 参数的值，则模块将该症状报告为接触损失错误。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Voltage", "input", "并联组件电压，V vector"),
    ("CellConnectionError", "output", "接触损失错误指示，无单位 vector"),
    ("CellConnectionSymptom", "output", "接触损失症状指示，无单位 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time constant for voltage change smoothing (s)", "Time constant for voltage change smoothing (s)", "电压变化平滑的时间常数", "value", "10"),
    ("Threshold for voltage change detection (dV/dt)", "Threshold for voltage change detection (dV/dt)", "电压变化检测阈值", "value", "5e-4"),
    ("Allowed voltage change peak-to-average ratio", "Allowed voltage change peak-to-average ratio", "允许的电压变化峰值与平均值之比", "value", "0.02"),
    ("Cumulative error threshold", "Cumulative error threshold", "接触损失症状的累积误差阈值", "value", "1e-4"),
    ("Qualification time (s)", "Qualification time (s)", "确认接触损失错误的时间", "value", "20"),
    ("Disqualification time (s)", "Disqualification time (s)", "取消接触损失错误确认的时间", "value", "0"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "1"),
    ("Algorithm data type", "Algorithm data type", "用于选择模块算法数据类型的选项", "choice", "Inherit: auto"),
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
    # Time constant for voltage change smoothing (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for voltage change smoothing (s)")
    if _v in (None, ''):
        parts.append("电压变化平滑的时间常数 = 10")
    else:
        parts.append("电压变化平滑的时间常数 = " + _one(_v))
    # Threshold for voltage change detection (dV/dt)：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for voltage change detection (dV/dt)")
    if _v in (None, ''):
        parts.append("电压变化检测阈值 = 5e-4")
    else:
        parts.append("电压变化检测阈值 = " + _one(_v))
    # Allowed voltage change peak-to-average ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Allowed voltage change peak-to-average ratio")
    if _v in (None, ''):
        parts.append("允许的电压变化峰值与平均值之比 = 0.02")
    else:
        parts.append("允许的电压变化峰值与平均值之比 = " + _one(_v))
    # Cumulative error threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Cumulative error threshold")
    if _v in (None, ''):
        parts.append("接触损失症状的累积误差阈值 = 1e-4")
    else:
        parts.append("接触损失症状的累积误差阈值 = " + _one(_v))
    # Qualification time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Qualification time (s)")
    if _v in (None, ''):
        parts.append("确认接触损失错误的时间 = 20")
    else:
        parts.append("确认接触损失错误的时间 = " + _one(_v))
    # Disqualification time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Disqualification time (s)")
    if _v in (None, ''):
        parts.append("取消接触损失错误确认的时间 = 0")
    else:
        parts.append("取消接触损失错误确认的时间 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = 1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Algorithm data type：选择量，按文档取值分支
    _v = _get(values, "Algorithm data type")
    if _v is None:
        parts.append("用于选择模块算法数据类型的选项 = Inherit: auto")
    elif _same(_v, "Inherit: auto"):
        parts.append("用于选择模块算法数据类型的选项 = Inherit: auto")
    elif _same(_v, "double"):
        parts.append("用于选择模块算法数据类型的选项 = double")
    elif _same(_v, "single"):
        parts.append("用于选择模块算法数据类型的选项 = single")
    else:
        parts.append("用于选择模块算法数据类型的选项 = " + _one(_v))

