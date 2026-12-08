# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Statistics and Machine Learning Toolbox/Cluster Analysis/KNN_Search.md
"""块描述：KNN Search（Statistics and Machine Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "KNN Search"
TITLE = "KNN Search"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Cluster Analysis/KNN_Search.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用搜索器对象查找 k 最近邻"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "KNN Search 模块使用最近邻搜索器对象（ExhaustiveSearcher 或 KDTreeSearcher）在数据中查找一个查询点的最近邻。 通过指定包含某经过训练的搜索器对象的工作区变量的名称，将包含观测数据的该对象导入模块中。输入端口 x 接收一个查询点，输出端口 Idx 返回数据中 k 最近邻点的索引。可选输出端口 D 返回查询点和最近邻点之间的距离。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "查询点 行向量"),
    ("Idx", "output", "最近邻的索引 数值行向量 | 1×1 元胞数组"),
    ("D", "output", "最近邻的距离 数值行向量 | 1×1 元胞数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select nearest neighbor searcher", "选择最近邻搜索器", "最近邻搜索方法", "choice", "searcher"),
    ("Add output port for nearest neighbor distances", "添加最近邻距离的输出端口", "为最邻距离添加第二个输出端口", "toggle", "off"),
    ("Number of nearest neighbors", "最近邻的数量", "最近邻的数量", "value", "1"),
    ("Include ties", "包括结值", "包含所有最近邻的标志", "toggle", "off"),
    ("Distance metric", "距离度量", "距离度量", "value", "euclidean"),
    ("Covariance matrix", "协方差矩阵", "马氏距离度量的协方差矩阵 使用搜索器中的数据计算", "choice", "Computed using data in searcher"),
    ("Scale", "尺度", "标准化的欧几里德距离度量的尺度参数值 搜索器中数据的标准差", "choice", "Standard deviation of data in searcher"),
    ("P", "P", "闵可夫斯基距离度量的指数", "value", "Minkowski distance metric 2"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Index data type", "索引数据类型", "索引输出的数据类型", "value", "Inherit: auto"),
    ("Index data type Minimum", "索引数据类型最小值", "索引输出的最小值", "value", "[]"),
    ("Index data type Maximum", "索引数据类型最大值", "索引输出的最大值", "value", "[]"),
    ("Distance data type", "距离数据类型", "距离输出的数据类型", "value", "Inherit: auto"),
    ("Distance data type Minimum", "距离数据类型最小值", "距离输出的最小值", "value", "[]"),
    ("Distance data type Maximum", "距离数据类型最大值", "距离输出的最大值", "value", "[]"),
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
    # 选择最近邻搜索器：选择量，按文档取值分支
    _v = _get(values, "Select nearest neighbor searcher")
    if _v is None:
        parts.append("最近邻搜索方法 = searcher")
    elif _same(_v, "searcher"):
        parts.append("最近邻搜索方法 = searcher")
    elif _same(_v, "ExhaustiveSearcher object"):
        parts.append("最近邻搜索方法 = ExhaustiveSearcher 对象")
    elif _same(_v, "KDTreeSearcher object"):
        parts.append("最近邻搜索方法 = KDTreeSearcher 对象")
    else:
        parts.append("最近邻搜索方法 = " + _one(_v))
    # 添加最近邻距离的输出端口：开关量，if/else 分支
    _v = _get(values, "Add output port for nearest neighbor distances")
    if _v is None:
        parts.append("为最邻距离添加第二个输出端口 = 关")
    elif _on(_v):
        parts.append("为最邻距离添加第二个输出端口 = 开")
    else:
        parts.append("为最邻距离添加第二个输出端口 = 关")
    # 最近邻的数量：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of nearest neighbors")
    if _v in (None, ''):
        parts.append("最近邻的数量 = 1")
    else:
        parts.append("最近邻的数量 = " + _one(_v))
    # 包括结值：开关量，if/else 分支
    _v = _get(values, "Include ties")
    if _v is None:
        parts.append("包含所有最近邻的标志 = 关")
    elif _on(_v):
        parts.append("包含所有最近邻的标志 = 开")
    else:
        parts.append("包含所有最近邻的标志 = 关")
    # 距离度量：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance metric")
    if _v in (None, ''):
        parts.append("距离度量 = euclidean")
    else:
        parts.append("距离度量 = " + _one(_v))
    # 协方差矩阵：选择量，按文档取值分支
    _v = _get(values, "Covariance matrix")
    if _v is None:
        parts.append("马氏距离度量的协方差矩阵 使用搜索器中的数据计算 = 自定义")
    elif _same(_v, "Computed using data in searcher"):
        parts.append("马氏距离度量的协方差矩阵 使用搜索器中的数据计算 = Computed using data in searcher")
    elif _same(_v, "Customized"):
        parts.append("马氏距离度量的协方差矩阵 使用搜索器中的数据计算 = Customized")
    else:
        parts.append("马氏距离度量的协方差矩阵 使用搜索器中的数据计算 = " + _one(_v))
    # 尺度：选择量，按文档取值分支
    _v = _get(values, "Scale")
    if _v is None:
        parts.append("标准化的欧几里德距离度量的尺度参数值 搜索器中数据的标准差 = 自定义")
    elif _same(_v, "Standard deviation of data in searcher"):
        parts.append("标准化的欧几里德距离度量的尺度参数值 搜索器中数据的标准差 = Standard deviation of data in searcher")
    elif _same(_v, "Customized"):
        parts.append("标准化的欧几里德距离度量的尺度参数值 搜索器中数据的标准差 = Customized")
    else:
        parts.append("标准化的欧几里德距离度量的尺度参数值 搜索器中数据的标准差 = " + _one(_v))
    # P：要填值或数据，取实例值或占位符
    _v = _get(values, "P")
    if _v in (None, ''):
        parts.append("闵可夫斯基距离度量的指数 = 2")
    else:
        parts.append("闵可夫斯基距离度量的指数 = " + _one(_v))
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
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # 索引数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Index data type")
    if _v in (None, ''):
        parts.append("索引输出的数据类型 = Inherit: auto")
    else:
        parts.append("索引输出的数据类型 = " + _one(_v))
    # 索引数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Index data type Minimum")
    if _v in (None, ''):
        parts.append("索引输出的最小值 = []")
    else:
        parts.append("索引输出的最小值 = " + _one(_v))
    # 索引数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Index data type Maximum")
    if _v in (None, ''):
        parts.append("索引输出的最大值 = []")
    else:
        parts.append("索引输出的最大值 = " + _one(_v))
    # 距离数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type")
    if _v in (None, ''):
        parts.append("距离输出的数据类型 = Inherit: auto")
    else:
        parts.append("距离输出的数据类型 = " + _one(_v))
    # 距离数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type Minimum")
    if _v in (None, ''):
        parts.append("距离输出的最小值 = []")
    else:
        parts.append("距离输出的最小值 = " + _one(_v))
    # 距离数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type Maximum")
    if _v in (None, ''):
        parts.append("距离输出的最大值 = []")
    else:
        parts.append("距离输出的最大值 = " + _one(_v))

