# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Model Predictive Control Toolbox/Nonlinear_MPC_Controller.md
"""块描述：NonlinearMPC（Model Predictive Control Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NonlinearMPC"
TITLE = "Nonlinear MPC Controller"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/Nonlinear_MPC_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "仿真非线性模型预测控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Nonlinear MPC Controller 模块仿真非线性模型预测控制器。在每个控制区间，该模块通过求解非线性规划问题来计算最优控制动作。有关非线性 MPC 的详细信息，请参阅 Nonlinear MPC。 要使用此模块，您必须先在 MATLAB® 工作区中创建一个 nlmpc 对象。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入 vector"),
    ("ref", "input", "模型输出参考值 row vector | matrix"),
    ("last_mv", "input", "上一控制区间内用于被控对象的控制信号 vector"),
    ("md", "input", "输入 row vector | matrix"),
    ("params", "input", "可选参数 bus"),
    ("mv.target", "input", "操纵变量目标 vector"),
    ("y.min", "input", "输出变量最小约束 vector | matrix"),
    ("y.max", "input", "输出变量最大约束 vector | matrix"),
    ("mv.min", "input", "最小操纵变量约束 vector | matrix"),
    ("mv.max", "input", "最大操纵变量约束 vector | matrix"),
    ("dmv.min", "input", "最小操纵变量速率约束 vector | matrix"),
    ("dmv.max", "input", "最大操纵变量变化率约束 vector | matrix"),
    ("x.min", "input", "最小状态约束 vector | matrix"),
    ("x.max", "input", "最大状态约束 vector | matrix"),
    ("y.wt", "input", "输出变量调节权重 row vector | matrix"),
    ("mv.wt", "input", "操作变量调节权重 row vector | matrix"),
    ("dmv.wt", "input", "操作变量速率调节权重 row vector | matrix"),
    ("ecr.wt", "input", "松弛变量调节权重 scalar"),
    ("mv.init", "input", "最优操纵变量解的初始猜测 vector | matrix"),
    ("x.init", "input", "最优状态变量解的初始猜测 vector | matrix"),
    ("e.init", "input", "解处松弛变量的初始猜测 nonnegative scalar"),
    ("mv", "output", "最优操纵变量控制作用 column vector"),
    ("cost", "output", "目标函数代价 nonnegative scalar"),
    ("slack", "output", "松弛变量 0 | nonnegative scalar"),
    ("nlp.status", "output", "优化状态 scalar"),
    ("mv.seq", "output", "最优操纵变量序列 matrix"),
    ("x.seq", "output", "最优预测模型状态序列 matrix"),
    ("y.seq", "output", "最优输出变量序列 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Nonlinear MPC Controller", "Nonlinear MPC Controller", "控制器对象 nlmpc object name", "value", None),
    ("Use prediction model sample time", "Use prediction model sample time", "使用预测模型采样时间的标志", "toggle", "on"),
    ("Make block run at a different sample time", "Make block run at a different sample time", "控制器采样时间 positive finite", "value", None),
    ("Use MEX to speed up simulation", "Use MEX to speed up simulation", "使用 MEX 函数仿真控制器的标志", "toggle", "off"),
    ("Specify MEX function name", "Specify MEX function name", "控制器 MEX 函数名称 string", "value", None),
    ("Measured disturbances", "Measured disturbances", "添加可测扰动输入端口", "toggle", "off"),
    ("Targets for manipulated variables", "Targets for manipulated variables", "添加操纵变量目标输入端口", "toggle", "off"),
    ("Model parameters", "Model parameters", "添加模型参数输入端口", "toggle", "off"),
    ("Optimal cost", "Optimal cost", "添加最优代价输出端口", "toggle", "off"),
    ("Optimal control sequence", "Optimal control sequence", "添加最优控制序列输出端口", "toggle", "off"),
    ("Optimal state sequence", "Optimal state sequence", "添加最优状态序列输出端口", "toggle", "off"),
    ("Optimal output sequence", "Optimal output sequence", "添加最优输出序列输出端口", "toggle", "off"),
    ("Slack variable", "Slack variable", "添加松弛变量输出端口", "toggle", "off"),
    ("Optimization status", "Optimization status", "添加优化状态输出端口", "toggle", "off"),
    ("Lower OV limits", "Lower OV limits", "添加最小 OV 约束输入端口", "toggle", "off"),
    ("Upper OV limits", "Upper OV limits", "添加最大 OV 约束输入端口", "toggle", "off"),
    ("Lower MV limits", "Lower MV limits", "添加最小 MV 约束输入端口", "toggle", "off"),
    ("Upper MV limits", "Upper MV limits", "添加最大 MV 约束输入端口", "toggle", "off"),
    ("Lower MVRate limits", "Lower MVRate limits", "添加最小 MV 变化率约束输入端口", "toggle", "off"),
    ("Upper MVRate limits", "Upper MVRate limits", "添加最大 MV 变化率约束输入端口", "toggle", "off"),
    ("Lower state limits", "Lower state limits", "添加最小状态约束输入端口", "toggle", "off"),
    ("Upper state limits", "Upper state limits", "添加最大状态约束输入端口", "toggle", "off"),
    ("OV weights", "OV weights", "添加 OV 调节权重输入端口", "toggle", "off"),
    ("MV weights", "MV weights", "添加 MV 调节权重输入端口", "toggle", "off"),
    ("MVRate weights", "MVRate weights", "添加 MV 速率调节权重输入端口", "toggle", "off"),
    ("ECR weight", "ECR weight", "添加 ECR 调节权重输入端口", "toggle", "off"),
    ("Initial guess", "Initial guess", "添加初始猜测输入端口", "toggle", "off"),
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
    # Nonlinear MPC Controller：要填值或数据，取实例值或占位符
    _v = _get(values, "Nonlinear MPC Controller")
    if _v not in (None, ''):
        parts.append("控制器对象 nlmpc object name = " + _one(_v))
    # Use prediction model sample time：开关量，if/else 分支
    _v = _get(values, "Use prediction model sample time")
    if _v is None:
        parts.append("使用预测模型采样时间的标志 = 开")
    elif _on(_v):
        parts.append("使用预测模型采样时间的标志 = 开")
    else:
        parts.append("使用预测模型采样时间的标志 = 关")
    # Make block run at a different sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Make block run at a different sample time")
    if _v not in (None, ''):
        parts.append("控制器采样时间 positive finite = " + _one(_v))
    # Use MEX to speed up simulation：开关量，if/else 分支
    _v = _get(values, "Use MEX to speed up simulation")
    if _v is None:
        parts.append("使用 MEX 函数仿真控制器的标志 = 关")
    elif _on(_v):
        parts.append("使用 MEX 函数仿真控制器的标志 = 开")
    else:
        parts.append("使用 MEX 函数仿真控制器的标志 = 关")
    # Specify MEX function name：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify MEX function name")
    if _v not in (None, ''):
        parts.append("控制器 MEX 函数名称 string = " + _one(_v))
    # Measured disturbances：开关量，if/else 分支
    _v = _get(values, "Measured disturbances")
    if _v is None:
        parts.append("添加可测扰动输入端口 = 关")
    elif _on(_v):
        parts.append("添加可测扰动输入端口 = 开")
    else:
        parts.append("添加可测扰动输入端口 = 关")
    # Targets for manipulated variables：开关量，if/else 分支
    _v = _get(values, "Targets for manipulated variables")
    if _v is None:
        parts.append("添加操纵变量目标输入端口 = 关")
    elif _on(_v):
        parts.append("添加操纵变量目标输入端口 = 开")
    else:
        parts.append("添加操纵变量目标输入端口 = 关")
    # Model parameters：开关量，if/else 分支
    _v = _get(values, "Model parameters")
    if _v is None:
        parts.append("添加模型参数输入端口 = 关")
    elif _on(_v):
        parts.append("添加模型参数输入端口 = 开")
    else:
        parts.append("添加模型参数输入端口 = 关")
    # Optimal cost：开关量，if/else 分支
    _v = _get(values, "Optimal cost")
    if _v is None:
        parts.append("添加最优代价输出端口 = 关")
    elif _on(_v):
        parts.append("添加最优代价输出端口 = 开")
    else:
        parts.append("添加最优代价输出端口 = 关")
    # Optimal control sequence：开关量，if/else 分支
    _v = _get(values, "Optimal control sequence")
    if _v is None:
        parts.append("添加最优控制序列输出端口 = 关")
    elif _on(_v):
        parts.append("添加最优控制序列输出端口 = 开")
    else:
        parts.append("添加最优控制序列输出端口 = 关")
    # Optimal state sequence：开关量，if/else 分支
    _v = _get(values, "Optimal state sequence")
    if _v is None:
        parts.append("添加最优状态序列输出端口 = 关")
    elif _on(_v):
        parts.append("添加最优状态序列输出端口 = 开")
    else:
        parts.append("添加最优状态序列输出端口 = 关")
    # Optimal output sequence：开关量，if/else 分支
    _v = _get(values, "Optimal output sequence")
    if _v is None:
        parts.append("添加最优输出序列输出端口 = 关")
    elif _on(_v):
        parts.append("添加最优输出序列输出端口 = 开")
    else:
        parts.append("添加最优输出序列输出端口 = 关")
    # Slack variable：开关量，if/else 分支
    _v = _get(values, "Slack variable")
    if _v is None:
        parts.append("添加松弛变量输出端口 = 关")
    elif _on(_v):
        parts.append("添加松弛变量输出端口 = 开")
    else:
        parts.append("添加松弛变量输出端口 = 关")
    # Optimization status：开关量，if/else 分支
    _v = _get(values, "Optimization status")
    if _v is None:
        parts.append("添加优化状态输出端口 = 关")
    elif _on(_v):
        parts.append("添加优化状态输出端口 = 开")
    else:
        parts.append("添加优化状态输出端口 = 关")
    # Lower OV limits：开关量，if/else 分支
    _v = _get(values, "Lower OV limits")
    if _v is None:
        parts.append("添加最小 OV 约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最小 OV 约束输入端口 = 开")
    else:
        parts.append("添加最小 OV 约束输入端口 = 关")
    # Upper OV limits：开关量，if/else 分支
    _v = _get(values, "Upper OV limits")
    if _v is None:
        parts.append("添加最大 OV 约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最大 OV 约束输入端口 = 开")
    else:
        parts.append("添加最大 OV 约束输入端口 = 关")
    # Lower MV limits：开关量，if/else 分支
    _v = _get(values, "Lower MV limits")
    if _v is None:
        parts.append("添加最小 MV 约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最小 MV 约束输入端口 = 开")
    else:
        parts.append("添加最小 MV 约束输入端口 = 关")
    # Upper MV limits：开关量，if/else 分支
    _v = _get(values, "Upper MV limits")
    if _v is None:
        parts.append("添加最大 MV 约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最大 MV 约束输入端口 = 开")
    else:
        parts.append("添加最大 MV 约束输入端口 = 关")
    # Lower MVRate limits：开关量，if/else 分支
    _v = _get(values, "Lower MVRate limits")
    if _v is None:
        parts.append("添加最小 MV 变化率约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最小 MV 变化率约束输入端口 = 开")
    else:
        parts.append("添加最小 MV 变化率约束输入端口 = 关")
    # Upper MVRate limits：开关量，if/else 分支
    _v = _get(values, "Upper MVRate limits")
    if _v is None:
        parts.append("添加最大 MV 变化率约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最大 MV 变化率约束输入端口 = 开")
    else:
        parts.append("添加最大 MV 变化率约束输入端口 = 关")
    # Lower state limits：开关量，if/else 分支
    _v = _get(values, "Lower state limits")
    if _v is None:
        parts.append("添加最小状态约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最小状态约束输入端口 = 开")
    else:
        parts.append("添加最小状态约束输入端口 = 关")
    # Upper state limits：开关量，if/else 分支
    _v = _get(values, "Upper state limits")
    if _v is None:
        parts.append("添加最大状态约束输入端口 = 关")
    elif _on(_v):
        parts.append("添加最大状态约束输入端口 = 开")
    else:
        parts.append("添加最大状态约束输入端口 = 关")
    # OV weights：开关量，if/else 分支
    _v = _get(values, "OV weights")
    if _v is None:
        parts.append("添加 OV 调节权重输入端口 = 关")
    elif _on(_v):
        parts.append("添加 OV 调节权重输入端口 = 开")
    else:
        parts.append("添加 OV 调节权重输入端口 = 关")
    # MV weights：开关量，if/else 分支
    _v = _get(values, "MV weights")
    if _v is None:
        parts.append("添加 MV 调节权重输入端口 = 关")
    elif _on(_v):
        parts.append("添加 MV 调节权重输入端口 = 开")
    else:
        parts.append("添加 MV 调节权重输入端口 = 关")
    # MVRate weights：开关量，if/else 分支
    _v = _get(values, "MVRate weights")
    if _v is None:
        parts.append("添加 MV 速率调节权重输入端口 = 关")
    elif _on(_v):
        parts.append("添加 MV 速率调节权重输入端口 = 开")
    else:
        parts.append("添加 MV 速率调节权重输入端口 = 关")
    # ECR weight：开关量，if/else 分支
    _v = _get(values, "ECR weight")
    if _v is None:
        parts.append("添加 ECR 调节权重输入端口 = 关")
    elif _on(_v):
        parts.append("添加 ECR 调节权重输入端口 = 开")
    else:
        parts.append("添加 ECR 调节权重输入端口 = 关")
    # Initial guess：开关量，if/else 分支
    _v = _get(values, "Initial guess")
    if _v is None:
        parts.append("添加初始猜测输入端口 = 关")
    elif _on(_v):
        parts.append("添加初始猜测输入端口 = 开")
    else:
        parts.append("添加初始猜测输入端口 = 关")

