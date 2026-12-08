# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sources/From_Spreadsheet.md
"""块描述：FromSpreadsheet（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FromSpreadsheet"
TITLE = "From Spreadsheet"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sources/From_Spreadsheet.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从电子表格读取数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "From Spreadsheet 模块可以从 Microsoft® Excel®（所有平台）或 CSV（仅限安装了 Microsoft Office 的 Microsoft Windows® 平台）电子表格读取数据并将数据输出为信号。From Spreadsheet 模块不支持 Microsoft Excel 电子表格图。 From Spreadsheet 图标显示在模块的文件名和工作表名称参数中指定的电子表格文件名和工作表名称。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "来自电子表格的数据 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("过零检测",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "文件名", "完整路径和文件名", "choice", "untitled.xlsx"),
    ("Sheet name", "工作表名称", "电子表格中工作表的名称", "choice", "Sheet1"),
    ("Range", "范围", "单元格范围 工作表中使用的单元格的全部范围", "choice", "sheet"),
    ("Output data type", "输出数据类型", "输出数据类型", "value", "Inherit: auto"),
    ("Treat first column as", "将第一列视为", "时间或数据", "choice", "Time"),
    ("Sample time", "采样时间", "采样周期和偏移量", "value", "0"),
    ("Data extrapolation before first data point", "第一个数据点之前的数据外插", "在电子表格中的初始时间戳之前的仿真时间的外插方法", "choice", "Linear extrapolation"),
    ("Data interpolation within time range", "时间范围内的数据插值", "电子表格中两个时间戳之间的仿真时间的插值方法", "choice", "Linear interpolation"),
    ("Data extrapolation after last data point", "末尾数据点后的数据外插", "电子表格中最后一个时间戳之后的仿真时间的外插方法", "choice", "Linear extrapolation"),
    ("Output after last data point", "最后一个数据点后的输出", "在读完最后一个数据点后的操作", "choice", "Repeating sequence"),
    ("Enable zero-crossing detection", "启用过零检测", "启用过零检测的选项", "toggle", "off"),
    ("Mode", "模式", "要指定的数据的类别", "value", "Inherit"),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Signedness", "符号性", "指定有符号或无符号", "choice", "Signed"),
    ("Scaling", "定标", "定标定点数据的方法", "choice", "Binary point"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Fraction length", "小数长度", "指定定点数据类型的小数长度", "value", "0"),
    ("Slope", "斜率", "指定定点数据类型的斜率", "value", "2^0"),
    ("Bias", "偏置", "指定定点数据类型的偏置", "value", "0"),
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
    # 文件名：选择量，按文档取值分支
    _v = _get(values, "File name")
    if _v is None:
        parts.append("完整路径和文件名 = untitled.xlsx")
    elif _same(_v, "untitled.xlsx"):
        parts.append("完整路径和文件名 = untitled.xlsx")
    elif _same(_v, "full path"):
        parts.append("完整路径和文件名 = 完整路径")
    elif _same(_v, "relative path"):
        parts.append("完整路径和文件名 = 相对路径")
    else:
        parts.append("完整路径和文件名 = " + _one(_v))
    # 工作表名称：选择量，按文档取值分支
    _v = _get(values, "Sheet name")
    if _v is None:
        parts.append("电子表格中工作表的名称 = Sheet1")
    elif _same(_v, "Sheet1"):
        parts.append("电子表格中工作表的名称 = Sheet1")
    elif _same(_v, "sheet name"):
        parts.append("电子表格中工作表的名称 = 工作表名称")
    else:
        parts.append("电子表格中工作表的名称 = " + _one(_v))
    # 范围：选择量，按文档取值分支
    _v = _get(values, "Range")
    if _v is None:
        parts.append("单元格范围 工作表中使用的单元格的全部范围 = 以逗号分隔的 column: row 列表")
    elif _same(_v, "sheet"):
        parts.append("单元格范围 工作表中使用的单元格的全部范围 = sheet")
    elif _same(_v, "comma-separated list of column: row"):
        parts.append("单元格范围 工作表中使用的单元格的全部范围 = comma-separated list of column: row")
    else:
        parts.append("单元格范围 工作表中使用的单元格的全部范围 = " + _one(_v))
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: auto")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 将第一列视为：选择量，按文档取值分支
    _v = _get(values, "Treat first column as")
    if _v is None:
        parts.append("时间或数据 = 时间")
    elif _same(_v, "Time"):
        parts.append("时间或数据 = 时间")
    elif _same(_v, "Data"):
        parts.append("时间或数据 = 数据")
    else:
        parts.append("时间或数据 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样周期和偏移量 = 0")
    else:
        parts.append("采样周期和偏移量 = " + _one(_v))
    # 第一个数据点之前的数据外插：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation before first data point")
    if _v is None:
        parts.append("在电子表格中的初始时间戳之前的仿真时间的外插方法 = 线性外插")
    elif _same(_v, "Linear extrapolation"):
        parts.append("在电子表格中的初始时间戳之前的仿真时间的外插方法 = 线性外插")
    elif _same(_v, "Hold first value"):
        parts.append("在电子表格中的初始时间戳之前的仿真时间的外插方法 = 保持第一个值")
    elif _same(_v, "Ground value"):
        parts.append("在电子表格中的初始时间戳之前的仿真时间的外插方法 = 接地值")
    else:
        parts.append("在电子表格中的初始时间戳之前的仿真时间的外插方法 = " + _one(_v))
    # 时间范围内的数据插值：选择量，按文档取值分支
    _v = _get(values, "Data interpolation within time range")
    if _v is None:
        parts.append("电子表格中两个时间戳之间的仿真时间的插值方法 = 线性插值")
    elif _same(_v, "Linear interpolation"):
        parts.append("电子表格中两个时间戳之间的仿真时间的插值方法 = 线性插值")
    elif _same(_v, "Zero order hold"):
        parts.append("电子表格中两个时间戳之间的仿真时间的插值方法 = 零阶保持")
    else:
        parts.append("电子表格中两个时间戳之间的仿真时间的插值方法 = " + _one(_v))
    # 末尾数据点后的数据外插：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation after last data point")
    if _v is None:
        parts.append("电子表格中最后一个时间戳之后的仿真时间的外插方法 = 线性外插")
    elif _same(_v, "Linear extrapolation"):
        parts.append("电子表格中最后一个时间戳之后的仿真时间的外插方法 = 线性外插")
    elif _same(_v, "Hold last value"):
        parts.append("电子表格中最后一个时间戳之后的仿真时间的外插方法 = 保留最后一个值")
    elif _same(_v, "Ground value"):
        parts.append("电子表格中最后一个时间戳之后的仿真时间的外插方法 = 接地值")
    else:
        parts.append("电子表格中最后一个时间戳之后的仿真时间的外插方法 = " + _one(_v))
    # 最后一个数据点后的输出：选择量，按文档取值分支
    _v = _get(values, "Output after last data point")
    if _v is None:
        parts.append("在读完最后一个数据点后的操作 = 重复序列")
    elif _same(_v, "Repeating sequence"):
        parts.append("在读完最后一个数据点后的操作 = 重复序列")
    elif _same(_v, "Hold final value"):
        parts.append("在读完最后一个数据点后的操作 = 保留最终值")
    elif _same(_v, "Ground value"):
        parts.append("在读完最后一个数据点后的操作 = 接地值")
    else:
        parts.append("在读完最后一个数据点后的操作 = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测的选项 = 关")
    elif _on(_v):
        parts.append("启用过零检测的选项 = 开")
    else:
        parts.append("启用过零检测的选项 = 关")
    # 模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("要指定的数据的类别 = 继承")
    else:
        parts.append("要指定的数据的类别 = " + _one(_v))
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
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Signed"):
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("指定有符号或无符号 = Unsigned")
    else:
        parts.append("指定有符号或无符号 = " + _one(_v))
    # 定标：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("定标定点数据的方法 = 二进制小数点")
    elif _same(_v, "Binary point"):
        parts.append("定标定点数据的方法 = 二进制小数点")
    elif _same(_v, "Best precision"):
        parts.append("定标定点数据的方法 = 最佳精度")
    elif _same(_v, "Slope and bias"):
        parts.append("定标定点数据的方法 = 斜率和偏置")
    else:
        parts.append("定标定点数据的方法 = " + _one(_v))
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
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

