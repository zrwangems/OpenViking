# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Quick Insert/Ports & Subsystems/Outport.md
"""块描述：Outport（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Outport"
TITLE = "Outport"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Quick Insert/Ports & Subsystems/Outport.md",
    "Simulink/Commonly Used Blocks/Out1.md",
    "Simulink/Ports & Subsystems/Out1.md",
    "Simulink/Sinks/Out1.md",
    "Simulink/Quick Insert/Ports & Subsystems/Output.md",
    "Simulink/Ports & Subsystems/Out_Bus_Element.md",
    "Simulink/Signal Routing/Bus_Element_Out.md",
    "Simulink/Sinks/Out_Bus_Element.md",
    "Simulink/Ports & Subsystems/Function_Element.md",
    "RF Blockset/Circuit Envelope/Utilities/Outport.md",
    "HDL Coder/Commonly Used Blocks/Out1.md",
    "HDL Coder/Ports & Subsystems/Out1.md",
    "HDL Coder/Sinks/Out1.md",
    "HDL Coder/Ports & Subsystems/Out_Bus_Element.md",
    "HDL Coder/Signal Routing/Bus_Element_Out.md",
    "HDL Coder/Sinks/Out_Bus_Element.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为子系统或外部输出创建输出端口"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Outport 模块将信号从系统内链接到系统外部的目标。它们可以连接从子系统流动到模型其他部分的信号。它们还可以在模型层次结构的顶层提供外部输出。 Outport 模块端口号根据以下规则进行分配： 根级系统或子系统中的 Outport 模块按顺序编号，从 1 开始、如果添加一个 Outport 模块，Simulink 将为其分配下一个可用的编号、如果您删除一个 Outport 模块，其他端口号会自动重新编号，以确保 Outport 模块的连续的且没有遗漏任何编号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输出端口信号 标量 | 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port number", "端口号", "端口在父模块上的位置", "value", "1"),
    ("Signal name", "信号名称", "信号名称", "value", "' '"),
    ("Icon display", "图标显示", "图标显示", "choice", "Port number"),
    ("Specify output when source is unconnected", "指定未连接源时的输出", "指定未连接的输出值", "toggle", "off"),
    ("Constant value", "常量值", "模块未连接时的输出值", "value", "0"),
    ("Interpret vector parameters as 1-D", "将向量参数解释为一维向量", "将向量视为一维", "toggle", "on"),
    ("Ensure outport is virtual", "确保输出端口为虚拟端口", "确保输出端口为虚拟", "toggle", "off"),
    ("Output when disabled", "禁用时的输出", "禁用时的输出", "choice", "held"),
    ("Initial output", "初始输出", "条件执行子系统的初始输出", "value", "[]"),
    ("Minimum", "最小", "最小输出值", "value", "[]"),
    ("Maximum", "最大", "最大输出值", "value", "[]"),
    ("Data type", "数据类型", "输出数据类型", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型的选项", "toggle", "off"),
    ("Output as nonvirtual bus in parent model", "在父模型中以非虚拟总线输出", "在父模型中以非虚拟总线输出", "toggle", "off"),
    ("Unit (e.g., m, m/s^2, N*m)", "单位(例如，m、m/s^2、N*m)", "模块的输入信号的物理单位", "choice", "inherit"),
    ("Port dimensions (-1 for inherited)", "端口维度(-1 表示继承)", "端口维度", "value", "-1"),
    ("Variable-size signal", "可变大小信号", "允许可变大小信号", "choice", "Inherit"),
    ("Signal type", "信号类型", "输出信号类型", "choice", "auto"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "指定采样时间的选项", "value", "-1"),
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
    # 端口号：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number")
    if _v in (None, ''):
        parts.append("端口在父模块上的位置 = 1")
    else:
        parts.append("端口在父模块上的位置 = " + _one(_v))
    # 信号名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal name")
    if _v in (None, ''):
        parts.append("信号名称 = ' '")
    else:
        parts.append("信号名称 = " + _one(_v))
    # 图标显示：选择量，按文档取值分支
    _v = _get(values, "Icon display")
    if _v is None:
        parts.append("图标显示 = 端口号")
    elif _same(_v, "Port number"):
        parts.append("图标显示 = 端口号")
    elif _same(_v, "Signal name"):
        parts.append("图标显示 = 信号名称")
    elif _same(_v, "Port number and signal name"):
        parts.append("图标显示 = 端口号和信号名称")
    else:
        parts.append("图标显示 = " + _one(_v))
    # 指定未连接源时的输出：开关量，if/else 分支
    _v = _get(values, "Specify output when source is unconnected")
    if _v is None:
        parts.append("指定未连接的输出值 = 关")
    elif _on(_v):
        parts.append("指定未连接的输出值 = 开")
    else:
        parts.append("指定未连接的输出值 = 关")
    # 常量值：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant value")
    if _v in (None, ''):
        parts.append("模块未连接时的输出值 = 0")
    else:
        parts.append("模块未连接时的输出值 = " + _one(_v))
    # 将向量参数解释为一维向量：开关量，if/else 分支
    _v = _get(values, "Interpret vector parameters as 1-D")
    if _v is None:
        parts.append("将向量视为一维 = 开")
    elif _on(_v):
        parts.append("将向量视为一维 = 开")
    else:
        parts.append("将向量视为一维 = 关")
    # 确保输出端口为虚拟端口：开关量，if/else 分支
    _v = _get(values, "Ensure outport is virtual")
    if _v is None:
        parts.append("确保输出端口为虚拟 = 关")
    elif _on(_v):
        parts.append("确保输出端口为虚拟 = 开")
    else:
        parts.append("确保输出端口为虚拟 = 关")
    # 禁用时的输出：选择量，按文档取值分支
    _v = _get(values, "Output when disabled")
    if _v is None:
        parts.append("禁用时的输出 = 保持")
    elif _same(_v, "held"):
        parts.append("禁用时的输出 = 保持")
    elif _same(_v, "reset"):
        parts.append("禁用时的输出 = 重置")
    else:
        parts.append("禁用时的输出 = " + _one(_v))
    # 初始输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("条件执行子系统的初始输出 = []")
    else:
        parts.append("条件执行子系统的初始输出 = " + _one(_v))
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("最小输出值 = []")
    else:
        parts.append("最小输出值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("最大输出值 = []")
    else:
        parts.append("最大输出值 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: auto")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型的选项 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型的选项 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型的选项 = 关")
    # 在父模型中以非虚拟总线输出：开关量，if/else 分支
    _v = _get(values, "Output as nonvirtual bus in parent model")
    if _v is None:
        parts.append("在父模型中以非虚拟总线输出 = 关")
    elif _on(_v):
        parts.append("在父模型中以非虚拟总线输出 = 开")
    else:
        parts.append("在父模型中以非虚拟总线输出 = 关")
    # 单位(例如，m、m/s^2、N*m)：选择量，按文档取值分支
    _v = _get(values, "Unit (e.g., m, m/s^2, N*m)")
    if _v is None:
        parts.append("模块的输入信号的物理单位 = inherit")
    elif _same(_v, "inherit"):
        parts.append("模块的输入信号的物理单位 = inherit")
    else:
        parts.append("模块的输入信号的物理单位 = " + _one(_v))
    # 端口维度(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Port dimensions (-1 for inherited)")
    if _v in (None, ''):
        parts.append("端口维度 = -1")
    else:
        parts.append("端口维度 = " + _one(_v))
    # 可变大小信号：选择量，按文档取值分支
    _v = _get(values, "Variable-size signal")
    if _v is None:
        parts.append("允许可变大小信号 = 继承")
    elif _same(_v, "Inherit"):
        parts.append("允许可变大小信号 = 继承")
    elif _same(_v, "No"):
        parts.append("允许可变大小信号 = 否")
    elif _same(_v, "Yes"):
        parts.append("允许可变大小信号 = 是")
    else:
        parts.append("允许可变大小信号 = " + _one(_v))
    # 信号类型：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("输出信号类型 = 自动")
    elif _same(_v, "auto"):
        parts.append("输出信号类型 = 自动")
    elif _same(_v, "real"):
        parts.append("输出信号类型 = 实数")
    elif _same(_v, "complex"):
        parts.append("输出信号类型 = 复")
    else:
        parts.append("输出信号类型 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("指定采样时间的选项 = -1")
    else:
        parts.append("指定采样时间的选项 = " + _one(_v))

