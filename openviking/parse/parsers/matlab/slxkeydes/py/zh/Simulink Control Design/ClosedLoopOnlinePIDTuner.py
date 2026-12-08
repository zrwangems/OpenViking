# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Autotuning/Closed_Loop_PID_Autotuner.md
"""块描述：ClosedLoopOnlinePIDTuner（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ClosedLoopOnlinePIDTuner"
TITLE = "Closed-Loop PID Autotuner"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Closed_Loop_PID_Autotuner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于从闭环实验实时估计的被控对象频率响应，自动调整 PID 增益"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Closed-Loop PID Autotuner 模块允许您针对物理被控对象实时整定 PID 控制器，前提是您已有能使闭环稳定的初始 PID 控制器。在整个自动整定过程中，被控对象始终处于初始 PID 控制器的闭环控制之下。该模块无需参数化被控对象模型，即可将 PID 控制器整定到指定的带宽和相位裕度。如果您有 Simulink® Coder™ 等代码生成产品，您可以生成在硬件上实现整定算法的代码，从而在有或没有使用 Simulink 管理自动整定过程的情况下进行实时整定。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "来自控制器的信号 scalar"),
    ("y", "input", "被控对象输出 scalar"),
    ("start/stop", "input", "启动和停止自动整定实验 scalar"),
    ("bandwidth", "input", "用于整定的目标带宽 scalar"),
    ("target PM", "input", "用于整定的目标相位裕度 scalar"),
    ("signal Amp", "input", "注入扰动信号的幅值 scalar | vector"),
    ("isExpGood", "input", "禁用扰动和整定 scalar"),
    ("u+Δu", "output", "用于被控对象输入的信号 scalar"),
    ("Δu", "output", "被控对象输入扰动 scalar"),
    ("% conv", "output", "实验期间 FRD 估计的收敛情况 scalar"),
    ("pid gains", "output", "整定后的 PID 系数 bus"),
    ("estimated PM", "output", "使用整定后控制器得到的估计相位裕度 scalar"),
    ("frd", "output", "估计频率响应 vector"),
    ("nominal", "output", "标称工作点处的被控对象输入和输出 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "PID 控制器作用", "choice", "PI"),
    ("Form", "Form", "PID 控制器形式", "choice", "Parallel"),
    ("Time Domain", "Time Domain", "PID 控制器时域", "choice", "discrete-time"),
    ("Controller sample time (sec)", "Controller sample time (sec)", "PID 控制器的采样时间", "value", "PID controller 0.1"),
    ("Tune at different sample time", "Tune at different sample time", "启用与 PID 控制器和实验不同的采样时间进行整定", "toggle", "off"),
    ("Tuning sample time (sec)", "Tuning sample time (sec)", "整定算法的采样时间", "value", "0.2"),
    ("Experiment sample time (sec)", "Experiment sample time (sec)", "实验的采样时间", "value", "0.02"),
    ("Integrator method", "Integrator method", "积分项的离散积分公式 Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "微分滤波项的离散积分公式 Forward", "choice", "Euler"),
    ("Target bandwidth (rad/sec)", "Target bandwidth (rad/sec)", "整定后响应的目标穿越频率", "value", "1"),
    ("Target phase margin (degrees)", "Target phase margin (degrees)", "开环响应的目标最小相位裕度", "value", "60"),
    ("Experiment Mode", "Experiment Mode", "扰动信号类型", "choice", "Superposition"),
    ("Plant Type", "Plant Type", "被控对象稳定性", "choice", "Stable"),
    ("Plant Sign", "Plant Sign", "被控对象符号", "value", None),
    ("Signal Amplitudes", "Signal Amplitudes", "扰动幅值", "value", "1"),
    ("Reduce memory and avoid task overrun (external mode only)", "Reduce memory and avoid task overrun (external mode only)", "仅部署整定算法", "toggle", "off"),
    ("Configure block for PLC Coder", "Configure block for PLC Coder", "配置模块以使用 Simulink PLC Coder 进行代码生成", "toggle", "off"),
    ("Output Signal Configuration", "Output Signal Configuration", "提供控制信号加扰动或仅提供扰动 control action +", "choice", "perturbation"),
    ("Data Type", "Data Type", "浮点精度", "choice", "double"),
    ("Clicking \"Update PID Block\" writes tuned gains to the PID block connected to \"u\" port", "Clicking \"Update PID Block\" writes tuned gains to the PID block connected to \"u\" port", "自动检测用于写入整定后 PID 系数的目标", "toggle", "on"),
    ("Specify PID block path", "Specify PID block path", "用于写入整定后系数的目标 PID 控制器模块", "value", "[]"),
    ("Update PID Block", "Update PID Block", "将整定后的 PID 增益写入目标控制器模块 button", "action", None),
    ("Export to MATLAB", "Export to MATLAB", "将实验和整定结果发送到 MATLAB ® 工作区 button", "action", None),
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
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("PID 控制器作用 = PI")
    elif _same(_v, "PI"):
        parts.append("PID 控制器作用 = PI")
    elif _same(_v, "PID"):
        parts.append("PID 控制器作用 = PID")
    elif _same(_v, "PIDF"):
        parts.append("PID 控制器作用 = PIDF")
    else:
        parts.append("PID 控制器作用 = " + _one(_v))
    # Form：选择量，按文档取值分支
    _v = _get(values, "Form")
    if _v is None:
        parts.append("PID 控制器形式 = Parallel")
    elif _same(_v, "Parallel"):
        parts.append("PID 控制器形式 = Parallel")
    elif _same(_v, "Ideal"):
        parts.append("PID 控制器形式 = Ideal")
    else:
        parts.append("PID 控制器形式 = " + _one(_v))
    # Time Domain：选择量，按文档取值分支
    _v = _get(values, "Time Domain")
    if _v is None:
        parts.append("PID 控制器时域 = discrete-time")
    elif _same(_v, "discrete-time"):
        parts.append("PID 控制器时域 = discrete-time")
    elif _same(_v, "continuous-time"):
        parts.append("PID 控制器时域 = continuous-time")
    else:
        parts.append("PID 控制器时域 = " + _one(_v))
    # Controller sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller sample time (sec)")
    if _v in (None, ''):
        parts.append("PID 控制器的采样时间 = 0.1")
    else:
        parts.append("PID 控制器的采样时间 = " + _one(_v))
    # Tune at different sample time：开关量，if/else 分支
    _v = _get(values, "Tune at different sample time")
    if _v is None:
        parts.append("启用与 PID 控制器和实验不同的采样时间进行整定 = 关")
    elif _on(_v):
        parts.append("启用与 PID 控制器和实验不同的采样时间进行整定 = 开")
    else:
        parts.append("启用与 PID 控制器和实验不同的采样时间进行整定 = 关")
    # Tuning sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tuning sample time (sec)")
    if _v in (None, ''):
        parts.append("整定算法的采样时间 = 0.2")
    else:
        parts.append("整定算法的采样时间 = " + _one(_v))
    # Experiment sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Experiment sample time (sec)")
    if _v in (None, ''):
        parts.append("实验的采样时间 = 0.02")
    else:
        parts.append("实验的采样时间 = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("积分项的离散积分公式 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("积分项的离散积分公式 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("积分项的离散积分公式 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("积分项的离散积分公式 Forward = Trapezoidal")
    else:
        parts.append("积分项的离散积分公式 Forward = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("微分滤波项的离散积分公式 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("微分滤波项的离散积分公式 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("微分滤波项的离散积分公式 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("微分滤波项的离散积分公式 Forward = Trapezoidal")
    else:
        parts.append("微分滤波项的离散积分公式 Forward = " + _one(_v))
    # Target bandwidth (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target bandwidth (rad/sec)")
    if _v in (None, ''):
        parts.append("整定后响应的目标穿越频率 = 1")
    else:
        parts.append("整定后响应的目标穿越频率 = " + _one(_v))
    # Target phase margin (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase margin (degrees)")
    if _v in (None, ''):
        parts.append("开环响应的目标最小相位裕度 = 60")
    else:
        parts.append("开环响应的目标最小相位裕度 = " + _one(_v))
    # Experiment Mode：选择量，按文档取值分支
    _v = _get(values, "Experiment Mode")
    if _v is None:
        parts.append("扰动信号类型 = Superposition")
    elif _same(_v, "Superposition"):
        parts.append("扰动信号类型 = Superposition")
    elif _same(_v, "Sinestream"):
        parts.append("扰动信号类型 = Sinestream")
    elif _same(_v, "PRBS (since R2023b)"):
        parts.append("扰动信号类型 = PRBS (since R2023b)")
    else:
        parts.append("扰动信号类型 = " + _one(_v))
    # Plant Type：选择量，按文档取值分支
    _v = _get(values, "Plant Type")
    if _v is None:
        parts.append("被控对象稳定性 = Stable")
    elif _same(_v, "Stable"):
        parts.append("被控对象稳定性 = Stable")
    elif _same(_v, "Integrating"):
        parts.append("被控对象稳定性 = Integrating")
    else:
        parts.append("被控对象稳定性 = " + _one(_v))
    # Plant Sign：要填值或数据，取实例值或占位符
    _v = _get(values, "Plant Sign")
    if _v not in (None, ''):
        parts.append("被控对象符号 = " + _one(_v))
    # Signal Amplitudes：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal Amplitudes")
    if _v in (None, ''):
        parts.append("扰动幅值 = 1")
    else:
        parts.append("扰动幅值 = " + _one(_v))
    # Reduce memory and avoid task overrun (external mode only)：开关量，if/else 分支
    _v = _get(values, "Reduce memory and avoid task overrun (external mode only)")
    if _v is None:
        parts.append("仅部署整定算法 = 关")
    elif _on(_v):
        parts.append("仅部署整定算法 = 开")
    else:
        parts.append("仅部署整定算法 = 关")
    # Configure block for PLC Coder：开关量，if/else 分支
    _v = _get(values, "Configure block for PLC Coder")
    if _v is None:
        parts.append("配置模块以使用 Simulink PLC Coder 进行代码生成 = 关")
    elif _on(_v):
        parts.append("配置模块以使用 Simulink PLC Coder 进行代码生成 = 开")
    else:
        parts.append("配置模块以使用 Simulink PLC Coder 进行代码生成 = 关")
    # Output Signal Configuration：选择量，按文档取值分支
    _v = _get(values, "Output Signal Configuration")
    if _v is None:
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = perturbation")
    elif _same(_v, "perturbation"):
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = perturbation")
    elif _same(_v, "perturbation only"):
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = perturbation only")
    else:
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("浮点精度 = double")
    elif _same(_v, "double"):
        parts.append("浮点精度 = double")
    elif _same(_v, "single"):
        parts.append("浮点精度 = single")
    else:
        parts.append("浮点精度 = " + _one(_v))
    # Clicking "Update PID Block" writes tuned gains to the PID block connected to "u" port：开关量，if/else 分支
    _v = _get(values, "Clicking \"Update PID Block\" writes tuned gains to the PID block connected to \"u\" port")
    if _v is None:
        parts.append("自动检测用于写入整定后 PID 系数的目标 = 开")
    elif _on(_v):
        parts.append("自动检测用于写入整定后 PID 系数的目标 = 开")
    else:
        parts.append("自动检测用于写入整定后 PID 系数的目标 = 关")
    # Specify PID block path：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify PID block path")
    if _v in (None, ''):
        parts.append("用于写入整定后系数的目标 PID 控制器模块 = []")
    else:
        parts.append("用于写入整定后系数的目标 PID 控制器模块 = " + _one(_v))
    # Update PID Block：按钮型，只有帮助说明
    parts.append("将整定后的 PID 增益写入目标控制器模块")
    # Export to MATLAB：按钮型，只有帮助说明
    parts.append("将实验和整定结果发送到 MATLAB ® 工作区")

