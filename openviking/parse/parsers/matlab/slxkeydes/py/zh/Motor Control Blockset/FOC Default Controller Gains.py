# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Controllers/FOC_Default_Controller_Gains.md
"""块描述：FOC Default Controller Gains（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FOC Default Controller Gains"
TITLE = "FOC Default Controller Gains"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/FOC_Default_Controller_Gains.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在运行时基于经验方法或最优理论计算基于 FOC 的算法的控制器增益"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "FOC Default Controller Gains 模块基于经验方法或最优理论，为基于磁场定向控制 (FOC) 的算法中使用的 PI 控制器计算控制器增益。 如果选择 Empirical method 选项： 模块通过将控制环近似为低阶线性时不变系统，并应用考虑系统中固定延迟的最优理论来计算控制器增益、模块使用基于 d-q 参考坐标系的电机模型，计算电流控制器、速度控制器和弱磁控制器中使用的 PI 控制器增益。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("R s", "input", "定子电阻 scalar"),
    ("L d", "input", "d 轴电感 scalar"),
    ("L q", "input", "q 轴电感 scalar"),
    ("L m", "input", "励磁电感 scalar"),
    ("L ls", "input", "定子漏电感 scalar"),
    ("L lr", "input", "转子漏电感 scalar"),
    ("J", "input", "电机惯量 scalar"),
    ("T s", "input", "电流控制器采样时间 scalar"),
    ("T sc", "input", "速度控制器采样时间 scalar"),
    ("SlowdownFactor", "input", "减慢系统响应的因子 scalar in the range of [1, 20]"),
    ("I Max", "input", "最大可测峰值中性电流 scalar"),
    ("V dc", "input", "直流母线电压 scalar"),
    ("N base", "input", "电机额定转速 scalar"),
    ("R s", "input", "定子电阻 scalar"),
    ("L d", "input", "d 轴电感 scalar"),
    ("L q", "input", "q 轴电感 scalar"),
    ("J", "input", "电机惯量 scalar"),
    ("p", "input", "电机中可用的极对数 scalar"),
    ("Flux PM", "input", "永磁体磁链峰值 scalar"),
    ("T s", "input", "电流控制器采样时间 scalar"),
    ("T sc", "input", "速度控制器采样时间 scalar"),
    ("CurrLoopDelay", "input", "反馈路径中存在的电流延迟的总时间常数值 scalar"),
    ("SpeedLoopDelay", "input", "反馈路径中存在的速度延迟的总时间常数值 scalar"),
    ("V base", "input", "基准电压 scalar"),
    ("I base", "input", "基准电流 scalar"),
    ("N base", "input", "电机额定转速 scalar"),
    ("PI Gains", "output", "PI 控制器增益 bus"),
    ("Status", "output", "PI 增益计算状态 true | false"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor selection", "Motor selection", "电机类型", "choice", "PMSM"),
    ("Output unit", "Output unit", "模块输出的单位 SI", "choice", "Unit"),
    ("Block Output", "Block Output", "模块的输出 Current controller", "choice", "(d,q-axes)"),
    ("Specify filter and sensor delays", "Specify filter and sensor delays", "启用添加滤波器和传感器延迟", "toggle", "off"),
    ("Current sensor delay (s)", "Current sensor delay (s)", "电流传感器导致的延迟", "value", "50e-6"),
    ("Speed sensor delay (s)", "Speed sensor delay (s)", "速度传感器导致的延迟", "value", "50e-6"),
    ("Speed filter delay (s)", "Speed filter delay (s)", "速度滤波导致的延迟", "value", "0.02"),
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
    # Motor selection：选择量，按文档取值分支
    _v = _get(values, "Motor selection")
    if _v is None:
        parts.append("电机类型 = PMSM")
    elif _same(_v, "PMSM"):
        parts.append("电机类型 = PMSM")
    elif _same(_v, "ACIM"):
        parts.append("电机类型 = ACIM")
    else:
        parts.append("电机类型 = " + _one(_v))
    # Output unit：选择量，按文档取值分支
    _v = _get(values, "Output unit")
    if _v is None:
        parts.append("模块输出的单位 SI = Unit")
    elif _same(_v, "Unit"):
        parts.append("模块输出的单位 SI = Unit")
    elif _same(_v, "Per-Unit"):
        parts.append("模块输出的单位 SI = Per-Unit")
    else:
        parts.append("模块输出的单位 SI = " + _one(_v))
    # Block Output：选择量，按文档取值分支
    _v = _get(values, "Block Output")
    if _v is None:
        parts.append("模块的输出 Current controller = (d,q-axes)")
    elif _same(_v, "(d,q-axes)"):
        parts.append("模块的输出 Current controller = (d,q-axes)")
    elif _same(_v, "Field-weakening controller"):
        parts.append("模块的输出 Current controller = Field-weakening controller")
    elif _same(_v, "Speed controller"):
        parts.append("模块的输出 Current controller = Speed controller")
    else:
        parts.append("模块的输出 Current controller = " + _one(_v))
    # Specify filter and sensor delays：开关量，if/else 分支
    _v = _get(values, "Specify filter and sensor delays")
    if _v is None:
        parts.append("启用添加滤波器和传感器延迟 = 关")
    elif _on(_v):
        parts.append("启用添加滤波器和传感器延迟 = 开")
    else:
        parts.append("启用添加滤波器和传感器延迟 = 关")
    # Current sensor delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current sensor delay (s)")
    if _v in (None, ''):
        parts.append("电流传感器导致的延迟 = 50e-6")
    else:
        parts.append("电流传感器导致的延迟 = " + _one(_v))
    # Speed sensor delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed sensor delay (s)")
    if _v in (None, ''):
        parts.append("速度传感器导致的延迟 = 50e-6")
    else:
        parts.append("速度传感器导致的延迟 = " + _one(_v))
    # Speed filter delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed filter delay (s)")
    if _v in (None, ''):
        parts.append("速度滤波导致的延迟 = 0.02")
    else:
        parts.append("速度滤波导致的延迟 = " + _one(_v))

