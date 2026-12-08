# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Disturbance Observer/Disturbance_Compensator.md
"""块描述：Disturbance Compensator（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Disturbance Compensator"
TITLE = "Disturbance Compensator"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Disturbance Observer/Disturbance_Compensator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "修改控制动作以补偿未知动态和扰动"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Disturbance Compensator 模块修改标称控制器的控制作用，以抑制并补偿模型中的扰动。为补偿扰动，Disturbance Compensator 模块使用扩展状态观测器估计模型中的总扰动，并返回修改后的控制器作用，您可将其用作被控对象输入。 该模块按如下方式扩展 ESO 的实现。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u0", "input", "标称控制器输入 scalar | vector"),
    ("y", "input", "测量输出 scalar | vector"),
    ("A", "input", "状态矩阵 scalar | vector | matrix"),
    ("Bu", "input", "输入矩阵 scalar | vector | matrix"),
    ("Cm", "input", "输出矩阵 scalar | vector | matrix"),
    ("Bd", "input", "扰动矩阵 scalar | vector | matrix"),
    ("S0", "input", "初始条件 scalar | vector"),
    ("L", "input", "观测器矩阵 scalar | vector | matrix"),
    ("Kd", "input", "补偿增益矩阵 scalar | vector | matrix"),
    ("u", "output", "修改后的控制输入 scalar"),
    ("dhat", "output", "估计的扰动 vector"),
    ("xhat", "output", "估计状态 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time domain", "Time domain", "控制器时域", "choice", "discrete-time"),
    ("LTI state-space variable", "LTI state-space variable", "已知被控对象动态 ss", "choice", "object"),
    ("Use external source for model matrices (A,Bu,Cm)", "Use external source for model matrices (A,Bu,Cm)", "在模块输入端口指定模型矩阵", "toggle", "off"),
    ("Number of states", "Number of states", "模型中的状态数", "value", "1"),
    ("Number of inputs", "Number of inputs", "模型中的输入数", "value", "1"),
    ("Number of outputs", "Number of outputs", "模型中的输出数", "value", "1"),
    ("Specify gain k (such that Bd = k*Bu)", "Specify gain k (such that Bd = k*Bu)", "用于计算扰动输入矩阵的增益值", "value", "1"),
    ("Use external source for matrix Bd", "Use external source for matrix Bd", "在模块输入端口指定扰动矩阵", "toggle", "off"),
    ("Number of disturbances", "Number of disturbances", "模型中的扰动数", "value", "1"),
    ("Initial conditions", "Initial conditions", "扩展状态的初始条件", "value", "0"),
    ("Use external source for initial conditions S0 (x0,d0)", "Use external source for initial conditions S0 (x0,d0)", "在模块输入端口指定初始条件", "toggle", "off"),
    ("Bandwidth (rad/s)", "Bandwidth (rad/s)", "观测器带宽", "value", "1"),
    ("Spacing (rad/s)", "Spacing (rad/s)", "观测器带宽间距", "value", "0.01"),
    ("Use external source for matrix L", "Use external source for matrix L", "在模块输入端口指定观测器矩阵", "toggle", "off"),
    ("Use external source for matrix Kd", "Use external source for matrix Kd", "在模块输入端口指定补偿增益矩阵", "toggle", "off"),
    ("Limit output (u)", "Limit output (u)", "将模块输出限制为指定的饱和限值", "toggle", "off"),
    ("Upper limit", "Upper limit", "模块输出的饱和上限", "value", "inf"),
    ("Lower limit", "Lower limit", "模块输出的饱和下限", "value", "–inf"),
    ("Data type", "Data type", "浮点精度", "choice", "double"),
    ("Time delay", "Time delay", "指定时间延迟", "value", "1"),
    ("Output estimated model states xhat", "Output estimated model states xhat", "在模块输出端口输出估计状态", "toggle", "off"),
    ("Output estimated model states dhat", "Output estimated model states dhat", "在模块输出端口输出估计扰动", "toggle", "off"),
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
    # Time domain：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("控制器时域 = discrete-time")
    elif _same(_v, "discrete-time"):
        parts.append("控制器时域 = discrete-time")
    elif _same(_v, "continuous-time"):
        parts.append("控制器时域 = continuous-time")
    else:
        parts.append("控制器时域 = " + _one(_v))
    # LTI state-space variable：选择量，按文档取值分支
    _v = _get(values, "LTI state-space variable")
    if _v is None:
        parts.append("已知被控对象动态 ss = object")
    elif _same(_v, "object"):
        parts.append("已知被控对象动态 ss = object")
    elif _same(_v, "idss object"):
        parts.append("已知被控对象动态 ss = idss object")
    else:
        parts.append("已知被控对象动态 ss = " + _one(_v))
    # Use external source for model matrices (A,Bu,Cm)：开关量，if/else 分支
    _v = _get(values, "Use external source for model matrices (A,Bu,Cm)")
    if _v is None:
        parts.append("在模块输入端口指定模型矩阵 = 关")
    elif _on(_v):
        parts.append("在模块输入端口指定模型矩阵 = 开")
    else:
        parts.append("在模块输入端口指定模型矩阵 = 关")
    # Number of states：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of states")
    if _v in (None, ''):
        parts.append("模型中的状态数 = 1")
    else:
        parts.append("模型中的状态数 = " + _one(_v))
    # Number of inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("模型中的输入数 = 1")
    else:
        parts.append("模型中的输入数 = " + _one(_v))
    # Number of outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of outputs")
    if _v in (None, ''):
        parts.append("模型中的输出数 = 1")
    else:
        parts.append("模型中的输出数 = " + _one(_v))
    # Specify gain k (such that Bd = k*Bu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify gain k (such that Bd = k*Bu)")
    if _v in (None, ''):
        parts.append("用于计算扰动输入矩阵的增益值 = 1")
    else:
        parts.append("用于计算扰动输入矩阵的增益值 = " + _one(_v))
    # Use external source for matrix Bd：开关量，if/else 分支
    _v = _get(values, "Use external source for matrix Bd")
    if _v is None:
        parts.append("在模块输入端口指定扰动矩阵 = 关")
    elif _on(_v):
        parts.append("在模块输入端口指定扰动矩阵 = 开")
    else:
        parts.append("在模块输入端口指定扰动矩阵 = 关")
    # Number of disturbances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of disturbances")
    if _v in (None, ''):
        parts.append("模型中的扰动数 = 1")
    else:
        parts.append("模型中的扰动数 = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("扩展状态的初始条件 = 0")
    else:
        parts.append("扩展状态的初始条件 = " + _one(_v))
    # Use external source for initial conditions S0 (x0,d0)：开关量，if/else 分支
    _v = _get(values, "Use external source for initial conditions S0 (x0,d0)")
    if _v is None:
        parts.append("在模块输入端口指定初始条件 = 关")
    elif _on(_v):
        parts.append("在模块输入端口指定初始条件 = 开")
    else:
        parts.append("在模块输入端口指定初始条件 = 关")
    # Bandwidth (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth (rad/s)")
    if _v in (None, ''):
        parts.append("观测器带宽 = 1")
    else:
        parts.append("观测器带宽 = " + _one(_v))
    # Spacing (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing (rad/s)")
    if _v in (None, ''):
        parts.append("观测器带宽间距 = 0.01")
    else:
        parts.append("观测器带宽间距 = " + _one(_v))
    # Use external source for matrix L：开关量，if/else 分支
    _v = _get(values, "Use external source for matrix L")
    if _v is None:
        parts.append("在模块输入端口指定观测器矩阵 = 关")
    elif _on(_v):
        parts.append("在模块输入端口指定观测器矩阵 = 开")
    else:
        parts.append("在模块输入端口指定观测器矩阵 = 关")
    # Use external source for matrix Kd：开关量，if/else 分支
    _v = _get(values, "Use external source for matrix Kd")
    if _v is None:
        parts.append("在模块输入端口指定补偿增益矩阵 = 关")
    elif _on(_v):
        parts.append("在模块输入端口指定补偿增益矩阵 = 开")
    else:
        parts.append("在模块输入端口指定补偿增益矩阵 = 关")
    # Limit output (u)：开关量，if/else 分支
    _v = _get(values, "Limit output (u)")
    if _v is None:
        parts.append("将模块输出限制为指定的饱和限值 = 关")
    elif _on(_v):
        parts.append("将模块输出限制为指定的饱和限值 = 开")
    else:
        parts.append("将模块输出限制为指定的饱和限值 = 关")
    # Upper limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit")
    if _v in (None, ''):
        parts.append("模块输出的饱和上限 = inf")
    else:
        parts.append("模块输出的饱和上限 = " + _one(_v))
    # Lower limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit")
    if _v in (None, ''):
        parts.append("模块输出的饱和下限 = –inf")
    else:
        parts.append("模块输出的饱和下限 = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("浮点精度 = double")
    elif _same(_v, "double"):
        parts.append("浮点精度 = double")
    elif _same(_v, "single"):
        parts.append("浮点精度 = single")
    else:
        parts.append("浮点精度 = " + _one(_v))
    # Time delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Time delay")
    if _v in (None, ''):
        parts.append("指定时间延迟 = 1")
    else:
        parts.append("指定时间延迟 = " + _one(_v))
    # Output estimated model states xhat：开关量，if/else 分支
    _v = _get(values, "Output estimated model states xhat")
    if _v is None:
        parts.append("在模块输出端口输出估计状态 = 关")
    elif _on(_v):
        parts.append("在模块输出端口输出估计状态 = 开")
    else:
        parts.append("在模块输出端口输出估计状态 = 关")
    # Output estimated model states dhat：开关量，if/else 分支
    _v = _get(values, "Output estimated model states dhat")
    if _v is None:
        parts.append("在模块输出端口输出估计扰动 = 关")
    elif _on(_v):
        parts.append("在模块输出端口输出估计扰动 = 开")
    else:
        parts.append("在模块输出端口输出估计扰动 = 关")

