# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Discrete/Discrete_Filter.md
"""块描述：DiscreteFilter（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DiscreteFilter"
TITLE = "Discrete Filter"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Discrete/Discrete_Filter.md",
    "Simulink/Quick Insert/Discrete/Discrete_Filter.md",
    "DSP System Toolbox/Filtering/Filter Implementations/Discrete_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "构建无限冲激响应 (IIR) 滤波器模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Discrete Filter 模块使用指定的数字 IIR 滤波器单独对输入信号的每个通道进行滤波。您可以将滤波器结构指定为 Direct form I、Direct form I transposed、Direct form II 或 Direct form II transposed。该模块实现了具有固定系数的静态滤波器。您可以调整这些静态滤波器的系数。 此模块随时间的推移单独对输入信号的每个通道进行滤波。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Num", "input", "分子系数 标量 | 向量"),
    ("Den", "input", "分母系数 标量 | 向量"),
    ("External reset", "input", "外部重置信号 标量"),
    ("x0", "input", "初始状态 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "滤波后的输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter structure", "滤波器结构", "滤波器结构 直接", "choice", "II"),
    ("Numerator Source", "分子源", "分子系数的信源", "choice", "Dialog"),
    ("Numerator Value", "分子值", "分子系数", "value", "[1]"),
    ("Denominator Source", "分母源", "分母系数的信源", "choice", "Dialog"),
    ("Denominator Value", "分母值", "分母系数", "value", "[1 0.5]"),
    ("Initial states Source", "初始状态源", "初始状态的信源", "choice", "Dialog"),
    ("Initial states Value", "初始状态值", "初始滤波器状态", "value", "0"),
    ("Initial states on numerator side", "初始分子状态", "初始分子状态", "value", "0"),
    ("Initial states on denominator side", "初始分母状态", "初始分母状态", "value", "0"),
    ("External reset", "外部重置", "外部状态重置", "choice", "None"),
    ("Input processing", "输入处理", "基于采样或基于帧的处理", "choice", "(sample based)"),
    ("Optimize by skipping divide by leading denominator coefficient (a0)", "通过跳过除以分母首项系数(a0)进行优化", "跳过除以 a0 的运算", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("View Filter Response", "查看滤波器响应", "查看滤波器响应 按钮", "action", None),
    ("State", "状态", "状态数据类型", "choice", "Inherit: Same as input"),
    ("Numerator coefficients", "分子系数", "分子系数数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Numerator coefficient minimum", "分子系数最小值", "分子系数的最小值", "value", "[]"),
    ("Numerator coefficient maximum", "分子系数最大值", "分子系数的最大值", "value", "[]"),
    ("Numerator product output", "分子乘积输出", "分子乘积输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Numerator accumulator", "分子累加器", "分子累加器数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Denominator coefficients", "分母系数", "分母系数数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Denominator coefficient minimum", "分母系数最小值", "分母系数的最小值", "value", "[]"),
    ("Denominator coefficient maximum", "分母系数最大值", "分母系数的最大值", "value", "[]"),
    ("Denominator product output", "分母乘积输出", "分母乘积输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Denominator accumulator", "分母累加器", "分母累加器数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Output", "输出", "输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Output minimum", "输出最小值", "输出的最小值", "value", "[]"),
    ("Output maximum", "输出最大值", "输出的最大值", "value", "[]"),
    ("Multiplicand data type", "被乘数数据类型", "被乘数数据类型", "choice", "Inherit: Same as input"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("State name", "状态名称", "为每个状态指定唯一名称", "choice", "' '"),
    ("State name must resolve to Simulink signal object", "状态名称必须解析为 Simulink 信号对象", "要求将状态名称解析为信号对象", "toggle", "off"),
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
    # 滤波器结构：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("滤波器结构 直接 = II 型")
    elif _same(_v, "II"):
        parts.append("滤波器结构 直接 = II 型")
    elif _same(_v, "Direct form I transposed"):
        parts.append("滤波器结构 直接 = 直接 I 型转置")
    elif _same(_v, "Direct form I"):
        parts.append("滤波器结构 直接 = 直接 I 型")
    elif _same(_v, "Direct form II transposed"):
        parts.append("滤波器结构 直接 = 直接 II 型转置")
    else:
        parts.append("滤波器结构 直接 = " + _one(_v))
    # 分子源：选择量，按文档取值分支
    _v = _get(values, "Numerator Source")
    if _v is None:
        parts.append("分子系数的信源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("分子系数的信源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("分子系数的信源 = 输入端口")
    else:
        parts.append("分子系数的信源 = " + _one(_v))
    # 分子值：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator Value")
    if _v in (None, ''):
        parts.append("分子系数 = [1]")
    else:
        parts.append("分子系数 = " + _one(_v))
    # 分母源：选择量，按文档取值分支
    _v = _get(values, "Denominator Source")
    if _v is None:
        parts.append("分母系数的信源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("分母系数的信源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("分母系数的信源 = 输入端口")
    else:
        parts.append("分母系数的信源 = " + _one(_v))
    # 分母值：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator Value")
    if _v in (None, ''):
        parts.append("分母系数 = [1 0.5]")
    else:
        parts.append("分母系数 = " + _one(_v))
    # 初始状态源：选择量，按文档取值分支
    _v = _get(values, "Initial states Source")
    if _v is None:
        parts.append("初始状态的信源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("初始状态的信源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("初始状态的信源 = 输入端口")
    else:
        parts.append("初始状态的信源 = " + _one(_v))
    # 初始状态值：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states Value")
    if _v in (None, ''):
        parts.append("初始滤波器状态 = 0")
    else:
        parts.append("初始滤波器状态 = " + _one(_v))
    # 初始分子状态：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states on numerator side")
    if _v in (None, ''):
        parts.append("初始分子状态 = 0")
    else:
        parts.append("初始分子状态 = " + _one(_v))
    # 初始分母状态：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states on denominator side")
    if _v in (None, ''):
        parts.append("初始分母状态 = 0")
    else:
        parts.append("初始分母状态 = " + _one(_v))
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("外部状态重置 = 无")
    elif _same(_v, "None"):
        parts.append("外部状态重置 = 无")
    elif _same(_v, "Rising"):
        parts.append("外部状态重置 = 上升沿")
    elif _same(_v, "Falling"):
        parts.append("外部状态重置 = 下降沿")
    elif _same(_v, "Either"):
        parts.append("外部状态重置 = 任一沿")
    elif _same(_v, "Level"):
        parts.append("外部状态重置 = 电平")
    elif _same(_v, "Level hold"):
        parts.append("外部状态重置 = 电平保持")
    else:
        parts.append("外部状态重置 = " + _one(_v))
    # 输入处理：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("基于采样或基于帧的处理 = 元素作为通道(基于采样)")
    elif _same(_v, "(sample based)"):
        parts.append("基于采样或基于帧的处理 = 元素作为通道(基于采样)")
    elif _same(_v, "Columns as channels (frame based)"):
        parts.append("基于采样或基于帧的处理 = 列作为通道(基于帧)")
    else:
        parts.append("基于采样或基于帧的处理 = " + _one(_v))
    # 通过跳过除以分母首项系数(a0)进行优化：开关量，if/else 分支
    _v = _get(values, "Optimize by skipping divide by leading denominator coefficient (a0)")
    if _v is None:
        parts.append("跳过除以 a0 的运算 = 关")
    elif _on(_v):
        parts.append("跳过除以 a0 的运算 = 开")
    else:
        parts.append("跳过除以 a0 的运算 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 查看滤波器响应：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
    # 状态：选择量，按文档取值分支
    _v = _get(values, "State")
    if _v is None:
        parts.append("状态数据类型 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("状态数据类型 = Inherit: Same as input")
    elif _same(_v, "int8"):
        parts.append("状态数据类型 = int8")
    elif _same(_v, "int16"):
        parts.append("状态数据类型 = int16")
    elif _same(_v, "int32"):
        parts.append("状态数据类型 = int32")
    elif _same(_v, "int64"):
        parts.append("状态数据类型 = int64")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("状态数据类型 = fixdt(1,16,0)")
    else:
        parts.append("状态数据类型 = " + _one(_v))
    # 分子系数：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator coefficients")
    if _v in (None, ''):
        parts.append("分子系数数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("分子系数数据类型 = " + _one(_v))
    # 分子系数最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator coefficient minimum")
    if _v in (None, ''):
        parts.append("分子系数的最小值 = []")
    else:
        parts.append("分子系数的最小值 = " + _one(_v))
    # 分子系数最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator coefficient maximum")
    if _v in (None, ''):
        parts.append("分子系数的最大值 = []")
    else:
        parts.append("分子系数的最大值 = " + _one(_v))
    # 分子乘积输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator product output")
    if _v in (None, ''):
        parts.append("分子乘积输出数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("分子乘积输出数据类型 = " + _one(_v))
    # 分子累加器：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator accumulator")
    if _v in (None, ''):
        parts.append("分子累加器数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("分子累加器数据类型 = " + _one(_v))
    # 分母系数：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator coefficients")
    if _v in (None, ''):
        parts.append("分母系数数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("分母系数数据类型 = " + _one(_v))
    # 分母系数最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator coefficient minimum")
    if _v in (None, ''):
        parts.append("分母系数的最小值 = []")
    else:
        parts.append("分母系数的最小值 = " + _one(_v))
    # 分母系数最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator coefficient maximum")
    if _v in (None, ''):
        parts.append("分母系数的最大值 = []")
    else:
        parts.append("分母系数的最大值 = " + _one(_v))
    # 分母乘积输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator product output")
    if _v in (None, ''):
        parts.append("分母乘积输出数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("分母乘积输出数据类型 = " + _one(_v))
    # 分母累加器：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator accumulator")
    if _v in (None, ''):
        parts.append("分母累加器数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("分母累加器数据类型 = " + _one(_v))
    # 输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("输出数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("输出的最小值 = []")
    else:
        parts.append("输出的最小值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("输出的最大值 = []")
    else:
        parts.append("输出的最大值 = " + _one(_v))
    # 被乘数数据类型：选择量，按文档取值分支
    _v = _get(values, "Multiplicand data type")
    if _v is None:
        parts.append("被乘数数据类型 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("被乘数数据类型 = Inherit: Same as input")
    elif _same(_v, "int8"):
        parts.append("被乘数数据类型 = int8")
    elif _same(_v, "int16"):
        parts.append("被乘数数据类型 = int16")
    elif _same(_v, "int32"):
        parts.append("被乘数数据类型 = int32")
    elif _same(_v, "int64"):
        parts.append("被乘数数据类型 = int64")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("被乘数数据类型 = fixdt(1,16,0)")
    else:
        parts.append("被乘数数据类型 = " + _one(_v))
    # 锁定数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = 向下")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # 状态名称：选择量，按文档取值分支
    _v = _get(values, "State name")
    if _v is None:
        parts.append("为每个状态指定唯一名称 = ' '")
    elif _same(_v, "' '"):
        parts.append("为每个状态指定唯一名称 = ' '")
    elif _same(_v, "'position'"):
        parts.append("为每个状态指定唯一名称 = 'position'")
    elif _same(_v, "（'a', 'b', 'c'）"):
        parts.append("为每个状态指定唯一名称 = （'a', 'b', 'c'）")
    elif _same(_v, "a"):
        parts.append("为每个状态指定唯一名称 = a")
    else:
        parts.append("为每个状态指定唯一名称 = " + _one(_v))
    # 状态名称必须解析为 Simulink 信号对象：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("要求将状态名称解析为信号对象 = 关")
    elif _on(_v):
        parts.append("要求将状态名称解析为信号对象 = 开")
    else:
        parts.append("要求将状态名称解析为信号对象 = 关")

