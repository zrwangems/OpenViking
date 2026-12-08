# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/Induction Machine Control/Induction_Machine_Field_Oriented_Control_Single_Phase.md
"""块描述：Induction Machine Field-Oriented Control (Single-Phase)（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Induction Machine Field-Oriented Control (Single-Phase)"
TITLE = "Induction Machine Field-Oriented Control (Single-Phase)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Induction Machine Control/Induction_Machine_Field_Oriented_Control_Single_Phase.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "标幺制离散时间单相感应电机磁场定向控制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Induction Machine Field-Oriented Control (Single-Phase) 模块实现单相感应电机磁场定向控制结构。 单相感应电机的磁场定向控制架构为： 您可以将转矩参考作为输入提供，或者在速度控制的情况下，使用 PI 速度控制器在内部生成参考。由 PI 速度控制器导出的转矩参考为： T\\*=(Kp\\_ω+Ki\\_ωTszz−1)(ωref−ωr) 其中 ωr 是转子角机械速度，单位为 rad/s。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Reference", "input", "转矩或角速度参考 scalar"),
    ("iab", "input", "定子电流 scalar"),
    ("wr", "input", "转子角速度 scalar"),
    ("G", "output", "逆变器门极脉冲 0 | 1"),
    ("Visualization", "output", "用于可视化的内部信号 Reference | Rotor velocity | θ | iab | iabRef | TqRef | FluxRef"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Control mode", "Control mode", "指定控制模式", "choice", "Speed control"),
    ("Rated electrical frequency (Hz)", "Rated electrical frequency (Hz)", "指定额定电频率", "value", "60"),
    ("Number of pole pairs", "Number of pole pairs", "指定极对数", "value", "2"),
    ("Main winding rotor resistance, Rar' (Ohm)", "Main winding rotor resistance, Rar' (Ohm)", "指定主绕组转子电阻", "value", "3.7080"),
    ("Main winding rotor leakage inductance, Llar' (H)", "Main winding rotor leakage inductance, Llar' (H)", "指定主绕组转子漏电感", "value", "0.0050"),
    ("Main winding mutual inductance, Lms (H)", "Main winding mutual inductance, Lms (H)", "指定主绕组互感", "value", "0.1595"),
    ("Auxiliary/main windings turn ratio", "Auxiliary/main windings turn ratio", "指定辅助绕组与主绕组的匝数比", "value", "1.1"),
    ("Fundamental sample time (s)", "Fundamental sample time (s)", "指定模块采样时间", "value", "5e-6"),
    ("Control sample time (s)", "Control sample time (s)", "指定控制采样时间", "value", "5e-5"),
    ("Speed controller proportional gain", "Speed controller proportional gain", "指定速度控制器比例增益", "value", "1"),
    ("Speed controller integral gain", "Speed controller integral gain", "指定速度控制器积分增益", "value", "10"),
    ("Speed controller integral anti-windup gain", "Speed controller integral anti-windup gain", "指定速度控制器积分抗饱和增益", "value", "1000"),
    ("Maximum torque (Nm)", "Maximum torque (Nm)", "指定最大转矩", "value", "5"),
    ("Minimum torque (Nm)", "Minimum torque (Nm)", "指定最小转矩", "value", "-5"),
    ("Rated flux (Wb)", "Rated flux (Wb)", "指定额定磁链", "value", "0.5"),
    ("Control type", "Control type", "指定控制类型", "choice", "Hysteresis control"),
    ("Current hysteresis band (A)", "Current hysteresis band (A)", "指定电流滞环带宽", "value", "0.5"),
    ("A-phase current proportional gain", "A-phase current proportional gain", "主绕组电流比例增益", "value", "1"),
    ("A-phase current integral gain", "A-phase current integral gain", "主绕组电流积分增益 500", "value", None),
    ("A-phase current anti-windup gain", "A-phase current anti-windup gain", "主绕组电流抗积分饱和增益 1000", "value", None),
    ("B-phase current proportional gain", "B-phase current proportional gain", "辅助绕组电流比例增益 1", "value", None),
    ("B-phase current integral gain", "B-phase current integral gain", "辅助绕组电流积分增益 500", "value", None),
    ("B-phase current anti-windup gain", "B-phase current anti-windup gain", "辅助绕组电流抗积分饱和增益 1000", "value", None),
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
    # Control mode：选择量，按文档取值分支
    _v = _get(values, "Control mode")
    if _v is None:
        parts.append("指定控制模式 = Speed control")
    elif _same(_v, "Speed control"):
        parts.append("指定控制模式 = Speed control")
    elif _same(_v, "Torque control"):
        parts.append("指定控制模式 = Torque control")
    else:
        parts.append("指定控制模式 = " + _one(_v))
    # Rated electrical frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated electrical frequency (Hz)")
    if _v in (None, ''):
        parts.append("指定额定电频率 = 60")
    else:
        parts.append("指定额定电频率 = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("指定极对数 = 2")
    else:
        parts.append("指定极对数 = " + _one(_v))
    # Main winding rotor resistance, Rar' (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Main winding rotor resistance, Rar' (Ohm)")
    if _v in (None, ''):
        parts.append("指定主绕组转子电阻 = 3.7080")
    else:
        parts.append("指定主绕组转子电阻 = " + _one(_v))
    # Main winding rotor leakage inductance, Llar' (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Main winding rotor leakage inductance, Llar' (H)")
    if _v in (None, ''):
        parts.append("指定主绕组转子漏电感 = 0.0050")
    else:
        parts.append("指定主绕组转子漏电感 = " + _one(_v))
    # Main winding mutual inductance, Lms (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Main winding mutual inductance, Lms (H)")
    if _v in (None, ''):
        parts.append("指定主绕组互感 = 0.1595")
    else:
        parts.append("指定主绕组互感 = " + _one(_v))
    # Auxiliary/main windings turn ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Auxiliary/main windings turn ratio")
    if _v in (None, ''):
        parts.append("指定辅助绕组与主绕组的匝数比 = 1.1")
    else:
        parts.append("指定辅助绕组与主绕组的匝数比 = " + _one(_v))
    # Fundamental sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Fundamental sample time (s)")
    if _v in (None, ''):
        parts.append("指定模块采样时间 = 5e-6")
    else:
        parts.append("指定模块采样时间 = " + _one(_v))
    # Control sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control sample time (s)")
    if _v in (None, ''):
        parts.append("指定控制采样时间 = 5e-5")
    else:
        parts.append("指定控制采样时间 = " + _one(_v))
    # Speed controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed controller proportional gain")
    if _v in (None, ''):
        parts.append("指定速度控制器比例增益 = 1")
    else:
        parts.append("指定速度控制器比例增益 = " + _one(_v))
    # Speed controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed controller integral gain")
    if _v in (None, ''):
        parts.append("指定速度控制器积分增益 = 10")
    else:
        parts.append("指定速度控制器积分增益 = " + _one(_v))
    # Speed controller integral anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed controller integral anti-windup gain")
    if _v in (None, ''):
        parts.append("指定速度控制器积分抗饱和增益 = 1000")
    else:
        parts.append("指定速度控制器积分抗饱和增益 = " + _one(_v))
    # Maximum torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque (Nm)")
    if _v in (None, ''):
        parts.append("指定最大转矩 = 5")
    else:
        parts.append("指定最大转矩 = " + _one(_v))
    # Minimum torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum torque (Nm)")
    if _v in (None, ''):
        parts.append("指定最小转矩 = -5")
    else:
        parts.append("指定最小转矩 = " + _one(_v))
    # Rated flux (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated flux (Wb)")
    if _v in (None, ''):
        parts.append("指定额定磁链 = 0.5")
    else:
        parts.append("指定额定磁链 = " + _one(_v))
    # Control type：选择量，按文档取值分支
    _v = _get(values, "Control type")
    if _v is None:
        parts.append("指定控制类型 = Hysteresis control")
    elif _same(_v, "Hysteresis control"):
        parts.append("指定控制类型 = Hysteresis control")
    elif _same(_v, "PI control"):
        parts.append("指定控制类型 = PI control")
    else:
        parts.append("指定控制类型 = " + _one(_v))
    # Current hysteresis band (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current hysteresis band (A)")
    if _v in (None, ''):
        parts.append("指定电流滞环带宽 = 0.5")
    else:
        parts.append("指定电流滞环带宽 = " + _one(_v))
    # A-phase current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "A-phase current proportional gain")
    if _v in (None, ''):
        parts.append("主绕组电流比例增益 = 1")
    else:
        parts.append("主绕组电流比例增益 = " + _one(_v))
    # A-phase current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "A-phase current integral gain")
    if _v not in (None, ''):
        parts.append("主绕组电流积分增益 500 = " + _one(_v))
    # A-phase current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "A-phase current anti-windup gain")
    if _v not in (None, ''):
        parts.append("主绕组电流抗积分饱和增益 1000 = " + _one(_v))
    # B-phase current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "B-phase current proportional gain")
    if _v not in (None, ''):
        parts.append("辅助绕组电流比例增益 1 = " + _one(_v))
    # B-phase current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "B-phase current integral gain")
    if _v not in (None, ''):
        parts.append("辅助绕组电流积分增益 500 = " + _one(_v))
    # B-phase current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "B-phase current anti-windup gain")
    if _v not in (None, ''):
        parts.append("辅助绕组电流抗积分饱和增益 1000 = " + _one(_v))

