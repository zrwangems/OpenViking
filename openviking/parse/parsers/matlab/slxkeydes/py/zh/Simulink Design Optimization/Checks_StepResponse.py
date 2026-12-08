# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Design Optimization/Model Verification/Check_Step_Response_Characteristics.md
"""块描述：Checks_StepResponse（Simulink Design Optimization，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Checks_StepResponse"
TITLE = "Check Step Response Characteristics"
TOOLBOX = "Simulink Design Optimization"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Design Optimization/Model Verification/Check_Step_Response_Characteristics.md",
    "Simulink Design Optimization/Signal Constraints/Check_Step_Response_Characteristics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "检查模型信号在仿真期间是否满足阶跃响应边界"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "检查信号在仿真期间是否满足阶跃响应边界。 如果信号满足所有边界，则该模块不执行任何操作、如果信号不满足某个边界，则 MATLAB® 命令窗口中会出现一条警告消息。您还可以指定该模块：、计算 MATLAB 表达式、停止仿真并返回错误消息。 在仿真期间，该模块还可以返回一个逻辑断言信号。 如果信号满足所有边界，则断言信号为 true。 (1)。 如果信号不满足某个边界，则断言信号为 false。 (0)。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1 (u)", "input", "要对照指定边界检查的信号 scalar | vector | matrix"),
    ("Port_1 (out)", "output", "Output assertion signal 1 | 0"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show Plot", "Show Plot", "打开绘图窗口 button", "action", None),
    ("Show plot on block open", "Show plot on block open", "双击模块以打开绘图", "toggle", "off"),
    ("Response Optimization", "Response Optimization", "打开 Response Optimizer button", "action", None),
    ("Include step response bound in assertion", "Include step response bound in assertion", "检查信号是否满足阶跃响应边界", "toggle", "on"),
    ("Step time", "Step time", "阶跃响应边界开始的时间", "value", "0"),
    ("Initial value", "Initial value", "阶跃前的信号值", "value", "0"),
    ("Final value", "Final value", "阶跃后的信号值", "value", "1"),
    ("Rise time", "Rise time", "达到阶跃范围指定百分比所需的时间", "value", "5"),
    ("% Rise", "% Rise", "上升时间对应的阶跃范围值百分比", "value", "80"),
    ("Settling time (seconds)", "Settling time (seconds)", "达到稳定范围所需的时间", "value", "7"),
    ("% Settling", "% Settling", "围绕最终值的稳定范围", "value", "1"),
    ("% Overshoot", "% Overshoot", "信号可以超过最终值的量", "value", "10"),
    ("% Undershoot", "% Undershoot", "信号可以低于初始值的量", "value", "1"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "在界限边界处计算模型", "toggle", "on"),
    ("Enable assertion", "Enable assertion", "启用或禁用检查", "toggle", "on"),
    ("Simulation callback when assertion fails (optional)", "Simulation callback when assertion fails (optional)", "断言失败时要计算的表达式", "value", "''"),
    ("Stop simulation when assertion fails", "Stop simulation when assertion fails", "断言失败时停止仿真", "toggle", "off"),
    ("Output assertion signal", "Output assertion signal", "创建输出信号", "toggle", "off"),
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
    # Show Plot：按钮型，只有帮助说明
    parts.append("打开绘图窗口")
    # Show plot on block open：开关量，if/else 分支
    _v = _get(values, "Show plot on block open")
    if _v is None:
        parts.append("双击模块以打开绘图 = 关")
    elif _on(_v):
        parts.append("双击模块以打开绘图 = 开")
    else:
        parts.append("双击模块以打开绘图 = 关")
    # Response Optimization：按钮型，只有帮助说明
    parts.append("打开 Response Optimizer")
    # Include step response bound in assertion：开关量，if/else 分支
    _v = _get(values, "Include step response bound in assertion")
    if _v is None:
        parts.append("检查信号是否满足阶跃响应边界 = 开")
    elif _on(_v):
        parts.append("检查信号是否满足阶跃响应边界 = 开")
    else:
        parts.append("检查信号是否满足阶跃响应边界 = 关")
    # Step time：要填值或数据，取实例值或占位符
    _v = _get(values, "Step time")
    if _v in (None, ''):
        parts.append("阶跃响应边界开始的时间 = 0")
    else:
        parts.append("阶跃响应边界开始的时间 = " + _one(_v))
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v in (None, ''):
        parts.append("阶跃前的信号值 = 0")
    else:
        parts.append("阶跃前的信号值 = " + _one(_v))
    # Final value：要填值或数据，取实例值或占位符
    _v = _get(values, "Final value")
    if _v in (None, ''):
        parts.append("阶跃后的信号值 = 1")
    else:
        parts.append("阶跃后的信号值 = " + _one(_v))
    # Rise time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise time")
    if _v in (None, ''):
        parts.append("达到阶跃范围指定百分比所需的时间 = 5")
    else:
        parts.append("达到阶跃范围指定百分比所需的时间 = " + _one(_v))
    # % Rise：要填值或数据，取实例值或占位符
    _v = _get(values, "% Rise")
    if _v in (None, ''):
        parts.append("上升时间对应的阶跃范围值百分比 = 80")
    else:
        parts.append("上升时间对应的阶跃范围值百分比 = " + _one(_v))
    # Settling time (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (seconds)")
    if _v in (None, ''):
        parts.append("达到稳定范围所需的时间 = 7")
    else:
        parts.append("达到稳定范围所需的时间 = " + _one(_v))
    # % Settling：要填值或数据，取实例值或占位符
    _v = _get(values, "% Settling")
    if _v in (None, ''):
        parts.append("围绕最终值的稳定范围 = 1")
    else:
        parts.append("围绕最终值的稳定范围 = " + _one(_v))
    # % Overshoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Overshoot")
    if _v in (None, ''):
        parts.append("信号可以超过最终值的量 = 10")
    else:
        parts.append("信号可以超过最终值的量 = " + _one(_v))
    # % Undershoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Undershoot")
    if _v in (None, ''):
        parts.append("信号可以低于初始值的量 = 1")
    else:
        parts.append("信号可以低于初始值的量 = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("在界限边界处计算模型 = 开")
    elif _on(_v):
        parts.append("在界限边界处计算模型 = 开")
    else:
        parts.append("在界限边界处计算模型 = 关")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("启用或禁用检查 = 开")
    elif _on(_v):
        parts.append("启用或禁用检查 = 开")
    else:
        parts.append("启用或禁用检查 = 关")
    # Simulation callback when assertion fails (optional)：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation callback when assertion fails (optional)")
    if _v in (None, ''):
        parts.append("断言失败时要计算的表达式 = ''")
    else:
        parts.append("断言失败时要计算的表达式 = " + _one(_v))
    # Stop simulation when assertion fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when assertion fails")
    if _v is None:
        parts.append("断言失败时停止仿真 = 关")
    elif _on(_v):
        parts.append("断言失败时停止仿真 = 开")
    else:
        parts.append("断言失败时停止仿真 = 关")
    # Output assertion signal：开关量，if/else 分支
    _v = _get(values, "Output assertion signal")
    if _v is None:
        parts.append("创建输出信号 = 关")
    elif _on(_v):
        parts.append("创建输出信号 = 开")
    else:
        parts.append("创建输出信号 = 关")

