# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/RF Impairments Correction/DPD_Coefficient_Estimator.md
"""块描述：DPD Coefficient Estimator（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DPD Coefficient Estimator"
TITLE = "DPD Coefficient Estimator"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/RF Impairments Correction/DPD_Coefficient_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计用于数字预失真的记忆多项式系数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "给定非线性功率放大器的基带等效输入和基带等效输出，估计用于该功率放大器数字预失真 (DPD) 的记忆多项式系数。有关详细信息，请参阅 Digital Predistortion 和 Optimizing Estimator Polynomial Degree and Memory Depth。 此图标显示启用了所有端口的模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PA In", "input", "功率放大器基带等效输入 column vector"),
    ("PA Out", "input", "功率放大器基带等效输出 column vector"),
    ("Forgetting Factor", "input", "遗忘因子 scalar in the range (0, 1]"),
    ("Out", "output", "记忆多项式系数 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Desired amplitude gain (dB)", "Desired amplitude gain (dB)", "期望幅度增益", "value", "10"),
    ("Polynomial type", "Polynomial type", "多项式类型", "choice", "Memory polynomial"),
    ("Degree", "Degree", "记忆多项式阶数", "value", "5"),
    ("Memory depth", "Memory depth", "记忆多项式深度", "value", "3"),
    ("Algorithm", "Algorithm", "估计算法", "choice", "Least squares"),
    ("Forgetting factor source", "Forgetting factor source", "遗忘因子来源", "choice", "Property"),
    ("Forgetting factor", "Forgetting factor", "遗忘因子", "value", "0.99"),
    ("Initial coefficient estimate", "Initial coefficient estimate", "初始系数估计", "value", "[]"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Code generation"),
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
    # Desired amplitude gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Desired amplitude gain (dB)")
    if _v in (None, ''):
        parts.append("期望幅度增益 = (dB) 10")
    else:
        parts.append("期望幅度增益 = " + _one(_v))
    # Polynomial type：选择量，按文档取值分支
    _v = _get(values, "Polynomial type")
    if _v is None:
        parts.append("多项式类型 = Memory polynomial")
    elif _same(_v, "Memory polynomial"):
        parts.append("多项式类型 = Memory polynomial")
    elif _same(_v, "Cross-term memory polynomial"):
        parts.append("多项式类型 = Cross-term memory polynomial")
    else:
        parts.append("多项式类型 = " + _one(_v))
    # Degree：要填值或数据，取实例值或占位符
    _v = _get(values, "Degree")
    if _v in (None, ''):
        parts.append("记忆多项式阶数 = 5")
    else:
        parts.append("记忆多项式阶数 = " + _one(_v))
    # Memory depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Memory depth")
    if _v in (None, ''):
        parts.append("记忆多项式深度 = 3")
    else:
        parts.append("记忆多项式深度 = " + _one(_v))
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("估计算法 = Least squares")
    elif _same(_v, "Least squares"):
        parts.append("估计算法 = Least squares")
    elif _same(_v, "Recursive least squares"):
        parts.append("估计算法 = Recursive least squares")
    else:
        parts.append("估计算法 = " + _one(_v))
    # Forgetting factor source：选择量，按文档取值分支
    _v = _get(values, "Forgetting factor source")
    if _v is None:
        parts.append("遗忘因子来源 = Property")
    elif _same(_v, "Property"):
        parts.append("遗忘因子来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("遗忘因子来源 = Input port")
    else:
        parts.append("遗忘因子来源 = " + _one(_v))
    # Forgetting factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting factor")
    if _v in (None, ''):
        parts.append("遗忘因子 = 0.99")
    else:
        parts.append("遗忘因子 = " + _one(_v))
    # Initial coefficient estimate：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial coefficient estimate")
    if _v in (None, ''):
        parts.append("初始系数估计 = []")
    else:
        parts.append("初始系数估计 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

