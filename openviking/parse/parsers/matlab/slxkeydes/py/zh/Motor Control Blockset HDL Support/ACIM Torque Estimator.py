# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Controls/Control Reference/ACIM_Torque_Estimator.md
"""块描述：ACIM Torque Estimator（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ACIM Torque Estimator"
TITLE = "ACIM Torque Estimator"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Controls/Control Reference/ACIM_Torque_Estimator.md",
    "Motor Control Blockset/Controls/Control Reference/ACIM_Torque_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计机电转矩和功率"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "ACIM Torque Estimator 模块生成感应电机的机电转矩和功率估计值。该模块在电机参数不变的情况下输出以数学方式计算的机电转矩。为了测量精确的转矩值，我们建议您使用物理传感器。 该模块接受 d- 轴和 q 轴定子电流和机械转速的反馈值作为输入。 如果您在输入单位参数中选择标幺(PU)，则该模块会在执行任何计算之前将输入转换为 SI 单位。在计算输出后，该模块将输出转换回标幺单位值。 下列方程描述了该模块对机电转矩和功率估计的计算。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I sd", "input", "D 轴定子电流 标量"),
    ("I sq", "input", "Q 轴定子电流 标量"),
    ("ω m", "input", "转子的机械转速 标量"),
    ("T e", "output", "机电转矩 标量"),
    ("P e", "output", "机电功率 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of pole pairs", "极对数", "电机中可用的极对数", "value", "2"),
    ("Motor parameter input method", "定子泄漏电感(H)", "定子绕组的泄漏电感", "choice", "Linear model with lumped parameters"),
    ("Stator leakage inductance (H)", "转子泄漏电感(H)", "转子绕组的漏感", "value", "6.81e-3"),
    ("Rotor leakage inductance (H)", "磁化电感(H)", "感应电机的磁化电感", "value", "6.81e-3"),
    ("Magnetizing Inductance (H)", "额定磁通(Wb)", "电机的额定磁通", "value", "30e-3"),
    ("Rated Flux (Wb)", "输入单位", "输入值的单位", "value", "38.2e-3"),
    ("D-axis current breakpoint vector, id (A)", "基电压(V)", "标幺制的基电压", "value", "[0, 150, 350, 500]"),
    ("Q-axis current breakpoint vector, id (A)", "基电流(A)", "标幺制的基电流", "value", "[0, 250, 500]"),
    ("D-axis flux linkage LUT, FluxD (id,iq) (Wb)", "基转速(rpm)", "标幺制的基转速", "value", "3)"),
    ("Q-axis flux linkage LUT, FluxD (id,iq) (Wb)", "基转矩(Nm)", "标幺制的基转矩", "value", "1)"),
    ("Input units", "基功率(W)", "标幺制的基功率", "choice", "(PU)"),
    ("Base Voltage (V)", "Base Voltage (V)", "Base voltage for per-unit system", "value", "24/sqrt(3)"),
    ("Base Current (A)", "Base Current (A)", "Base current for per-unit system", "value", "5.3611"),
    ("Base Speed (rpm)", "Base Speed (rpm)", "Base speed for per-unit system", "value", "1500"),
    ("Base torque (Nm)", "Base torque (Nm)", "Base torque for per-unit system", "value", "0.50072"),
    ("Base power (W)", "Base power (W)", "Base power for per-unit system", "value", "111.4284"),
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
    # 极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("电机中可用的极对数 = 2")
    else:
        parts.append("电机中可用的极对数 = " + _one(_v))
    # 定子泄漏电感(H)：选择量，按文档取值分支
    _v = _get(values, "Motor parameter input method")
    if _v is None:
        parts.append("定子绕组的泄漏电感 = 6.81e-3")
    elif _same(_v, "Linear model with lumped parameters"):
        parts.append("定子绕组的泄漏电感 = 6.81e-3")
    elif _same(_v, "Non-linear model with D,Q-flux linkage LUTs"):
        parts.append("定子绕组的泄漏电感 = 标量")
    else:
        parts.append("定子绕组的泄漏电感 = " + _one(_v))
    # 转子泄漏电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator leakage inductance (H)")
    if _v in (None, ''):
        parts.append("转子绕组的漏感 = 6.81e-3")
    else:
        parts.append("转子绕组的漏感 = " + _one(_v))
    # 磁化电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor leakage inductance (H)")
    if _v in (None, ''):
        parts.append("感应电机的磁化电感 = 30e-3")
    else:
        parts.append("感应电机的磁化电感 = " + _one(_v))
    # 额定磁通(Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing Inductance (H)")
    if _v in (None, ''):
        parts.append("电机的额定磁通 = 38.2e-3")
    else:
        parts.append("电机的额定磁通 = " + _one(_v))
    # 输入单位：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated Flux (Wb)")
    if _v in (None, ''):
        parts.append("输入值的单位 = 标幺(PU)")
    else:
        parts.append("输入值的单位 = " + _one(_v))
    # 基电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current breakpoint vector, id (A)")
    if _v in (None, ''):
        parts.append("标幺制的基电压 = 24/sqrt(3)")
    else:
        parts.append("标幺制的基电压 = " + _one(_v))
    # 基电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current breakpoint vector, id (A)")
    if _v in (None, ''):
        parts.append("标幺制的基电流 = 5.3611")
    else:
        parts.append("标幺制的基电流 = " + _one(_v))
    # 基转速(rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis flux linkage LUT, FluxD (id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("标幺制的基转速 = 1500")
    else:
        parts.append("标幺制的基转速 = " + _one(_v))
    # 基转矩(Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis flux linkage LUT, FluxD (id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("标幺制的基转矩 = 0.50072")
    else:
        parts.append("标幺制的基转矩 = " + _one(_v))
    # 基功率(W)：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("标幺制的基功率 = 111.4284")
    elif _same(_v, "(PU)"):
        parts.append("标幺制的基功率 = 111.4284")
    elif _same(_v, "SI Units"):
        parts.append("标幺制的基功率 = 标量")
    else:
        parts.append("标幺制的基功率 = " + _one(_v))
    # Base Voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base Voltage (V)")
    if _v in (None, ''):
        parts.append("Base voltage for per-unit system = 24/sqrt(3)")
    else:
        parts.append("Base voltage for per-unit system = " + _one(_v))
    # Base Current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base Current (A)")
    if _v in (None, ''):
        parts.append("Base current for per-unit system = 5.3611")
    else:
        parts.append("Base current for per-unit system = " + _one(_v))
    # Base Speed (rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base Speed (rpm)")
    if _v in (None, ''):
        parts.append("Base speed for per-unit system = 1500")
    else:
        parts.append("Base speed for per-unit system = " + _one(_v))
    # Base torque (Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base torque (Nm)")
    if _v in (None, ''):
        parts.append("Base torque for per-unit system = 0.50072")
    else:
        parts.append("Base torque for per-unit system = " + _one(_v))
    # Base power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base power (W)")
    if _v in (None, ''):
        parts.append("Base power for per-unit system = 111.4284")
    else:
        parts.append("Base power for per-unit system = " + _one(_v))

