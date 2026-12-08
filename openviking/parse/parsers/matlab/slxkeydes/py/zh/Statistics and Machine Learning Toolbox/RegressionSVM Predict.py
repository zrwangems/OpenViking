# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Statistics and Machine Learning Toolbox/Regression/RegressionSVM_Predict.md
"""块描述：RegressionSVM Predict（Statistics and Machine Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RegressionSVM Predict"
TITLE = "RegressionSVM Predict"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Regression/RegressionSVM_Predict.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用支持向量机 (SVM) 回归模型预测响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "RegressionSVM Predict 模块使用 SVM 回归对象（RegressionSVM 或 CompactRegressionSVM）预测响应。 通过指定包含经过训练的 SVM 回归对象的工作区变量的名称，将该对象导入模块中。输入端口 x 接收一个观测值（预测变量数据），输出端口 yfit 返回该观测值的预测响应。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "预测变量数据 行向量 | 列向量"),
    ("yfit", "output", "预测响应 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select trained machine learning model", "选择经过训练的机器学习模型", "SVM 回归模型", "choice", "svmMdl"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Output data type", "输出数据类型", "yfit 输出的数据类型", "value", "Inherit: auto"),
    ("Output data type Minimum", "输出数据类型最小值", "范围检查的 yfit 输出最小值", "value", "[]"),
    ("Output data type Maximum", "输出数据类型最大值", "范围检查的 yfit 输出最大值", "value", "[]"),
    ("Kernel data type", "核数据类型", "核计算数据类型", "value", "double"),
    ("Kernel data type Minimum", "核数据类型最小值", "范围检查的最小核计算值", "value", "[]"),
    ("Kernel data type Maximum", "核数据类型最大值", "范围检查的最大核计算值", "value", "[]"),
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
    # 选择经过训练的机器学习模型：选择量，按文档取值分支
    _v = _get(values, "Select trained machine learning model")
    if _v is None:
        parts.append("SVM 回归模型 = svmMdl")
    elif _same(_v, "svmMdl"):
        parts.append("SVM 回归模型 = svmMdl")
    elif _same(_v, "RegressionSVM object"):
        parts.append("SVM 回归模型 = RegressionSVM 对象")
    elif _same(_v, "CompactRegressionSVM object"):
        parts.append("SVM 回归模型 = CompactRegressionSVM 对象")
    else:
        parts.append("SVM 回归模型 = " + _one(_v))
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
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("yfit 输出的数据类型 = Inherit: auto")
    else:
        parts.append("yfit 输出的数据类型 = " + _one(_v))
    # 输出数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type Minimum")
    if _v in (None, ''):
        parts.append("范围检查的 yfit 输出最小值 = []")
    else:
        parts.append("范围检查的 yfit 输出最小值 = " + _one(_v))
    # 输出数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type Maximum")
    if _v in (None, ''):
        parts.append("范围检查的 yfit 输出最大值 = []")
    else:
        parts.append("范围检查的 yfit 输出最大值 = " + _one(_v))
    # 核数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Kernel data type")
    if _v in (None, ''):
        parts.append("核计算数据类型 = 双精度")
    else:
        parts.append("核计算数据类型 = " + _one(_v))
    # 核数据类型最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Kernel data type Minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小核计算值 = []")
    else:
        parts.append("范围检查的最小核计算值 = " + _one(_v))
    # 核数据类型最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Kernel data type Maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大核计算值 = []")
    else:
        parts.append("范围检查的最大核计算值 = " + _one(_v))

