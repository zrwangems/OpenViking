# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/Turbine-Governors/Controller_LCFB1.md
"""块描述：Controller LCFB1（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Controller LCFB1"
TITLE = "Controller LCFB1"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Turbine-Governors/Controller_LCFB1.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于汽轮机-调速器模型的负载控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Controller LCFB1 模块对 LCFB1 型汽轮机负载控制器进行建模。您可以将此负载控制器与任何汽轮机-调速器模型一起使用，例如 Governor Type 1 或 Governor Type 3 模块。 您可以使用 Sample time (-1 for inherited) 参数在该模块的连续实现和离散实现之间切换。要将控制器配置为连续时间，请将 Sample time (-1 for inherited) 属性设置为 0。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("speed_pu", "input", "转速负载 scalar"),
    ("Pmwset", "input", "功率设定点 scalar"),
    ("Pelec", "input", "电功率输入 scalar"),
    ("Pref", "output", "偏置 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Speed reference (pu)", "Speed reference (pu)", "转速参考", "value", "1"),
    ("Initial power reference, P_ref0 (pu)", "Initial power reference, P_ref0 (pu)", "初始功率参考", "value", "0.45"),
    ("Controller deadband (pu)", "Controller deadband (pu)", "控制器死区", "value", "0"),
    ("Maximum error, e_max (pu)", "Maximum error, e_max (pu)", "最大误差", "value", "0.1"),
    ("Frequency bias gain, f_b (pu)", "Frequency bias gain, f_b (pu)", "频率偏置增益", "value", "0"),
    ("Proportional gain, K_p (pu)", "Proportional gain, K_p (pu)", "PI 控制的比例增益", "value", "PI control 0"),
    ("Integral gain, K_i (pu/s)", "Integral gain, K_i (pu/s)", "PI 控制的积分增益", "value", "PI control 0.1"),
    ("Power transducer time constant, T_pelec (s)", "Power transducer time constant, T_pelec (s)", "功率传感器的时间常数", "value", "3.5"),
    ("Maximum output, I_rmax (pu)", "Maximum output, I_rmax (pu)", "输出上限", "value", "0.035"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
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
    # Speed reference (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed reference (pu)")
    if _v in (None, ''):
        parts.append("转速参考 = 1")
    else:
        parts.append("转速参考 = " + _one(_v))
    # Initial power reference, P_ref0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial power reference, P_ref0 (pu)")
    if _v in (None, ''):
        parts.append("初始功率参考 = 0.45")
    else:
        parts.append("初始功率参考 = " + _one(_v))
    # Controller deadband (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller deadband (pu)")
    if _v in (None, ''):
        parts.append("控制器死区 = 0")
    else:
        parts.append("控制器死区 = " + _one(_v))
    # Maximum error, e_max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum error, e_max (pu)")
    if _v in (None, ''):
        parts.append("最大误差 = 0.1")
    else:
        parts.append("最大误差 = " + _one(_v))
    # Frequency bias gain, f_b (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency bias gain, f_b (pu)")
    if _v in (None, ''):
        parts.append("频率偏置增益 = 0")
    else:
        parts.append("频率偏置增益 = " + _one(_v))
    # Proportional gain, K_p (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, K_p (pu)")
    if _v in (None, ''):
        parts.append("PI 控制的比例增益 = 0")
    else:
        parts.append("PI 控制的比例增益 = " + _one(_v))
    # Integral gain, K_i (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, K_i (pu/s)")
    if _v in (None, ''):
        parts.append("PI 控制的积分增益 = 0.1")
    else:
        parts.append("PI 控制的积分增益 = " + _one(_v))
    # Power transducer time constant, T_pelec (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power transducer time constant, T_pelec (s)")
    if _v in (None, ''):
        parts.append("功率传感器的时间常数 = 3.5")
    else:
        parts.append("功率传感器的时间常数 = " + _one(_v))
    # Maximum output, I_rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum output, I_rmax (pu)")
    if _v in (None, ''):
        parts.append("输出上限 = 0.035")
    else:
        parts.append("输出上限 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))

