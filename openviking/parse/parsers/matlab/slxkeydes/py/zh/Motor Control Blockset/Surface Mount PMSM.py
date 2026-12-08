# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Electrical Systems/Motors/Surface_Mount_PMSM.md
"""块描述：Surface Mount PMSM（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Surface Mount PMSM"
TITLE = "Surface Mount PMSM"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Electrical Systems/Motors/Surface_Mount_PMSM.md",
    "Powertrain Blockset/Propulsion/Electric Motors and Inverters/Surface_Mount_PMSM.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "具有正弦反电动势的三相外置式永磁同步电机"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Surface Mount PMSM 模块实现具有正弦反电动势的三相外置式永磁同步电机 (PMSM)。该模块使用三相输入电压调节各相电流，从而允许控制电机转矩或转速。 默认情况下，该模块将 Simulation type 参数设置为 Continuous，以便在仿真期间使用连续采样时间。如果要为定步长双精度和单精度目标生成代码，可考虑将参数设置为 Discrete。然后指定 Sample Time, Ts 参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("LdTrq", "input", "电机上的负载转矩 scalar"),
    ("Spd", "input", "电机轴转速 scalar"),
    ("PhaseVolt", "input", "定子端电压 1 -by- 3 array"),
    ("Info", "output", "总线信号 bus"),
    ("PhaseCurr", "output", "a、b、c 相电流 1 -by- 3 array"),
    ("MtrTrq", "output", "电机转矩 scalar"),
    ("MtrSpd", "output", "电机转速 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mechanical input configuration", "Mechanical input configuration", "选择端口配置", "choice", "Torque"),
    ("Simulation type", "Simulation type", "选择仿真类型", "choice", "Continuous"),
    ("Sample Time (Ts)", "Sample Time (Ts)", "离散积分的采样时间", "value", "0.001"),
    ("Number of pole pairs (P)", "Number of pole pairs (P)", "极对数", "value", "4"),
    ("Stator resistance per phase (Rs)", "Stator resistance per phase (Rs)", "电阻", "value", ".2"),
    ("Stator d-axis inductance (Ldq_)", "Stator d-axis inductance (Ldq_)", "电感", "value", "3.752e-4"),
    ("Permanent flux linkage constant (lambda_pm)", "Permanent flux linkage constant (lambda_pm)", "磁链", "value", "0.1194"),
    ("Back-emf constant (Ke)", "Back-emf constant (Ke)", "反电动势", "value", "159.9771"),
    ("Torque constant (Kt)", "Torque constant (Kt)", "转矩常数", "value", "1.323"),
    ("Physical inertia, viscous damping, static friction (mechanical)", "Physical inertia, viscous damping, static friction (mechanical)", "惯量、阻尼、摩擦", "value", "[0.002700,4.924e-4,0]"),
    ("Initial d-axis and q-axis current (idq0)", "Initial d-axis and q-axis current (idq0)", "电流", "value", "[0 0]"),
    ("Initial mechanical position (theta_init)", "Initial mechanical position (theta_init)", "角度", "value", "0"),
    ("Initial mechanical speed (omega_init)", "Initial mechanical speed (omega_init)", "速度", "value", "0"),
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
    # Mechanical input configuration：选择量，按文档取值分支
    _v = _get(values, "Mechanical input configuration")
    if _v is None:
        parts.append("选择端口配置 = Torque")
    elif _same(_v, "Torque"):
        parts.append("选择端口配置 = Torque")
    elif _same(_v, "Speed"):
        parts.append("选择端口配置 = Speed")
    else:
        parts.append("选择端口配置 = " + _one(_v))
    # Simulation type：选择量，按文档取值分支
    _v = _get(values, "Simulation type")
    if _v is None:
        parts.append("选择仿真类型 = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("选择仿真类型 = Continuous")
    elif _same(_v, "Discrete"):
        parts.append("选择仿真类型 = Discrete")
    else:
        parts.append("选择仿真类型 = " + _one(_v))
    # Sample Time (Ts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time (Ts)")
    if _v in (None, ''):
        parts.append("离散积分的采样时间 = 0.001")
    else:
        parts.append("离散积分的采样时间 = " + _one(_v))
    # Number of pole pairs (P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs (P)")
    if _v in (None, ''):
        parts.append("极对数 = 4")
    else:
        parts.append("极对数 = " + _one(_v))
    # Stator resistance per phase (Rs)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance per phase (Rs)")
    if _v in (None, ''):
        parts.append("电阻 = .2")
    else:
        parts.append("电阻 = " + _one(_v))
    # Stator d-axis inductance (Ldq_)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (Ldq_)")
    if _v in (None, ''):
        parts.append("电感 = 3.752e-4")
    else:
        parts.append("电感 = " + _one(_v))
    # Permanent flux linkage constant (lambda_pm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent flux linkage constant (lambda_pm)")
    if _v in (None, ''):
        parts.append("磁链 = 0.1194")
    else:
        parts.append("磁链 = " + _one(_v))
    # Back-emf constant (Ke)：要填值或数据，取实例值或占位符
    _v = _get(values, "Back-emf constant (Ke)")
    if _v in (None, ''):
        parts.append("反电动势 = 159.9771")
    else:
        parts.append("反电动势 = " + _one(_v))
    # Torque constant (Kt)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque constant (Kt)")
    if _v in (None, ''):
        parts.append("转矩常数 = 1.323")
    else:
        parts.append("转矩常数 = " + _one(_v))
    # Physical inertia, viscous damping, static friction (mechanical)：要填值或数据，取实例值或占位符
    _v = _get(values, "Physical inertia, viscous damping, static friction (mechanical)")
    if _v in (None, ''):
        parts.append("惯量、阻尼、摩擦 = [0.002700,4.924e-4,0]")
    else:
        parts.append("惯量、阻尼、摩擦 = " + _one(_v))
    # Initial d-axis and q-axis current (idq0)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial d-axis and q-axis current (idq0)")
    if _v in (None, ''):
        parts.append("电流 = [0 0]")
    else:
        parts.append("电流 = " + _one(_v))
    # Initial mechanical position (theta_init)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mechanical position (theta_init)")
    if _v in (None, ''):
        parts.append("角度 = 0")
    else:
        parts.append("角度 = " + _one(_v))
    # Initial mechanical speed (omega_init)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mechanical speed (omega_init)")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))

