# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Control System Toolbox/Linear Parameter Varying/LPV_System.md
"""块描述：LPV Block（Control System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LPV Block"
TITLE = "LPV System"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Control System Toolbox/Linear Parameter Varying/LPV_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对线性参数变化 (LPV) 系统进行仿真"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "线性参数变化 (LPV) 系统是一种线性状态空间模型，其动态特性作为某些称为*调度参数*的时变参数的函数而变化。在 MATLAB® 中，LPV 模型表示为使用参数相关系数的状态空间形式。 在数学上，您可以将 LPV 系统表示如下。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "输入信号 标量 | 向量"),
    ("par", "input", "参数值 标量 | 向量"),
    ("IC", "input", "初始条件 向量"),
    ("y", "output", "模型输出 标量 | 向量"),
    ("x", "output", "状态值 标量 | 向量"),
    ("dx", "output", "状态导数值 标量 | 向量"),
    ("ss", "output", "局部状态空间模型 总线"),
    ("offset", "output", "LPV 模型偏移量 总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("State-space array", "状态空间数组", "状态空间模型数组 ss 或 idss 模型数组", "value", None),
    ("Initial condition source", "初始条件源", "用于使用外部信号设置初始条件的选项", "choice", "internal"),
    ("Initial condition", "初始条件", "初始条件", "value", "0"),
    ("Operating Point Offsets", "工作点偏移量", "偏移量设定格式 将偏移量指定为双精度数组", "value", "Offsets as double arrays"),
    ("Input offset", "输入偏移量", "输入偏移量", "value", "0"),
    ("Output offset", "输出偏移量", "输出偏移量", "value", "0"),
    ("State offset", "状态偏移量", "状态偏移量", "value", "0"),
    ("State derivative/update offset", "状态导数/更新偏移量", "状态导数或更新偏移量 数组", "value", None),
    ("Struct array", "结构体数组", "偏移量结构体数组", "value", None),
    ("Coefficients To Fix", "要固定的系数", "状态空间矩阵的固定系数 false 或", "value", "0"),
    ("Read values from", "从以下位置读取值", "固定系数值的来源 状态空间数组中的第一个模型", "value", None),
    ("Interpolation method", "内插方法", "内插方法", "choice", "Linear"),
    ("Extrapolation method", "外插方法", "外插方法", "choice", "Clip"),
    ("Index search method", "索引搜索方法", "预查找算法", "choice", "Binary search"),
    ("Begin index search using previous index result", "使用上一个索引结果开始索引搜索", "从上一个时间步开始搜索", "toggle", "on"),
    ("Block data type (discrete-time case only)", "模块数据类型(仅限离散时间情形)", "模块数据类型", "choice", "double"),
    ("Initial buffer size for delays", "初始缓冲区大小(用于延迟)", "初始缓冲区大小", "value", "1024"),
    ("Use fixed buffer size", "使用固定缓冲区大小", "使用固定缓冲区大小", "toggle", "off"),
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
    # 状态空间数组：要填值或数据，取实例值或占位符
    _v = _get(values, "State-space array")
    if _v not in (None, ''):
        parts.append("状态空间模型数组 ss 或 idss 模型数组 = " + _one(_v))
    # 初始条件源：选择量，按文档取值分支
    _v = _get(values, "Initial condition source")
    if _v is None:
        parts.append("用于使用外部信号设置初始条件的选项 = 内部")
    elif _same(_v, "internal"):
        parts.append("用于使用外部信号设置初始条件的选项 = 内部")
    elif _same(_v, "external"):
        parts.append("用于使用外部信号设置初始条件的选项 = 外部")
    else:
        parts.append("用于使用外部信号设置初始条件的选项 = " + _one(_v))
    # 初始条件：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v in (None, ''):
        parts.append("初始条件 = 0")
    else:
        parts.append("初始条件 = " + _one(_v))
    # 工作点偏移量：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating Point Offsets")
    if _v in (None, ''):
        parts.append("偏移量设定格式 将偏移量指定为双精度数组 = 将偏移量指定为结构体数组")
    else:
        parts.append("偏移量设定格式 将偏移量指定为双精度数组 = " + _one(_v))
    # 输入偏移量：要填值或数据，取实例值或占位符
    _v = _get(values, "Input offset")
    if _v in (None, ''):
        parts.append("输入偏移量 = 0")
    else:
        parts.append("输入偏移量 = " + _one(_v))
    # 输出偏移量：要填值或数据，取实例值或占位符
    _v = _get(values, "Output offset")
    if _v in (None, ''):
        parts.append("输出偏移量 = 0")
    else:
        parts.append("输出偏移量 = " + _one(_v))
    # 状态偏移量：要填值或数据，取实例值或占位符
    _v = _get(values, "State offset")
    if _v in (None, ''):
        parts.append("状态偏移量 = 0")
    else:
        parts.append("状态偏移量 = " + _one(_v))
    # 状态导数/更新偏移量：要填值或数据，取实例值或占位符
    _v = _get(values, "State derivative/update offset")
    if _v not in (None, ''):
        parts.append("状态导数或更新偏移量 数组 = " + _one(_v))
    # 结构体数组：要填值或数据，取实例值或占位符
    _v = _get(values, "Struct array")
    if _v not in (None, ''):
        parts.append("偏移量结构体数组 = " + _one(_v))
    # 要固定的系数：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients To Fix")
    if _v in (None, ''):
        parts.append("状态空间矩阵的固定系数 false 或 = 0")
    else:
        parts.append("状态空间矩阵的固定系数 false 或 = " + _one(_v))
    # 从以下位置读取值：要填值或数据，取实例值或占位符
    _v = _get(values, "Read values from")
    if _v not in (None, ''):
        parts.append("固定系数值的来源 状态空间数组中的第一个模型 = " + _one(_v))
    # 内插方法：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("内插方法 = 线性")
    elif _same(_v, "Linear"):
        parts.append("内插方法 = 线性")
    elif _same(_v, "Nearest"):
        parts.append("内插方法 = 最邻近值")
    elif _same(_v, "Flat"):
        parts.append("内插方法 = 均一")
    else:
        parts.append("内插方法 = " + _one(_v))
    # 外插方法：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("外插方法 = 裁剪")
    elif _same(_v, "Clip"):
        parts.append("外插方法 = 裁剪")
    elif _same(_v, "Linear"):
        parts.append("外插方法 = 线性")
    else:
        parts.append("外插方法 = " + _one(_v))
    # 索引搜索方法：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("预查找算法 = 二分搜索")
    elif _same(_v, "Binary search"):
        parts.append("预查找算法 = 二分搜索")
    elif _same(_v, "Linear search"):
        parts.append("预查找算法 = 线性搜索")
    else:
        parts.append("预查找算法 = " + _one(_v))
    # 使用上一个索引结果开始索引搜索：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("从上一个时间步开始搜索 = 开")
    elif _on(_v):
        parts.append("从上一个时间步开始搜索 = 开")
    else:
        parts.append("从上一个时间步开始搜索 = 关")
    # 模块数据类型(仅限离散时间情形)：选择量，按文档取值分支
    _v = _get(values, "Block data type (discrete-time case only)")
    if _v is None:
        parts.append("模块数据类型 = 双精度")
    elif _same(_v, "double"):
        parts.append("模块数据类型 = 双精度")
    elif _same(_v, "single"):
        parts.append("模块数据类型 = 单精度")
    else:
        parts.append("模块数据类型 = " + _one(_v))
    # 初始缓冲区大小(用于延迟)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial buffer size for delays")
    if _v in (None, ''):
        parts.append("初始缓冲区大小 = 1024")
    else:
        parts.append("初始缓冲区大小 = " + _one(_v))
    # 使用固定缓冲区大小：开关量，if/else 分支
    _v = _get(values, "Use fixed buffer size")
    if _v is None:
        parts.append("使用固定缓冲区大小 = 关")
    elif _on(_v):
        parts.append("使用固定缓冲区大小 = 开")
    else:
        parts.append("使用固定缓冲区大小 = 关")

