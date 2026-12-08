# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Lookup Tables/n_D_Lookup_Table.md
"""块描述：Lookup_n-D（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Lookup_n-D"
TITLE = "n-D Lookup Table"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/n_D_Lookup_Table.md",
    "Simulink/Lookup Tables/b_1_D_Lookup_Table.md",
    "Simulink/Lookup Tables/b_2_D_Lookup_Table.md",
    "Simulink/Quick Insert/Lookup Tables/b_3_D_Lookup_Table.md",
    "Simulink/Quick Insert/Lookup Tables/Lookup_with_Akima_spline_Interpolation.md",
    "Simulink/Quick Insert/Lookup Tables/Lookup_with_Linear_Lagrange_Interpolation.md",
    "Simulink/Quick Insert/Lookup Tables/Lookup_with_Linear_Point_slope_Interpolation.md",
    "HDL Coder/Lookup Tables/n_D_Lookup_Table.md",
    "HDL Coder/Lookup Tables/b_1_D_Lookup_Table.md",
    "HDL Coder/Lookup Tables/b_2_D_Lookup_Table.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "逼近 N 维函数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "1-D、2-D 和 n-D Lookup Table 模块计算一个函数的 N 变量采样表示 y=F(x1,x2,x3,...,xN) 其中函数 F 可以是经验函数。此模块通过查找或插入您使用模块参数定义的值表，将输入映射到输出值。该模块支持均一（常量）、线性（线性点-斜率）、拉格朗日（线性拉格朗日）、最近、三次样条和 Akima 样条插值方法。您可以将这些方法应用于从 1 维到 30 维的表。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u1", "input", "第一个维度（行）输入 标量 | 向量 | 矩阵"),
    ("uN", "input", "第 n 维输入值 标量 | 向量 | 矩阵"),
    ("T", "input", "定义输出值的表 值组成的矩阵，其维度与 表维数 匹配，每个维度与表中每个维度的断点长度匹配"),
    ("bp1", "input", "显式断点值 单调递增值的 1×n 或 n×1 向量"),
    ("bp2", "input", "显式断点值 单调递增值的 1×n 或 n×1 向量"),
    ("bp3", "input", "显式断点值 单调递增值的 1×n 或 n×1 向量"),
    ("Port_1", "output", "通过查找或估算表值计算的输出 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of table dimensions", "表维数", "查找表维度的数量", "choice", "3"),
    ("Data specification", "数据设定", "表和断点的设定方法", "choice", "Table and breakpoints"),
    ("Name", "名称", "查找表对象的名称", "value", "[]"),
    ("Breakpoints specification", "断点设定", "断点设定的方法", "choice", "Explicit values"),
    ("Support tunable size", "支持可调大小", "用于启用可调表大小的选项", "toggle", "off"),
    ("Source", "源", "表和断点数据的源", "choice", "Dialog"),
    ("Tunable size", "可调大小", "每个数组的最大元素数", "value", "-1"),
    ("Table data", "表数据", "定义输出值的表", "value", "reshape(repmat([4 5 6;16 19 20;10 18 23],1,2),[3,3,2])"),
    ("Breakpoints", "断点", "显式断点值，或断点的第一个点和间距", "value", "[10,22,31]"),
    ("First point", "第一个点", "等间距断点数据中的第一个点", "value", "1"),
    ("Spacing", "间距", "等间距断点之间的间距", "value", "1"),
    ("Edit table and breakpoints", "编辑表和断点", "打开“查找表编辑器”对话框 按钮", "action", None),
    ("Interpolation method", "插值方法", "断点值之间插值的方法", "choice", "Linear point-slope"),
    ("Extrapolation method", "外插方法", "处理超出断点向量范围的输入值的方法", "choice", "Linear"),
    ("Index search method", "索引搜索方法", "计算表索引的方法", "choice", "Binary search"),
    ("Apply more accurate and efficient rounding when possible", "尽可能应用更准确高效的舍入", "使用高效舍入到最接近值进行更精确的定点表查找", "toggle", "off"),
    ("Begin index search using previous index result", "使用上一个索引结果开始索引搜索", "开始使用来自上一时间步的索引", "toggle", "off"),
    ("Assume input is within range", "假设输入在范围内", "检查输入值是否超出范围的选项", "toggle", "off"),
    ("Diagnostic for out-of-range input", "输入超出范围的诊断", "当输入超出范围时的模块操作", "choice", "None"),
    ("Apply full precision fixed-point algorithm when possible", "尽可能应用全精度定点算法", "更精确的定点表查找", "toggle", "off"),
    ("Use last table value for inputs at or above last breakpoint", "输入等于或高于最后一个断点时使用最后一个表值", "用于计算最后一个断点上或高于该断点的输入的输出的方法", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Use one input port for all input data", "所有输入数据使用一个输入端口", "只使用一个输入端口", "toggle", "off"),
    ("Table data Minimum", "表数据最小值", "表数据的最小值", "value", "[]"),
    ("Table data Maximum", "表数据最大值", "表数据的最大值", "value", "[]"),
    ("Breakpoints Minimum", "断点最小值", "最小值断点数据可以有", "value", "[]"),
    ("Breakpoints Maximum", "断点最大值", "最大值断点数据可以有", "value", "[]"),
    ("Fraction", "区间比", "区间比数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Intermediate results", "中间结果", "中间结果数据类型", "value", "Inherit: Same as output"),
    ("Output", "输出", "输出数据类型", "value", "Inherit: Same as input"),
    ("Output Minimum", "输出最小值", "范围检查的最小值", "value", "[]"),
    ("Output Maximum", "输出最大值", "范围检查的最大值", "value", "[]"),
    ("Internal rule priority", "内部规则优先级", "进行中间计算的内部规则", "choice", "Speed"),
    ("Require all inputs to have the same data type", "要求所有输入具有相同的数据类型", "要求所有输入具有相同的数据类型", "toggle", "on"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Simplest"),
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
    # 表维数：选择量，按文档取值分支
    _v = _get(values, "Number of table dimensions")
    if _v is None:
        parts.append("查找表维度的数量 = 3")
    elif _same(_v, "3"):
        parts.append("查找表维度的数量 = 3")
    elif _same(_v, "1"):
        parts.append("查找表维度的数量 = 1")
    elif _same(_v, "2"):
        parts.append("查找表维度的数量 = 2")
    elif _same(_v, "4"):
        parts.append("查找表维度的数量 = 4")
    elif _same(_v, "30"):
        parts.append("查找表维度的数量 = 30")
    else:
        parts.append("查找表维度的数量 = " + _one(_v))
    # 数据设定：选择量，按文档取值分支
    _v = _get(values, "Data specification")
    if _v is None:
        parts.append("表和断点的设定方法 = 表和断点")
    elif _same(_v, "Table and breakpoints"):
        parts.append("表和断点的设定方法 = 表和断点")
    elif _same(_v, "Lookup table object"):
        parts.append("表和断点的设定方法 = 查找表对象")
    else:
        parts.append("表和断点的设定方法 = " + _one(_v))
    # 名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("查找表对象的名称 = []")
    else:
        parts.append("查找表对象的名称 = " + _one(_v))
    # 断点设定：选择量，按文档取值分支
    _v = _get(values, "Breakpoints specification")
    if _v is None:
        parts.append("断点设定的方法 = 显式值")
    elif _same(_v, "Explicit values"):
        parts.append("断点设定的方法 = 显式值")
    elif _same(_v, "Even spacing"):
        parts.append("断点设定的方法 = 等间距")
    else:
        parts.append("断点设定的方法 = " + _one(_v))
    # 支持可调大小：开关量，if/else 分支
    _v = _get(values, "Support tunable size")
    if _v is None:
        parts.append("用于启用可调表大小的选项 = 关")
    elif _on(_v):
        parts.append("用于启用可调表大小的选项 = 开")
    else:
        parts.append("用于启用可调表大小的选项 = 关")
    # 源：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("表和断点数据的源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("表和断点数据的源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("表和断点数据的源 = 输入端口")
    else:
        parts.append("表和断点数据的源 = " + _one(_v))
    # 可调大小：要填值或数据，取实例值或占位符
    _v = _get(values, "Tunable size")
    if _v in (None, ''):
        parts.append("每个数组的最大元素数 = -1")
    else:
        parts.append("每个数组的最大元素数 = " + _one(_v))
    # 表数据：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("定义输出值的表 = reshape(repmat([4 5 6;16 19 20;10 18 23],1,2),[3,3,2])")
    else:
        parts.append("定义输出值的表 = " + _one(_v))
    # 断点：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("显式断点值，或断点的第一个点和间距 = [10,22,31]")
    else:
        parts.append("显式断点值，或断点的第一个点和间距 = " + _one(_v))
    # 第一个点：要填值或数据，取实例值或占位符
    _v = _get(values, "First point")
    if _v in (None, ''):
        parts.append("等间距断点数据中的第一个点 = 1")
    else:
        parts.append("等间距断点数据中的第一个点 = " + _one(_v))
    # 间距：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing")
    if _v in (None, ''):
        parts.append("等间距断点之间的间距 = 1")
    else:
        parts.append("等间距断点之间的间距 = " + _one(_v))
    # 编辑表和断点：按钮型，只有帮助说明
    parts.append("打开“查找表编辑器”对话框")
    # 插值方法：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("断点值之间插值的方法 = 线性点-斜率")
    elif _same(_v, "Linear point-slope"):
        parts.append("断点值之间插值的方法 = 线性点-斜率")
    elif _same(_v, "Flat"):
        parts.append("断点值之间插值的方法 = 均一")
    elif _same(_v, "Nearest"):
        parts.append("断点值之间插值的方法 = 最邻近值")
    elif _same(_v, "Linear Lagrange"):
        parts.append("断点值之间插值的方法 = 线性拉格朗日")
    elif _same(_v, "Cubic spline"):
        parts.append("断点值之间插值的方法 = 三次样条")
    elif _same(_v, "Akima spline"):
        parts.append("断点值之间插值的方法 = Akima 样条")
    else:
        parts.append("断点值之间插值的方法 = " + _one(_v))
    # 外插方法：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("处理超出断点向量范围的输入值的方法 = 线性")
    elif _same(_v, "Linear"):
        parts.append("处理超出断点向量范围的输入值的方法 = 线性")
    elif _same(_v, "Clip"):
        parts.append("处理超出断点向量范围的输入值的方法 = 裁剪")
    elif _same(_v, "Cubic spline"):
        parts.append("处理超出断点向量范围的输入值的方法 = 三次样条")
    elif _same(_v, "Akima spline"):
        parts.append("处理超出断点向量范围的输入值的方法 = Akima 样条")
    else:
        parts.append("处理超出断点向量范围的输入值的方法 = " + _one(_v))
    # 索引搜索方法：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("计算表索引的方法 = 二分搜索")
    elif _same(_v, "Binary search"):
        parts.append("计算表索引的方法 = 二分搜索")
    elif _same(_v, "Linear search"):
        parts.append("计算表索引的方法 = 线性搜索")
    elif _same(_v, "Evenly spaced points"):
        parts.append("计算表索引的方法 = 等间距点")
    else:
        parts.append("计算表索引的方法 = " + _one(_v))
    # 尽可能应用更准确高效的舍入：开关量，if/else 分支
    _v = _get(values, "Apply more accurate and efficient rounding when possible")
    if _v is None:
        parts.append("使用高效舍入到最接近值进行更精确的定点表查找 = 关")
    elif _on(_v):
        parts.append("使用高效舍入到最接近值进行更精确的定点表查找 = 开")
    else:
        parts.append("使用高效舍入到最接近值进行更精确的定点表查找 = 关")
    # 使用上一个索引结果开始索引搜索：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("开始使用来自上一时间步的索引 = 关")
    elif _on(_v):
        parts.append("开始使用来自上一时间步的索引 = 开")
    else:
        parts.append("开始使用来自上一时间步的索引 = 关")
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
    # 尽可能应用全精度定点算法：开关量，if/else 分支
    _v = _get(values, "Apply full precision fixed-point algorithm when possible")
    if _v is None:
        parts.append("更精确的定点表查找 = 关")
    elif _on(_v):
        parts.append("更精确的定点表查找 = 开")
    else:
        parts.append("更精确的定点表查找 = 关")
    # 输入等于或高于最后一个断点时使用最后一个表值：开关量，if/else 分支
    _v = _get(values, "Use last table value for inputs at or above last breakpoint")
    if _v is None:
        parts.append("用于计算最后一个断点上或高于该断点的输入的输出的方法 = 关")
    elif _on(_v):
        parts.append("用于计算最后一个断点上或高于该断点的输入的输出的方法 = 开")
    else:
        parts.append("用于计算最后一个断点上或高于该断点的输入的输出的方法 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 所有输入数据使用一个输入端口：开关量，if/else 分支
    _v = _get(values, "Use one input port for all input data")
    if _v is None:
        parts.append("只使用一个输入端口 = 关")
    elif _on(_v):
        parts.append("只使用一个输入端口 = 开")
    else:
        parts.append("只使用一个输入端口 = 关")
    # 表数据最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data Minimum")
    if _v in (None, ''):
        parts.append("表数据的最小值 = []")
    else:
        parts.append("表数据的最小值 = " + _one(_v))
    # 表数据最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data Maximum")
    if _v in (None, ''):
        parts.append("表数据的最大值 = []")
    else:
        parts.append("表数据的最大值 = " + _one(_v))
    # 断点最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints Minimum")
    if _v in (None, ''):
        parts.append("最小值断点数据可以有 = []")
    else:
        parts.append("最小值断点数据可以有 = " + _one(_v))
    # 断点最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints Maximum")
    if _v in (None, ''):
        parts.append("最大值断点数据可以有 = []")
    else:
        parts.append("最大值断点数据可以有 = " + _one(_v))
    # 区间比：选择量，按文档取值分支
    _v = _get(values, "Fraction")
    if _v is None:
        parts.append("区间比数据类型 = 继承: 从内部规则继承")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("区间比数据类型 = 继承: 从内部规则继承")
    elif _same(_v, "double"):
        parts.append("区间比数据类型 = double")
    elif _same(_v, "single"):
        parts.append("区间比数据类型 = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("区间比数据类型 = fixdt(1,16,0)")
    else:
        parts.append("区间比数据类型 = " + _one(_v))
    # 中间结果：要填值或数据，取实例值或占位符
    _v = _get(values, "Intermediate results")
    if _v in (None, ''):
        parts.append("中间结果数据类型 = 继承: 与输出相同")
    else:
        parts.append("中间结果数据类型 = " + _one(_v))
    # 输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("输出数据类型 = 继承: 与输入相同")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小值 = []")
    else:
        parts.append("范围检查的最小值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大值 = []")
    else:
        parts.append("范围检查的最大值 = " + _one(_v))
    # 内部规则优先级：选择量，按文档取值分支
    _v = _get(values, "Internal rule priority")
    if _v is None:
        parts.append("进行中间计算的内部规则 = 速度")
    elif _same(_v, "Speed"):
        parts.append("进行中间计算的内部规则 = 速度")
    elif _same(_v, "Precision"):
        parts.append("进行中间计算的内部规则 = 精度")
    else:
        parts.append("进行中间计算的内部规则 = " + _one(_v))
    # 要求所有输入具有相同的数据类型：开关量，if/else 分支
    _v = _get(values, "Require all inputs to have the same data type")
    if _v is None:
        parts.append("要求所有输入具有相同的数据类型 = 开")
    elif _on(_v):
        parts.append("要求所有输入具有相同的数据类型 = 开")
    else:
        parts.append("要求所有输入具有相同的数据类型 = 关")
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
        parts.append("定点运算的舍入模式 = 最简")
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

