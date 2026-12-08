# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Statistics and Machine Learning Toolbox/Incremental Learning/Drift Detection/Detect_Drift.md
"""块描述：Detect Drift（Statistics and Machine Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Detect Drift"
TITLE = "Detect Drift"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Incremental Learning/Drift Detection/Detect_Drift.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用新数据更新漂移检测器状态和漂移状态"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Detect Drift 模块在给定新数据时更新漂移检测器的内部统计量和漂移状态。 通过指定包含该对象的工作区变量的名称，将初始化的增量概念漂移检测器对象 (incrementalConceptDriftDetector) 导入该模块中。输入端口 x 接收用于计算漂移的数据流。输入端口 reset 接收重置漂移检测器内部状态的信号。输出端口 IsWarm 返回指示漂移检测器是否已预热的值，这意味着它会跟踪漂移状态。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入数据 n×1 数值向量 | 逻辑向量"),
    ("reset", "input", "重置信号 数值或 | 0 ( false ) | 1 ( true )"),
    ("w", "input", "观测值权重 n×1 数值向量"),
    ("IsWarm", "output", "指示模块是否跟踪漂移状态的标志 0 ( false ) | 1 ( true )"),
    ("status", "output", "当前漂移状态 0 （稳定） | 1 （警告） | 2 （漂移）"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select concept drift detector", "选择概念漂移检测器", "初始增量概念漂移检测器", "choice", "IncCDDetector"),
    ("Add input port for observation weights", "添加观测值权重输入端口", "添加观测值权重的第三个输入端口", "toggle", "off"),
    ("Sample time (–1 for inherited)", "采样时间(-1 表示继承)", "指定采样时间的选项", "value", "–1"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Drift status data type", "漂移状态数据类型", "漂移状态输出的数据类型", "value", "Inherit: auto"),
    ("Drift status data type Minimum", "漂移状态数据类型最小值", "用于范围检查的漂移状态输出的最小值", "value", "[]"),
    ("Drift status data type Maximum", "漂移状态数据类型最大值", "用于范围检查的漂移状态输出的最大值", "value", "[]"),
    ("Mean data type", "均值数据类型", "均值的数据类型", "value", "Inherit: auto"),
    ("Mean data type Minimum", "均值数据类型最小值", "用于范围检查的均值最小值", "value", "[]"),
    ("Mean data type Maximum", "均值数据类型最大值", "用于范围检查的均值最大值", "value", "[]"),
    ("Variance data type", "方差数据类型", "方差的数据类型", "value", "Inherit: auto"),
    ("Variance data type Minimum", "方差数据类型最小值", "用于范围检查的方差最小值", "value", "[]"),
    ("Variance data type Maximum", "方差数据类型最大值", "用于范围检查的方差的最大值", "value", "[]"),
    ("Weights sum data type", "权重加和数据类型", "权重加和的数据类型", "value", "Inherit: auto"),
    ("Weights sum data type Minimum", "权重加和数据类型最小值", "用于范围检查的权重加和的最小值", "value", "[]"),
    ("Weights sum data type Maximum", "权重加和数据类型最大值", "用于范围检查的权重加和的最大值", "value", "[]"),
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
    # 选择概念漂移检测器：选择量，按文档取值分支
    _v = _get(values, "Select concept drift detector")
    if _v is None:
        parts.append("初始增量概念漂移检测器 = IncCDDetector")
    elif _same(_v, "IncCDDetector"):
        parts.append("初始增量概念漂移检测器 = IncCDDetector")
    elif _same(_v, "incrementalConceptDriftDetector object"):
        parts.append("初始增量概念漂移检测器 = incrementalConceptDriftDetector 对象")
    else:
        parts.append("初始增量概念漂移检测器 = " + _one(_v))
    # 添加观测值权重输入端口：开关量，if/else 分支
    _v = _get(values, "Add input port for observation weights")
    if _v is None:
        parts.append("添加观测值权重的第三个输入端口 = 关")
    elif _on(_v):
        parts.append("添加观测值权重的第三个输入端口 = 开")
    else:
        parts.append("添加观测值权重的第三个输入端口 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (–1 for inherited)")
    if _v in (None, ''):
        parts.append("指定采样时间的选项 = –1")
    else:
        parts.append("指定采样时间的选项 = " + _one(_v))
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
    # 漂移状态数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Drift status data type")
    if _v in (None, ''):
        parts.append("漂移状态输出的数据类型 = 继承: 自动")
    else:
        parts.append("漂移状态输出的数据类型 = " + _one(_v))
    # 漂移状态数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Drift status data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的漂移状态输出的最小值 = []")
    else:
        parts.append("用于范围检查的漂移状态输出的最小值 = " + _one(_v))
    # 漂移状态数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Drift status data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的漂移状态输出的最大值 = []")
    else:
        parts.append("用于范围检查的漂移状态输出的最大值 = " + _one(_v))
    # 均值数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean data type")
    if _v in (None, ''):
        parts.append("均值的数据类型 = Inherit: auto")
    else:
        parts.append("均值的数据类型 = " + _one(_v))
    # 均值数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的均值最小值 = []")
    else:
        parts.append("用于范围检查的均值最小值 = " + _one(_v))
    # 均值数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的均值最大值 = []")
    else:
        parts.append("用于范围检查的均值最大值 = " + _one(_v))
    # 方差数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Variance data type")
    if _v in (None, ''):
        parts.append("方差的数据类型 = Inherit: auto")
    else:
        parts.append("方差的数据类型 = " + _one(_v))
    # 方差数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Variance data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的方差最小值 = []")
    else:
        parts.append("用于范围检查的方差最小值 = " + _one(_v))
    # 方差数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Variance data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的方差的最大值 = []")
    else:
        parts.append("用于范围检查的方差的最大值 = " + _one(_v))
    # 权重加和数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Weights sum data type")
    if _v in (None, ''):
        parts.append("权重加和的数据类型 = Inherit: auto")
    else:
        parts.append("权重加和的数据类型 = " + _one(_v))
    # 权重加和数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Weights sum data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的权重加和的最小值 = []")
    else:
        parts.append("用于范围检查的权重加和的最小值 = " + _one(_v))
    # 权重加和数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Weights sum data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的权重加和的最大值 = []")
    else:
        parts.append("用于范围检查的权重加和的最大值 = " + _one(_v))

