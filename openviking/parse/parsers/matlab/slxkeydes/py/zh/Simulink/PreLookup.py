# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Lookup Tables/Prelookup.md
"""块描述：PreLookup（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PreLookup"
TITLE = "Prelookup"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/Prelookup.md",
    "Simulink/Quick Insert/Lookup Tables/Index_Search.md",
    "HDL Coder/Lookup Tables/Prelookup.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算 Interpolation Using Prelookup 模块的索引和区间比"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Prelookup 模块计算索引和区间比，这些数据说明输入值 u 与断点数据集的相对关系。Prelookup 模块最适合与 Interpolation Using Prelookup 模块结合使用。将生成的索引和区间比值馈送给 Interpolation Using Prelookup 模块，以便对 n 维表进行插值。这两个模块采用分布式算法。二者结合使用时，执行的运算与 n-D Lookup Table 模块中的积分算法相同。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号， u 标量 | 向量 | 矩阵"),
    ("bp", "input", "断点数据 实数值信号的一维向量"),
    ("k", "output", "包含输入 u 的区间的索引 标量 | 向量 | 矩阵"),
    ("f", "output", "表示区间 k 内输入 u 的归一化位置的小数 标量 | 向量 | 矩阵"),
    ("Port_2", "output", "包含索引 k 和区间比 f 的总线 总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specification", "设定", "选择如何输入断点数据", "choice", "Explicit values"),
    ("Source", "源", "指定断点数据的来源", "choice", "Dialog"),
    ("Value", "值", "断点数据值", "value", "[10:10:110]"),
    ("First point", "第一个点", "等间距断点数据中的第一个点", "value", "10"),
    ("Spacing", "间距", "等间距断点之间的间距", "value", "10"),
    ("Number of points", "点数", "等间距点数量", "value", "11"),
    ("Name", "名称", "Simulink.Breakpoint 对象的名称", "choice", "default"),
    ("Output selection", "输出选择", "指定模块输出的信号", "choice", "Index and fraction"),
    ("Index search method", "索引搜索方法", "搜索断点数据的方法", "choice", "Binary search"),
    ("Begin index search using previous index result", "使用上一个索引结果开始索引搜索", "使用在上一个时间步中找到的索引开始搜索", "toggle", "off"),
    ("Extrapolation method", "外插方法", "处理超出范围的输入值的方法", "choice", "Clip"),
    ("Use last breakpoint for input at or above upper limit", "将最后一个断点用于等于或高于上限的输入", "处理等于或高于上限的输入的方法", "toggle", "off"),
    ("Assume input is within range", "假设输入在范围内", "检查输入值是否超出范围的选项", "toggle", "off"),
    ("Diagnostic for out-of-range input", "输入超出范围的诊断", "当输入超出范围时的模块操作", "choice", "None"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Breakpoint", "断点", "断点数据类型", "value", "Inherit: Same as input"),
    ("Index", "索引", "索引数据类型", "value", "uint32"),
    ("Fraction", "区间比", "区间比数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Output", "输出", "输出数据类型", "choice", "Inherit: auto"),
    ("Breakpoint Minimum", "断点最小值", "最小值断点数据可以有", "value", "[]"),
    ("Breakpoint Maximum", "断点最大值", "最大值断点数据可以有", "value", "[]"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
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
    # 设定：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("选择如何输入断点数据 = 显式值")
    elif _same(_v, "Explicit values"):
        parts.append("选择如何输入断点数据 = 显式值")
    elif _same(_v, "Even spacing"):
        parts.append("选择如何输入断点数据 = 等间距")
    elif _same(_v, "Breakpoint object"):
        parts.append("选择如何输入断点数据 = 断点对象")
    else:
        parts.append("选择如何输入断点数据 = " + _one(_v))
    # 源：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("指定断点数据的来源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("指定断点数据的来源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("指定断点数据的来源 = 输入端口")
    else:
        parts.append("指定断点数据的来源 = " + _one(_v))
    # 值：要填值或数据，取实例值或占位符
    _v = _get(values, "Value")
    if _v in (None, ''):
        parts.append("断点数据值 = [10:10:110]")
    else:
        parts.append("断点数据值 = " + _one(_v))
    # 第一个点：要填值或数据，取实例值或占位符
    _v = _get(values, "First point")
    if _v in (None, ''):
        parts.append("等间距断点数据中的第一个点 = 10")
    else:
        parts.append("等间距断点数据中的第一个点 = " + _one(_v))
    # 间距：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing")
    if _v in (None, ''):
        parts.append("等间距断点之间的间距 = 10")
    else:
        parts.append("等间距断点之间的间距 = " + _one(_v))
    # 点数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of points")
    if _v in (None, ''):
        parts.append("等间距点数量 = 11")
    else:
        parts.append("等间距点数量 = " + _one(_v))
    # 名称：选择量，按文档取值分支
    _v = _get(values, "Name")
    if _v is None:
        parts.append("Simulink.Breakpoint 对象的名称 = 无默认值")
    elif _same(_v, "default"):
        parts.append("Simulink.Breakpoint 对象的名称 = 无默认值")
    elif _same(_v, "Simulink.Breakpoint object"):
        parts.append("Simulink.Breakpoint 对象的名称 = Simulink.Breakpoint 对象")
    else:
        parts.append("Simulink.Breakpoint 对象的名称 = " + _one(_v))
    # 输出选择：选择量，按文档取值分支
    _v = _get(values, "Output selection")
    if _v is None:
        parts.append("指定模块输出的信号 = 索引和区间比")
    elif _same(_v, "Index and fraction"):
        parts.append("指定模块输出的信号 = 索引和区间比")
    elif _same(_v, "Index and fraction as bus"):
        parts.append("指定模块输出的信号 = 索引和区间比作为总线")
    elif _same(_v, "Index only"):
        parts.append("指定模块输出的信号 = 仅索引")
    else:
        parts.append("指定模块输出的信号 = " + _one(_v))
    # 索引搜索方法：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("搜索断点数据的方法 = 二分搜索")
    elif _same(_v, "Binary search"):
        parts.append("搜索断点数据的方法 = 二分搜索")
    elif _same(_v, "Linear search"):
        parts.append("搜索断点数据的方法 = 线性搜索")
    elif _same(_v, "Evenly spaced points"):
        parts.append("搜索断点数据的方法 = 等间距点")
    else:
        parts.append("搜索断点数据的方法 = " + _one(_v))
    # 使用上一个索引结果开始索引搜索：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("使用在上一个时间步中找到的索引开始搜索 = 关")
    elif _on(_v):
        parts.append("使用在上一个时间步中找到的索引开始搜索 = 开")
    else:
        parts.append("使用在上一个时间步中找到的索引开始搜索 = 关")
    # 外插方法：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("处理超出范围的输入值的方法 = 裁剪")
    elif _same(_v, "Clip"):
        parts.append("处理超出范围的输入值的方法 = 裁剪")
    elif _same(_v, "Linear"):
        parts.append("处理超出范围的输入值的方法 = 线性")
    else:
        parts.append("处理超出范围的输入值的方法 = " + _one(_v))
    # 将最后一个断点用于等于或高于上限的输入：开关量，if/else 分支
    _v = _get(values, "Use last breakpoint for input at or above upper limit")
    if _v is None:
        parts.append("处理等于或高于上限的输入的方法 = 关")
    elif _on(_v):
        parts.append("处理等于或高于上限的输入的方法 = 开")
    else:
        parts.append("处理等于或高于上限的输入的方法 = 关")
    # 假设输入在范围内：开关量，if/else 分支
    _v = _get(values, "Assume input is within range")
    if _v is None:
        parts.append("检查输入值是否超出范围的选项 = 关")
    elif _on(_v):
        parts.append("检查输入值是否超出范围的选项 = 开")
    else:
        parts.append("检查输入值是否超出范围的选项 = 关")
    # 输入超出范围的诊断：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for out-of-range input")
    if _v is None:
        parts.append("当输入超出范围时的模块操作 = 无")
    elif _same(_v, "None"):
        parts.append("当输入超出范围时的模块操作 = 无")
    elif _same(_v, "Warning"):
        parts.append("当输入超出范围时的模块操作 = 警告")
    elif _same(_v, "Error"):
        parts.append("当输入超出范围时的模块操作 = 错误")
    else:
        parts.append("当输入超出范围时的模块操作 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 断点：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoint")
    if _v in (None, ''):
        parts.append("断点数据类型 = Inherit: Same as input")
    else:
        parts.append("断点数据类型 = " + _one(_v))
    # 索引：要填值或数据，取实例值或占位符
    _v = _get(values, "Index")
    if _v in (None, ''):
        parts.append("索引数据类型 = uint32")
    else:
        parts.append("索引数据类型 = " + _one(_v))
    # 区间比：选择量，按文档取值分支
    _v = _get(values, "Fraction")
    if _v is None:
        parts.append("区间比数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("区间比数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "double"):
        parts.append("区间比数据类型 = double")
    elif _same(_v, "single"):
        parts.append("区间比数据类型 = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("区间比数据类型 = fixdt(1,16,0)")
    else:
        parts.append("区间比数据类型 = " + _one(_v))
    # 输出：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 = Inherit: auto")
    elif _same(_v, "Inherit: auto"):
        parts.append("输出数据类型 = Inherit: auto")
    elif _same(_v, "bus:"):
        parts.append("输出数据类型 = bus:")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 断点最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoint Minimum")
    if _v in (None, ''):
        parts.append("最小值断点数据可以有 = []")
    else:
        parts.append("最小值断点数据可以有 = " + _one(_v))
    # 断点最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoint Maximum")
    if _v in (None, ''):
        parts.append("最大值断点数据可以有 = []")
    else:
        parts.append("最大值断点数据可以有 = " + _one(_v))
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
        parts.append("定点运算的舍入模式 = 向下")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))

