# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Adaptive Control/Active_Disturbance_Rejection_Control.md
"""块描述：Active Disturbance Rejection Control (ADRC)（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Active Disturbance Rejection Control (ADRC)"
TITLE = "Active Disturbance Rejection Control"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Adaptive Control/Active_Disturbance_Rejection_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为具有未知动态特性和扰动的被控对象设计控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Active Disturbance Rejection Control 模块，您可以为具有未知动态特性以及内外部扰动的被控对象设计自抗扰控制 (ADRC)。ADRC 是一种无模型控制方法，它只需逼近被控对象动态特性，即可设计提供稳健抗扰性能的控制器。 该模块使用已知系统动态特性的一阶或二阶模型逼近以及建模为被控对象的扩张状态的未知动态特性和扰动。通常，您可以根据工作范围内被控对象的开环阶跃响应来确定此阶数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("r", "input", "参考信号 标量"),
    ("y", "input", "被控对象输出 标量"),
    ("u", "output", "控制输入 标量"),
    ("xhat", "output", "估计的扩张状态 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time domain", "时域", "控制器时域", "choice", "discrete-time"),
    ("Sample time", "采样时间", "控制器采样时间", "value", "0.01"),
    ("Model type", "模型类型", "被控对象阶数类型", "choice", "first-order"),
    ("Critical gain", "临界增益", "临界增益", "value", "1"),
    ("Controller bandwidth (rad/sec)", "控制器带宽(弧度/秒)", "控制器带宽", "value", "1"),
    ("Observer bandwidth (rad/sec)", "观测器带宽(弧度/秒)", "观测器带宽", "value", "10"),
    ("Initial conditions", "初始条件", "扩张状态观测器的初始状态值", "value", "0"),
    ("Limit output (u)", "限制输出(u)", "将模块输出限制到指定的饱和界限", "toggle", "off"),
    ("Upper limit", "上限", "模块输出的饱和上限", "value", "inf"),
    ("Lower limit", "下限", "模块输出的饱和下限", "value", "–inf"),
    ("Estimated extended states (xhat)", "估计的扩张状态(xhat)", "从观测器输出估计的状态", "toggle", "off"),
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
    # 时域：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("控制器时域 = 离散时间")
    elif _same(_v, "discrete-time"):
        parts.append("控制器时域 = 离散时间")
    elif _same(_v, "continuous-time"):
        parts.append("控制器时域 = 连续时间")
    else:
        parts.append("控制器时域 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("控制器采样时间 = 0.01")
    else:
        parts.append("控制器采样时间 = " + _one(_v))
    # 模型类型：选择量，按文档取值分支
    _v = _get(values, "Model type")
    if _v is None:
        parts.append("被控对象阶数类型 = 一阶")
    elif _same(_v, "first-order"):
        parts.append("被控对象阶数类型 = 一阶")
    elif _same(_v, "second-order"):
        parts.append("被控对象阶数类型 = 二阶")
    else:
        parts.append("被控对象阶数类型 = " + _one(_v))
    # 临界增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Critical gain")
    if _v in (None, ''):
        parts.append("临界增益 = 1")
    else:
        parts.append("临界增益 = " + _one(_v))
    # 控制器带宽(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller bandwidth (rad/sec)")
    if _v in (None, ''):
        parts.append("控制器带宽 = 1")
    else:
        parts.append("控制器带宽 = " + _one(_v))
    # 观测器带宽(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Observer bandwidth (rad/sec)")
    if _v in (None, ''):
        parts.append("观测器带宽 = 10")
    else:
        parts.append("观测器带宽 = " + _one(_v))
    # 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("扩张状态观测器的初始状态值 = 0")
    else:
        parts.append("扩张状态观测器的初始状态值 = " + _one(_v))
    # 限制输出(u)：开关量，if/else 分支
    _v = _get(values, "Limit output (u)")
    if _v is None:
        parts.append("将模块输出限制到指定的饱和界限 = 关")
    elif _on(_v):
        parts.append("将模块输出限制到指定的饱和界限 = 开")
    else:
        parts.append("将模块输出限制到指定的饱和界限 = 关")
    # 上限：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit")
    if _v in (None, ''):
        parts.append("模块输出的饱和上限 = inf")
    else:
        parts.append("模块输出的饱和上限 = " + _one(_v))
    # 下限：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit")
    if _v in (None, ''):
        parts.append("模块输出的饱和下限 = –inf")
    else:
        parts.append("模块输出的饱和下限 = " + _one(_v))
    # 估计的扩张状态(xhat)：开关量，if/else 分支
    _v = _get(values, "Estimated extended states (xhat)")
    if _v is None:
        parts.append("从观测器输出估计的状态 = 关")
    elif _on(_v):
        parts.append("从观测器输出估计的状态 = 开")
    else:
        parts.append("从观测器输出估计的状态 = 关")

