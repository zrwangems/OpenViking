# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Autotuning/Gain_Scheduled_PID_Autotuner.md
"""块描述：GainScheduledPIDAutotuner（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "GainScheduledPIDAutotuner"
TITLE = "Gain-Scheduled PID Autotuner"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Gain_Scheduled_PID_Autotuner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在多个工作点自动整定 PID 增益"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Autotuning 库中的新 Gain-Scheduled PID Autotuner 模块，基于从闭环实验估计的被控对象频率响应，在多个工作点自动整定 PID 增益。整定工作流与 Closed-Loop PID Autotuner 模块类似，并且该模块允许您指定附加选项来设置增益调度，例如断点和调度变量。该模块针对每个工作点依次执行整定。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "来自控制器的信号 scalar"),
    ("y", "input", "被控对象输出 scalar"),
    ("start/stop", "input", "启动和停止自动整定实验 scalar"),
    ("bandwidth", "input", "用于整定的目标带宽 scalar"),
    ("target PM", "input", "用于整定的目标相位裕度 scalar"),
    ("signal Amp", "input", "注入扰动信号的幅值 scalar | vector"),
    ("scheduling Variable", "input", "调度变量 scalar"),
    ("Breakpoints", "input", "断点数据 vector"),
    ("Update Trigger", "input", "触发控制信号 scalar"),
    ("u+Δu", "output", "用于被控对象输入的信号 scalar"),
    ("Δu", "output", "被控对象输入扰动 scalar"),
    ("pid gains", "output", "整定后的 PID 系数 bus"),
    ("estimated PM", "output", "使用整定后控制器得到的估计相位裕度 scalar"),
    ("frd", "output", "估计频率响应 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Controller type", "Controller type", "PID 控制器作用", "value", "PIDN"),
    ("Form", "Form", "PID 控制器形式", "choice", "Parallel"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "PID 控制器的采样时间", "value", "PID controller 0.1"),
    ("Data Type", "Data Type", "浮点精度", "choice", "double"),
    ("Tune at different sample time", "Tune at different sample time", "启用与 PID 控制器和实验不同的采样时间进行整定", "toggle", "off"),
    ("Tuning sample time (sec)", "Tuning sample time (sec)", "整定算法的采样时间", "value", "0.2"),
    ("Integrator method", "Integrator method", "积分项的离散积分公式 Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "微分滤波项的离散积分公式 Forward", "choice", "Euler"),
    ("Target bandwidth (rad/sec)", "Target bandwidth (rad/sec)", "整定后响应的目标穿越频率", "value", "1"),
    ("Target phase margin (degrees)", "Target phase margin (degrees)", "开环响应的目标最小相位裕度", "value", "60"),
    ("Experiment Mode", "Experiment Mode", "扰动信号类型", "choice", "Superposition"),
    ("Plant Type", "Plant Type", "被控对象稳定性", "choice", "Stable"),
    ("Plant Sign", "Plant Sign", "被控对象符号", "value", None),
    ("Signal Amplitudes", "Signal Amplitudes", "扰动幅值", "value", "1"),
    ("Breakpoints", "Breakpoints", "Gain scheduling breakpoints", "value", "[1 2 3]"),
    ("Use external signal", "Use external signal", "Specify breakpoints from input port", "toggle", "off"),
    ("Number of breakpoints", "Number of breakpoints", "断点数", "value", "3"),
    ("Gain index tolerance", "Gain index tolerance", "Gain index tolerance", "value", "1e-3"),
    ("Use y as scheduling variable", "Use y as scheduling variable", "Schedule breakpoints using plant output", "toggle", "on"),
    ("Method of storing gains", "Method of storing gains", "Method of storing gains", "choice", "Internal to block"),
    ("P Gain initial conditions", "P Gain initial conditions", "Proportional gain initial value", "value", "0"),
    ("P Gain Parameter Name", "P Gain Parameter Name", "比例增益数据名称", "choice", "PGain"),
    ("I Gain initial conditions", "I Gain initial conditions", "积分增益初始值", "value", "0"),
    ("I Gain Parameter Name", "I Gain Parameter Name", "积分增益数据名称", "choice", "IGain"),
    ("D Gain initial conditions", "D Gain initial conditions", "微分增益初始值", "value", "0"),
    ("D Gain Parameter Name", "D Gain Parameter Name", "微分增益数据名称", "choice", "DGain"),
    ("N Gain initial conditions", "N Gain initial conditions", "滤波器增益初始值", "value", "100"),
    ("N Gain Parameter Name", "N Gain Parameter Name", "滤波器增益数据名称", "choice", "NGain"),
    ("Save breakpoints in gain array", "Save breakpoints in gain array", "将断点与 PID 增益一起保存", "toggle", "off"),
    ("Method to trigger gain update", "Method to trigger gain update", "更新触发方法 Detect change in", "choice", "PID gains"),
    ("Number of samples to delay update", "Number of samples to delay update", "延迟更新的采样点数", "value", "1"),
    ("P gain lookup method", "P gain lookup method", "比例增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("I gain lookup method", "I gain lookup method", "积分增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("D gain lookup method", "D gain lookup method", "微分增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("N gain lookup method", "N gain lookup method", "微分滤波器增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("Saturate to max or min when overflows occur", "Saturate to max or min when overflows occur", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Output Signal Configuration", "Output Signal Configuration", "提供控制信号加扰动或仅提供扰动 control action +", "choice", "perturbation"),
    ("Display Bode plot", "Display Bode plot", "绘制估计频率响应", "toggle", "off"),
    ("Baseline plant model", "Baseline plant model", "Bode 图基线模型", "value", "[]"),
    ("Display gain surface plot", "Display gain surface plot", "显示增益曲面图", "toggle", "off"),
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
    # Controller type：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller type")
    if _v in (None, ''):
        parts.append("PID 控制器作用 = PIDN")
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
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("PID 控制器的采样时间 = 0.1")
    else:
        parts.append("PID 控制器的采样时间 = " + _one(_v))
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
    elif _same(_v, "PRBS"):
        parts.append("扰动信号类型 = PRBS")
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
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("Gain scheduling breakpoints = [1 2 3]")
    else:
        parts.append("Gain scheduling breakpoints = " + _one(_v))
    # Use external signal：开关量，if/else 分支
    _v = _get(values, "Use external signal")
    if _v is None:
        parts.append("Specify breakpoints from input port = 关")
    elif _on(_v):
        parts.append("Specify breakpoints from input port = 开")
    else:
        parts.append("Specify breakpoints from input port = 关")
    # Number of breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of breakpoints")
    if _v in (None, ''):
        parts.append("断点数 = 3")
    else:
        parts.append("断点数 = " + _one(_v))
    # Gain index tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain index tolerance")
    if _v in (None, ''):
        parts.append("Gain index tolerance = 1e-3")
    else:
        parts.append("Gain index tolerance = " + _one(_v))
    # Use y as scheduling variable：开关量，if/else 分支
    _v = _get(values, "Use y as scheduling variable")
    if _v is None:
        parts.append("Schedule breakpoints using plant output = 开")
    elif _on(_v):
        parts.append("Schedule breakpoints using plant output = 开")
    else:
        parts.append("Schedule breakpoints using plant output = 关")
    # Method of storing gains：选择量，按文档取值分支
    _v = _get(values, "Method of storing gains")
    if _v is None:
        parts.append("Method of storing gains = Internal to block")
    elif _same(_v, "Internal to block"):
        parts.append("Method of storing gains = Internal to block")
    elif _same(_v, "Data store memory"):
        parts.append("Method of storing gains = Data store memory")
    else:
        parts.append("Method of storing gains = " + _one(_v))
    # P Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "P Gain initial conditions")
    if _v in (None, ''):
        parts.append("Proportional gain initial value = 0")
    else:
        parts.append("Proportional gain initial value = " + _one(_v))
    # P Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "P Gain Parameter Name")
    if _v is None:
        parts.append("比例增益数据名称 = PGain")
    elif _same(_v, "PGain"):
        parts.append("比例增益数据名称 = PGain")
    elif _same(_v, "string"):
        parts.append("比例增益数据名称 = string")
    else:
        parts.append("比例增益数据名称 = " + _one(_v))
    # I Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "I Gain initial conditions")
    if _v in (None, ''):
        parts.append("积分增益初始值 = 0")
    else:
        parts.append("积分增益初始值 = " + _one(_v))
    # I Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "I Gain Parameter Name")
    if _v is None:
        parts.append("积分增益数据名称 = IGain")
    elif _same(_v, "IGain"):
        parts.append("积分增益数据名称 = IGain")
    elif _same(_v, "string"):
        parts.append("积分增益数据名称 = string")
    else:
        parts.append("积分增益数据名称 = " + _one(_v))
    # D Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "D Gain initial conditions")
    if _v in (None, ''):
        parts.append("微分增益初始值 = 0")
    else:
        parts.append("微分增益初始值 = " + _one(_v))
    # D Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "D Gain Parameter Name")
    if _v is None:
        parts.append("微分增益数据名称 = DGain")
    elif _same(_v, "DGain"):
        parts.append("微分增益数据名称 = DGain")
    elif _same(_v, "string"):
        parts.append("微分增益数据名称 = string")
    else:
        parts.append("微分增益数据名称 = " + _one(_v))
    # N Gain initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "N Gain initial conditions")
    if _v in (None, ''):
        parts.append("滤波器增益初始值 = 100")
    else:
        parts.append("滤波器增益初始值 = " + _one(_v))
    # N Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "N Gain Parameter Name")
    if _v is None:
        parts.append("滤波器增益数据名称 = NGain")
    elif _same(_v, "NGain"):
        parts.append("滤波器增益数据名称 = NGain")
    elif _same(_v, "string"):
        parts.append("滤波器增益数据名称 = string")
    else:
        parts.append("滤波器增益数据名称 = " + _one(_v))
    # Save breakpoints in gain array：开关量，if/else 分支
    _v = _get(values, "Save breakpoints in gain array")
    if _v is None:
        parts.append("将断点与 PID 增益一起保存 = 关")
    elif _on(_v):
        parts.append("将断点与 PID 增益一起保存 = 开")
    else:
        parts.append("将断点与 PID 增益一起保存 = 关")
    # Method to trigger gain update：选择量，按文档取值分支
    _v = _get(values, "Method to trigger gain update")
    if _v is None:
        parts.append("更新触发方法 Detect change in = PID gains")
    elif _same(_v, "PID gains"):
        parts.append("更新触发方法 Detect change in = PID gains")
    elif _same(_v, "External trigger"):
        parts.append("更新触发方法 Detect change in = External trigger")
    else:
        parts.append("更新触发方法 Detect change in = " + _one(_v))
    # Number of samples to delay update：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to delay update")
    if _v in (None, ''):
        parts.append("延迟更新的采样点数 = 1")
    else:
        parts.append("延迟更新的采样点数 = " + _one(_v))
    # P gain lookup method：选择量，按文档取值分支
    _v = _get(values, "P gain lookup method")
    if _v is None:
        parts.append("比例增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("比例增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("比例增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("比例增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("比例增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("比例增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("比例增益查找方法 Interpolation-Use End = " + _one(_v))
    # I gain lookup method：选择量，按文档取值分支
    _v = _get(values, "I gain lookup method")
    if _v is None:
        parts.append("积分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("积分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("积分增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("积分增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("积分增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("积分增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("积分增益查找方法 Interpolation-Use End = " + _one(_v))
    # D gain lookup method：选择量，按文档取值分支
    _v = _get(values, "D gain lookup method")
    if _v is None:
        parts.append("微分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("微分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("微分增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("微分增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("微分增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("微分增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("微分增益查找方法 Interpolation-Use End = " + _one(_v))
    # N gain lookup method：选择量，按文档取值分支
    _v = _get(values, "N gain lookup method")
    if _v is None:
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = " + _one(_v))
    # Saturate to max or min when overflows occur：开关量，if/else 分支
    _v = _get(values, "Saturate to max or min when overflows occur")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    elif _on(_v):
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 开")
    else:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = Floor")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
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
    # Display Bode plot：开关量，if/else 分支
    _v = _get(values, "Display Bode plot")
    if _v is None:
        parts.append("绘制估计频率响应 = 关")
    elif _on(_v):
        parts.append("绘制估计频率响应 = 开")
    else:
        parts.append("绘制估计频率响应 = 关")
    # Baseline plant model：要填值或数据，取实例值或占位符
    _v = _get(values, "Baseline plant model")
    if _v in (None, ''):
        parts.append("Bode 图基线模型 = []")
    else:
        parts.append("Bode 图基线模型 = " + _one(_v))
    # Display gain surface plot：开关量，if/else 分支
    _v = _get(values, "Display gain surface plot")
    if _v is None:
        parts.append("显示增益曲面图 = 关")
    elif _on(_v):
        parts.append("显示增益曲面图 = 开")
    else:
        parts.append("显示增益曲面图 = 关")

