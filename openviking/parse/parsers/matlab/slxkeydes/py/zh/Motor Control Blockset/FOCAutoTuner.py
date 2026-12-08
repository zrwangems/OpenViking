# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Controllers/Field_Oriented_Control_Autotuner.md
"""块描述：FOCAutoTuner（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FOCAutoTuner"
TITLE = "Field Oriented Control Autotuner"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/Field_Oriented_Control_Autotuner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在磁场定向控制应用中自动且依次调节多个 PID 控制回路"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Field Oriented Control Autotuner 模块允许您在磁场定向控制 (FOC) 应用中实时自动整定 PID 控制环。有关磁场定向控制的详细信息，请参阅 Field-Oriented Control (FOC)。 您可以自动整定与以下环关联的 PID 控制器： 直轴 (d 轴) 电流环、正交轴 (q 轴) 电流环、速度环、磁通环。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PIDout daxis", "input", "来自 d 轴电流控制器的信号 scalar"),
    ("measured feedback daxis", "input", "测量的 d 轴电流 scalar"),
    ("PIDout qaxis", "input", "来自 q 轴电流控制器的信号 scalar"),
    ("measured feedback qaxis", "input", "测量的 q 轴电流 scalar"),
    ("PIDout spd", "input", "来自速度控制器的信号 scalar"),
    ("measured feedback spd", "input", "测量的速度 scalar"),
    ("PIDout flux", "input", "来自磁通控制器的信号 scalar"),
    ("measured feedback flux", "input", "测量的磁通 scalar"),
    ("start/stop", "input", "启动和停止自整定实验 scalar"),
    ("ActiveLoop", "input", "指定用于自动整定实验的活动回路 scalar"),
    ("bandwidth", "input", "用于整定的目标带宽 scalar | vector | bus"),
    ("target PM", "input", "用于整定的目标相位裕度 scalar | vector | bus"),
    ("sine Amp", "input", "注入的正弦扰动信号的幅值 vector | matrix"),
    ("perturbation daxis", "output", "d 轴电流输入扰动 scalar"),
    ("perturbation qaxis", "output", "q 轴电流输入扰动 scalar"),
    ("perturbation spd", "output", "速度输入扰动 scalar"),
    ("perturbation flux", "output", "磁通输入扰动 scalar"),
    ("pid gains", "output", "整定后的 PID 系数 bus"),
    ("convergence", "output", "实验期间 FRD 估计的收敛情况 scalar"),
    ("estimated PM", "output", "最近整定回路的估计相位裕度 scalar"),
    ("frd", "output", "最近整定回路的估计频率响应 vector"),
    ("nominal", "output", "最近整定回路的标称工作点处的对象输入和输出 vector"),
    ("loop startstops", "output", "活动回路 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tune D-axis current loop", "Tune D-axis current loop", "启用 d 轴电流环整定", "toggle", "on"),
    ("Tune Q-axis current loop", "Tune Q-axis current loop", "启用 q 轴电流环整定", "toggle", "on"),
    ("Tune speed loop", "Tune speed loop", "启用速度环整定", "toggle", "on"),
    ("Tune flux loop", "Tune flux loop", "启用磁通环整定", "toggle", "on"),
    ("Use same settings for current loop controllers (D-axis + Q-axis)", "Use same settings for current loop controllers (D-axis + Q-axis)", "为直轴和交轴电流环启用相同的整定和实验设置", "toggle", "off"),
    ("Use same settings for outer loop controllers (Speed + Flux)", "Use same settings for outer loop controllers (Speed + Flux)", "为速度环和磁通环启用相同的整定和实验设置", "toggle", "off"),
    ("Experiment sample time", "Experiment sample time", "频率响应估计实验的采样时间", "value", "–1"),
    ("Use different sample time for tuning", "Use different sample time for tuning", "启用与环 PID 控制器和实验不同的采样时间进行整定", "toggle", "off"),
    ("Tuning sample time (sec)", "Tuning sample time (sec)", "整定算法的采样时间", "value", "0.2"),
    ("Type", "Type", "d 轴电流环 PID 控制器作用", "choice", "PI"),
    ("Form", "Form", "d 轴电流环 PID 控制器形式", "choice", "Parallel"),
    ("Controller sample time (sec)", "Controller sample time (sec)", "d 轴电流环", "value", "PID controller sample time 0.001"),
    ("Integrator method", "Integrator method", "d 轴电流环控制器积分项的离散积分公式 Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "d 轴电流环控制器微分滤波器项的离散积分公式 Forward", "choice", "Euler"),
    ("Target bandwidth (rad/sec)", "Target bandwidth (rad/sec)", "d 轴电流环整定后响应的目标穿越频率", "value", "100"),
    ("Target phase margin (degrees)", "Target phase margin (degrees)", "d 轴电流环目标最小相位裕度", "value", "60"),
    ("D-axis current loop start time (sec)", "D-axis current loop start time (sec)", "指定直轴电流环整定实验开始时间 1", "value", None),
    ("D-axis current loop experiment duration (sec)", "D-axis current loop experiment duration (sec)", "指定直轴电流环整定实验持续时间 0.05", "value", None),
    ("Q-axis current loop start time (sec)", "Q-axis current loop start time (sec)", "指定交轴电流环整定实验开始时间 1.1", "value", None),
    ("Q-axis current loop experiment duration (sec)", "Q-axis current loop experiment duration (sec)", "指定交轴电流环整定实验持续时间 0.05", "value", None),
    ("Speed loop start time (sec)", "Speed loop start time (sec)", "指定速度环整定实验开始时间 2", "value", None),
    ("Speed loop experiment duration (sec)", "Speed loop experiment duration (sec)", "指定速度环整定实验持续时间 3", "value", None),
    ("Flux loop start time (sec)", "Flux loop start time (sec)", "指定磁通环整定实验开始时间 6", "value", None),
    ("Flux loop experiment duration (sec)", "Flux loop experiment duration (sec)", "指定磁通环整定实验持续时间 3", "value", None),
    ("Experiment Mode", "Experiment Mode", "正弦扰动信号类型", "choice", "Superposition"),
    ("Plant Type", "Plant Type", "直轴电流被控对象的稳定性", "choice", "Stable"),
    ("Plant Sign", "Plant Sign", "直轴电流被控对象的符号", "value", None),
    ("Sine Amplitudes", "Sine Amplitudes", "直轴电流环中正弦扰动的幅值", "value", "1"),
    ("Use external source for bandwidths", "Use external source for bandwidths", "为目标带宽提供外部信号", "toggle", "off"),
    ("Use external source for target phase margins", "Use external source for target phase margins", "为目标相位裕度提供外部信号", "toggle", "off"),
    ("Use external source for start/stops of experiment", "Use external source for start/stops of experiment", "为整定实验的启动和停止提供外部信号", "toggle", "off"),
    ("Use external source for sine amplitudes", "Use external source for sine amplitudes", "为正弦扰动幅值提供外部信号", "toggle", "off"),
    ("Data Type", "Data Type", "浮点精度", "choice", "double"),
    ("Estimated phase margin achieved by tuned controllers", "Estimated phase margin achieved by tuned controllers", "最近整定的环所达到的相位裕度", "toggle", "off"),
    ("Plant frequency responses near bandwidth", "Plant frequency responses near bandwidth", "最近整定回路的估计频率响应", "toggle", "off"),
    ("Plant nominal input and output", "Plant nominal input and output", "标称工作点处的被控对象输入和输出", "toggle", "off"),
    ("Start/stop of autotuning process", "Start/stop of autotuning process", "指示每个已整定环的实验开始和结束的信号", "toggle", "off"),
    ("Export to MATLAB", "Export to MATLAB", "将实验和整定结果发送到 MATLAB 工作区 button", "action", None),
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
    # Tune D-axis current loop：开关量，if/else 分支
    _v = _get(values, "Tune D-axis current loop")
    if _v is None:
        parts.append("启用 d 轴电流环整定 = 开")
    elif _on(_v):
        parts.append("启用 d 轴电流环整定 = 开")
    else:
        parts.append("启用 d 轴电流环整定 = 关")
    # Tune Q-axis current loop：开关量，if/else 分支
    _v = _get(values, "Tune Q-axis current loop")
    if _v is None:
        parts.append("启用 q 轴电流环整定 = 开")
    elif _on(_v):
        parts.append("启用 q 轴电流环整定 = 开")
    else:
        parts.append("启用 q 轴电流环整定 = 关")
    # Tune speed loop：开关量，if/else 分支
    _v = _get(values, "Tune speed loop")
    if _v is None:
        parts.append("启用速度环整定 = 开")
    elif _on(_v):
        parts.append("启用速度环整定 = 开")
    else:
        parts.append("启用速度环整定 = 关")
    # Tune flux loop：开关量，if/else 分支
    _v = _get(values, "Tune flux loop")
    if _v is None:
        parts.append("启用磁通环整定 = 开")
    elif _on(_v):
        parts.append("启用磁通环整定 = 开")
    else:
        parts.append("启用磁通环整定 = 关")
    # Use same settings for current loop controllers (D-axis + Q-axis)：开关量，if/else 分支
    _v = _get(values, "Use same settings for current loop controllers (D-axis + Q-axis)")
    if _v is None:
        parts.append("为直轴和交轴电流环启用相同的整定和实验设置 = 关")
    elif _on(_v):
        parts.append("为直轴和交轴电流环启用相同的整定和实验设置 = 开")
    else:
        parts.append("为直轴和交轴电流环启用相同的整定和实验设置 = 关")
    # Use same settings for outer loop controllers (Speed + Flux)：开关量，if/else 分支
    _v = _get(values, "Use same settings for outer loop controllers (Speed + Flux)")
    if _v is None:
        parts.append("为速度环和磁通环启用相同的整定和实验设置 = 关")
    elif _on(_v):
        parts.append("为速度环和磁通环启用相同的整定和实验设置 = 开")
    else:
        parts.append("为速度环和磁通环启用相同的整定和实验设置 = 关")
    # Experiment sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Experiment sample time")
    if _v in (None, ''):
        parts.append("频率响应估计实验的采样时间 = –1")
    else:
        parts.append("频率响应估计实验的采样时间 = " + _one(_v))
    # Use different sample time for tuning：开关量，if/else 分支
    _v = _get(values, "Use different sample time for tuning")
    if _v is None:
        parts.append("启用与环 PID 控制器和实验不同的采样时间进行整定 = 关")
    elif _on(_v):
        parts.append("启用与环 PID 控制器和实验不同的采样时间进行整定 = 开")
    else:
        parts.append("启用与环 PID 控制器和实验不同的采样时间进行整定 = 关")
    # Tuning sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tuning sample time (sec)")
    if _v in (None, ''):
        parts.append("整定算法的采样时间 = 0.2")
    else:
        parts.append("整定算法的采样时间 = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("d 轴电流环 PID 控制器作用 = PI")
    elif _same(_v, "PI"):
        parts.append("d 轴电流环 PID 控制器作用 = PI")
    elif _same(_v, "PID"):
        parts.append("d 轴电流环 PID 控制器作用 = PID")
    elif _same(_v, "PIDF"):
        parts.append("d 轴电流环 PID 控制器作用 = PIDF")
    else:
        parts.append("d 轴电流环 PID 控制器作用 = " + _one(_v))
    # Form：选择量，按文档取值分支
    _v = _get(values, "Form")
    if _v is None:
        parts.append("d 轴电流环 PID 控制器形式 = Parallel")
    elif _same(_v, "Parallel"):
        parts.append("d 轴电流环 PID 控制器形式 = Parallel")
    elif _same(_v, "Ideal"):
        parts.append("d 轴电流环 PID 控制器形式 = Ideal")
    else:
        parts.append("d 轴电流环 PID 控制器形式 = " + _one(_v))
    # Controller sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller sample time (sec)")
    if _v in (None, ''):
        parts.append("d 轴电流环 = PID 控制器采样时间 0.001")
    else:
        parts.append("d 轴电流环 = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("d 轴电流环控制器积分项的离散积分公式 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("d 轴电流环控制器积分项的离散积分公式 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("d 轴电流环控制器积分项的离散积分公式 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("d 轴电流环控制器积分项的离散积分公式 Forward = Trapezoidal")
    else:
        parts.append("d 轴电流环控制器积分项的离散积分公式 Forward = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("d 轴电流环控制器微分滤波器项的离散积分公式 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("d 轴电流环控制器微分滤波器项的离散积分公式 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("d 轴电流环控制器微分滤波器项的离散积分公式 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("d 轴电流环控制器微分滤波器项的离散积分公式 Forward = Trapezoidal")
    else:
        parts.append("d 轴电流环控制器微分滤波器项的离散积分公式 Forward = " + _one(_v))
    # Target bandwidth (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target bandwidth (rad/sec)")
    if _v in (None, ''):
        parts.append("d 轴电流环整定后响应的目标穿越频率 = 100")
    else:
        parts.append("d 轴电流环整定后响应的目标穿越频率 = " + _one(_v))
    # Target phase margin (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase margin (degrees)")
    if _v in (None, ''):
        parts.append("d 轴电流环目标最小相位裕度 = 60")
    else:
        parts.append("d 轴电流环目标最小相位裕度 = " + _one(_v))
    # D-axis current loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current loop start time (sec)")
    if _v not in (None, ''):
        parts.append("指定直轴电流环整定实验开始时间 1 = " + _one(_v))
    # D-axis current loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("指定直轴电流环整定实验持续时间 0.05 = " + _one(_v))
    # Q-axis current loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current loop start time (sec)")
    if _v not in (None, ''):
        parts.append("指定交轴电流环整定实验开始时间 1.1 = " + _one(_v))
    # Q-axis current loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("指定交轴电流环整定实验持续时间 0.05 = " + _one(_v))
    # Speed loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed loop start time (sec)")
    if _v not in (None, ''):
        parts.append("指定速度环整定实验开始时间 2 = " + _one(_v))
    # Speed loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("指定速度环整定实验持续时间 3 = " + _one(_v))
    # Flux loop start time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux loop start time (sec)")
    if _v not in (None, ''):
        parts.append("指定磁通环整定实验开始时间 6 = " + _one(_v))
    # Flux loop experiment duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux loop experiment duration (sec)")
    if _v not in (None, ''):
        parts.append("指定磁通环整定实验持续时间 3 = " + _one(_v))
    # Experiment Mode：选择量，按文档取值分支
    _v = _get(values, "Experiment Mode")
    if _v is None:
        parts.append("正弦扰动信号类型 = Superposition")
    elif _same(_v, "Superposition"):
        parts.append("正弦扰动信号类型 = Superposition")
    elif _same(_v, "Sinestream"):
        parts.append("正弦扰动信号类型 = Sinestream")
    elif _same(_v, "PRBS (since R2024a)"):
        parts.append("正弦扰动信号类型 = PRBS (since R2024a)")
    else:
        parts.append("正弦扰动信号类型 = " + _one(_v))
    # Plant Type：选择量，按文档取值分支
    _v = _get(values, "Plant Type")
    if _v is None:
        parts.append("直轴电流被控对象的稳定性 = Stable")
    elif _same(_v, "Stable"):
        parts.append("直轴电流被控对象的稳定性 = Stable")
    elif _same(_v, "Integrating"):
        parts.append("直轴电流被控对象的稳定性 = Integrating")
    else:
        parts.append("直轴电流被控对象的稳定性 = " + _one(_v))
    # Plant Sign：要填值或数据，取实例值或占位符
    _v = _get(values, "Plant Sign")
    if _v not in (None, ''):
        parts.append("直轴电流被控对象的符号 = " + _one(_v))
    # Sine Amplitudes：要填值或数据，取实例值或占位符
    _v = _get(values, "Sine Amplitudes")
    if _v in (None, ''):
        parts.append("直轴电流环中正弦扰动的幅值 = 1")
    else:
        parts.append("直轴电流环中正弦扰动的幅值 = " + _one(_v))
    # Use external source for bandwidths：开关量，if/else 分支
    _v = _get(values, "Use external source for bandwidths")
    if _v is None:
        parts.append("为目标带宽提供外部信号 = 关")
    elif _on(_v):
        parts.append("为目标带宽提供外部信号 = 开")
    else:
        parts.append("为目标带宽提供外部信号 = 关")
    # Use external source for target phase margins：开关量，if/else 分支
    _v = _get(values, "Use external source for target phase margins")
    if _v is None:
        parts.append("为目标相位裕度提供外部信号 = 关")
    elif _on(_v):
        parts.append("为目标相位裕度提供外部信号 = 开")
    else:
        parts.append("为目标相位裕度提供外部信号 = 关")
    # Use external source for start/stops of experiment：开关量，if/else 分支
    _v = _get(values, "Use external source for start/stops of experiment")
    if _v is None:
        parts.append("为整定实验的启动和停止提供外部信号 = 关")
    elif _on(_v):
        parts.append("为整定实验的启动和停止提供外部信号 = 开")
    else:
        parts.append("为整定实验的启动和停止提供外部信号 = 关")
    # Use external source for sine amplitudes：开关量，if/else 分支
    _v = _get(values, "Use external source for sine amplitudes")
    if _v is None:
        parts.append("为正弦扰动幅值提供外部信号 = 关")
    elif _on(_v):
        parts.append("为正弦扰动幅值提供外部信号 = 开")
    else:
        parts.append("为正弦扰动幅值提供外部信号 = 关")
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
    # Estimated phase margin achieved by tuned controllers：开关量，if/else 分支
    _v = _get(values, "Estimated phase margin achieved by tuned controllers")
    if _v is None:
        parts.append("最近整定的环所达到的相位裕度 = 关")
    elif _on(_v):
        parts.append("最近整定的环所达到的相位裕度 = 开")
    else:
        parts.append("最近整定的环所达到的相位裕度 = 关")
    # Plant frequency responses near bandwidth：开关量，if/else 分支
    _v = _get(values, "Plant frequency responses near bandwidth")
    if _v is None:
        parts.append("最近整定回路的估计频率响应 = 关")
    elif _on(_v):
        parts.append("最近整定回路的估计频率响应 = 开")
    else:
        parts.append("最近整定回路的估计频率响应 = 关")
    # Plant nominal input and output：开关量，if/else 分支
    _v = _get(values, "Plant nominal input and output")
    if _v is None:
        parts.append("标称工作点处的被控对象输入和输出 = 关")
    elif _on(_v):
        parts.append("标称工作点处的被控对象输入和输出 = 开")
    else:
        parts.append("标称工作点处的被控对象输入和输出 = 关")
    # Start/stop of autotuning process：开关量，if/else 分支
    _v = _get(values, "Start/stop of autotuning process")
    if _v is None:
        parts.append("指示每个已整定环的实验开始和结束的信号 = 关")
    elif _on(_v):
        parts.append("指示每个已整定环的实验开始和结束的信号 = 开")
    else:
        parts.append("指示每个已整定环的实验开始和结束的信号 = 关")
    # Export to MATLAB：按钮型，只有帮助说明
    parts.append("将实验和整定结果发送到 MATLAB 工作区")

