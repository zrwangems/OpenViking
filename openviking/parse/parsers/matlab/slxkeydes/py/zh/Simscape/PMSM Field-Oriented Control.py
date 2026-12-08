# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/PMSM Control/PMSM_Field_Oriented_Control.md
"""块描述：PMSM Field-Oriented Control（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PMSM Field-Oriented Control"
TITLE = "PMSM Field-Oriented Control"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/PMSM Control/PMSM_Field_Oriented_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "永磁同步电机磁场定向控制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PMSM Field-Oriented Control 模块为永磁同步电机 (PMSM) 实现磁场定向控制结构。磁场定向控制 (FOC) 是一种高性能交流电机控制策略，它通过将静止相电流变换到旋转坐标系来解耦转矩和磁通。当转子速度和位置已知且应用需要以下条件时，请使用 FOC： 启动时高转矩和低电流、高效率。 PMSM FOC 结构通过使用转子 d-q 参考坐标系来解耦转矩和磁通。此图显示了该模块的总体架构。 在图中： ω 和。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Reference", "input", "系统参考 scalar"),
    ("iabcSens", "input", "测量的相电流 vector"),
    ("wSens", "input", "旋翼转速 scalar"),
    ("thSens", "input", "转子角度 scalar"),
    ("vdcSens", "input", "直流母线电压 scalar"),
    ("G", "output", "门极脉冲 vector"),
    ("Visualization", "output", "可视化的信号 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Winding Type", "Winding Type", "控制参数化", "choice", "Wye-wound"),
    ("Control Mode", "Control Mode", "控制模式策略", "choice", "Torque control"),
    ("Nominal dc-link voltage (V)", "Nominal dc-link voltage (V)", "额定直流电压", "value", "DC voltage 300"),
    ("Maximum power (W)", "Maximum power (W)", "最大功率", "value", "35000"),
    ("Maximum torque (N*m)", "Maximum torque (N*m)", "最大转矩", "value", "250"),
    ("Number of rotor pole pairs", "Number of rotor pole pairs", "极对数", "value", "8"),
    ("Inverter dc-link voltage threshold (V)", "Inverter dc-link voltage threshold (V)", "直流母线电压阈值", "value", "100"),
    ("Fundamental sample time (s)", "Fundamental sample time (s)", "模块采样时间", "value", "5e-6"),
    ("Control sample time (s)", "Control sample time (s)", "控制采样时间", "value", "1e-4"),
    ("Control Type", "Control Type", "控制类型策略", "choice", "PI control"),
    ("Controller proportional gain", "Controller proportional gain", "PI 控制器的比例增益", "value", "PI controller 1"),
    ("Controller integral gain", "Controller integral gain", "PI 控制器的积分增益", "value", "PI controller 1"),
    ("P controller proportional gain", "P controller proportional gain", "P 控制器的比例增益", "value", "P controller 1"),
    ("Integral anti-windup gain", "Integral anti-windup gain", "抗积分饱和增益", "value", "1"),
    ("Current references", "Current references", "电流参考策略", "choice", "Zero d-axis control"),
    ("Mechanical speed vector, wMechanical (rpm)", "Mechanical speed vector, wMechanical (rpm)", "转子转速查找向量", "value", "[0, 3000]"),
    ("Torque reference vector, TqRef (N*m)", "Torque reference vector, TqRef (N*m)", "转矩参考查找向量", "value", "[-100, 0, 100]"),
    ("DC-link voltage vector, Vdc (V)", "DC-link voltage vector, Vdc (V)", "直流母线电压查找向量", "value", "[300, 350]"),
    ("D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)", "D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)", "参考 d 轴电流值", "value", "zeros(2,3,2)"),
    ("Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)", "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)", "参考 q 轴电流值", "value", "zeros(2,3,2)"),
    ("Modulation factor", "Modulation factor", "调制因子", "value", "1"),
    ("Permanent magnet flux linkage (Wb)", "Permanent magnet flux linkage (Wb)", "永磁体磁链", "value", "Linkage 0.04"),
    ("D-axis inductance (H)", "D-axis inductance (H)", "d 轴电感", "value", "0.00024"),
    ("Q-axis inductance (H)", "Q-axis inductance (H)", "q 轴电感", "value", "0.00029"),
    ("Stator resistance (Ohm)", "Stator resistance (Ohm)", "定子电阻", "value", "0.01"),
    ("D-axis current proportional gain", "D-axis current proportional gain", "D 轴比例增益", "value", "1"),
    ("D-axis current integral gain", "D-axis current integral gain", "D 轴积分增益", "value", "100"),
    ("D-axis current anti-windup gain", "D-axis current anti-windup gain", "D 轴抗积分饱和增益", "value", "1"),
    ("Q-axis current proportional gain", "Q-axis current proportional gain", "Q 轴比例增益", "value", "1"),
    ("Q-axis current integral gain", "Q-axis current integral gain", "Q 轴积分增益", "value", "100"),
    ("Q-axis current anti-windup gain", "Q-axis current anti-windup gain", "Q 轴抗积分饱和增益", "value", "1"),
    ("Axis prioritization", "Axis prioritization", "电压限幅器的轴优先级", "choice", "q-axis"),
    ("Enable zero cancellation", "Enable zero cancellation", "前馈零消去", "toggle", "off"),
    ("Enable pre-control voltage", "Enable pre-control voltage", "预控制电压", "toggle", "on"),
    ("Machine parameters", "Machine parameters", "电机参数化", "choice", "Constant parameters"),
    ("D-axis inductance for feed-forward pre-control (H)", "D-axis inductance for feed-forward pre-control (H)", "前馈 d 轴电感", "value", "0.00024"),
    ("Q-axis inductance for feed-forward pre-control (H)", "Q-axis inductance for feed-forward pre-control (H)", "前馈 q 轴电感", "value", "0.00029"),
    ("Permanent magnet flux linkage for feed-forward pre-control (H)", "Permanent magnet flux linkage for feed-forward pre-control (H)", "前馈磁链", "value", "0.04"),
    ("D-axis current vector, id (A)", "D-axis current vector, id (A)", "D 轴电流断点向量", "value", "[-200,0,200]"),
    ("Q-axis current vector, iq (A)", "Q-axis current vector, iq (A)", "Q 轴电流断点向量", "value", "[-200,0,200]"),
    ("Ld matrix, Ld(id,iq) (H)", "Ld matrix, Ld(id,iq) (H)", "D 轴电感查找表数据 0.0002 * ones(3", "value", "3)"),
    ("Lq matrix, Lq(id,iq) (H)", "Lq matrix, Lq(id,iq) (H)", "Q 轴电感查找表数据 0.0002 * ones(3", "value", "3)"),
    ("Permanent magnet flux linkage matrix, PM(id,iq) (Wb)", "Permanent magnet flux linkage matrix, PM(id,iq) (Wb)", "磁链查找表数据 0.04 * ones(3", "value", "3)"),
    ("PWM method", "PWM method", "脉宽调制方法", "value", None),
    ("Sampling mode", "Sampling mode", "波形采样方法", "choice", "Natural"),
    ("Switching frequency (Hz)", "Switching frequency (Hz)", "开关速率", "value", "1000"),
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
    # Winding Type：选择量，按文档取值分支
    _v = _get(values, "Winding Type")
    if _v is None:
        parts.append("控制参数化 = Wye-wound")
    elif _same(_v, "Wye-wound"):
        parts.append("控制参数化 = Wye-wound")
    elif _same(_v, "Delta-wound"):
        parts.append("控制参数化 = Delta-wound")
    else:
        parts.append("控制参数化 = " + _one(_v))
    # Control Mode：选择量，按文档取值分支
    _v = _get(values, "Control Mode")
    if _v is None:
        parts.append("控制模式策略 = Torque control")
    elif _same(_v, "Torque control"):
        parts.append("控制模式策略 = Torque control")
    elif _same(_v, "Velocity control"):
        parts.append("控制模式策略 = Velocity control")
    else:
        parts.append("控制模式策略 = " + _one(_v))
    # Nominal dc-link voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal dc-link voltage (V)")
    if _v in (None, ''):
        parts.append("额定直流电压 = 300")
    else:
        parts.append("额定直流电压 = " + _one(_v))
    # Maximum power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum power (W)")
    if _v in (None, ''):
        parts.append("最大功率 = 35000")
    else:
        parts.append("最大功率 = " + _one(_v))
    # Maximum torque (N*m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque (N*m)")
    if _v in (None, ''):
        parts.append("最大转矩 = 250")
    else:
        parts.append("最大转矩 = " + _one(_v))
    # Number of rotor pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of rotor pole pairs")
    if _v in (None, ''):
        parts.append("极对数 = 8")
    else:
        parts.append("极对数 = " + _one(_v))
    # Inverter dc-link voltage threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inverter dc-link voltage threshold (V)")
    if _v in (None, ''):
        parts.append("直流母线电压阈值 = 100")
    else:
        parts.append("直流母线电压阈值 = " + _one(_v))
    # Fundamental sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Fundamental sample time (s)")
    if _v in (None, ''):
        parts.append("模块采样时间 = 5e-6")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Control sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control sample time (s)")
    if _v in (None, ''):
        parts.append("控制采样时间 = 1e-4")
    else:
        parts.append("控制采样时间 = " + _one(_v))
    # Control Type：选择量，按文档取值分支
    _v = _get(values, "Control Type")
    if _v is None:
        parts.append("控制类型策略 = PI control")
    elif _same(_v, "PI control"):
        parts.append("控制类型策略 = PI control")
    elif _same(_v, "P control"):
        parts.append("控制类型策略 = P control")
    elif _same(_v, "P-PI control"):
        parts.append("控制类型策略 = P-PI control")
    else:
        parts.append("控制类型策略 = " + _one(_v))
    # Controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller proportional gain")
    if _v in (None, ''):
        parts.append("PI 控制器的比例增益 = 1")
    else:
        parts.append("PI 控制器的比例增益 = " + _one(_v))
    # Controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller integral gain")
    if _v in (None, ''):
        parts.append("PI 控制器的积分增益 = 1")
    else:
        parts.append("PI 控制器的积分增益 = " + _one(_v))
    # P controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "P controller proportional gain")
    if _v in (None, ''):
        parts.append("P 控制器的比例增益 = 1")
    else:
        parts.append("P 控制器的比例增益 = " + _one(_v))
    # Integral anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral anti-windup gain")
    if _v in (None, ''):
        parts.append("抗积分饱和增益 = 1")
    else:
        parts.append("抗积分饱和增益 = " + _one(_v))
    # Current references：选择量，按文档取值分支
    _v = _get(values, "Current references")
    if _v is None:
        parts.append("电流参考策略 = Zero d-axis control")
    elif _same(_v, "Zero d-axis control"):
        parts.append("电流参考策略 = Zero d-axis control")
    elif _same(_v, "Lookup-table based"):
        parts.append("电流参考策略 = Lookup-table based")
    elif _same(_v, "Automatically generated lookup-table"):
        parts.append("电流参考策略 = Automatically generated lookup-table")
    else:
        parts.append("电流参考策略 = " + _one(_v))
    # Mechanical speed vector, wMechanical (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mechanical speed vector, wMechanical (rpm)")
    if _v in (None, ''):
        parts.append("转子转速查找向量 = [0, 3000]")
    else:
        parts.append("转子转速查找向量 = " + _one(_v))
    # Torque reference vector, TqRef (N*m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque reference vector, TqRef (N*m)")
    if _v in (None, ''):
        parts.append("转矩参考查找向量 = [-100, 0, 100]")
    else:
        parts.append("转矩参考查找向量 = " + _one(_v))
    # DC-link voltage vector, Vdc (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC-link voltage vector, Vdc (V)")
    if _v in (None, ''):
        parts.append("直流母线电压查找向量 = [300, 350]")
    else:
        parts.append("直流母线电压查找向量 = " + _one(_v))
    # D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current reference matrix, id(wMechanical,TqRef,Vdc) (A)")
    if _v in (None, ''):
        parts.append("参考 d 轴电流值 = zeros(2,3,2)")
    else:
        parts.append("参考 d 轴电流值 = " + _one(_v))
    # Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current reference matrix, iq(wMechanical,TqRef,Vdc) (A)")
    if _v in (None, ''):
        parts.append("参考 q 轴电流值 = zeros(2,3,2)")
    else:
        parts.append("参考 q 轴电流值 = " + _one(_v))
    # Modulation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation factor")
    if _v in (None, ''):
        parts.append("调制因子 = 1")
    else:
        parts.append("调制因子 = " + _one(_v))
    # Permanent magnet flux linkage (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage (Wb)")
    if _v in (None, ''):
        parts.append("永磁体磁链 = 0.04")
    else:
        parts.append("永磁体磁链 = " + _one(_v))
    # D-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis inductance (H)")
    if _v in (None, ''):
        parts.append("d 轴电感 = 0.00024")
    else:
        parts.append("d 轴电感 = " + _one(_v))
    # Q-axis inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("q 轴电感 = 0.00029")
    else:
        parts.append("q 轴电感 = " + _one(_v))
    # Stator resistance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (Ohm)")
    if _v in (None, ''):
        parts.append("定子电阻 = 0.01")
    else:
        parts.append("定子电阻 = " + _one(_v))
    # D-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current proportional gain")
    if _v in (None, ''):
        parts.append("D 轴比例增益 = 1")
    else:
        parts.append("D 轴比例增益 = " + _one(_v))
    # D-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current integral gain")
    if _v in (None, ''):
        parts.append("D 轴积分增益 = 100")
    else:
        parts.append("D 轴积分增益 = " + _one(_v))
    # D-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("D 轴抗积分饱和增益 = 1")
    else:
        parts.append("D 轴抗积分饱和增益 = " + _one(_v))
    # Q-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current proportional gain")
    if _v in (None, ''):
        parts.append("Q 轴比例增益 = 1")
    else:
        parts.append("Q 轴比例增益 = " + _one(_v))
    # Q-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current integral gain")
    if _v in (None, ''):
        parts.append("Q 轴积分增益 = 100")
    else:
        parts.append("Q 轴积分增益 = " + _one(_v))
    # Q-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("Q 轴抗积分饱和增益 = 1")
    else:
        parts.append("Q 轴抗积分饱和增益 = " + _one(_v))
    # Axis prioritization：选择量，按文档取值分支
    _v = _get(values, "Axis prioritization")
    if _v is None:
        parts.append("电压限幅器的轴优先级 = q-axis")
    elif _same(_v, "q-axis"):
        parts.append("电压限幅器的轴优先级 = q-axis")
    elif _same(_v, "d-axis"):
        parts.append("电压限幅器的轴优先级 = d-axis")
    elif _same(_v, "d-q equivalence"):
        parts.append("电压限幅器的轴优先级 = d-q equivalence")
    else:
        parts.append("电压限幅器的轴优先级 = " + _one(_v))
    # Enable zero cancellation：开关量，if/else 分支
    _v = _get(values, "Enable zero cancellation")
    if _v is None:
        parts.append("前馈零消去 = 关")
    elif _on(_v):
        parts.append("前馈零消去 = 开")
    else:
        parts.append("前馈零消去 = 关")
    # Enable pre-control voltage：开关量，if/else 分支
    _v = _get(values, "Enable pre-control voltage")
    if _v is None:
        parts.append("预控制电压 = 开")
    elif _on(_v):
        parts.append("预控制电压 = 开")
    else:
        parts.append("预控制电压 = 关")
    # Machine parameters：选择量，按文档取值分支
    _v = _get(values, "Machine parameters")
    if _v is None:
        parts.append("电机参数化 = Constant parameters")
    elif _same(_v, "Constant parameters"):
        parts.append("电机参数化 = Constant parameters")
    elif _same(_v, "Lookup table based parameters"):
        parts.append("电机参数化 = Lookup table based parameters")
    else:
        parts.append("电机参数化 = " + _one(_v))
    # D-axis inductance for feed-forward pre-control (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis inductance for feed-forward pre-control (H)")
    if _v in (None, ''):
        parts.append("前馈 d 轴电感 = 0.00024")
    else:
        parts.append("前馈 d 轴电感 = " + _one(_v))
    # Q-axis inductance for feed-forward pre-control (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis inductance for feed-forward pre-control (H)")
    if _v in (None, ''):
        parts.append("前馈 q 轴电感 = 0.00029")
    else:
        parts.append("前馈 q 轴电感 = " + _one(_v))
    # Permanent magnet flux linkage for feed-forward pre-control (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage for feed-forward pre-control (H)")
    if _v in (None, ''):
        parts.append("前馈磁链 = 0.04")
    else:
        parts.append("前馈磁链 = " + _one(_v))
    # D-axis current vector, id (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current vector, id (A)")
    if _v in (None, ''):
        parts.append("D 轴电流断点向量 = [-200,0,200]")
    else:
        parts.append("D 轴电流断点向量 = " + _one(_v))
    # Q-axis current vector, iq (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current vector, iq (A)")
    if _v in (None, ''):
        parts.append("Q 轴电流断点向量 = [-200,0,200]")
    else:
        parts.append("Q 轴电流断点向量 = " + _one(_v))
    # Ld matrix, Ld(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ld matrix, Ld(id,iq) (H)")
    if _v in (None, ''):
        parts.append("D 轴电感查找表数据 0.0002 * ones(3 = 3)")
    else:
        parts.append("D 轴电感查找表数据 0.0002 * ones(3 = " + _one(_v))
    # Lq matrix, Lq(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lq matrix, Lq(id,iq) (H)")
    if _v in (None, ''):
        parts.append("Q 轴电感查找表数据 0.0002 * ones(3 = 3)")
    else:
        parts.append("Q 轴电感查找表数据 0.0002 * ones(3 = " + _one(_v))
    # Permanent magnet flux linkage matrix, PM(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage matrix, PM(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("磁链查找表数据 0.04 * ones(3 = 3)")
    else:
        parts.append("磁链查找表数据 0.04 * ones(3 = " + _one(_v))
    # PWM method：要填值或数据，取实例值或占位符
    _v = _get(values, "PWM method")
    if _v not in (None, ''):
        parts.append("脉宽调制方法 = " + _one(_v))
    # Sampling mode：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("波形采样方法 = Natural")
    elif _same(_v, "Natural"):
        parts.append("波形采样方法 = Natural")
    elif _same(_v, "Asymmetric"):
        parts.append("波形采样方法 = Asymmetric")
    elif _same(_v, "Symmetric"):
        parts.append("波形采样方法 = Symmetric")
    else:
        parts.append("波形采样方法 = " + _one(_v))
    # Switching frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency (Hz)")
    if _v in (None, ''):
        parts.append("开关速率 = 1000")
    else:
        parts.append("开关速率 = " + _one(_v))

