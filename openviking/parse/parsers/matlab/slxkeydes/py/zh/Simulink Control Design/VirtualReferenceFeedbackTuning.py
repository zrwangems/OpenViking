# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Autotuning/Virtual_Reference_Feedback_Tuning.md
"""块描述：VirtualReferenceFeedbackTuning（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VirtualReferenceFeedbackTuning"
TITLE = "Virtual Reference Feedback Tuning"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Virtual_Reference_Feedback_Tuning.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于输入输出数据自动整定线性参数化控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "虚拟参考反馈整定（VRFT）是一种直接数据驱动控制技术，允许您基于被控对象输入和输出数据整定线性参数化控制器。您可以使用 Virtual Reference Feedback Tuning 模块实现 VRFT。Virtual Reference Feedback Tuning 模块的主要优点包括：能够执行一次性整定，仅需一次实验；适合整定线性控制律的线性组合，包括 PID 和 FIR；支持在线和离线工作流。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "被控对象输入信号 scalar signal"),
    ("y", "input", "被控对象输出信号 scalar signal"),
    ("start/stop", "input", "整定区间信号 scalar signal"),
    ("θ", "output", "整定后的控制器参数 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time (Ts)", "Sample time (Ts)", "采样时间", "value", "0.1"),
    ("Reference Model", "Reference Model", "参考模型", "choice", "tf(1,[3 1])"),
    ("Weighting Function", "Weighting Function", "加权函数", "choice", "1"),
    ("Controller Structure", "Controller Structure", "控制器结构", "choice", "PID"),
    ("Type", "Type", "PID 控制器类型", "choice", "PI"),
    ("Integrator Method", "Integrator Method", "离散积分方法 Forward", "choice", "Euler"),
    ("FIR Filter Order", "FIR Filter Order", "FIR 滤波器阶数", "value", "2"),
    ("SISO Linear Systems Ci(z)", "SISO Linear Systems Ci(z)", "SISO 线性系统数组", "value", "SISO linear systems （tf([1],[1],0.1);0.1*tf([1],[1 -1],0.1)）"),
    ("Show θ values while tuning", "Show θ values while tuning", "输出整定后的参数值", "toggle", "on"),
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
    # Sample time (Ts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (Ts)")
    if _v in (None, ''):
        parts.append("采样时间 = 0.1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Reference Model：选择量，按文档取值分支
    _v = _get(values, "Reference Model")
    if _v is None:
        parts.append("参考模型 = tf(1,[3 1])")
    elif _same(_v, "tf(1,[3 1])"):
        parts.append("参考模型 = tf(1,[3 1])")
    elif _same(_v, "tf model object"):
        parts.append("参考模型 = tf model object")
    elif _same(_v, "ss model object"):
        parts.append("参考模型 = ss model object")
    elif _same(_v, "zpk model object"):
        parts.append("参考模型 = zpk model object")
    else:
        parts.append("参考模型 = " + _one(_v))
    # Weighting Function：选择量，按文档取值分支
    _v = _get(values, "Weighting Function")
    if _v is None:
        parts.append("加权函数 = 1")
    elif _same(_v, "1"):
        parts.append("加权函数 = 1")
    elif _same(_v, "tf model object"):
        parts.append("加权函数 = tf model object")
    elif _same(_v, "ss model object"):
        parts.append("加权函数 = ss model object")
    elif _same(_v, "zpk model object"):
        parts.append("加权函数 = zpk model object")
    else:
        parts.append("加权函数 = " + _one(_v))
    # Controller Structure：选择量，按文档取值分支
    _v = _get(values, "Controller Structure")
    if _v is None:
        parts.append("控制器结构 = PID")
    elif _same(_v, "PID"):
        parts.append("控制器结构 = PID")
    elif _same(_v, "FIR Filter"):
        parts.append("控制器结构 = FIR Filter")
    elif _same(_v, "Generic Form"):
        parts.append("控制器结构 = Generic Form")
    else:
        parts.append("控制器结构 = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("PID 控制器类型 = PI")
    elif _same(_v, "PI"):
        parts.append("PID 控制器类型 = PI")
    elif _same(_v, "P"):
        parts.append("PID 控制器类型 = P")
    elif _same(_v, "I"):
        parts.append("PID 控制器类型 = I")
    elif _same(_v, "PD"):
        parts.append("PID 控制器类型 = PD")
    elif _same(_v, "PID"):
        parts.append("PID 控制器类型 = PID")
    else:
        parts.append("PID 控制器类型 = " + _one(_v))
    # Integrator Method：选择量，按文档取值分支
    _v = _get(values, "Integrator Method")
    if _v is None:
        parts.append("离散积分方法 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("离散积分方法 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("离散积分方法 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散积分方法 Forward = Trapezoidal")
    else:
        parts.append("离散积分方法 Forward = " + _one(_v))
    # FIR Filter Order：要填值或数据，取实例值或占位符
    _v = _get(values, "FIR Filter Order")
    if _v in (None, ''):
        parts.append("FIR 滤波器阶数 = 2")
    else:
        parts.append("FIR 滤波器阶数 = " + _one(_v))
    # SISO Linear Systems Ci(z)：要填值或数据，取实例值或占位符
    _v = _get(values, "SISO Linear Systems Ci(z)")
    if _v in (None, ''):
        parts.append("SISO 线性系统数组 = （tf([1],[1],0.1);0.1*tf([1],[1 -1],0.1)）")
    else:
        parts.append("SISO 线性系统数组 = " + _one(_v))
    # Show θ values while tuning：开关量，if/else 分支
    _v = _get(values, "Show θ values while tuning")
    if _v is None:
        parts.append("输出整定后的参数值 = 开")
    elif _on(_v):
        parts.append("输出整定后的参数值 = 开")
    else:
        parts.append("输出整定后的参数值 = 关")

