# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Ports & Subsystems/Trigger.md
"""块描述：TriggerPort（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "TriggerPort"
TITLE = "Trigger"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Ports & Subsystems/Trigger.md",
    "HDL Coder/Ports & Subsystems/Trigger.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "向子系统或模型添加触发器或函数端口"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Trigger 模块可以添加外部信号或消息端口来控制子系统或模型的执行。要启用此功能，可在 Subsystem 模块中添加此模块，或在 Model 模块所引用模型的根级别添加此模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "描述控制信号或消息有效负载的值 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Trigger type", "触发器类型", "选择控制信号的类型", "choice", "rising"),
    ("Treat as Simulink function", "视为 Simulink 函数", "创建 Simulink Function 模块", "toggle", "off"),
    ("Execute function call asynchronously", "异步执行函数调用", "调用函数的调用方请求是否可以等待服务执行", "toggle", "off"),
    ("Function name", "函数名称", "指定 Simulink", "choice", "Function block f"),
    ("Function visibility", "函数可见性", "选择函数的作用域可见性", "choice", "scoped"),
    ("Scope to port", "示波器到端口", "指定导出函数端口的名称", "value", "''"),
    ("Enable variant condition", "启用变体条件", "控制是否激活变体控制项（条件）", "choice", "(condition) off"),
    ("Variant control", "变体控制项", "指定变体控制项（条件）表达式", "value", None),
    ("Generate preprocessor conditionals", "生成预处理器条件句", "控制条件语句中包含的变体选择项", "toggle", "off"),
    ("States when enabling", "启用时的状态", "选择如何设置模块状态值", "choice", "held"),
    ("Propagate sizes of variable-size signals", "传播可变大小信号的大小", "选择何时传播可变大小的信号", "choice", "During execution"),
    ("Show output port", "显示输出端口", "控制输出端口的显示", "toggle", "off"),
    ("Output data type", "输出数据类型", "选择输出端口的数据类型", "choice", "auto"),
    ("Sample time type", "采样时间类型", "选择调用速率", "choice", "triggered"),
    ("Sample time", "采样时间", "指定时间间隔", "choice", "1"),
    ("Enable zero-crossing detection", "启用过零检测", "控制过零检测", "toggle", "on"),
    ("Initial trigger signal state", "初始触发信号状态", "选择触发信号的初始状态", "value", "(no trigger on first evaluation)"),
    ("Trigger time", "触发时间", "指定消息输入触发子系统执行的时间", "choice", "available"),
    ("Schedule as aperiodic partition", "作为非周期性分区调度", "指定执行模式为即时模式还是调度模式", "toggle", "on"),
    ("Port dimensions", "端口维度", "指定触发信号的维度", "choice", "1"),
    ("Trigger signal sample time", "触发信号采样时间", "指定时间间隔", "choice", "-1"),
    ("Minimum", "最小", "指定触发信号的最小输出值", "value", "[]"),
    ("Maximum", "最大", "指定触发信号的最大输出值", "value", "[]"),
    ("Data type", "数据类型", "选择触发信号的输出数据类型", "value", "Inherit: auto"),
    ("Mode", "模式", "选择数据类型类别", "value", "Built in"),
    ("Interpolate data", "数据插值", "控制如何估算缺失的工作区数据", "toggle", "on"),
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
    # 触发器类型：选择量，按文档取值分支
    _v = _get(values, "Trigger type")
    if _v is None:
        parts.append("选择控制信号的类型 = 上升沿")
    elif _same(_v, "rising"):
        parts.append("选择控制信号的类型 = 上升沿")
    elif _same(_v, "falling"):
        parts.append("选择控制信号的类型 = 下降沿")
    elif _same(_v, "either"):
        parts.append("选择控制信号的类型 = 任一沿")
    elif _same(_v, "function-call"):
        parts.append("选择控制信号的类型 = 函数调用")
    elif _same(_v, "message"):
        parts.append("选择控制信号的类型 = 消息")
    else:
        parts.append("选择控制信号的类型 = " + _one(_v))
    # 视为 Simulink 函数：开关量，if/else 分支
    _v = _get(values, "Treat as Simulink function")
    if _v is None:
        parts.append("创建 Simulink Function 模块 = 关")
    elif _on(_v):
        parts.append("创建 Simulink Function 模块 = 开")
    else:
        parts.append("创建 Simulink Function 模块 = 关")
    # 异步执行函数调用：开关量，if/else 分支
    _v = _get(values, "Execute function call asynchronously")
    if _v is None:
        parts.append("调用函数的调用方请求是否可以等待服务执行 = 关")
    elif _on(_v):
        parts.append("调用函数的调用方请求是否可以等待服务执行 = 开")
    else:
        parts.append("调用函数的调用方请求是否可以等待服务执行 = 关")
    # 函数名称：选择量，按文档取值分支
    _v = _get(values, "Function name")
    if _v is None:
        parts.append("指定 Simulink = Function 模块的函数名称 f")
    elif _same(_v, "Function block f"):
        parts.append("指定 Simulink = Function 模块的函数名称 f")
    elif _same(_v, "function name"):
        parts.append("指定 Simulink = 函数名称")
    else:
        parts.append("指定 Simulink = " + _one(_v))
    # 函数可见性：选择量，按文档取值分支
    _v = _get(values, "Function visibility")
    if _v is None:
        parts.append("选择函数的作用域可见性 = 限定作用域")
    elif _same(_v, "scoped"):
        parts.append("选择函数的作用域可见性 = 限定作用域")
    elif _same(_v, "global"):
        parts.append("选择函数的作用域可见性 = 全局")
    elif _same(_v, "port"):
        parts.append("选择函数的作用域可见性 = 端口")
    else:
        parts.append("选择函数的作用域可见性 = " + _one(_v))
    # 示波器到端口：要填值或数据，取实例值或占位符
    _v = _get(values, "Scope to port")
    if _v in (None, ''):
        parts.append("指定导出函数端口的名称 = ''")
    else:
        parts.append("指定导出函数端口的名称 = " + _one(_v))
    # 启用变体条件：选择量，按文档取值分支
    _v = _get(values, "Enable variant condition")
    if _v is None:
        parts.append("控制是否激活变体控制项（条件） = off")
    elif _same(_v, "(condition) off"):
        parts.append("控制是否激活变体控制项（条件） = off")
    elif _same(_v, "on"):
        parts.append("控制是否激活变体控制项（条件） = on")
    else:
        parts.append("控制是否激活变体控制项（条件） = " + _one(_v))
    # 变体控制项：要填值或数据，取实例值或占位符
    _v = _get(values, "Variant control")
    if _v not in (None, ''):
        parts.append("指定变体控制项（条件）表达式 = " + _one(_v))
    # 生成预处理器条件句：开关量，if/else 分支
    _v = _get(values, "Generate preprocessor conditionals")
    if _v is None:
        parts.append("控制条件语句中包含的变体选择项 = 关")
    elif _on(_v):
        parts.append("控制条件语句中包含的变体选择项 = 开")
    else:
        parts.append("控制条件语句中包含的变体选择项 = 关")
    # 启用时的状态：选择量，按文档取值分支
    _v = _get(values, "States when enabling")
    if _v is None:
        parts.append("选择如何设置模块状态值 = 保持")
    elif _same(_v, "held"):
        parts.append("选择如何设置模块状态值 = 保持")
    elif _same(_v, "reset"):
        parts.append("选择如何设置模块状态值 = 重置")
    elif _same(_v, "inherit"):
        parts.append("选择如何设置模块状态值 = inherit")
    else:
        parts.append("选择如何设置模块状态值 = " + _one(_v))
    # 传播可变大小信号的大小：选择量，按文档取值分支
    _v = _get(values, "Propagate sizes of variable-size signals")
    if _v is None:
        parts.append("选择何时传播可变大小的信号 = 执行期间")
    elif _same(_v, "During execution"):
        parts.append("选择何时传播可变大小的信号 = 执行期间")
    elif _same(_v, "Only when enabling"):
        parts.append("选择何时传播可变大小的信号 = 仅在启用时")
    else:
        parts.append("选择何时传播可变大小的信号 = " + _one(_v))
    # 显示输出端口：开关量，if/else 分支
    _v = _get(values, "Show output port")
    if _v is None:
        parts.append("控制输出端口的显示 = 关")
    elif _on(_v):
        parts.append("控制输出端口的显示 = 开")
    else:
        parts.append("控制输出端口的显示 = 关")
    # 输出数据类型：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("选择输出端口的数据类型 = auto")
    elif _same(_v, "auto"):
        parts.append("选择输出端口的数据类型 = auto")
    elif _same(_v, "double"):
        parts.append("选择输出端口的数据类型 = double")
    elif _same(_v, "int8"):
        parts.append("选择输出端口的数据类型 = int8")
    else:
        parts.append("选择输出端口的数据类型 = " + _one(_v))
    # 采样时间类型：选择量，按文档取值分支
    _v = _get(values, "Sample time type")
    if _v is None:
        parts.append("选择调用速率 = 已触发")
    elif _same(_v, "triggered"):
        parts.append("选择调用速率 = 已触发")
    elif _same(_v, "periodic"):
        parts.append("选择调用速率 = 周期性")
    else:
        parts.append("选择调用速率 = " + _one(_v))
    # 采样时间：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("指定时间间隔 = 1")
    elif _same(_v, "1"):
        parts.append("指定时间间隔 = 1")
    elif _same(_v, "Ts"):
        parts.append("指定时间间隔 = Ts")
    elif _same(_v, "[Ts, To]"):
        parts.append("指定时间间隔 = [Ts, To]")
    elif _same(_v, "-1"):
        parts.append("指定时间间隔 = -1")
    else:
        parts.append("指定时间间隔 = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("控制过零检测 = 开")
    elif _on(_v):
        parts.append("控制过零检测 = 开")
    else:
        parts.append("控制过零检测 = 关")
    # 初始触发信号状态：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial trigger signal state")
    if _v in (None, ''):
        parts.append("选择触发信号的初始状态 = 兼容性(首次计算时不触发)")
    else:
        parts.append("选择触发信号的初始状态 = " + _one(_v))
    # 触发时间：选择量，按文档取值分支
    _v = _get(values, "Trigger time")
    if _v is None:
        parts.append("指定消息输入触发子系统执行的时间 = 在消息可用时")
    elif _same(_v, "available"):
        parts.append("指定消息输入触发子系统执行的时间 = 在消息可用时")
    elif _same(_v, "on sample time hit"):
        parts.append("指定消息输入触发子系统执行的时间 = 在采样时间命中点上")
    else:
        parts.append("指定消息输入触发子系统执行的时间 = " + _one(_v))
    # 作为非周期性分区调度：开关量，if/else 分支
    _v = _get(values, "Schedule as aperiodic partition")
    if _v is None:
        parts.append("指定执行模式为即时模式还是调度模式 = 开")
    elif _on(_v):
        parts.append("指定执行模式为即时模式还是调度模式 = 开")
    else:
        parts.append("指定执行模式为即时模式还是调度模式 = 关")
    # 端口维度：选择量，按文档取值分支
    _v = _get(values, "Port dimensions")
    if _v is None:
        parts.append("指定触发信号的维度 = 1")
    elif _same(_v, "1"):
        parts.append("指定触发信号的维度 = 1")
    elif _same(_v, "[n]"):
        parts.append("指定触发信号的维度 = [n]")
    elif _same(_v, "[m n]"):
        parts.append("指定触发信号的维度 = [m n]")
    elif _same(_v, "-1"):
        parts.append("指定触发信号的维度 = -1")
    else:
        parts.append("指定触发信号的维度 = " + _one(_v))
    # 触发信号采样时间：选择量，按文档取值分支
    _v = _get(values, "Trigger signal sample time")
    if _v is None:
        parts.append("指定时间间隔 = -1")
    elif _same(_v, "-1"):
        parts.append("指定时间间隔 = -1")
    elif _same(_v, "Ts"):
        parts.append("指定时间间隔 = Ts")
    elif _same(_v, "[Ts, To]"):
        parts.append("指定时间间隔 = [Ts, To]")
    else:
        parts.append("指定时间间隔 = " + _one(_v))
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("指定触发信号的最小输出值 = []")
    else:
        parts.append("指定触发信号的最小输出值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("指定触发信号的最大输出值 = []")
    else:
        parts.append("指定触发信号的最大输出值 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("选择触发信号的输出数据类型 = Inherit: auto")
    else:
        parts.append("选择触发信号的输出数据类型 = " + _one(_v))
    # 模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("选择数据类型类别 = 内置")
    else:
        parts.append("选择数据类型类别 = " + _one(_v))
    # 数据插值：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("控制如何估算缺失的工作区数据 = 开")
    elif _on(_v):
        parts.append("控制如何估算缺失的工作区数据 = 开")
    else:
        parts.append("控制如何估算缺失的工作区数据 = 关")

