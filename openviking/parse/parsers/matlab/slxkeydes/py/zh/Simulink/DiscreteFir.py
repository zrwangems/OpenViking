# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Discrete/Discrete_FIR_Filter.md
"""块描述：DiscreteFir（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DiscreteFir"
TITLE = "Discrete FIR Filter"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Discrete/Discrete_FIR_Filter.md",
    "DSP System Toolbox/Filtering/Filter Implementations/Discrete_FIR_Filter.md",
    "HDL Coder/Discrete/Discrete_FIR_Filter.md",
    "HDL Coder/HDL Floating Point Operations/Discrete_FIR_Filter.md",
    "DSP System Toolbox HDL Support/Filtering/Discrete_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "构建 FIR 滤波器模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Discrete FIR Filter 模块使用指定的数字 FIR 滤波器单独对输入信号的每个通道进行滤波。该模块可以实现系数固定的静态滤波器以及系数随时间变化的时变滤波器。您可以在仿真期间调整静态滤波器的系数。 此模块随时间的推移单独对输入信号的每个通道进行滤波。输入处理参数用于指定该模块将输入的每个元素作为独立通道处理（基于采样的处理）还是将输入的每个列作为独立通道处理（基于帧的处理）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Num", "input", "滤波器系数 标量 | 向量"),
    ("External reset", "input", "外部重置信号 标量"),
    ("⎍", "input", "启用信号 标量"),
    ("Port_1", "output", "滤波后的输出信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "系数来源", "系数的信源", "choice", "Dialog parameters"),
    ("Filter structure", "滤波器结构", "滤波器结构", "choice", "Direct form"),
    ("Coefficients", "系数", "滤波器系数", "value", "[0.5 0.5]"),
    ("Input processing", "输入处理", "基于采样或基于帧的处理", "choice", "(sample based)"),
    ("Initial states", "初始状态", "滤波器状态的初始条件", "value", "0"),
    ("Show enable port", "显示使能端口", "创建使能端口", "toggle", "off"),
    ("External reset", "外部重置", "外部状态重置", "choice", "None"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("View Filter Response", "查看滤波器响应", "查看滤波器响应 按钮", "action", None),
    ("Tap sum", "抽头总和", "抽头加和数据类型", "value", "Inherit: Same as input"),
    ("Coefficients minimum", "系数最小值", "系数的最小值", "value", "[]"),
    ("Coefficients maximum", "系数最大值", "系数的最大值", "value", "[]"),
    ("Product output", "乘积输出", "乘积输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Accumulator", "累加器", "累加器数据类型", "value", "Inherit: Inherit via internal rule"),
    ("State", "状态", "状态数据类型", "value", "Inherit: Same as accumulator"),
    ("Output", "输出", "输出数据类型", "value", "Inherit: Same as accumulator"),
    ("Output minimum", "输出最小值", "范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "输出最大值", "范围检查的最大输出值", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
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
    # 系数来源：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("系数的信源 = 对话框参数")
    elif _same(_v, "Dialog parameters"):
        parts.append("系数的信源 = 对话框参数")
    elif _same(_v, "Input port"):
        parts.append("系数的信源 = 输入端口")
    else:
        parts.append("系数的信源 = " + _one(_v))
    # 滤波器结构：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("滤波器结构 = 直接型")
    elif _same(_v, "Direct form"):
        parts.append("滤波器结构 = 直接型")
    elif _same(_v, "Direct form symmetric"):
        parts.append("滤波器结构 = 直接型对称")
    elif _same(_v, "Direct form antisymmetric"):
        parts.append("滤波器结构 = 直接型反对称")
    elif _same(_v, "Direct form transposed"):
        parts.append("滤波器结构 = 直接型转置")
    elif _same(_v, "Lattice MA"):
        parts.append("滤波器结构 = 格型 MA")
    else:
        parts.append("滤波器结构 = " + _one(_v))
    # 系数：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("滤波器系数 = [0.5 0.5]")
    else:
        parts.append("滤波器系数 = " + _one(_v))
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
    # 初始状态：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states")
    if _v in (None, ''):
        parts.append("滤波器状态的初始条件 = 0")
    else:
        parts.append("滤波器状态的初始条件 = " + _one(_v))
    # 显示使能端口：开关量，if/else 分支
    _v = _get(values, "Show enable port")
    if _v is None:
        parts.append("创建使能端口 = 关")
    elif _on(_v):
        parts.append("创建使能端口 = 开")
    else:
        parts.append("创建使能端口 = 关")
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
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 查看滤波器响应：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
    # 抽头总和：要填值或数据，取实例值或占位符
    _v = _get(values, "Tap sum")
    if _v in (None, ''):
        parts.append("抽头加和数据类型 = Inherit: Same as input")
    else:
        parts.append("抽头加和数据类型 = " + _one(_v))
    # 系数最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients minimum")
    if _v in (None, ''):
        parts.append("系数的最小值 = []")
    else:
        parts.append("系数的最小值 = " + _one(_v))
    # 系数最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients maximum")
    if _v in (None, ''):
        parts.append("系数的最大值 = []")
    else:
        parts.append("系数的最大值 = " + _one(_v))
    # 乘积输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Product output")
    if _v in (None, ''):
        parts.append("乘积输出数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("乘积输出数据类型 = " + _one(_v))
    # 累加器：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator")
    if _v in (None, ''):
        parts.append("累加器数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("累加器数据类型 = " + _one(_v))
    # 状态：要填值或数据，取实例值或占位符
    _v = _get(values, "State")
    if _v in (None, ''):
        parts.append("状态数据类型 = Inherit: Same as accumulator")
    else:
        parts.append("状态数据类型 = " + _one(_v))
    # 输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: Same as accumulator")
    else:
        parts.append("输出数据类型 = " + _one(_v))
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

