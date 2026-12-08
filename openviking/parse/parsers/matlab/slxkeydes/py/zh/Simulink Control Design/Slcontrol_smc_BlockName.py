# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Sliding Mode/Sliding_Mode_Controller_Reaching_Law.md
"""块描述：Slcontrol:smc:BlockName（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Slcontrol:smc:BlockName"
TITLE = "Sliding Mode Controller (Reaching Law)"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Sliding Mode/Sliding_Mode_Controller_Reaching_Law.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于趋近律设计滑模控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sliding Mode Control (SMC) 是一种鲁棒控制策略，可将系统状态轨迹引导至指定滑动面并使其保持在该处。对于需要高精度和高鲁棒性的系统，尤其是在存在扰动和不确定性时，此方法具有优势。一旦系统到达滑动面，SMC 可确保其保持在该路径上，即使系统动力学发生任何外部或内部变化。 Sliding Mode Controller 模块使您能够为以方程 x˙=f(x)+g(x)u 为特征的非线性系统实现 SMC。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "系统状态 vector"),
    ("f(x)", "input", "系统动力学函数 vector"),
    ("g(x)", "input", "输入函数 vector"),
    ("x.ref", "input", "状态参考轨迹 vector"),
    ("x.ref.dot", "input", "状态参考轨迹的导数 vector"),
    ("u", "output", "控制作用 vector"),
    ("s(x)", "output", "滑动变量值 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Task Mode", "Task Mode", "模块运行模式 Regulation", "choice", "Mode"),
    ("Sliding Coefficient Matrix (C)", "Sliding Coefficient Matrix (C)", "滑动系数矩阵", "value", "1"),
    ("Use externally sourced derivative", "Use externally sourced derivative", "从外部指定状态参考的导数", "toggle", "off"),
    ("Output Switching Function", "Output Switching Function", "输出切换函数", "toggle", "off"),
    ("Reaching Law", "Reaching Law", "趋近律 Constant", "choice", "Rate"),
    ("Reaching Rate (Eta)", "Reaching Rate (Eta)", "趋近速率", "value", "0.01"),
    ("Control Gain (K)", "Control Gain (K)", "控制增益", "value", "0.01"),
    ("Power Rate Exponent (Alpha)", "Power Rate Exponent (Alpha)", "幂次趋近律指数", "value", "0.01"),
    ("Select Boundary Layer", "Select Boundary Layer", "边界层函数", "choice", "Sign"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "启用过零检测", "toggle", "off"),
    ("Phi", "Phi", "边界层厚度", "value", "0.01"),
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
    # Task Mode：选择量，按文档取值分支
    _v = _get(values, "Task Mode")
    if _v is None:
        parts.append("模块运行模式 Regulation = Mode")
    elif _same(_v, "Mode"):
        parts.append("模块运行模式 Regulation = Mode")
    elif _same(_v, "Tracking Mode"):
        parts.append("模块运行模式 Regulation = Tracking Mode")
    else:
        parts.append("模块运行模式 Regulation = " + _one(_v))
    # Sliding Coefficient Matrix (C)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sliding Coefficient Matrix (C)")
    if _v in (None, ''):
        parts.append("滑动系数矩阵 = 1")
    else:
        parts.append("滑动系数矩阵 = " + _one(_v))
    # Use externally sourced derivative：开关量，if/else 分支
    _v = _get(values, "Use externally sourced derivative")
    if _v is None:
        parts.append("从外部指定状态参考的导数 = 关")
    elif _on(_v):
        parts.append("从外部指定状态参考的导数 = 开")
    else:
        parts.append("从外部指定状态参考的导数 = 关")
    # Output Switching Function：开关量，if/else 分支
    _v = _get(values, "Output Switching Function")
    if _v is None:
        parts.append("输出切换函数 = 关")
    elif _on(_v):
        parts.append("输出切换函数 = 开")
    else:
        parts.append("输出切换函数 = 关")
    # Reaching Law：选择量，按文档取值分支
    _v = _get(values, "Reaching Law")
    if _v is None:
        parts.append("趋近律 Constant = Rate")
    elif _same(_v, "Rate"):
        parts.append("趋近律 Constant = Rate")
    elif _same(_v, "Exponential"):
        parts.append("趋近律 Constant = Exponential")
    elif _same(_v, "Power Rate"):
        parts.append("趋近律 Constant = Power Rate")
    else:
        parts.append("趋近律 Constant = " + _one(_v))
    # Reaching Rate (Eta)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reaching Rate (Eta)")
    if _v in (None, ''):
        parts.append("趋近速率 = 0.01")
    else:
        parts.append("趋近速率 = " + _one(_v))
    # Control Gain (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control Gain (K)")
    if _v in (None, ''):
        parts.append("控制增益 = 0.01")
    else:
        parts.append("控制增益 = " + _one(_v))
    # Power Rate Exponent (Alpha)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power Rate Exponent (Alpha)")
    if _v in (None, ''):
        parts.append("幂次趋近律指数 = 0.01")
    else:
        parts.append("幂次趋近律指数 = " + _one(_v))
    # Select Boundary Layer：选择量，按文档取值分支
    _v = _get(values, "Select Boundary Layer")
    if _v is None:
        parts.append("边界层函数 = Sign")
    elif _same(_v, "Sign"):
        parts.append("边界层函数 = Sign")
    elif _same(_v, "Relay"):
        parts.append("边界层函数 = Relay")
    elif _same(_v, "Hyperbolic Tangent"):
        parts.append("边界层函数 = Hyperbolic Tangent")
    elif _same(_v, "Saturation"):
        parts.append("边界层函数 = Saturation")
    else:
        parts.append("边界层函数 = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 关")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # Phi：要填值或数据，取实例值或占位符
    _v = _get(values, "Phi")
    if _v in (None, ''):
        parts.append("边界层厚度 = 0.01")
    else:
        parts.append("边界层厚度 = " + _one(_v))

