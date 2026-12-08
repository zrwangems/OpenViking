# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Signal Routing/Data_Store_Memory.md
"""块描述：DataStoreMemory（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DataStoreMemory"
TITLE = "Data Store Memory"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Signal Routing/Data_Store_Memory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "定义数据存储"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Data Store Memory 模块定义并初始化一个命名的共享数据存储，即一个内存区域，供指定相同数据存储名称的 Data Store Read 和 Data Store Write 模块使用。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data store name", "数据存储名称", "数据存储的名称", "value", "A"),
    ("Rename All", "全部重命名", "用于在整个模型中重命名数据存储的选项 按钮", "action", None),
    ("Data store reference", "数据存储引用", "访问在更高层级的模型中定义的内存", "toggle", "off"),
    ("Corresponding Data Store Read/Write blocks", "对应的 Data Store Read/Write 模块", "所连接的 Data Store Read/Write 模块的路径 模块路径", "value", None),
    ("Initial value", "初始值", "数据存储的初始值", "value", "0"),
    ("Minimum", "最小", "范围检查的最小输出值", "value", "[]"),
    ("Maximum", "最大", "范围检查的最大输出值", "value", "[]"),
    ("Data type", "数据类型", "输出数据类型", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Dimensions (-1 to infer from Initial value)", "维度(-1 表示从初始值推断)", "数据存储的维度", "value", "-1"),
    ("Interpret vector parameters as 1-D", "将向量参数解释为一维向量", "用于将向量解释为一维的选项", "toggle", "on"),
    ("Signal type", "信号类型", "数据存储值的复/实性", "choice", "auto"),
    ("Share across model instances", "跨模型实例共享", "用于允许 Model 模块从同一个数据存储中读取数据的选项", "toggle", "off"),
    ("Data store name must resolve to Simulink signal object", "数据存储名称必须解析为 Simulink 信号对象", "用于将数据存储名称解析为 Simulink 信号对象的选项", "toggle", "off"),
    ("Detect Read Before Write", "检测写前读", "模型在当前时间步中写入之前尝试读取数据时的操作", "choice", "warning"),
    ("Detect Write After Read", "检测读后写", "模块在同一时间步中读取数据后尝试写入时的操作", "choice", "warning"),
    ("Detect Write After Write", "检测写后写", "模型在同一时间步中写入两次时的操作", "choice", "warning"),
    ("Log data store data", "记录数据存储数据", "用于记录数据存储数据的选项", "toggle", "off"),
    ("Logging name", "记录名称", "与记录的信号数据相关联的名称", "choice", "Use data store name"),
    ("Limit data points to last", "将数据点限制为最后", "用于丢弃除最后", "value", "N data points 5000"),
    ("Decimation", "抽取", "用于每隔", "value", "N th data point 2"),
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
    # 数据存储名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Data store name")
    if _v in (None, ''):
        parts.append("数据存储的名称 = A")
    else:
        parts.append("数据存储的名称 = " + _one(_v))
    # 全部重命名：按钮型，只有帮助说明
    parts.append("用于在整个模型中重命名数据存储的选项")
    # 数据存储引用：开关量，if/else 分支
    _v = _get(values, "Data store reference")
    if _v is None:
        parts.append("访问在更高层级的模型中定义的内存 = 关")
    elif _on(_v):
        parts.append("访问在更高层级的模型中定义的内存 = 开")
    else:
        parts.append("访问在更高层级的模型中定义的内存 = 关")
    # 对应的 Data Store Read/Write 模块：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding Data Store Read/Write blocks")
    if _v not in (None, ''):
        parts.append("所连接的 Data Store Read/Write 模块的路径 模块路径 = " + _one(_v))
    # 初始值：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v in (None, ''):
        parts.append("数据存储的初始值 = 0")
    else:
        parts.append("数据存储的初始值 = " + _one(_v))
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小输出值 = []")
    else:
        parts.append("范围检查的最小输出值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大输出值 = []")
    else:
        parts.append("范围检查的最大输出值 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: auto")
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
    # 维度(-1 表示从初始值推断)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions (-1 to infer from Initial value)")
    if _v in (None, ''):
        parts.append("数据存储的维度 = -1")
    else:
        parts.append("数据存储的维度 = " + _one(_v))
    # 将向量参数解释为一维向量：开关量，if/else 分支
    _v = _get(values, "Interpret vector parameters as 1-D")
    if _v is None:
        parts.append("用于将向量解释为一维的选项 = 开")
    elif _on(_v):
        parts.append("用于将向量解释为一维的选项 = 开")
    else:
        parts.append("用于将向量解释为一维的选项 = 关")
    # 信号类型：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("数据存储值的复/实性 = 自动")
    elif _same(_v, "auto"):
        parts.append("数据存储值的复/实性 = 自动")
    elif _same(_v, "real"):
        parts.append("数据存储值的复/实性 = 实数")
    elif _same(_v, "complex"):
        parts.append("数据存储值的复/实性 = 复")
    else:
        parts.append("数据存储值的复/实性 = " + _one(_v))
    # 跨模型实例共享：开关量，if/else 分支
    _v = _get(values, "Share across model instances")
    if _v is None:
        parts.append("用于允许 Model 模块从同一个数据存储中读取数据的选项 = 关")
    elif _on(_v):
        parts.append("用于允许 Model 模块从同一个数据存储中读取数据的选项 = 开")
    else:
        parts.append("用于允许 Model 模块从同一个数据存储中读取数据的选项 = 关")
    # 数据存储名称必须解析为 Simulink 信号对象：开关量，if/else 分支
    _v = _get(values, "Data store name must resolve to Simulink signal object")
    if _v is None:
        parts.append("用于将数据存储名称解析为 Simulink 信号对象的选项 = 关")
    elif _on(_v):
        parts.append("用于将数据存储名称解析为 Simulink 信号对象的选项 = 开")
    else:
        parts.append("用于将数据存储名称解析为 Simulink 信号对象的选项 = 关")
    # 检测写前读：选择量，按文档取值分支
    _v = _get(values, "Detect Read Before Write")
    if _v is None:
        parts.append("模型在当前时间步中写入之前尝试读取数据时的操作 = 警告")
    elif _same(_v, "warning"):
        parts.append("模型在当前时间步中写入之前尝试读取数据时的操作 = 警告")
    elif _same(_v, "none"):
        parts.append("模型在当前时间步中写入之前尝试读取数据时的操作 = 无")
    elif _same(_v, "error"):
        parts.append("模型在当前时间步中写入之前尝试读取数据时的操作 = 错误")
    else:
        parts.append("模型在当前时间步中写入之前尝试读取数据时的操作 = " + _one(_v))
    # 检测读后写：选择量，按文档取值分支
    _v = _get(values, "Detect Write After Read")
    if _v is None:
        parts.append("模块在同一时间步中读取数据后尝试写入时的操作 = 警告")
    elif _same(_v, "warning"):
        parts.append("模块在同一时间步中读取数据后尝试写入时的操作 = 警告")
    elif _same(_v, "none"):
        parts.append("模块在同一时间步中读取数据后尝试写入时的操作 = 无")
    elif _same(_v, "error"):
        parts.append("模块在同一时间步中读取数据后尝试写入时的操作 = 错误")
    else:
        parts.append("模块在同一时间步中读取数据后尝试写入时的操作 = " + _one(_v))
    # 检测写后写：选择量，按文档取值分支
    _v = _get(values, "Detect Write After Write")
    if _v is None:
        parts.append("模型在同一时间步中写入两次时的操作 = 警告")
    elif _same(_v, "warning"):
        parts.append("模型在同一时间步中写入两次时的操作 = 警告")
    elif _same(_v, "none"):
        parts.append("模型在同一时间步中写入两次时的操作 = 无")
    elif _same(_v, "error"):
        parts.append("模型在同一时间步中写入两次时的操作 = 错误")
    else:
        parts.append("模型在同一时间步中写入两次时的操作 = " + _one(_v))
    # 记录数据存储数据：开关量，if/else 分支
    _v = _get(values, "Log data store data")
    if _v is None:
        parts.append("用于记录数据存储数据的选项 = 关")
    elif _on(_v):
        parts.append("用于记录数据存储数据的选项 = 开")
    else:
        parts.append("用于记录数据存储数据的选项 = 关")
    # 记录名称：选择量，按文档取值分支
    _v = _get(values, "Logging name")
    if _v is None:
        parts.append("与记录的信号数据相关联的名称 = 使用数据存储名称")
    elif _same(_v, "Use data store name"):
        parts.append("与记录的信号数据相关联的名称 = 使用数据存储名称")
    elif _same(_v, "Custom"):
        parts.append("与记录的信号数据相关联的名称 = 自定义")
    else:
        parts.append("与记录的信号数据相关联的名称 = " + _one(_v))
    # 将数据点限制为最后：要填值或数据，取实例值或占位符
    _v = _get(values, "Limit data points to last")
    if _v in (None, ''):
        parts.append("用于丢弃除最后 = N 个数据点外的所有数据点的选项 5000")
    else:
        parts.append("用于丢弃除最后 = " + _one(_v))
    # 抽取：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation")
    if _v in (None, ''):
        parts.append("用于每隔 = N 个数据点记录一次的选项 2")
    else:
        parts.append("用于每隔 = " + _one(_v))

