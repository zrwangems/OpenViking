# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/Renewables Control/Solar_PV_Controller_Three_Phase.md
"""块描述：Solar PV Controller (Three-Phase)（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Solar PV Controller (Three-Phase)"
TITLE = "Solar PV Controller (Three-Phase)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Renewables Control/Solar_PV_Controller_Three_Phase.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "太阳能光伏 (PV) 跟网型 (GF) 控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Solar PV Controller (Three-Phase) 模块实现一个光伏 (PV) 跟网型 (GF) 控制器，该控制器使用最大功率点跟踪 (MPPT) 算法。该模块的输入为： 标幺无功功率参考值 Qref、直流侧电流，单位为安培 ipv、直流侧电压，单位为伏特 vdc、交流侧标幺电压 vabc、交流侧标幺电流 iabc。 该模块的输出为太阳能逆变器的标幺参考电压波 vabcRef，以及一个包含用于可视化的信号的总线。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Qref (pu)", "input", "无功功率参考值，pu scalar"),
    ("ipv (A)", "input", "直流侧电流，A scalar"),
    ("vdc (V)", "input", "直流侧电压，V scalar"),
    ("vabc (pu)", "input", "交流侧电压，pu vector"),
    ("iabc (pu)", "input", "交流侧电流，pu vector"),
    ("vabcRef (pu)", "output", "标幺参考电压波，pu vector"),
    ("visualization", "output", "可视化总线 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("AC filter inductance (H)", "AC filter inductance (H)", "交流滤波器电感", "value", "3e-3"),
    ("System frequency (Hz)", "System frequency (Hz)", "系统频率", "value", "60"),
    ("Inverter current limit (pu)", "Inverter current limit (pu)", "逆变器电流限值", "value", "1.2"),
    ("Base impedance on AC side (Ohm)", "Base impedance on AC side (Ohm)", "交流侧基准阻抗", "value", "0.34"),
    ("Base power on AC side (V*A)", "Base power on AC side (V*A)", "交流侧基准功率", "value", "6e5"),
    ("DC bus base voltage (V)", "DC bus base voltage (V)", "直流母线基准电压", "value", "1000"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Algorithm", "Algorithm", "MPPT 算法 Perturb and observe", "choice", "(P&O)"),
    ("Initial voltage for MPPT (V)", "Initial voltage for MPPT (V)", "MPPT 的初始电压", "value", "MPPT 2000"),
    ("Voltage step of MPPT (V)", "Voltage step of MPPT (V)", "MPPT 的电压步长", "value", "MPPT 3"),
    ("Settling time of MPPT (s)", "Settling time of MPPT (s)", "MPPT 的稳定时间", "value", "MPPT 5e-4"),
    ("Proportional gain", "Proportional gain", "比例增益", "value", "200"),
    ("Integral gain", "Integral gain", "积分增益", "value", "2000"),
    ("Initial phase angle (deg)", "Initial phase angle (deg)", "初始相位角", "value", "0"),
    ("Derivative gain", "Derivative gain", "微分增益", "value", "0"),
    ("D-axis proportional gain", "D-axis proportional gain", "D 轴比例增益", "value", "1"),
    ("D-axis integral gain", "D-axis integral gain", "D 轴积分增益", "value", "250"),
    ("D-axis derivative gain", "D-axis derivative gain", "D 轴微分增益", "value", "0"),
    ("Q-axis proportional gain", "Q-axis proportional gain", "Q 轴比例增益", "value", "1"),
    ("Q-axis integral gain", "Q-axis integral gain", "Q 轴积分增益", "value", "250"),
    ("Q-axis derivative gain", "Q-axis derivative gain", "Q 轴微分增益", "value", "0"),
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
    # AC filter inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC filter inductance (H)")
    if _v in (None, ''):
        parts.append("交流滤波器电感 = 3e-3")
    else:
        parts.append("交流滤波器电感 = " + _one(_v))
    # System frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "System frequency (Hz)")
    if _v in (None, ''):
        parts.append("系统频率 = 60")
    else:
        parts.append("系统频率 = " + _one(_v))
    # Inverter current limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inverter current limit (pu)")
    if _v in (None, ''):
        parts.append("逆变器电流限值 = 1.2")
    else:
        parts.append("逆变器电流限值 = " + _one(_v))
    # Base impedance on AC side (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base impedance on AC side (Ohm)")
    if _v in (None, ''):
        parts.append("交流侧基准阻抗 = 0.34")
    else:
        parts.append("交流侧基准阻抗 = " + _one(_v))
    # Base power on AC side (V*A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base power on AC side (V*A)")
    if _v in (None, ''):
        parts.append("交流侧基准功率 = 6e5")
    else:
        parts.append("交流侧基准功率 = " + _one(_v))
    # DC bus base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC bus base voltage (V)")
    if _v in (None, ''):
        parts.append("直流母线基准电压 = 1000")
    else:
        parts.append("直流母线基准电压 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("MPPT 算法 Perturb and observe = (P&O)")
    elif _same(_v, "(P&O)"):
        parts.append("MPPT 算法 Perturb and observe = (P&O)")
    elif _same(_v, "Incremental conductance (INC)"):
        parts.append("MPPT 算法 Perturb and observe = Incremental conductance (INC)")
    else:
        parts.append("MPPT 算法 Perturb and observe = " + _one(_v))
    # Initial voltage for MPPT (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial voltage for MPPT (V)")
    if _v in (None, ''):
        parts.append("MPPT 的初始电压 = 2000")
    else:
        parts.append("MPPT 的初始电压 = " + _one(_v))
    # Voltage step of MPPT (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage step of MPPT (V)")
    if _v in (None, ''):
        parts.append("MPPT 的电压步长 = 3")
    else:
        parts.append("MPPT 的电压步长 = " + _one(_v))
    # Settling time of MPPT (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time of MPPT (s)")
    if _v in (None, ''):
        parts.append("MPPT 的稳定时间 = 5e-4")
    else:
        parts.append("MPPT 的稳定时间 = " + _one(_v))
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("比例增益 = 200")
    else:
        parts.append("比例增益 = " + _one(_v))
    # Integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("积分增益 = 2000")
    else:
        parts.append("积分增益 = " + _one(_v))
    # Initial phase angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial phase angle (deg)")
    if _v in (None, ''):
        parts.append("初始相位角 = 0")
    else:
        parts.append("初始相位角 = " + _one(_v))
    # Derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain")
    if _v in (None, ''):
        parts.append("微分增益 = 0")
    else:
        parts.append("微分增益 = " + _one(_v))
    # D-axis proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis proportional gain")
    if _v in (None, ''):
        parts.append("D 轴比例增益 = 1")
    else:
        parts.append("D 轴比例增益 = " + _one(_v))
    # D-axis integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis integral gain")
    if _v in (None, ''):
        parts.append("D 轴积分增益 = 250")
    else:
        parts.append("D 轴积分增益 = " + _one(_v))
    # D-axis derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis derivative gain")
    if _v in (None, ''):
        parts.append("D 轴微分增益 = 0")
    else:
        parts.append("D 轴微分增益 = " + _one(_v))
    # Q-axis proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis proportional gain")
    if _v in (None, ''):
        parts.append("Q 轴比例增益 = 1")
    else:
        parts.append("Q 轴比例增益 = " + _one(_v))
    # Q-axis integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis integral gain")
    if _v in (None, ''):
        parts.append("Q 轴积分增益 = 250")
    else:
        parts.append("Q 轴积分增益 = " + _one(_v))
    # Q-axis derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis derivative gain")
    if _v in (None, ''):
        parts.append("Q 轴微分增益 = 0")
    else:
        parts.append("Q 轴微分增益 = " + _one(_v))

