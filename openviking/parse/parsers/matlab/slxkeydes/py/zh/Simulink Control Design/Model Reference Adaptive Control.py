# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Adaptive Control/Model_Reference_Adaptive_Control.md
"""块描述：Model Reference Adaptive Control（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Model Reference Adaptive Control"
TITLE = "Model Reference Adaptive Control"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Adaptive Control/Model_Reference_Adaptive_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算控制动作以使受控系统跟踪参考模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Model Reference Adaptive Control 模块计算控制动作，以使不确定的受控系统跟踪给定参考被控对象模型的行为。使用此模块，您可以实现以下模型参考自适应控制 (MRAC) 算法。 直接 MRAC — 估计以下控制器增益，并使用估计的控制器计算控制动作、将受控系统状态与控制信号关联的反馈增益、将参考信号与控制信号关联的前馈增益、间接 MRAC — 估计不确定受控系统的以下矩阵，并基于估计的模型推导控制动作、状态矩阵 A、控制有效矩阵 B。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("r", "input", "参考信号 scalar signal | vector signal"),
    ("state", "input", "受控系统状态 vector signal"),
    ("phi", "input", "扰动模型特征 vector signal | matrix signal"),
    ("u", "output", "控制输入 scalar signal | matrix signal"),
    ("u_ad", "output", "扰动和不确定性估计 scalar signal | matrix signal"),
    ("Ahat", "output", "估计器状态矩阵 matrix signal"),
    ("Bhat", "output", "估计器控制有效矩阵 vector signal | matrix signal"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("A", "A", "标称模型状态矩阵", "value", "0"),
    ("B", "B", "标称模型控制有效矩阵", "value", "1"),
    ("Am", "Am", "参考模型状态矩阵", "value", "-1"),
    ("Bm", "Bm", "参考模型控制有效矩阵", "value", "1"),
    ("Ahat", "Ahat", "估计器被控对象模型状态矩阵", "value", "0"),
    ("Adapt Ahat", "Adapt Ahat", "用于自适应估计器被控对象模型状态矩阵的选项", "toggle", "on"),
    ("Learning rate (gamma_a)", "Learning rate (gamma_a)", "用于自适应估计器被控对象模型状态矩阵的学习率", "value", "1"),
    ("Use learning modification", "Use learning modification", "用于启用学习修正以更新估计器模型状态矩阵的选项", "toggle", "on"),
    ("Bhat", "Bhat", "估计器被控对象模型控制有效矩阵", "value", "1"),
    ("Adapt Bhat", "Adapt Bhat", "用于自适应估计器被控对象模型控制有效矩阵的选项", "toggle", "on"),
    ("Learning rate (gamma_b)", "Learning rate (gamma_b)", "用于自适应估计器被控对象模型控制有效矩阵的学习率", "value", "1"),
    ("Specify estimator feedback gain", "Specify estimator feedback gain", "用于启用估计器反馈增益指定的选项", "toggle", "off"),
    ("Estimator feedback gain", "Estimator feedback gain", "估计器反馈增益", "value", "-1"),
    ("Output estimated parameters", "Output estimated parameters", "用于输出估计器状态矩阵和控制有效矩阵的选项", "toggle", "off"),
    ("Feedback gains", "Feedback gains", "用于模型匹配的反馈增益", "value", "0"),
    ("Adapt feedback gains", "Adapt feedback gains", "用于自适应反馈增益的选项", "toggle", "on"),
    ("Learning rate (gamma_x)", "Learning rate (gamma_x)", "用于自适应反馈增益的学习率", "value", "1"),
    ("Feedforward gains", "Feedforward gains", "用于模型匹配的前馈增益", "value", "0"),
    ("Adapt feedforward gains", "Adapt feedforward gains", "用于自适应前馈增益的选项", "toggle", "on"),
    ("Learning rate (gamma_r)", "Learning rate (gamma_r)", "用于自适应前馈增益的学习率", "value", "1"),
    ("Enable disturbance adaptation", "Enable disturbance adaptation", "用于启用对系统扰动和不确定性进行自适应的选项", "toggle", "on"),
    ("Learning rate (gamma_w)", "Learning rate (gamma_w)", "用于调整扰动模型参数的学习率", "value", "1"),
    ("Channel learning rate (Q)", "Channel learning rate (Q)", "用于", "value", "Lyapunov solution 1"),
    ("Feature type", "Feature type", "扰动模型特征类型", "choice", "State"),
    ("Number of RBF centers", "Number of RBF centers", "扰动模型的径向基函数中心数", "value", "20"),
    ("Centers min", "Centers min", "径向基函数中心的下限", "value", "-1"),
    ("Centers max", "Centers max", "径向基函数中心的上限", "value", "1"),
    ("Bandwidth", "Bandwidth", "径向基函数标准差", "value", "5"),
    ("Number of neurons in hidden layer", "Number of neurons in hidden layer", "神经元数", "value", "10"),
    ("Hidden layer learning rate (gamma_v)", "Hidden layer learning rate (gamma_v)", "用于更新神经网络权重的学习率", "value", "0.1"),
    ("Output disturbance/uncertancy estimate", "Output disturbance/uncertancy estimate", "用于输出扰动和不确定性估计的选项", "toggle", "on"),
    ("Modification Methods", "Modification Methods", "用于更新参数的修正方法", "choice", "None"),
    ("Sigma", "Sigma", "参数更新的动量权重", "value", "0.1"),
    ("Use discrete-time integration in adaptation", "Use discrete-time integration in adaptation", "在自适应中使用离散时间积分", "toggle", "off"),
    ("Sample time", "Sample time", "采样时间", "value", "0.05"),
    ("Integration method", "Integration method", "离散积分方法 Forward", "choice", "Euler"),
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
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v in (None, ''):
        parts.append("标称模型状态矩阵 = 0")
    else:
        parts.append("标称模型状态矩阵 = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v in (None, ''):
        parts.append("标称模型控制有效矩阵 = 1")
    else:
        parts.append("标称模型控制有效矩阵 = " + _one(_v))
    # Am：要填值或数据，取实例值或占位符
    _v = _get(values, "Am")
    if _v in (None, ''):
        parts.append("参考模型状态矩阵 = -1")
    else:
        parts.append("参考模型状态矩阵 = " + _one(_v))
    # Bm：要填值或数据，取实例值或占位符
    _v = _get(values, "Bm")
    if _v in (None, ''):
        parts.append("参考模型控制有效矩阵 = 1")
    else:
        parts.append("参考模型控制有效矩阵 = " + _one(_v))
    # Ahat：要填值或数据，取实例值或占位符
    _v = _get(values, "Ahat")
    if _v in (None, ''):
        parts.append("估计器被控对象模型状态矩阵 = 0")
    else:
        parts.append("估计器被控对象模型状态矩阵 = " + _one(_v))
    # Adapt Ahat：开关量，if/else 分支
    _v = _get(values, "Adapt Ahat")
    if _v is None:
        parts.append("用于自适应估计器被控对象模型状态矩阵的选项 = 开")
    elif _on(_v):
        parts.append("用于自适应估计器被控对象模型状态矩阵的选项 = 开")
    else:
        parts.append("用于自适应估计器被控对象模型状态矩阵的选项 = 关")
    # Learning rate (gamma_a)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_a)")
    if _v in (None, ''):
        parts.append("用于自适应估计器被控对象模型状态矩阵的学习率 = 1")
    else:
        parts.append("用于自适应估计器被控对象模型状态矩阵的学习率 = " + _one(_v))
    # Use learning modification：开关量，if/else 分支
    _v = _get(values, "Use learning modification")
    if _v is None:
        parts.append("用于启用学习修正以更新估计器模型状态矩阵的选项 = 开")
    elif _on(_v):
        parts.append("用于启用学习修正以更新估计器模型状态矩阵的选项 = 开")
    else:
        parts.append("用于启用学习修正以更新估计器模型状态矩阵的选项 = 关")
    # Bhat：要填值或数据，取实例值或占位符
    _v = _get(values, "Bhat")
    if _v in (None, ''):
        parts.append("估计器被控对象模型控制有效矩阵 = 1")
    else:
        parts.append("估计器被控对象模型控制有效矩阵 = " + _one(_v))
    # Adapt Bhat：开关量，if/else 分支
    _v = _get(values, "Adapt Bhat")
    if _v is None:
        parts.append("用于自适应估计器被控对象模型控制有效矩阵的选项 = 开")
    elif _on(_v):
        parts.append("用于自适应估计器被控对象模型控制有效矩阵的选项 = 开")
    else:
        parts.append("用于自适应估计器被控对象模型控制有效矩阵的选项 = 关")
    # Learning rate (gamma_b)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_b)")
    if _v in (None, ''):
        parts.append("用于自适应估计器被控对象模型控制有效矩阵的学习率 = 1")
    else:
        parts.append("用于自适应估计器被控对象模型控制有效矩阵的学习率 = " + _one(_v))
    # Specify estimator feedback gain：开关量，if/else 分支
    _v = _get(values, "Specify estimator feedback gain")
    if _v is None:
        parts.append("用于启用估计器反馈增益指定的选项 = 关")
    elif _on(_v):
        parts.append("用于启用估计器反馈增益指定的选项 = 开")
    else:
        parts.append("用于启用估计器反馈增益指定的选项 = 关")
    # Estimator feedback gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Estimator feedback gain")
    if _v in (None, ''):
        parts.append("估计器反馈增益 = -1")
    else:
        parts.append("估计器反馈增益 = " + _one(_v))
    # Output estimated parameters：开关量，if/else 分支
    _v = _get(values, "Output estimated parameters")
    if _v is None:
        parts.append("用于输出估计器状态矩阵和控制有效矩阵的选项 = 关")
    elif _on(_v):
        parts.append("用于输出估计器状态矩阵和控制有效矩阵的选项 = 开")
    else:
        parts.append("用于输出估计器状态矩阵和控制有效矩阵的选项 = 关")
    # Feedback gains：要填值或数据，取实例值或占位符
    _v = _get(values, "Feedback gains")
    if _v in (None, ''):
        parts.append("用于模型匹配的反馈增益 = 0")
    else:
        parts.append("用于模型匹配的反馈增益 = " + _one(_v))
    # Adapt feedback gains：开关量，if/else 分支
    _v = _get(values, "Adapt feedback gains")
    if _v is None:
        parts.append("用于自适应反馈增益的选项 = 开")
    elif _on(_v):
        parts.append("用于自适应反馈增益的选项 = 开")
    else:
        parts.append("用于自适应反馈增益的选项 = 关")
    # Learning rate (gamma_x)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_x)")
    if _v in (None, ''):
        parts.append("用于自适应反馈增益的学习率 = 1")
    else:
        parts.append("用于自适应反馈增益的学习率 = " + _one(_v))
    # Feedforward gains：要填值或数据，取实例值或占位符
    _v = _get(values, "Feedforward gains")
    if _v in (None, ''):
        parts.append("用于模型匹配的前馈增益 = 0")
    else:
        parts.append("用于模型匹配的前馈增益 = " + _one(_v))
    # Adapt feedforward gains：开关量，if/else 分支
    _v = _get(values, "Adapt feedforward gains")
    if _v is None:
        parts.append("用于自适应前馈增益的选项 = 开")
    elif _on(_v):
        parts.append("用于自适应前馈增益的选项 = 开")
    else:
        parts.append("用于自适应前馈增益的选项 = 关")
    # Learning rate (gamma_r)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_r)")
    if _v in (None, ''):
        parts.append("用于自适应前馈增益的学习率 = 1")
    else:
        parts.append("用于自适应前馈增益的学习率 = " + _one(_v))
    # Enable disturbance adaptation：开关量，if/else 分支
    _v = _get(values, "Enable disturbance adaptation")
    if _v is None:
        parts.append("用于启用对系统扰动和不确定性进行自适应的选项 = 开")
    elif _on(_v):
        parts.append("用于启用对系统扰动和不确定性进行自适应的选项 = 开")
    else:
        parts.append("用于启用对系统扰动和不确定性进行自适应的选项 = 关")
    # Learning rate (gamma_w)：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate (gamma_w)")
    if _v in (None, ''):
        parts.append("用于调整扰动模型参数的学习率 = 1")
    else:
        parts.append("用于调整扰动模型参数的学习率 = " + _one(_v))
    # Channel learning rate (Q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Channel learning rate (Q)")
    if _v in (None, ''):
        parts.append("用于 = Lyapunov 求解的通道学习率 1")
    else:
        parts.append("用于 = " + _one(_v))
    # Feature type：选择量，按文档取值分支
    _v = _get(values, "Feature type")
    if _v is None:
        parts.append("扰动模型特征类型 = State")
    elif _same(_v, "State"):
        parts.append("扰动模型特征类型 = State")
    elif _same(_v, "Radial Basis Function"):
        parts.append("扰动模型特征类型 = Radial Basis Function")
    elif _same(_v, "Single Hidden Layer Network"):
        parts.append("扰动模型特征类型 = Single Hidden Layer Network")
    elif _same(_v, "Use External Source for Feature"):
        parts.append("扰动模型特征类型 = Use External Source for Feature")
    else:
        parts.append("扰动模型特征类型 = " + _one(_v))
    # Number of RBF centers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of RBF centers")
    if _v in (None, ''):
        parts.append("扰动模型的径向基函数中心数 = 20")
    else:
        parts.append("扰动模型的径向基函数中心数 = " + _one(_v))
    # Centers min：要填值或数据，取实例值或占位符
    _v = _get(values, "Centers min")
    if _v in (None, ''):
        parts.append("径向基函数中心的下限 = -1")
    else:
        parts.append("径向基函数中心的下限 = " + _one(_v))
    # Centers max：要填值或数据，取实例值或占位符
    _v = _get(values, "Centers max")
    if _v in (None, ''):
        parts.append("径向基函数中心的上限 = 1")
    else:
        parts.append("径向基函数中心的上限 = " + _one(_v))
    # Bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth")
    if _v in (None, ''):
        parts.append("径向基函数标准差 = 5")
    else:
        parts.append("径向基函数标准差 = " + _one(_v))
    # Number of neurons in hidden layer：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of neurons in hidden layer")
    if _v in (None, ''):
        parts.append("神经元数 = 10")
    else:
        parts.append("神经元数 = " + _one(_v))
    # Hidden layer learning rate (gamma_v)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hidden layer learning rate (gamma_v)")
    if _v in (None, ''):
        parts.append("用于更新神经网络权重的学习率 = 0.1")
    else:
        parts.append("用于更新神经网络权重的学习率 = " + _one(_v))
    # Output disturbance/uncertancy estimate：开关量，if/else 分支
    _v = _get(values, "Output disturbance/uncertancy estimate")
    if _v is None:
        parts.append("用于输出扰动和不确定性估计的选项 = 开")
    elif _on(_v):
        parts.append("用于输出扰动和不确定性估计的选项 = 开")
    else:
        parts.append("用于输出扰动和不确定性估计的选项 = 关")
    # Modification Methods：选择量，按文档取值分支
    _v = _get(values, "Modification Methods")
    if _v is None:
        parts.append("用于更新参数的修正方法 = None")
    elif _same(_v, "None"):
        parts.append("用于更新参数的修正方法 = None")
    elif _same(_v, "e-Modification"):
        parts.append("用于更新参数的修正方法 = e-Modification")
    elif _same(_v, "Sigma Modification"):
        parts.append("用于更新参数的修正方法 = Sigma Modification")
    else:
        parts.append("用于更新参数的修正方法 = " + _one(_v))
    # Sigma：要填值或数据，取实例值或占位符
    _v = _get(values, "Sigma")
    if _v in (None, ''):
        parts.append("参数更新的动量权重 = 0.1")
    else:
        parts.append("参数更新的动量权重 = " + _one(_v))
    # Use discrete-time integration in adaptation：开关量，if/else 分支
    _v = _get(values, "Use discrete-time integration in adaptation")
    if _v is None:
        parts.append("在自适应中使用离散时间积分 = 关")
    elif _on(_v):
        parts.append("在自适应中使用离散时间积分 = 开")
    else:
        parts.append("在自适应中使用离散时间积分 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = 0.05")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Integration method：选择量，按文档取值分支
    _v = _get(values, "Integration method")
    if _v is None:
        parts.append("离散积分方法 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("离散积分方法 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("离散积分方法 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散积分方法 Forward = Trapezoidal")
    else:
        parts.append("离散积分方法 Forward = " + _one(_v))

