# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Detection/GLRT_Detector.md
"""块描述：phased.internal.SimulinkGLRTDetector（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkGLRTDetector"
TITLE = "GLRT Detector"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/GLRT_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "执行广义似然比检验检测"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "广义似然比检验检测器 (GLRT) 在存在噪声的情况下执行未知参数信号的检测。未知参数包括信号幅度、相位、频率和到达时间。该检测器在信号不存在 *H*0 和备择信号存在 *H*1 假设下，用未知参数的最大似然估计替换未知参数。然后，二元检测器根据测量结果在零假设 *H*0 和备择假设 *H*1 之间进行选择。如果 *H*0 假设最能解释数据，则检测器宣布不存在目标。如果 *H*1 假设最能解释数据，则检测器宣布存在目标。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "输入数据 real-valued N -by- 1 vector | complex-valued N -by- 1 vector | real-valued N -by- M matrix | complex-valued N -by- M matrix"),
    ("Hyp", "input", "增广线性等式约束矩阵 real-valued R -by-( P + 1) matrix | complex-valued R -by-( P + 1) matrix"),
    ("Obs", "input", "观测矩阵 N -by- P -by- D array"),
    ("Ncov", "input", "已知噪声功率 positive scalar"),
    ("Y", "output", "检测结果 D -by- M logical-valued vector | 1-by- L integer-valued vector | 2-by- L integer-valued matrix"),
    ("Stat", "output", "检测统计量 N -by- M | 1-by- L"),
    ("Th", "output", "检测阈值 scalar"),
    ("Param", "output", "信号参数的最大似然估计 P -by- M -by- D array"),
    ("N", "output", "估计的噪声功率 positive scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Probability of false alarm", "Probability of false alarm", "虚警概率", "value", "0.1"),
    ("Output format", "Output format", "输出数据的格式", "choice", "Detection result"),
    ("Output detection statistics and threshold", "Output detection statistics and threshold", "输出检测统计量和阈值", "choice", "0"),
    ("Enable known noise power input", "Enable known noise power input", "启用已知噪声功率输入", "choice", "1"),
    ("Output MLEs of unknown signal parameters", "Output MLEs of unknown signal parameters", "输出未知信号参数的最大似然估计", "choice", "MLEs of unknown signal parameters 0"),
    ("Output estimated noise power", "Output estimated noise power", "输出估计噪声功率", "choice", "0"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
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
    # Probability of false alarm：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of false alarm")
    if _v in (None, ''):
        parts.append("虚警概率 = 0.1")
    else:
        parts.append("虚警概率 = " + _one(_v))
    # Output format：选择量，按文档取值分支
    _v = _get(values, "Output format")
    if _v is None:
        parts.append("输出数据的格式 = Detection result")
    elif _same(_v, "Detection result"):
        parts.append("输出数据的格式 = Detection result")
    elif _same(_v, "Detection index"):
        parts.append("输出数据的格式 = Detection index")
    else:
        parts.append("输出数据的格式 = " + _one(_v))
    # Output detection statistics and threshold：选择量，按文档取值分支
    _v = _get(values, "Output detection statistics and threshold")
    if _v is None:
        parts.append("输出检测统计量和阈值 = 0")
    elif _same(_v, "0"):
        parts.append("输出检测统计量和阈值 = 0")
    elif _same(_v, "1"):
        parts.append("输出检测统计量和阈值 = 1")
    else:
        parts.append("输出检测统计量和阈值 = " + _one(_v))
    # Enable known noise power input：选择量，按文档取值分支
    _v = _get(values, "Enable known noise power input")
    if _v is None:
        parts.append("启用已知噪声功率输入 = 1")
    elif _same(_v, "1"):
        parts.append("启用已知噪声功率输入 = 1")
    else:
        parts.append("启用已知噪声功率输入 = " + _one(_v))
    # Output MLEs of unknown signal parameters：选择量，按文档取值分支
    _v = _get(values, "Output MLEs of unknown signal parameters")
    if _v is None:
        parts.append("输出未知信号参数的最大似然估计 = 0")
    elif _same(_v, "MLEs of unknown signal parameters 0"):
        parts.append("输出未知信号参数的最大似然估计 = 0")
    elif _same(_v, "1"):
        parts.append("输出未知信号参数的最大似然估计 = 1")
    else:
        parts.append("输出未知信号参数的最大似然估计 = " + _one(_v))
    # Output estimated noise power：选择量，按文档取值分支
    _v = _get(values, "Output estimated noise power")
    if _v is None:
        parts.append("输出估计噪声功率 = 0")
    elif _same(_v, "0"):
        parts.append("输出估计噪声功率 = 0")
    elif _same(_v, "1"):
        parts.append("输出估计噪声功率 = 1")
    else:
        parts.append("输出估计噪声功率 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))

