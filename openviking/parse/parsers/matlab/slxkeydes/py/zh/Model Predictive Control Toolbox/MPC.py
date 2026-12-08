# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Model Predictive Control Toolbox/MPC_Controller.md
"""块描述：MPC（Model Predictive Control Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MPC"
TITLE = "MPC Controller"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/MPC_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "仿真模型预测控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MPC Controller 模块接收当前测量输出信号 (mo)、参考信号 (ref) 以及可选的可测扰动信号 (md)。该模块通过使用默认 KWIK 求解器或自定义 QP 求解器求解二次规划问题来计算最优操纵变量 (mv)。有关详细信息，请参阅线性 MPC 的 QP 求解器。 要在仿真和代码生成中使用该模块，必须指定一个 mpc 对象，该对象定义模型预测控制器。此控制器必须已针对其所控制的被控对象进行设计。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mo", "input", "测量输出 vector"),
    ("x[k|k]", "input", "自定义状态估计 vector"),
    ("ref", "input", "模型输出参考值 row vector | matrix"),
    ("md", "input", "输入 row vector | matrix"),
    ("ext.mv", "input", "上一控制区间内用于被控对象的控制信号 vector"),
    ("switch", "input", "启用或禁用优化 scalar"),
    ("mv.target", "input", "操纵变量目标 vector"),
    ("ymin", "input", "输出变量最小约束 vector | matrix"),
    ("ymax", "input", "输出变量最大约束 vector | matrix"),
    ("umin", "input", "最小操纵变量约束 vector | matrix"),
    ("umax", "input", "最大操纵变量约束 vector | matrix"),
    ("E", "input", "操纵变量约束矩阵 matrix"),
    ("F", "input", "受控输出约束矩阵 matrix"),
    ("G", "input", "自定义约束向量 row vector"),
    ("S", "input", "可测扰动约束矩阵 matrix"),
    ("y.wt", "input", "输出变量调节权重 row vector | matrix"),
    ("u.wt", "input", "操作变量调节权重 row vector | matrix"),
    ("du.wt", "input", "操作变量速率调节权重 row vector | matrix"),
    ("ecr.wt", "input", "松弛变量调节权重 scalar"),
    ("p", "input", "预测时域 positive integer"),
    ("m", "input", "控制时域 positive integer | vector"),
    ("mv", "output", "最优操纵变量控制作用 column vector"),
    ("cost", "output", "目标函数代价 nonnegative scalar"),
    ("qp.status", "output", "优化状态 integer"),
    ("est.state", "output", "估计的控制器状态 vector"),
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
    ("MPC Controller", "MPC Controller", "控制器对象 mpc object name", "value", None),
    ("Initial Controller State", "Initial Controller State", "初始状态 mpcstate object name", "value", None),
    ("Design", "Design", "交互式设计控制器 button", "action", None),
    ("Review", "Review", "检查控制器的稳定性和鲁棒性问题 button", "action", None),
    ("Measured disturbance", "Measured disturbance", "添加可测扰动输入端口", "toggle", "on"),
    ("External manipulated variable", "External manipulated variable", "添加外部操纵变量输入端口", "toggle", "off"),
    ("Targets for manipulated variables", "Targets for manipulated variables", "添加操纵变量目标输入端口", "toggle", "off"),
    ("Optimal cost", "Optimal cost", "添加最优代价输出端口", "toggle", "off"),
    ("Optimization status", "Optimization status", "添加优化状态输出端口", "toggle", "off"),
    ("Estimated controller states", "Estimated controller states", "添加估计状态输出端口", "toggle", "off"),
    ("Optimal control sequence", "Optimal control sequence", "添加最优控制序列输出端口", "toggle", "off"),
    ("Optimal state sequence", "Optimal state sequence", "添加最优状态序列输出端口", "toggle", "off"),
    ("Optimal output sequence", "Optimal output sequence", "添加最优输出序列输出端口", "toggle", "off"),
    ("Use custom state estimation instead of using the built-in Kalman filter", "Use custom state estimation instead of using the built-in Kalman filter", "使用自定义状态估计输入端口", "toggle", "off"),
    ("Lower OV limits", "Lower OV limits", "添加最小 OV 约束输入端口", "toggle", "off"),
    ("Upper OV limits", "Upper OV limits", "添加最大 OV 约束输入端口", "toggle", "off"),
    ("Lower MV limits", "Lower MV limits", "添加最小 MV 约束输入端口", "toggle", "off"),
    ("Upper MV limits", "Upper MV limits", "添加最大 MV 约束输入端口", "toggle", "off"),
    ("Custom constraints", "Custom constraints", "添加混合输入/输出线性约束矩阵的输入端口", "toggle", "off"),
    ("OV weights", "OV weights", "添加 OV 调节权重输入端口", "toggle", "off"),
    ("MV weights", "MV weights", "添加 MV 调节权重输入端口", "toggle", "off"),
    ("MVRate weights", "MVRate weights", "添加 MV 速率调节权重输入端口", "toggle", "off"),
    ("Slack variable weight", "Slack variable weight", "添加 ECR 调节权重输入端口", "toggle", "off"),
    ("Adjust prediction horizon and control horizon at run time", "Adjust prediction horizon and control horizon at run time", "添加时域输入端口", "toggle", "off"),
    ("Maximum prediction horizon", "Maximum prediction horizon", "添加时域输入端口", "value", "10"),
    ("Sample time", "Sample time", "默认模块采样时间", "value", "1"),
    ("Prediction horizon", "Prediction horizon", "默认预测时域", "value", "10"),
    ("Number of manipulated variables", "Number of manipulated variables", "默认操纵变量数", "value", "1"),
    ("Number of measured disturbances", "Number of measured disturbances", "默认可测扰动数", "value", "1"),
    ("Number of unmeasured disturbances", "Number of unmeasured disturbances", "默认不可测扰动数", "value", "0"),
    ("Number of measured outputs", "Number of measured outputs", "默认测量输出数", "value", "1"),
    ("Number of unmeasured outputs", "Number of unmeasured outputs", "默认未测量输出数", "value", "0"),
    ("Block data type", "Block data type", "指定操纵变量的数据类型", "value", "double"),
    ("Inherit sample time", "Inherit sample time", "从父子系统继承模块采样时间", "toggle", "off"),
    ("Use external signal to enable or disable optimization", "Use external signal to enable or disable optimization", "添加 switch 输入端口", "toggle", "off"),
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
    # MPC Controller：要填值或数据，取实例值或占位符
    _v = _get(values, "MPC Controller")
    if _v not in (None, ''):
        parts.append("控制器对象 mpc object name = " + _one(_v))
    # Initial Controller State：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Controller State")
    if _v not in (None, ''):
        parts.append("初始状态 mpcstate object name = " + _one(_v))
    # Design：按钮型，只有帮助说明
    parts.append("交互式设计控制器")
    # Review：按钮型，只有帮助说明
    parts.append("检查控制器的稳定性和鲁棒性问题")
    # Measured disturbance：开关量，if/else 分支
    _v = _get(values, "Measured disturbance")
    if _v is None:
        parts.append("添加可测扰动输入端口 = 开")
    elif _on(_v):
        parts.append("添加可测扰动输入端口 = 开")
    else:
        parts.append("添加可测扰动输入端口 = 关")
    # External manipulated variable：开关量，if/else 分支
    _v = _get(values, "External manipulated variable")
    if _v is None:
        parts.append("添加外部操纵变量输入端口 = 关")
    elif _on(_v):
        parts.append("添加外部操纵变量输入端口 = 开")
    else:
        parts.append("添加外部操纵变量输入端口 = 关")
    # Targets for manipulated variables：开关量，if/else 分支
    _v = _get(values, "Targets for manipulated variables")
    if _v is None:
        parts.append("添加操纵变量目标输入端口 = 关")
    elif _on(_v):
        parts.append("添加操纵变量目标输入端口 = 开")
    else:
        parts.append("添加操纵变量目标输入端口 = 关")
    # Optimal cost：开关量，if/else 分支
    _v = _get(values, "Optimal cost")
    if _v is None:
        parts.append("添加最优代价输出端口 = 关")
    elif _on(_v):
        parts.append("添加最优代价输出端口 = 开")
    else:
        parts.append("添加最优代价输出端口 = 关")
    # Optimization status：开关量，if/else 分支
    _v = _get(values, "Optimization status")
    if _v is None:
        parts.append("添加优化状态输出端口 = 关")
    elif _on(_v):
        parts.append("添加优化状态输出端口 = 开")
    else:
        parts.append("添加优化状态输出端口 = 关")
    # Estimated controller states：开关量，if/else 分支
    _v = _get(values, "Estimated controller states")
    if _v is None:
        parts.append("添加估计状态输出端口 = 关")
    elif _on(_v):
        parts.append("添加估计状态输出端口 = 开")
    else:
        parts.append("添加估计状态输出端口 = 关")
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
    # Use custom state estimation instead of using the built-in Kalman filter：开关量，if/else 分支
    _v = _get(values, "Use custom state estimation instead of using the built-in Kalman filter")
    if _v is None:
        parts.append("使用自定义状态估计输入端口 = 关")
    elif _on(_v):
        parts.append("使用自定义状态估计输入端口 = 开")
    else:
        parts.append("使用自定义状态估计输入端口 = 关")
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
    # Custom constraints：开关量，if/else 分支
    _v = _get(values, "Custom constraints")
    if _v is None:
        parts.append("添加混合输入/输出线性约束矩阵的输入端口 = 关")
    elif _on(_v):
        parts.append("添加混合输入/输出线性约束矩阵的输入端口 = 开")
    else:
        parts.append("添加混合输入/输出线性约束矩阵的输入端口 = 关")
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
    # Slack variable weight：开关量，if/else 分支
    _v = _get(values, "Slack variable weight")
    if _v is None:
        parts.append("添加 ECR 调节权重输入端口 = 关")
    elif _on(_v):
        parts.append("添加 ECR 调节权重输入端口 = 开")
    else:
        parts.append("添加 ECR 调节权重输入端口 = 关")
    # Adjust prediction horizon and control horizon at run time：开关量，if/else 分支
    _v = _get(values, "Adjust prediction horizon and control horizon at run time")
    if _v is None:
        parts.append("添加时域输入端口 = 关")
    elif _on(_v):
        parts.append("添加时域输入端口 = 开")
    else:
        parts.append("添加时域输入端口 = 关")
    # Maximum prediction horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum prediction horizon")
    if _v in (None, ''):
        parts.append("添加时域输入端口 = 10")
    else:
        parts.append("添加时域输入端口 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("默认模块采样时间 = 1")
    else:
        parts.append("默认模块采样时间 = " + _one(_v))
    # Prediction horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Prediction horizon")
    if _v in (None, ''):
        parts.append("默认预测时域 = 10")
    else:
        parts.append("默认预测时域 = " + _one(_v))
    # Number of manipulated variables：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of manipulated variables")
    if _v in (None, ''):
        parts.append("默认操纵变量数 = 1")
    else:
        parts.append("默认操纵变量数 = " + _one(_v))
    # Number of measured disturbances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of measured disturbances")
    if _v in (None, ''):
        parts.append("默认可测扰动数 = 1")
    else:
        parts.append("默认可测扰动数 = " + _one(_v))
    # Number of unmeasured disturbances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of unmeasured disturbances")
    if _v in (None, ''):
        parts.append("默认不可测扰动数 = 0")
    else:
        parts.append("默认不可测扰动数 = " + _one(_v))
    # Number of measured outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of measured outputs")
    if _v in (None, ''):
        parts.append("默认测量输出数 = 1")
    else:
        parts.append("默认测量输出数 = " + _one(_v))
    # Number of unmeasured outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of unmeasured outputs")
    if _v in (None, ''):
        parts.append("默认未测量输出数 = 0")
    else:
        parts.append("默认未测量输出数 = " + _one(_v))
    # Block data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Block data type")
    if _v in (None, ''):
        parts.append("指定操纵变量的数据类型 = double")
    else:
        parts.append("指定操纵变量的数据类型 = " + _one(_v))
    # Inherit sample time：开关量，if/else 分支
    _v = _get(values, "Inherit sample time")
    if _v is None:
        parts.append("从父子系统继承模块采样时间 = 关")
    elif _on(_v):
        parts.append("从父子系统继承模块采样时间 = 开")
    else:
        parts.append("从父子系统继承模块采样时间 = 关")
    # Use external signal to enable or disable optimization：开关量，if/else 分支
    _v = _get(values, "Use external signal to enable or disable optimization")
    if _v is None:
        parts.append("添加 switch 输入端口 = 关")
    elif _on(_v):
        parts.append("添加 switch 输入端口 = 开")
    else:
        parts.append("添加 switch 输入端口 = 关")

