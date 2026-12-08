# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Discrete_Time_Integrator.md
"""块描述：DiscreteIntegrator（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DiscreteIntegrator"
TITLE = "Discrete-Time Integrator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Discrete_Time_Integrator.md",
    "Simulink/Discrete/Discrete_Time_Integrator.md",
    "Simulink/Quick Insert/Discrete/Accumulator.md",
    "HDL Coder/Discrete/Discrete_Time_Integrator.md",
    "HDL Coder/HDL Floating Point Operations/Discrete_Time_Integrator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "执行信号的离散时间积分或累积"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Discrete-Time Integrator 模块替代 Integrator 模块来创建纯离散模型。使用 Discrete-Time Integrator 模块，您可以： 在模块对话框上定义初始条件，或作为模块的输入、定义输入增益 (K) 值、输出模块状态、定义积分的上限和下限、使用其他重置输入重置状态。 对于第一个时间步，模块状态为 n = 0，具有初始输出 y(0) = IC 或初始状态 x(0) = IC，具体取决于初始条件设置参数值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("External reset", "input", "外部重置信号 标量"),
    ("IC", "input", "状态的初始条件 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "输入的离散时间积分或累积 标量 | 向量 | 矩阵"),
    ("Port_2", "output", "饱和输出 标量 | 向量 | 矩阵"),
    ("Port_3", "output", "状态输出 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Integrator method", "积分器方法", "累积方法", "choice", "Integration: Forward Euler"),
    ("Gain value", "增益值", "与积分器输入相乘的值", "value", "1.0"),
    ("External reset", "外部重置", "选择何时将状态重置为初始条件", "choice", "none"),
    ("Initial condition source", "初始条件来源", "使用外部信号设置初始条件的选项", "choice", "internal"),
    ("Initial condition", "初始条件", "状态的初始条件", "value", "0"),
    ("Initial condition setting", "初始条件设置", "选择应用初始条件的位置", "choice", "Auto"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Limit output", "限制输出", "将模块输出值限制在指定范围内", "toggle", "off"),
    ("Upper saturation limit", "饱和上限", "指定积分的上限", "value", "inf"),
    ("Lower saturation limit", "饱和下限", "指定积分的下限", "value", "-inf"),
    ("Show saturation port", "显示饱和端口", "启用饱和输出端口", "toggle", "off"),
    ("Show state port", "显示状态端口", "启用状态输出端口", "toggle", "off"),
    ("Ignore limit and reset when linearizing", "线性化时忽略限制和重置", "将模块视为不可重置", "toggle", "off"),
    ("Output minimum", "输出最小值", "范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "输出最大值", "范围检查的最大输出值", "value", "[]"),
    ("Data type", "数据类型", "输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "指定定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Mode", "模式", "选择数据类型模式", "choice", "Inherit"),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Signedness", "符号性", "定点数据的符号性", "choice", "Signed"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Scaling", "定标", "定标定点数据的方法", "choice", "Best precision"),
    ("Fraction length", "小数长度", "指定定点数据类型的小数长度", "value", "0"),
    ("Slope", "斜率", "指定定点数据类型的斜率", "value", "2^0"),
    ("Bias", "偏置", "指定定点数据类型的偏置", "value", "0"),
    ("State name", "状态名称", "模块状态的唯一名称", "choice", "''"),
    ("State name must resolve to Simulink signal object", "状态名称必须解析为 Simulink 信号对象", "要求状态名称解析为信号对象的选项", "toggle", "off"),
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
    # 积分器方法：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("累积方法 = 集成:前向欧拉")
    elif _same(_v, "Integration: Forward Euler"):
        parts.append("累积方法 = 集成:前向欧拉")
    elif _same(_v, "Integration: Backward Euler"):
        parts.append("累积方法 = 集成:后向欧拉")
    elif _same(_v, "Integration: Trapezoidal"):
        parts.append("累积方法 = 集成:梯形")
    elif _same(_v, "Accumulation: Forward Euler"):
        parts.append("累积方法 = 累加:前向欧拉")
    elif _same(_v, "Accumulation: Backward Euler"):
        parts.append("累积方法 = 累加:后向欧拉")
    elif _same(_v, "Accumulation: Trapezoidal"):
        parts.append("累积方法 = 累加:梯形")
    else:
        parts.append("累积方法 = " + _one(_v))
    # 增益值：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain value")
    if _v in (None, ''):
        parts.append("与积分器输入相乘的值 = 1.0")
    else:
        parts.append("与积分器输入相乘的值 = " + _one(_v))
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("选择何时将状态重置为初始条件 = 无")
    elif _same(_v, "none"):
        parts.append("选择何时将状态重置为初始条件 = 无")
    elif _same(_v, "rising"):
        parts.append("选择何时将状态重置为初始条件 = 上升沿")
    elif _same(_v, "falling"):
        parts.append("选择何时将状态重置为初始条件 = 下降沿")
    elif _same(_v, "either"):
        parts.append("选择何时将状态重置为初始条件 = 任一沿")
    elif _same(_v, "level"):
        parts.append("选择何时将状态重置为初始条件 = 电平")
    elif _same(_v, "sampled level"):
        parts.append("选择何时将状态重置为初始条件 = 采样电平")
    else:
        parts.append("选择何时将状态重置为初始条件 = " + _one(_v))
    # 初始条件来源：选择量，按文档取值分支
    _v = _get(values, "Initial condition source")
    if _v is None:
        parts.append("使用外部信号设置初始条件的选项 = 内部")
    elif _same(_v, "internal"):
        parts.append("使用外部信号设置初始条件的选项 = 内部")
    elif _same(_v, "external"):
        parts.append("使用外部信号设置初始条件的选项 = 外部")
    else:
        parts.append("使用外部信号设置初始条件的选项 = " + _one(_v))
    # 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v in (None, ''):
        parts.append("状态的初始条件 = 0")
    else:
        parts.append("状态的初始条件 = " + _one(_v))
    # 初始条件设置：选择量，按文档取值分支
    _v = _get(values, "Initial condition setting")
    if _v is None:
        parts.append("选择应用初始条件的位置 = 自动")
    elif _same(_v, "Auto"):
        parts.append("选择应用初始条件的位置 = 自动")
    elif _same(_v, "Output"):
        parts.append("选择应用初始条件的位置 = 输出")
    elif _same(_v, "Compatibility"):
        parts.append("选择应用初始条件的位置 = 兼容性")
    else:
        parts.append("选择应用初始条件的位置 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 限制输出：开关量，if/else 分支
    _v = _get(values, "Limit output")
    if _v is None:
        parts.append("将模块输出值限制在指定范围内 = 关")
    elif _on(_v):
        parts.append("将模块输出值限制在指定范围内 = 开")
    else:
        parts.append("将模块输出值限制在指定范围内 = 关")
    # 饱和上限：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper saturation limit")
    if _v in (None, ''):
        parts.append("指定积分的上限 = inf")
    else:
        parts.append("指定积分的上限 = " + _one(_v))
    # 饱和下限：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower saturation limit")
    if _v in (None, ''):
        parts.append("指定积分的下限 = -inf")
    else:
        parts.append("指定积分的下限 = " + _one(_v))
    # 显示饱和端口：开关量，if/else 分支
    _v = _get(values, "Show saturation port")
    if _v is None:
        parts.append("启用饱和输出端口 = 关")
    elif _on(_v):
        parts.append("启用饱和输出端口 = 开")
    else:
        parts.append("启用饱和输出端口 = 关")
    # 显示状态端口：开关量，if/else 分支
    _v = _get(values, "Show state port")
    if _v is None:
        parts.append("启用状态输出端口 = 关")
    elif _on(_v):
        parts.append("启用状态输出端口 = 开")
    else:
        parts.append("启用状态输出端口 = 关")
    # 线性化时忽略限制和重置：开关量，if/else 分支
    _v = _get(values, "Ignore limit and reset when linearizing")
    if _v is None:
        parts.append("将模块视为不可重置 = 关")
    elif _on(_v):
        parts.append("将模块视为不可重置 = 开")
    else:
        parts.append("将模块视为不可重置 = 关")
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小输出值 = []")
    else:
        parts.append("范围检查的最小输出值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大输出值 = []")
    else:
        parts.append("范围检查的最大输出值 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    elif _on(_v):
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 开")
    else:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("指定定点运算的舍入模式 = 向下")
    else:
        parts.append("指定定点运算的舍入模式 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # 模式：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("选择数据类型模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("选择数据类型模式 = Inherit")
    elif _same(_v, "Built in"):
        parts.append("选择数据类型模式 = Built in")
    elif _same(_v, "Fixed Point"):
        parts.append("选择数据类型模式 = Fixed Point")
    else:
        parts.append("选择数据类型模式 = " + _one(_v))
    # 数据类型覆盖：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("为此信号指定数据类型覆盖模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("为此信号指定数据类型覆盖模式 = Inherit")
    elif _same(_v, "Off"):
        parts.append("为此信号指定数据类型覆盖模式 = Off")
    else:
        parts.append("为此信号指定数据类型覆盖模式 = " + _one(_v))
    # 符号性：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("定点数据的符号性 = 有符号")
    elif _same(_v, "Signed"):
        parts.append("定点数据的符号性 = 有符号")
    elif _same(_v, "Unsigned"):
        parts.append("定点数据的符号性 = 无符号")
    else:
        parts.append("定点数据的符号性 = " + _one(_v))
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
    # 定标：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("定标定点数据的方法 = 最佳精度")
    elif _same(_v, "Best precision"):
        parts.append("定标定点数据的方法 = 最佳精度")
    elif _same(_v, "Binary point"):
        parts.append("定标定点数据的方法 = 二进制小数点")
    elif _same(_v, "Slope and bias"):
        parts.append("定标定点数据的方法 = 斜率和偏置")
    else:
        parts.append("定标定点数据的方法 = " + _one(_v))
    # 小数长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("指定定点数据类型的小数长度 = 0")
    else:
        parts.append("指定定点数据类型的小数长度 = " + _one(_v))
    # 斜率：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("指定定点数据类型的斜率 = 2^0")
    else:
        parts.append("指定定点数据类型的斜率 = " + _one(_v))
    # 偏置：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("指定定点数据类型的偏置 = 0")
    else:
        parts.append("指定定点数据类型的偏置 = " + _one(_v))
    # 状态名称：选择量，按文档取值分支
    _v = _get(values, "State name")
    if _v is None:
        parts.append("模块状态的唯一名称 = ''")
    elif _same(_v, "''"):
        parts.append("模块状态的唯一名称 = ''")
    elif _same(_v, "alphanumeric string"):
        parts.append("模块状态的唯一名称 = 字母数字字符串")
    else:
        parts.append("模块状态的唯一名称 = " + _one(_v))
    # 状态名称必须解析为 Simulink 信号对象：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("要求状态名称解析为信号对象的选项 = 关")
    elif _on(_v):
        parts.append("要求状态名称解析为信号对象的选项 = 开")
    else:
        parts.append("要求状态名称解析为信号对象的选项 = 关")

