# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Ports & Subsystems/Model.md
"""块描述：ModelReference（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ModelReference"
TITLE = "Model"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Ports & Subsystems/Model.md",
    "HDL Coder/Ports & Subsystems/Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "引用另一个模型来创建模型层次结构"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Model 模块引用指定的模型。该模块显示与引用模型顶层输入和输出端口对应的输入和输出端口。这些端口可将引用模型连接到父模型中的其他模块。 要确定 Model 模块是否比另一个具有类似功能的模块更适合您的目标，请参阅探索模型组件的类型和比较模型组件的功能。 有关如何引用包含 Model 模块的模型的说明，请参阅引用现有模型。 默认情况下，Model 模块显示引用模型内容的表示。有关详细信息，请参阅预览模型组件的内容。要查看引用模型的内容，请双击 Model 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "与引用模型的根级模块对应的输入 标量 | 向量 | 矩阵 | 数组 | 总线"),
    ("Port_1", "output", "与引用模型的根级模块对应的输出 标量 | 向量 | 矩阵 | 数组 | 总线"),
    ("Enable", "", "启用引用模型的控制信号 标量 | 向量 | 矩阵"),
    ("Trigger", "", "触发引用模型的控制信号 标量 | 向量 | 矩阵"),
    ("Function Call", "", "函数调用事件的控制信号 标量"),
    ("initialize", "", "模型初始化事件的控制信号 标量"),
    ("reset", "", "模型重置事件的控制信号 标量"),
    ("reinit", "", "模型重新初始化事件的控制信号 标量"),
    ("terminate", "", "模型终止事件的控制信号 标量"),
    ("D", "", "用于调度周期性事件的控制信号 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model name", "模型名称", "引用模型的文件名 无默认值", "value", None),
    ("Simulation mode", "仿真模式", "模型引用的仿真模式", "choice", "Normal"),
    ("Code interface", "代码接口", "从顶层模型或引用模型生成代码的选项", "choice", "Model reference"),
    ("Show model initialize port", "显示模型初始化端口", "显示初始化事件端口的选项", "toggle", "off"),
    ("Show model reinitialize ports", "显示模型重新初始化端口", "显示重新初始化事件端口的选项", "toggle", "off"),
    ("Show model reset ports", "显示模型重置端口", "显示重置事件端口的选项", "toggle", "off"),
    ("Show model terminate port", "显示模型终止端口", "显示终止事件端口的选项", "toggle", "off"),
    ("Schedule rates", "调度速率", "调度周期性事件的选项", "toggle", "off"),
    ("Schedule rates with", "速率调度方式", "创建分区或周期性事件端口的选项", "choice", "Ports"),
    ("Instance parameters", "实例参数", "显示实例参数并指定引用模型的值", "value", "number"),
    ("Use local solver", "使用局部求解器", "使用局部求解器求解引用模型的选项 链接到引用模型配置参数", "value", None),
    ("Solver", "求解器", "选择局部求解器的选项 链接到引用模型配置参数", "value", None),
    ("Fixed step", "定步长", "为定步长局部求解器指定步长的选项 链接到引用模型配置参数", "value", None),
    ("Communication step size", "通信步长", "局部求解器和父求解器之间通信的离散间隔 双精度正标量", "value", None),
    ("Input signal handling", "输入信号处理", "局部求解器输入的外插方法", "choice", "Auto"),
    ("Output signal handling", "输出信号处理", "局部求解器输出的插值方法", "choice", "Auto"),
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
    # 模型名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Model name")
    if _v not in (None, ''):
        parts.append("引用模型的文件名 无默认值 = " + _one(_v))
    # 仿真模式：选择量，按文档取值分支
    _v = _get(values, "Simulation mode")
    if _v is None:
        parts.append("模型引用的仿真模式 = 普通")
    elif _same(_v, "Normal"):
        parts.append("模型引用的仿真模式 = 普通")
    elif _same(_v, "Accelerator"):
        parts.append("模型引用的仿真模式 = 加速")
    elif _same(_v, "Software-in-the-loop (SIL)"):
        parts.append("模型引用的仿真模式 = 软件在环(SIL)")
    elif _same(_v, "Processor-in-the-loop (PIL)"):
        parts.append("模型引用的仿真模式 = 处理器在环(PIL)")
    else:
        parts.append("模型引用的仿真模式 = " + _one(_v))
    # 代码接口：选择量，按文档取值分支
    _v = _get(values, "Code interface")
    if _v is None:
        parts.append("从顶层模型或引用模型生成代码的选项 = 模型引用")
    elif _same(_v, "Model reference"):
        parts.append("从顶层模型或引用模型生成代码的选项 = 模型引用")
    elif _same(_v, "Top model"):
        parts.append("从顶层模型或引用模型生成代码的选项 = 顶层模型")
    else:
        parts.append("从顶层模型或引用模型生成代码的选项 = " + _one(_v))
    # 显示模型初始化端口：开关量，if/else 分支
    _v = _get(values, "Show model initialize port")
    if _v is None:
        parts.append("显示初始化事件端口的选项 = 关")
    elif _on(_v):
        parts.append("显示初始化事件端口的选项 = 开")
    else:
        parts.append("显示初始化事件端口的选项 = 关")
    # 显示模型重新初始化端口：开关量，if/else 分支
    _v = _get(values, "Show model reinitialize ports")
    if _v is None:
        parts.append("显示重新初始化事件端口的选项 = 关")
    elif _on(_v):
        parts.append("显示重新初始化事件端口的选项 = 开")
    else:
        parts.append("显示重新初始化事件端口的选项 = 关")
    # 显示模型重置端口：开关量，if/else 分支
    _v = _get(values, "Show model reset ports")
    if _v is None:
        parts.append("显示重置事件端口的选项 = 关")
    elif _on(_v):
        parts.append("显示重置事件端口的选项 = 开")
    else:
        parts.append("显示重置事件端口的选项 = 关")
    # 显示模型终止端口：开关量，if/else 分支
    _v = _get(values, "Show model terminate port")
    if _v is None:
        parts.append("显示终止事件端口的选项 = 关")
    elif _on(_v):
        parts.append("显示终止事件端口的选项 = 开")
    else:
        parts.append("显示终止事件端口的选项 = 关")
    # 调度速率：开关量，if/else 分支
    _v = _get(values, "Schedule rates")
    if _v is None:
        parts.append("调度周期性事件的选项 = 关")
    elif _on(_v):
        parts.append("调度周期性事件的选项 = 开")
    else:
        parts.append("调度周期性事件的选项 = 关")
    # 速率调度方式：选择量，按文档取值分支
    _v = _get(values, "Schedule rates with")
    if _v is None:
        parts.append("创建分区或周期性事件端口的选项 = 端口")
    elif _same(_v, "Ports"):
        parts.append("创建分区或周期性事件端口的选项 = 端口")
    elif _same(_v, "Schedule Editor"):
        parts.append("创建分区或周期性事件端口的选项 = 调度编辑器")
    else:
        parts.append("创建分区或周期性事件端口的选项 = " + _one(_v))
    # 实例参数：要填值或数据，取实例值或占位符
    _v = _get(values, "Instance parameters")
    if _v in (None, ''):
        parts.append("显示实例参数并指定引用模型的值 = 数字")
    else:
        parts.append("显示实例参数并指定引用模型的值 = " + _one(_v))
    # 使用局部求解器：要填值或数据，取实例值或占位符
    _v = _get(values, "Use local solver")
    if _v not in (None, ''):
        parts.append("使用局部求解器求解引用模型的选项 链接到引用模型配置参数 = " + _one(_v))
    # 求解器：要填值或数据，取实例值或占位符
    _v = _get(values, "Solver")
    if _v not in (None, ''):
        parts.append("选择局部求解器的选项 链接到引用模型配置参数 = " + _one(_v))
    # 定步长：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed step")
    if _v not in (None, ''):
        parts.append("为定步长局部求解器指定步长的选项 链接到引用模型配置参数 = " + _one(_v))
    # 通信步长：要填值或数据，取实例值或占位符
    _v = _get(values, "Communication step size")
    if _v not in (None, ''):
        parts.append("局部求解器和父求解器之间通信的离散间隔 双精度正标量 = " + _one(_v))
    # 输入信号处理：选择量，按文档取值分支
    _v = _get(values, "Input signal handling")
    if _v is None:
        parts.append("局部求解器输入的外插方法 = 自动")
    elif _same(_v, "Auto"):
        parts.append("局部求解器输入的外插方法 = 自动")
    elif _same(_v, "Zero-order hold"):
        parts.append("局部求解器输入的外插方法 = 零阶保持")
    else:
        parts.append("局部求解器输入的外插方法 = " + _one(_v))
    # 输出信号处理：选择量，按文档取值分支
    _v = _get(values, "Output signal handling")
    if _v is None:
        parts.append("局部求解器输出的插值方法 = 自动")
    elif _same(_v, "Auto"):
        parts.append("局部求解器输出的插值方法 = 自动")
    elif _same(_v, "Use solver interpolant"):
        parts.append("局部求解器输出的插值方法 = 使用求解器插值")
    elif _same(_v, "Zero-order hold"):
        parts.append("局部求解器输出的插值方法 = 零阶保持")
    else:
        parts.append("局部求解器输出的插值方法 = " + _one(_v))

