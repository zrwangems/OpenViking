# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Lookup Tables/Interpolation_Using_Prelookup.md
"""块描述：Interpolation_n-D（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interpolation_n-D"
TITLE = "Interpolation Using Prelookup"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/Interpolation_Using_Prelookup.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用预先计算的索引和区间比值快速逼近 N 维函数。"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "当与 Prelookup 模块结合使用时，Interpolation Using Prelookup 模块的效率最高。Prelookup 模块计算索引和区间比，这些数据说明输入值 u 与断点数据集的相对关系。将生成的索引和区间比值馈送给 Interpolation Using Prelookup 模块，以便对 n 维表进行插值。这两个模块采用分布式算法。当二者结合使用时，执行的运算与 n-D Lookup Table 模块中的积分算法相同。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("k1", "input", "索引 k ，用于表的第一个维度 标量 | 向量 | 矩阵"),
    ("f1", "input", "区间比 f ，用于表的第一个维度 标量 | 向量 | 矩阵"),
    ("kn", "input", "索引 k ，用于表的第 n 个维度 标量 | 向量 | 矩阵"),
    ("fn", "input", "区间比 f ，用于表的第 n 个维度 标量 | 向量 | 矩阵"),
    ("kf1", "input", "包含索引 k 和区间比 f 的输入 总线对象"),
    ("kfn", "input", "包含索引 k 和区间比 f 的输入 总线对象"),
    ("sm", "input", "选择表数据的子集并对其进行插值 标量 | 向量 | 矩阵"),
    ("T", "input", "表数据 标量 | 向量 | 矩阵 | N 维数组"),
    ("Port_1", "output", "N 维函数的逼近 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of dimensions", "维数", "表数据的维数", "value", "2"),
    ("Require index and fraction as bus", "需要以总线输出的索引和区间比", "索引和区间比输入可以合并为一个总线", "toggle", "off"),
    ("Specification", "设定", "选择如何输入表数据", "choice", "Explicit values"),
    ("Source", "源", "表数据源", "choice", "Dialog"),
    ("Value", "值", "指定表数据值 sqrt([1:11]' *", "value", "[1:11])"),
    ("Name", "名称", "Simulink.LookupTable 对象的名称 Simulink.LookupTable object", "value", None),
    ("Interpolation method", "插值方法", "选择 Linear point-slope 、 Flat 、 Nearest 或 Linear", "choice", "Linear point-slope"),
    ("Extrapolation method", "外插方法", "处理超出断点数据集范围的输入的方法", "choice", "Linear"),
    ("Valid index input may reach last index", "有效的索引输入可到达最后一个索引", "允许输入访问表数据最后的元素", "toggle", "off"),
    ("Assume index is within range", "假设索引在范围内", "检查超范围索引值的选项", "toggle", "off"),
    ("Diagnostic for out-of-range input", "输入超出范围的诊断", "当输入超出范围时的模块操作", "choice", "None"),
    ("Number of sub-table selection dimensions", "子表选择维数", "用于计算输出的子表维数", "value", "0"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Table data", "表数据", "表值的数据类型", "value", "Inherit: Same as output"),
    ("Table minimum", "表数据最小值", "表数据的最小值", "value", "[]"),
    ("Table maximum", "表数据最大值", "表数据的最大值", "value", "[]"),
    ("Intermediate results", "中间结果", "中间结果的数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Output", "输出", "输出数据类型 继承: 从", "value", "'Table data'"),
    ("Output minimum", "输出最小值", "模块可以输出的最小值", "value", "[]"),
    ("Output maximum", "输出最大值", "模块可以输出的最大值", "value", "[]"),
    ("Internal rule priority", "内部规则优先级", "进行中间计算的内部规则", "choice", "Speed"),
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
    # 维数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of dimensions")
    if _v in (None, ''):
        parts.append("表数据的维数 = 2")
    else:
        parts.append("表数据的维数 = " + _one(_v))
    # 需要以总线输出的索引和区间比：开关量，if/else 分支
    _v = _get(values, "Require index and fraction as bus")
    if _v is None:
        parts.append("索引和区间比输入可以合并为一个总线 = 关")
    elif _on(_v):
        parts.append("索引和区间比输入可以合并为一个总线 = 开")
    else:
        parts.append("索引和区间比输入可以合并为一个总线 = 关")
    # 设定：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("选择如何输入表数据 = 显式值")
    elif _same(_v, "Explicit values"):
        parts.append("选择如何输入表数据 = 显式值")
    elif _same(_v, "Lookup table object"):
        parts.append("选择如何输入表数据 = 查找表对象")
    else:
        parts.append("选择如何输入表数据 = " + _one(_v))
    # 源：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("表数据源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("表数据源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("表数据源 = 输入端口")
    else:
        parts.append("表数据源 = " + _one(_v))
    # 值：要填值或数据，取实例值或占位符
    _v = _get(values, "Value")
    if _v in (None, ''):
        parts.append("指定表数据值 sqrt([1:11]' * = [1:11])")
    else:
        parts.append("指定表数据值 sqrt([1:11]' * = " + _one(_v))
    # 名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v not in (None, ''):
        parts.append("Simulink.LookupTable 对象的名称 Simulink.LookupTable object = " + _one(_v))
    # 插值方法：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("选择 Linear point-slope 、 Flat 、 Nearest 或 Linear = Lagrange 。 线性点-斜率")
    elif _same(_v, "Linear point-slope"):
        parts.append("选择 Linear point-slope 、 Flat 、 Nearest 或 Linear = Lagrange 。 线性点-斜率")
    elif _same(_v, "Nearest"):
        parts.append("选择 Linear point-slope 、 Flat 、 Nearest 或 Linear = 最邻近值")
    elif _same(_v, "Flat"):
        parts.append("选择 Linear point-slope 、 Flat 、 Nearest 或 Linear = 均一")
    elif _same(_v, "Linear Lagrange"):
        parts.append("选择 Linear point-slope 、 Flat 、 Nearest 或 Linear = Linear Lagrange")
    else:
        parts.append("选择 Linear point-slope 、 Flat 、 Nearest 或 Linear = " + _one(_v))
    # 外插方法：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("处理超出断点数据集范围的输入的方法 = 线性")
    elif _same(_v, "Linear"):
        parts.append("处理超出断点数据集范围的输入的方法 = 线性")
    elif _same(_v, "Clip"):
        parts.append("处理超出断点数据集范围的输入的方法 = 裁剪")
    else:
        parts.append("处理超出断点数据集范围的输入的方法 = " + _one(_v))
    # 有效的索引输入可到达最后一个索引：开关量，if/else 分支
    _v = _get(values, "Valid index input may reach last index")
    if _v is None:
        parts.append("允许输入访问表数据最后的元素 = 关")
    elif _on(_v):
        parts.append("允许输入访问表数据最后的元素 = 开")
    else:
        parts.append("允许输入访问表数据最后的元素 = 关")
    # 假设索引在范围内：开关量，if/else 分支
    _v = _get(values, "Assume index is within range")
    if _v is None:
        parts.append("检查超范围索引值的选项 = 关")
    elif _on(_v):
        parts.append("检查超范围索引值的选项 = 开")
    else:
        parts.append("检查超范围索引值的选项 = 关")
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
    # 子表选择维数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sub-table selection dimensions")
    if _v in (None, ''):
        parts.append("用于计算输出的子表维数 = 0")
    else:
        parts.append("用于计算输出的子表维数 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 表数据：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("表值的数据类型 = 继承: 与输出相同")
    else:
        parts.append("表值的数据类型 = " + _one(_v))
    # 表数据最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Table minimum")
    if _v in (None, ''):
        parts.append("表数据的最小值 = []")
    else:
        parts.append("表数据的最小值 = " + _one(_v))
    # 表数据最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Table maximum")
    if _v in (None, ''):
        parts.append("表数据的最大值 = []")
    else:
        parts.append("表数据的最大值 = " + _one(_v))
    # 中间结果：要填值或数据，取实例值或占位符
    _v = _get(values, "Intermediate results")
    if _v in (None, ''):
        parts.append("中间结果的数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("中间结果的数据类型 = " + _one(_v))
    # 输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("输出数据类型 继承: 从 = '表数据' 继承")
    else:
        parts.append("输出数据类型 继承: 从 = " + _one(_v))
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("模块可以输出的最小值 = []")
    else:
        parts.append("模块可以输出的最小值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("模块可以输出的最大值 = []")
    else:
        parts.append("模块可以输出的最大值 = " + _one(_v))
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

