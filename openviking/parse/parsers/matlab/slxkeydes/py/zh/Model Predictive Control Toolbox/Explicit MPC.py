# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Model Predictive Control Toolbox/Explicit_MPC_Controller.md
"""块描述：Explicit MPC（Model Predictive Control Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Explicit MPC"
TITLE = "Explicit MPC Controller"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/Explicit_MPC_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "显式模型预测控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Explicit MPC Controller 模块使用以下输入信号： 实测被控对象输出（mo）或自定义状态估计（x[k|k]）、参考值或设定点（ref）、可测对象扰动（md）（如果有）。 Explicit MPC Controller 模块使用查找表存储预先计算的分段仿射最优控制律，而不是像 MPC Controller 模块那样，在每个控制区间于运行时求解二次规划优化问题。给定相同的 MPC 问题，这两个模块会返回相同的解。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mo", "input", "测量输出 vector"),
    ("x[k|k]", "input", "自定义状态估计 vector"),
    ("ref", "input", "模型引用输出 vector"),
    ("md", "input", "可测扰动 vector"),
    ("ext.mv", "input", "上一控制区间内用于被控对象的控制信号 vector"),
    ("switch", "input", "禁用评估 scalar"),
    ("mv", "output", "最优操纵变量控制作用 column vector"),
    ("status", "output", "分段仿射函数评估状态 1 | 0 | -1"),
    ("region", "output", "已评估分段仿射函数的区域编号 nonnegative integer"),
    ("est.state", "output", "估计的控制器状态 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Explicit MPC Controller", "Explicit MPC Controller", "Explicit 控制器对象 explicitMPC object name", "value", None),
    ("Initial Controller State", "Initial Controller State", "初始状态 mpcstate object name", "value", None),
    ("Measured disturbance", "Measured disturbance", "添加可测扰动输入端口", "toggle", "on"),
    ("External manipulated variable", "External manipulated variable", "添加外部操纵变量输入端口", "toggle", "off"),
    ("Status of piecewise affine function evaluation", "Status of piecewise affine function evaluation", "添加评估状态输出端口", "toggle", "off"),
    ("Region number of evaluated piecewise affine function", "Region number of evaluated piecewise affine function", "添加区域编号输出端口", "toggle", "off"),
    ("Estimated controller states", "Estimated controller states", "添加估计状态输出端口", "toggle", "off"),
    ("Use custom state estimation instead of using the built-in Kalman filter", "Use custom state estimation instead of using the built-in Kalman filter", "使用自定义状态估计输入端口", "toggle", "off"),
    ("Block data type", "Block data type", "指定操纵变量的数据类型", "value", "double"),
    ("Inherit sample time", "Inherit sample time", "从父子系统继承模块采样时间", "toggle", "off"),
    ("Use external signal to enable controller evaluation", "Use external signal to enable controller evaluation", "添加 switch-off 输入端口", "toggle", "off"),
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
    # Explicit MPC Controller：要填值或数据，取实例值或占位符
    _v = _get(values, "Explicit MPC Controller")
    if _v not in (None, ''):
        parts.append("Explicit 控制器对象 explicitMPC object name = " + _one(_v))
    # Initial Controller State：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Controller State")
    if _v not in (None, ''):
        parts.append("初始状态 mpcstate object name = " + _one(_v))
    # Measured disturbance：开关量，if/else 分支
    _v = _get(values, "Measured disturbance")
    if _v is None:
        parts.append("添加可测扰动输入端口 = 开")
    elif _on(_v):
        parts.append("添加可测扰动输入端口 = 开")
    else:
        parts.append("添加可测扰动输入端口 = 关")
    # External manipulated variable：开关量，if/else 分支
    _v = _get(values, "External manipulated variable")
    if _v is None:
        parts.append("添加外部操纵变量输入端口 = 关")
    elif _on(_v):
        parts.append("添加外部操纵变量输入端口 = 开")
    else:
        parts.append("添加外部操纵变量输入端口 = 关")
    # Status of piecewise affine function evaluation：开关量，if/else 分支
    _v = _get(values, "Status of piecewise affine function evaluation")
    if _v is None:
        parts.append("添加评估状态输出端口 = 关")
    elif _on(_v):
        parts.append("添加评估状态输出端口 = 开")
    else:
        parts.append("添加评估状态输出端口 = 关")
    # Region number of evaluated piecewise affine function：开关量，if/else 分支
    _v = _get(values, "Region number of evaluated piecewise affine function")
    if _v is None:
        parts.append("添加区域编号输出端口 = 关")
    elif _on(_v):
        parts.append("添加区域编号输出端口 = 开")
    else:
        parts.append("添加区域编号输出端口 = 关")
    # Estimated controller states：开关量，if/else 分支
    _v = _get(values, "Estimated controller states")
    if _v is None:
        parts.append("添加估计状态输出端口 = 关")
    elif _on(_v):
        parts.append("添加估计状态输出端口 = 开")
    else:
        parts.append("添加估计状态输出端口 = 关")
    # Use custom state estimation instead of using the built-in Kalman filter：开关量，if/else 分支
    _v = _get(values, "Use custom state estimation instead of using the built-in Kalman filter")
    if _v is None:
        parts.append("使用自定义状态估计输入端口 = 关")
    elif _on(_v):
        parts.append("使用自定义状态估计输入端口 = 开")
    else:
        parts.append("使用自定义状态估计输入端口 = 关")
    # Block data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Block data type")
    if _v in (None, ''):
        parts.append("指定操纵变量的数据类型 = double")
    else:
        parts.append("指定操纵变量的数据类型 = " + _one(_v))
    # Inherit sample time：开关量，if/else 分支
    _v = _get(values, "Inherit sample time")
    if _v is None:
        parts.append("从父子系统继承模块采样时间 = 关")
    elif _on(_v):
        parts.append("从父子系统继承模块采样时间 = 开")
    else:
        parts.append("从父子系统继承模块采样时间 = 关")
    # Use external signal to enable controller evaluation：开关量，if/else 分支
    _v = _get(values, "Use external signal to enable controller evaluation")
    if _v is None:
        parts.append("添加 switch-off 输入端口 = 关")
    elif _on(_v):
        parts.append("添加 switch-off 输入端口 = 开")
    else:
        parts.append("添加 switch-off 输入端口 = 关")

