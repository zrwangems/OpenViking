# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Sensorless Estimators/Pulsating_High_Freq_Observer.md
"""块描述：Pulsating High Freq Observer（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Pulsating High Freq Observer"
TITLE = "Pulsating High Freq Observer"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensorless Estimators/Pulsating_High_Freq_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用脉动高频 (PHF) 注入估计内部 PMSM 的初始转子电气位置"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Pulsating High Frequency Observer 模块通过使用脉动高频 (PHF) 注入和双脉冲 (DP) 方法来估计静止的内部 PMSM 的初始位置（以电弧度为单位）。此外，该模块还使用（低速）闭环控制检测转子运行时的实时位置。 有关模块算法的详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I ab hf", "input", "PHF 电流响应 矢量"),
    ("Enable", "input", "触发模块运算的输入 标量"),
    ("θ in", "input", "初始转子位置 标量"),
    ("IPE En", "input", "启用阶段 1 初始位置估计 (IPE) 运算 标量"),
    ("V αβ hf", "output", "PHF 输出 标量"),
    ("θ est", "output", "估计的转子位置 标量"),
    ("Pos En", "output", "θ est 端口的状态 标量"),
    ("Info", "output", "总线信号 总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Discrete step size (s)", "离散步长(秒)", "采样时间，在此采样时间过后模块将再次执行", "value", "50e-6"),
    ("Input units", "输入单位", "模块输入的单位", "choice", "Per-unit"),
    ("Datatype", "数据类型", "输入和输出的数据类型", "choice", "single"),
    ("Compute PHF parameters automatically using motor parameters", "使用电机参数自动计算 PHF 参数", "自动计算 PHF 参数", "toggle", "off"),
    ("Compute DP parameters automatically using motor parameters", "使用电机参数自动计算 DP 参数", "自动计算 DP 参数", "toggle", "off"),
    ("Stator resistance (ohm)", "定子电阻(欧姆)", "电机电阻", "value", "0.1458"),
    ("Stator d-axis inductance (H)", "定子 d 轴电感(H)", "电机电感", "value", "0.00013016"),
    ("Stator q-axis inductance (H)", "定子 q 轴电感(H)", "电机电感", "value", "0.00014098"),
    ("Base voltage (V)", "基电压(V)", "额定电压", "value", "13.8564"),
    ("Base current (A)", "基电流(A)", "额定电流", "value", "21.4286"),
    ("Compute PHF parameters", "计算 PHF 参数", "手动计算 PHF 参数 button", "action", None),
    ("Compute DP parameters", "计算 DP 参数", "手动计算 DP 参数 按钮", "action", None),
    ("PHF peak voltage (PU)", "PHF 峰值电压(PU)", "PHF 的峰值电压", "value", "PHF 0.2"),
    ("PHF frequency (Hz)", "PHF 频率(Hz)", "PHF 电压频率", "value", "2000"),
    ("LP filter cutoff frequency (Hz)", "LP 滤波器截止频率(Hz)", "PHF 低通滤波器的截止频率", "value", "PHF 131.9037"),
    ("Select tuning parameters", "选择调节参数", "选择手动调节的控制参数", "choice", "Controller gains"),
    ("Proportional gain", "比例增益", "PHF 的", "value", "PHF 1954.6647"),
    ("Integral gain", "积分增益", "PHF 的", "value", "PHF 7392.5303"),
    ("Expected settling time (s)", "预期稳定时间(秒)", "估计的位置的预期稳定时间", "value", "0.66794"),
    ("Expected damping ratio", "预期阻尼比", "模块输出 θ est 的预期阻尼比", "value", "0.99"),
    ("Compute Control Parameters", "计算控制参数", "计算禁用的控制参数 按钮", "action", None),
    ("Open loop duration (s)", "开环持续时间(秒)", "阶段 1 的 A 部分期间开环", "value", "A 0.0066794"),
    ("Closed loop duration (s)", "闭环持续时间(秒)", "阶段 1 的 B 部分期间闭环", "value", "B 0.66794"),
    ("Idle time (s)", "空闲时间(秒)", "算法步骤之间的持续时间", "value", "0.0066794"),
    ("Error threshold (rad)", "误差阈值(rad)", "θ err 的最小误差阈值", "value", "4e-4"),
    ("Pulse voltage (PU)", "脉冲电压(PU)", "注入脉冲的振幅", "value", "0.5"),
    ("Pulse duration (s)", "脉冲持续时间(秒)", "注入脉冲的持续时间", "value", "0.00066955"),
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
    # 离散步长(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("采样时间，在此采样时间过后模块将再次执行 = 50e-6")
    else:
        parts.append("采样时间，在此采样时间过后模块将再次执行 = " + _one(_v))
    # 输入单位：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("模块输入的单位 = 标幺")
    elif _same(_v, "Per-unit"):
        parts.append("模块输入的单位 = 标幺")
    elif _same(_v, "SI"):
        parts.append("模块输入的单位 = SI")
    else:
        parts.append("模块输入的单位 = " + _one(_v))
    # 数据类型：选择量，按文档取值分支
    _v = _get(values, "Datatype")
    if _v is None:
        parts.append("输入和输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("输入和输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("输入和输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("输入和输出的数据类型 = 定点")
    else:
        parts.append("输入和输出的数据类型 = " + _one(_v))
    # 使用电机参数自动计算 PHF 参数：开关量，if/else 分支
    _v = _get(values, "Compute PHF parameters automatically using motor parameters")
    if _v is None:
        parts.append("自动计算 PHF 参数 = 关")
    elif _on(_v):
        parts.append("自动计算 PHF 参数 = 开")
    else:
        parts.append("自动计算 PHF 参数 = 关")
    # 使用电机参数自动计算 DP 参数：开关量，if/else 分支
    _v = _get(values, "Compute DP parameters automatically using motor parameters")
    if _v is None:
        parts.append("自动计算 DP 参数 = 关")
    elif _on(_v):
        parts.append("自动计算 DP 参数 = 开")
    else:
        parts.append("自动计算 DP 参数 = 关")
    # 定子电阻(欧姆)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (ohm)")
    if _v in (None, ''):
        parts.append("电机电阻 = 0.1458")
    else:
        parts.append("电机电阻 = " + _one(_v))
    # 定子 d 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("电机电感 = 0.00013016")
    else:
        parts.append("电机电感 = " + _one(_v))
    # 定子 q 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("电机电感 = 0.00014098")
    else:
        parts.append("电机电感 = " + _one(_v))
    # 基电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("额定电压 = 13.8564")
    else:
        parts.append("额定电压 = " + _one(_v))
    # 基电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("额定电流 = 21.4286")
    else:
        parts.append("额定电流 = " + _one(_v))
    # 计算 PHF 参数：按钮型，只有帮助说明
    parts.append("手动计算 PHF 参数")
    # 计算 DP 参数：按钮型，只有帮助说明
    parts.append("手动计算 DP 参数")
    # PHF 峰值电压(PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "PHF peak voltage (PU)")
    if _v in (None, ''):
        parts.append("PHF 的峰值电压 = 0.2")
    else:
        parts.append("PHF 的峰值电压 = " + _one(_v))
    # PHF 频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "PHF frequency (Hz)")
    if _v in (None, ''):
        parts.append("PHF 电压频率 = 2000")
    else:
        parts.append("PHF 电压频率 = " + _one(_v))
    # LP 滤波器截止频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "LP filter cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("PHF 低通滤波器的截止频率 = 131.9037")
    else:
        parts.append("PHF 低通滤波器的截止频率 = " + _one(_v))
    # 选择调节参数：选择量，按文档取值分支
    _v = _get(values, "Select tuning parameters")
    if _v is None:
        parts.append("选择手动调节的控制参数 = 控制器增益")
    elif _same(_v, "Controller gains"):
        parts.append("选择手动调节的控制参数 = 控制器增益")
    elif _same(_v, "Time response variables"):
        parts.append("选择手动调节的控制参数 = 时间响应变量")
    else:
        parts.append("选择手动调节的控制参数 = " + _one(_v))
    # 比例增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("PHF 的 = PI 控制器的比例增益 1954.6647")
    else:
        parts.append("PHF 的 = " + _one(_v))
    # 积分增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("PHF 的 = PI 控制器的积分增益 7392.5303")
    else:
        parts.append("PHF 的 = " + _one(_v))
    # 预期稳定时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Expected settling time (s)")
    if _v in (None, ''):
        parts.append("估计的位置的预期稳定时间 = 0.66794")
    else:
        parts.append("估计的位置的预期稳定时间 = " + _one(_v))
    # 预期阻尼比：要填值或数据，取实例值或占位符
    _v = _get(values, "Expected damping ratio")
    if _v in (None, ''):
        parts.append("模块输出 θ est 的预期阻尼比 = 0.99")
    else:
        parts.append("模块输出 θ est 的预期阻尼比 = " + _one(_v))
    # 计算控制参数：按钮型，只有帮助说明
    parts.append("计算禁用的控制参数")
    # 开环持续时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Open loop duration (s)")
    if _v in (None, ''):
        parts.append("阶段 1 的 A 部分期间开环 = PHF 注入的持续时间 0.0066794")
    else:
        parts.append("阶段 1 的 A 部分期间开环 = " + _one(_v))
    # 闭环持续时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed loop duration (s)")
    if _v in (None, ''):
        parts.append("阶段 1 的 B 部分期间闭环 = PHF 注入的持续时间 0.66794")
    else:
        parts.append("阶段 1 的 B 部分期间闭环 = " + _one(_v))
    # 空闲时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle time (s)")
    if _v in (None, ''):
        parts.append("算法步骤之间的持续时间 = 0.0066794")
    else:
        parts.append("算法步骤之间的持续时间 = " + _one(_v))
    # 误差阈值(rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error threshold (rad)")
    if _v in (None, ''):
        parts.append("θ err 的最小误差阈值 = 4e-4")
    else:
        parts.append("θ err 的最小误差阈值 = " + _one(_v))
    # 脉冲电压(PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse voltage (PU)")
    if _v in (None, ''):
        parts.append("注入脉冲的振幅 = 0.5")
    else:
        parts.append("注入脉冲的振幅 = " + _one(_v))
    # 脉冲持续时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse duration (s)")
    if _v in (None, ''):
        parts.append("注入脉冲的持续时间 = 0.00066955")
    else:
        parts.append("注入脉冲的持续时间 = " + _one(_v))

