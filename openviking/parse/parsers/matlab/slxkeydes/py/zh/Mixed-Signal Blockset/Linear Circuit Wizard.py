# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Linear_Circuit_Wizard.md
"""块描述：Linear Circuit Wizard（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Linear Circuit Wizard"
TITLE = "Linear Circuit Wizard"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Linear_Circuit_Wizard.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成或修改线性电路"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Linear Circuit Wizard 模块创建或修改线性时不变电路，例如自定义设计滤波器或带提取寄生参数的电路。使用此模块，您可以解析描述电路元件和电路节点的 SPICE 网表文件。然后，您可以使用模块参数对话框来细化输入和输出端口并对器件噪声建模。您可以从基础工作区输出结构体中查看端口和器件噪声定义。 Linear Circuit Wizard 模块建立并求解线性电路方程，以生成一组拉普拉斯域传递函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Circuit design name", "Circuit design name", "模块图标上显示的电路名称", "value", "'Linear Circuit'"),
    ("Netlist file name", "Netlist file name", "定义电路的网表文件名称 character", "value", None),
    ("Configuration name", "Configuration name", "配置文件的名称 character", "value", None),
    ("Parse netlist file and start new configuration", "Parse netlist file and start new configuration", "解析指定的网表文件 button", "action", None),
    ("Save configuration", "Save configuration", "将当前配置保存到文件 button", "action", None),
    ("Load configuration", "Load configuration", "加载现有配置文件 button", "action", None),
    ("Attach configuration to block", "Attach configuration to block", "将所选配置文件附加到 Simulink 模块", "toggle", "on"),
    ("Build Simulink block", "Build Simulink block", "创建 Simulink 模块或对象以对网表定义的电路建模 button", "action", None),
    ("Pole/zero report", "Pole/zero report", "将极点-零点报告添加到基础工作区", "toggle", "on"),
    ("Transfer function plot", "Transfer function plot", "绘制传递函数", "toggle", "on"),
    ("Linear control system", "Linear control system", "将控制系统微分方程的矩阵添加到基础工作区", "toggle", "on"),
    ("Analyze", "Analyze", "分析线性电路以生成所选输出 button", "action", None),
    ("Output port", "Output port", "主输出值的输出端口 drop-down menu created from port definitions", "value", None),
    ("Steady state output value(s)", "Steady state output value(s)", "所需主输出值", "value", "0"),
    ("Primary control variable", "Primary control variable", "用于调节输出的变量", "choice", "Duty cycle"),
    ("Duty cycle value [min,max]", "Duty cycle value [min,max]", "最小控制占空比", "value", "0"),
    ("Frequency [min,max]", "Frequency [min,max]", "最小控制频率", "value", "0"),
    ("Phase offset(s)", "Phase offset(s)", "控制信号上升沿的相位，以控制周期的比例表示", "value", "0"),
    ("Pulse Duration(s)", "Pulse Duration(s)", "控制信号的脉冲持续时间，作为控制周期的函数", "value", "0"),
    ("Samples per waveform", "Samples per waveform", "单个开关周期输出波中的采样点数", "value", "1024"),
    ("Analyze operating point", "Analyze operating point", "开关电路的工作点分析 button", "action", None),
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
    # Circuit design name：要填值或数据，取实例值或占位符
    _v = _get(values, "Circuit design name")
    if _v in (None, ''):
        parts.append("模块图标上显示的电路名称 = 'Linear Circuit'")
    else:
        parts.append("模块图标上显示的电路名称 = " + _one(_v))
    # Netlist file name：要填值或数据，取实例值或占位符
    _v = _get(values, "Netlist file name")
    if _v not in (None, ''):
        parts.append("定义电路的网表文件名称 character = " + _one(_v))
    # Configuration name：要填值或数据，取实例值或占位符
    _v = _get(values, "Configuration name")
    if _v not in (None, ''):
        parts.append("配置文件的名称 character = " + _one(_v))
    # Parse netlist file and start new configuration：按钮型，只有帮助说明
    parts.append("解析指定的网表文件")
    # Save configuration：按钮型，只有帮助说明
    parts.append("将当前配置保存到文件")
    # Load configuration：按钮型，只有帮助说明
    parts.append("加载现有配置文件")
    # Attach configuration to block：开关量，if/else 分支
    _v = _get(values, "Attach configuration to block")
    if _v is None:
        parts.append("将所选配置文件附加到 Simulink 模块 = 开")
    elif _on(_v):
        parts.append("将所选配置文件附加到 Simulink 模块 = 开")
    else:
        parts.append("将所选配置文件附加到 Simulink 模块 = 关")
    # Build Simulink block：按钮型，只有帮助说明
    parts.append("创建 Simulink 模块或对象以对网表定义的电路建模")
    # Pole/zero report：开关量，if/else 分支
    _v = _get(values, "Pole/zero report")
    if _v is None:
        parts.append("将极点-零点报告添加到基础工作区 = 开")
    elif _on(_v):
        parts.append("将极点-零点报告添加到基础工作区 = 开")
    else:
        parts.append("将极点-零点报告添加到基础工作区 = 关")
    # Transfer function plot：开关量，if/else 分支
    _v = _get(values, "Transfer function plot")
    if _v is None:
        parts.append("绘制传递函数 = 开")
    elif _on(_v):
        parts.append("绘制传递函数 = 开")
    else:
        parts.append("绘制传递函数 = 关")
    # Linear control system：开关量，if/else 分支
    _v = _get(values, "Linear control system")
    if _v is None:
        parts.append("将控制系统微分方程的矩阵添加到基础工作区 = 开")
    elif _on(_v):
        parts.append("将控制系统微分方程的矩阵添加到基础工作区 = 开")
    else:
        parts.append("将控制系统微分方程的矩阵添加到基础工作区 = 关")
    # Analyze：按钮型，只有帮助说明
    parts.append("分析线性电路以生成所选输出")
    # Output port：要填值或数据，取实例值或占位符
    _v = _get(values, "Output port")
    if _v not in (None, ''):
        parts.append("主输出值的输出端口 drop-down menu created from port definitions = " + _one(_v))
    # Steady state output value(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Steady state output value(s)")
    if _v in (None, ''):
        parts.append("所需主输出值 = 0")
    else:
        parts.append("所需主输出值 = " + _one(_v))
    # Primary control variable：选择量，按文档取值分支
    _v = _get(values, "Primary control variable")
    if _v is None:
        parts.append("用于调节输出的变量 = Duty cycle")
    elif _same(_v, "Duty cycle"):
        parts.append("用于调节输出的变量 = Duty cycle")
    elif _same(_v, "Frequency"):
        parts.append("用于调节输出的变量 = Frequency")
    else:
        parts.append("用于调节输出的变量 = " + _one(_v))
    # Duty cycle value [min,max]：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle value [min,max]")
    if _v in (None, ''):
        parts.append("最小控制占空比 = 0")
    else:
        parts.append("最小控制占空比 = " + _one(_v))
    # Frequency [min,max]：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency [min,max]")
    if _v in (None, ''):
        parts.append("最小控制频率 = 0")
    else:
        parts.append("最小控制频率 = " + _one(_v))
    # Phase offset(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset(s)")
    if _v in (None, ''):
        parts.append("控制信号上升沿的相位，以控制周期的比例表示 = 0")
    else:
        parts.append("控制信号上升沿的相位，以控制周期的比例表示 = " + _one(_v))
    # Pulse Duration(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse Duration(s)")
    if _v in (None, ''):
        parts.append("控制信号的脉冲持续时间，作为控制周期的函数 = 0")
    else:
        parts.append("控制信号的脉冲持续时间，作为控制周期的函数 = " + _one(_v))
    # Samples per waveform：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per waveform")
    if _v in (None, ''):
        parts.append("单个开关周期输出波中的采样点数 = 1024")
    else:
        parts.append("单个开关周期输出波中的采样点数 = " + _one(_v))
    # Analyze operating point：按钮型，只有帮助说明
    parts.append("开关电路的工作点分析")

