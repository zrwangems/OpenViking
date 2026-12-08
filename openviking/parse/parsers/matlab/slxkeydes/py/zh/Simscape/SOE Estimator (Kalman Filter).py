# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Battery/BMS/Estimators/SOE_Estimator_Kalman_Filter.md
"""块描述：SOE Estimator (Kalman Filter)（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SOE Estimator (Kalman Filter)"
TITLE = "SOE Estimator (Kalman Filter)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Battery/BMS/Estimators/SOE_Estimator_Kalman_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用卡尔曼滤波器的能量状态估计器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SOE Estimator (Kalman Filter) 模块实现一个估计器，该估计器使用卡尔曼滤波算法计算电池的能量状态 (SOE)。 SOE 是剩余能量 *E*remain 与总能量 *E*total 之比： SOE=EremainEtotal. 此模块支持单精度和双精度浮点仿真。 注意 要启用继承的单精度浮点仿真，除 Sample time (-1 for inherited) 参数外，所有输入和参数的数据类型都必须为 single。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Current", "input", "电池电流，安培 scalar | vector"),
    ("CellVoltage", "input", "电池单体电压，伏特 scalar | vector"),
    ("CellTemperature", "input", "电池单元温度 scalar | vector"),
    ("InitialSOE", "input", "初始能量状态，无单位 scalar | vector"),
    ("SOE", "output", "能量状态，无单位 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify Current input as cell current(s)", "Specify Current input as cell current(s)", "将电流输入端口指定为向量的选项", "toggle", "off"),
    ("Filter type", "Filter type", "卡尔曼滤波器类型 Extended", "choice", "Kalman filter"),
    ("Alpha", "Alpha", "Alpha 系数", "value", "1"),
    ("Beta", "Beta", "Beta 系数", "value", "2"),
    ("Kappa", "Kappa", "Kappa 系数", "value", "0"),
    ("Covariance of the process noise, Q", "Covariance of the process noise, Q", "过程噪声的协方差", "value", "[1e-6 0; 0 1e-6]"),
    ("Covariance of the measurement noise, R", "Covariance of the measurement noise, R", "测量噪声的协方差", "value", "0.1"),
    ("Initial state error covariance, P0", "Initial state error covariance, P0", "初始状态误差协方差", "value", "[1e-5 0; 0 1]"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "1"),
    ("Charge dynamics", "Charge dynamics", "用于对电池充电动态建模的选项", "choice", "One time-constant dynamics"),
    ("Vector of state-of-energy values, SOE (-)", "Vector of state-of-energy values, SOE (-)", "SOE 断点", "value", "[0,.1,.25,.5,.75,.9, 1]"),
    ("Vector of temperatures, T", "Vector of temperatures, T", "温度断点", "value", "[278, 293, 313]"),
    ("Terminal resistance, R0(SOE,T), (ohm)", "Terminal resistance, R0(SOE,T), (ohm)", "带有温度断点的 R0 查找表", "value", "[.0117,.0085,.009;.011,.0085,.009;.0114,.0087,.0092;.0107,.0082,.0088;.0107,.0083,.0091;.0113,.0085,.0089;.0116,.0085,.0089]"),
    ("First polarization resistance, R1(SOE,T), (ohm)", "First polarization resistance, R1(SOE,T), (ohm)", "温度断点处的第一 RC 电阻", "value", "[.0109,.0029,.0013;.0069,.0024,.0012;.0047,.0026,.0013;.0034,.0016,.001;.0033,.0023,.0014;.0033,.0018,.0011;.0028,.0017,.0011]"),
    ("First time constant, tau1(SOE,T), (s)", "First time constant, tau1(SOE,T), (s)", "温度断点处的第一 RC 时间常数", "value", "[20, 36, 39; 31, 45, 39; 109, 105, 61; 36, 29, 26; 59, 77, 67; 40, 33, 29; 25, 39, 33]"),
    ("Second polarization resistance, R2(SOE,T), (ohm)", "Second polarization resistance, R2(SOE,T), (ohm)", "温度断点处的第二 RC 电阻", "value", "[.0109,.0029,.0013;.0069,.0024,.0012;.0047,.0026,.0013;.0034,.0016,.001;.0033,.0023,.0014;.0033,.0018,.0011;.0028,.0017,.0011]"),
    ("Second time constant, tau2(SOE,T), (s)", "Second time constant, tau2(SOE,T), (s)", "温度断点处的第二 RC 时间常数", "value", "[20, 36, 39; 31, 45, 39; 109, 105, 61; 36, 29, 26; 59, 77, 67; 40, 33, 29; 25, 39, 33]"),
    ("No-load voltage, V0(SOE,T), (V)", "No-load voltage, V0(SOE,T), (V)", "V 0 查找表", "value", "[3.49, 3.5, 3.51; 3.55, 3.57, 3.56; 3.62, 3.63, 3.64; 3.71, 3.71, 3.72; 3.91, 3.93, 3.94; 4.07, 4.08, 4.08; 4.19, 4.19, 4.19]"),
    ("Nominal cell energy capacity, Enom, (W*Hr)", "Nominal cell energy capacity, Enom, (W*Hr)", "电池充满电时的电池单体能量容量", "value", "113.1300"),
    ("Algorithm data type", "Algorithm data type", "用于选择模块算法数据类型的选项", "choice", "Inherit: auto"),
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
    # Specify Current input as cell current(s)：开关量，if/else 分支
    _v = _get(values, "Specify Current input as cell current(s)")
    if _v is None:
        parts.append("将电流输入端口指定为向量的选项 = 关")
    elif _on(_v):
        parts.append("将电流输入端口指定为向量的选项 = 开")
    else:
        parts.append("将电流输入端口指定为向量的选项 = 关")
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("卡尔曼滤波器类型 Extended = Kalman filter")
    elif _same(_v, "Kalman filter"):
        parts.append("卡尔曼滤波器类型 Extended = Kalman filter")
    elif _same(_v, "Extended Kalman-Bucy filter"):
        parts.append("卡尔曼滤波器类型 Extended = Extended Kalman-Bucy filter")
    elif _same(_v, "Unscented Kalman filter"):
        parts.append("卡尔曼滤波器类型 Extended = Unscented Kalman filter")
    elif _same(_v, "Unscented Kalman-Bucy filter"):
        parts.append("卡尔曼滤波器类型 Extended = Unscented Kalman-Bucy filter")
    else:
        parts.append("卡尔曼滤波器类型 Extended = " + _one(_v))
    # Alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Alpha")
    if _v in (None, ''):
        parts.append("Alpha 系数 = 1")
    else:
        parts.append("Alpha 系数 = " + _one(_v))
    # Beta：要填值或数据，取实例值或占位符
    _v = _get(values, "Beta")
    if _v in (None, ''):
        parts.append("Beta 系数 = 2")
    else:
        parts.append("Beta 系数 = " + _one(_v))
    # Kappa：要填值或数据，取实例值或占位符
    _v = _get(values, "Kappa")
    if _v in (None, ''):
        parts.append("Kappa 系数 = 0")
    else:
        parts.append("Kappa 系数 = " + _one(_v))
    # Covariance of the process noise, Q：要填值或数据，取实例值或占位符
    _v = _get(values, "Covariance of the process noise, Q")
    if _v in (None, ''):
        parts.append("过程噪声的协方差 = [1e-6 0; 0 1e-6]")
    else:
        parts.append("过程噪声的协方差 = " + _one(_v))
    # Covariance of the measurement noise, R：要填值或数据，取实例值或占位符
    _v = _get(values, "Covariance of the measurement noise, R")
    if _v in (None, ''):
        parts.append("测量噪声的协方差 = 0.1")
    else:
        parts.append("测量噪声的协方差 = " + _one(_v))
    # Initial state error covariance, P0：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state error covariance, P0")
    if _v in (None, ''):
        parts.append("初始状态误差协方差 = [1e-5 0; 0 1]")
    else:
        parts.append("初始状态误差协方差 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = 1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Charge dynamics：选择量，按文档取值分支
    _v = _get(values, "Charge dynamics")
    if _v is None:
        parts.append("用于对电池充电动态建模的选项 = One time-constant dynamics")
    elif _same(_v, "One time-constant dynamics"):
        parts.append("用于对电池充电动态建模的选项 = One time-constant dynamics")
    elif _same(_v, "Two time-constant dynamics"):
        parts.append("用于对电池充电动态建模的选项 = Two time-constant dynamics")
    else:
        parts.append("用于对电池充电动态建模的选项 = " + _one(_v))
    # Vector of state-of-energy values, SOE (-)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of state-of-energy values, SOE (-)")
    if _v in (None, ''):
        parts.append("SOE 断点 = [0,.1,.25,.5,.75,.9, 1]")
    else:
        parts.append("SOE 断点 = " + _one(_v))
    # Vector of temperatures, T：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of temperatures, T")
    if _v in (None, ''):
        parts.append("温度断点 = [278, 293, 313]")
    else:
        parts.append("温度断点 = " + _one(_v))
    # Terminal resistance, R0(SOE,T), (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Terminal resistance, R0(SOE,T), (ohm)")
    if _v in (None, ''):
        parts.append("带有温度断点的 R0 查找表 = [.0117,.0085,.009;.011,.0085,.009;.0114,.0087,.0092;.0107,.0082,.0088;.0107,.0083,.0091;.0113,.0085,.0089;.0116,.0085,.0089]")
    else:
        parts.append("带有温度断点的 R0 查找表 = " + _one(_v))
    # First polarization resistance, R1(SOE,T), (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "First polarization resistance, R1(SOE,T), (ohm)")
    if _v in (None, ''):
        parts.append("温度断点处的第一 RC 电阻 = [.0109,.0029,.0013;.0069,.0024,.0012;.0047,.0026,.0013;.0034,.0016,.001;.0033,.0023,.0014;.0033,.0018,.0011;.0028,.0017,.0011]")
    else:
        parts.append("温度断点处的第一 RC 电阻 = " + _one(_v))
    # First time constant, tau1(SOE,T), (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "First time constant, tau1(SOE,T), (s)")
    if _v in (None, ''):
        parts.append("温度断点处的第一 RC 时间常数 = [20, 36, 39; 31, 45, 39; 109, 105, 61; 36, 29, 26; 59, 77, 67; 40, 33, 29; 25, 39, 33]")
    else:
        parts.append("温度断点处的第一 RC 时间常数 = " + _one(_v))
    # Second polarization resistance, R2(SOE,T), (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Second polarization resistance, R2(SOE,T), (ohm)")
    if _v in (None, ''):
        parts.append("温度断点处的第二 RC 电阻 = [.0109,.0029,.0013;.0069,.0024,.0012;.0047,.0026,.0013;.0034,.0016,.001;.0033,.0023,.0014;.0033,.0018,.0011;.0028,.0017,.0011]")
    else:
        parts.append("温度断点处的第二 RC 电阻 = " + _one(_v))
    # Second time constant, tau2(SOE,T), (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Second time constant, tau2(SOE,T), (s)")
    if _v in (None, ''):
        parts.append("温度断点处的第二 RC 时间常数 = [20, 36, 39; 31, 45, 39; 109, 105, 61; 36, 29, 26; 59, 77, 67; 40, 33, 29; 25, 39, 33]")
    else:
        parts.append("温度断点处的第二 RC 时间常数 = " + _one(_v))
    # No-load voltage, V0(SOE,T), (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "No-load voltage, V0(SOE,T), (V)")
    if _v in (None, ''):
        parts.append("V 0 查找表 = [3.49, 3.5, 3.51; 3.55, 3.57, 3.56; 3.62, 3.63, 3.64; 3.71, 3.71, 3.72; 3.91, 3.93, 3.94; 4.07, 4.08, 4.08; 4.19, 4.19, 4.19]")
    else:
        parts.append("V 0 查找表 = " + _one(_v))
    # Nominal cell energy capacity, Enom, (W*Hr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal cell energy capacity, Enom, (W*Hr)")
    if _v in (None, ''):
        parts.append("电池充满电时的电池单体能量容量 = 113.1300")
    else:
        parts.append("电池充满电时的电池单体能量容量 = " + _one(_v))
    # Algorithm data type：选择量，按文档取值分支
    _v = _get(values, "Algorithm data type")
    if _v is None:
        parts.append("用于选择模块算法数据类型的选项 = Inherit: auto")
    elif _same(_v, "Inherit: auto"):
        parts.append("用于选择模块算法数据类型的选项 = Inherit: auto")
    elif _same(_v, "double"):
        parts.append("用于选择模块算法数据类型的选项 = double")
    elif _same(_v, "single"):
        parts.append("用于选择模块算法数据类型的选项 = single")
    else:
        parts.append("用于选择模块算法数据类型的选项 = " + _one(_v))

