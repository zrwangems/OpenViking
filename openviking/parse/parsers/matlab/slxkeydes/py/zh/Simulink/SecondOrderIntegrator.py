# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Continuous/Integrator_Second_Order.md
"""块描述：SecondOrderIntegrator（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SecondOrderIntegrator"
TITLE = "Integrator, Second-Order"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Continuous/Integrator_Second_Order.md",
    "Simulink/Continuous/Integrator_Second_Order_Limited.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "输入信号的二阶积分"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Second-Order Integrator 模块和 Second-Order Integrator Limited 模块用来求解器二阶初始值问题： d2xdt2=u,dxdt|t=0=dxo,x|t=0=xo, 其中 u 是系统的输入信号。因此，此模块是一个动态系统，它具有两个连续状态：x 和 dx/dt。 注意 这两个状态存在一种数学关系，即，dx/dt 是 x 的导数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "输入信号 u 标量 | 向量 | 矩阵"),
    ("x0", "input", "初始条件 x0 标量 | 向量 | 矩阵"),
    ("dx0", "input", "初始条件 dx0 标量 | 向量 | 矩阵"),
    ("External Reset", "input", "将状态重置为初始条件的信号 标量 | 向量 | 矩阵"),
    ("x", "output", "输出信号 x 标量 | 向量 | 矩阵"),
    ("dx", "output", "输出信号 dx 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("过零检测",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial condition source x", "x 初始条件来源", "状态 x 的初始条件来源", "choice", "internal"),
    ("Initial condition x", "x 初始条件", "状态 x 的初始条件", "value", "0.0"),
    ("Limit x", "x 限制", "状态 x 的范围值", "toggle", "off"),
    ("Upper limit x", "x 上限", "状态 x 的上限", "value", "1"),
    ("Lower limit x", "x 下限", "状态 x 的下限", "value", "0"),
    ("Wrap x", "绕回 x", "启用 x 的绕回", "toggle", "off"),
    ("Wrapped upper value x", "x 绕回上限值", "绕回 x 的上限值", "value", "pi"),
    ("Wrapped lower value x", "x 绕回下限值", "绕回 x 的下限值", "value", "-pi"),
    ("Absolute tolerance x", "x 绝对容差", "用于计算状态 x 的绝对容差", "value", "auto"),
    ("State name x", "x 状态名称", "状态 x 的名称", "value", "''"),
    ("Initial condition source dx/dt", "dx/dt 初始条件来源", "状态 dx/dt 的初始条件来源", "choice", "internal"),
    ("Initial condition dx/dt", "dx/dt 初始条件", "状态 dx/dt 的初始条件", "value", "0.0"),
    ("Limit dx/dt", "dx/dt 限制", "状态 dx/dt 的范围值", "toggle", "off"),
    ("Upper limit dx/dt", "dx/dt 上限", "状态 dx/dt 的上限", "value", "inf"),
    ("Lower limit dx/dt", "dx/dt 下限", "状态 dx/dt 的下限", "value", "-inf"),
    ("Absolute tolerance dx/dt", "dx/dt 绝对容差", "用于计算状态 dx/dt 的绝对容差", "value", "auto"),
    ("State name dx/dt", "dx/dt 状态名称", "状态 dx/dt 的名称", "value", "' '"),
    ("External reset", "外部重置", "将状态重置为其初始条件", "choice", "none"),
    ("Enable zero-crossing detection", "启用过零检测", "启用过零检测", "toggle", "on"),
    ("Reinitialize dx/dt when x reaches saturation", "当 x 达到饱和时重新初始化 dx/dt", "当 x 达到饱和时，重置 dx/dt", "toggle", "off"),
    ("Ignore state limits and the reset for linearization", "忽略状态限制和重置以便于线性化", "忽略状态限制和外部重置以进行线性化", "toggle", "off"),
    ("Show output", "显示输出", "要显示的输出端口", "choice", "both"),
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
    # x 初始条件来源：选择量，按文档取值分支
    _v = _get(values, "Initial condition source x")
    if _v is None:
        parts.append("状态 x 的初始条件来源 = 内部")
    elif _same(_v, "internal"):
        parts.append("状态 x 的初始条件来源 = 内部")
    elif _same(_v, "external"):
        parts.append("状态 x 的初始条件来源 = 外部")
    else:
        parts.append("状态 x 的初始条件来源 = " + _one(_v))
    # x 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition x")
    if _v in (None, ''):
        parts.append("状态 x 的初始条件 = 0.0")
    else:
        parts.append("状态 x 的初始条件 = " + _one(_v))
    # x 限制：开关量，if/else 分支
    _v = _get(values, "Limit x")
    if _v is None:
        parts.append("状态 x 的范围值 = 关")
    elif _on(_v):
        parts.append("状态 x 的范围值 = 开")
    else:
        parts.append("状态 x 的范围值 = 关")
    # x 上限：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit x")
    if _v in (None, ''):
        parts.append("状态 x 的上限 = 1")
    else:
        parts.append("状态 x 的上限 = " + _one(_v))
    # x 下限：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit x")
    if _v in (None, ''):
        parts.append("状态 x 的下限 = 0")
    else:
        parts.append("状态 x 的下限 = " + _one(_v))
    # 绕回 x：开关量，if/else 分支
    _v = _get(values, "Wrap x")
    if _v is None:
        parts.append("启用 x 的绕回 = 关")
    elif _on(_v):
        parts.append("启用 x 的绕回 = 开")
    else:
        parts.append("启用 x 的绕回 = 关")
    # x 绕回上限值：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped upper value x")
    if _v in (None, ''):
        parts.append("绕回 x 的上限值 = pi")
    else:
        parts.append("绕回 x 的上限值 = " + _one(_v))
    # x 绕回下限值：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped lower value x")
    if _v in (None, ''):
        parts.append("绕回 x 的下限值 = -pi")
    else:
        parts.append("绕回 x 的下限值 = " + _one(_v))
    # x 绝对容差：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance x")
    if _v in (None, ''):
        parts.append("用于计算状态 x 的绝对容差 = auto")
    else:
        parts.append("用于计算状态 x 的绝对容差 = " + _one(_v))
    # x 状态名称：要填值或数据，取实例值或占位符
    _v = _get(values, "State name x")
    if _v in (None, ''):
        parts.append("状态 x 的名称 = ''")
    else:
        parts.append("状态 x 的名称 = " + _one(_v))
    # dx/dt 初始条件来源：选择量，按文档取值分支
    _v = _get(values, "Initial condition source dx/dt")
    if _v is None:
        parts.append("状态 dx/dt 的初始条件来源 = 内部")
    elif _same(_v, "internal"):
        parts.append("状态 dx/dt 的初始条件来源 = 内部")
    elif _same(_v, "external"):
        parts.append("状态 dx/dt 的初始条件来源 = 外部")
    else:
        parts.append("状态 dx/dt 的初始条件来源 = " + _one(_v))
    # dx/dt 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition dx/dt")
    if _v in (None, ''):
        parts.append("状态 dx/dt 的初始条件 = 0.0")
    else:
        parts.append("状态 dx/dt 的初始条件 = " + _one(_v))
    # dx/dt 限制：开关量，if/else 分支
    _v = _get(values, "Limit dx/dt")
    if _v is None:
        parts.append("状态 dx/dt 的范围值 = 关")
    elif _on(_v):
        parts.append("状态 dx/dt 的范围值 = 开")
    else:
        parts.append("状态 dx/dt 的范围值 = 关")
    # dx/dt 上限：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit dx/dt")
    if _v in (None, ''):
        parts.append("状态 dx/dt 的上限 = inf")
    else:
        parts.append("状态 dx/dt 的上限 = " + _one(_v))
    # dx/dt 下限：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit dx/dt")
    if _v in (None, ''):
        parts.append("状态 dx/dt 的下限 = -inf")
    else:
        parts.append("状态 dx/dt 的下限 = " + _one(_v))
    # dx/dt 绝对容差：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance dx/dt")
    if _v in (None, ''):
        parts.append("用于计算状态 dx/dt 的绝对容差 = auto")
    else:
        parts.append("用于计算状态 dx/dt 的绝对容差 = " + _one(_v))
    # dx/dt 状态名称：要填值或数据，取实例值或占位符
    _v = _get(values, "State name dx/dt")
    if _v in (None, ''):
        parts.append("状态 dx/dt 的名称 = ' '")
    else:
        parts.append("状态 dx/dt 的名称 = " + _one(_v))
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("将状态重置为其初始条件 = 无")
    elif _same(_v, "none"):
        parts.append("将状态重置为其初始条件 = 无")
    elif _same(_v, "rising"):
        parts.append("将状态重置为其初始条件 = 上升沿")
    elif _same(_v, "falling"):
        parts.append("将状态重置为其初始条件 = 下降沿")
    elif _same(_v, "either"):
        parts.append("将状态重置为其初始条件 = 任一沿")
    else:
        parts.append("将状态重置为其初始条件 = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 开")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # 当 x 达到饱和时重新初始化 dx/dt：开关量，if/else 分支
    _v = _get(values, "Reinitialize dx/dt when x reaches saturation")
    if _v is None:
        parts.append("当 x 达到饱和时，重置 dx/dt = 关")
    elif _on(_v):
        parts.append("当 x 达到饱和时，重置 dx/dt = 开")
    else:
        parts.append("当 x 达到饱和时，重置 dx/dt = 关")
    # 忽略状态限制和重置以便于线性化：开关量，if/else 分支
    _v = _get(values, "Ignore state limits and the reset for linearization")
    if _v is None:
        parts.append("忽略状态限制和外部重置以进行线性化 = 关")
    elif _on(_v):
        parts.append("忽略状态限制和外部重置以进行线性化 = 开")
    else:
        parts.append("忽略状态限制和外部重置以进行线性化 = 关")
    # 显示输出：选择量，按文档取值分支
    _v = _get(values, "Show output")
    if _v is None:
        parts.append("要显示的输出端口 = 两者")
    elif _same(_v, "both"):
        parts.append("要显示的输出端口 = 两者")
    elif _same(_v, "x"):
        parts.append("要显示的输出端口 = x")
    elif _same(_v, "dxdt"):
        parts.append("要显示的输出端口 = dxdt")
    else:
        parts.append("要显示的输出端口 = " + _one(_v))

