# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Electrical Systems/Motors/BLDC.md
"""块描述：BLDC（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "BLDC"
TITLE = "BLDC"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Electrical Systems/Motors/BLDC.md",
    "Simscape/Electrical/Electromechanical/Permanent Magnet/BLDC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "具有梯形磁通分布的三相无刷 DC 电机"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "BLDC 模块实现三相无刷 DC (BLDC) 电机，其梯形反电动势在电相位差为 120 度的位置范围内保持恒定。该模块使用三相输入电压来调节各相电流，从而控制电机转矩或转速。 默认情况下，该模块将仿真类型参数设置为连续以便在仿真期间使用连续采样时间。如果您要将模块用于定步长仿真，请将参数设置为离散。然后指定采样时间(秒)参数。 此图显示具有单个极对的电机。 永磁体产生的电机磁场会随着电机角度的变化而产生梯形磁通变化率。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("LdTrq", "input", "电机上的负载转矩 scalar"),
    ("Spd", "input", "电机轴转速 scalar"),
    ("PhaseVolt", "input", "定子端电压 1 × 3 数组"),
    ("Info", "output", "总线信号 总线"),
    ("PhaseCurr", "output", "a、b、c 相电流 1×3 数组"),
    ("MtrTrq", "output", "电机转矩 标量"),
    ("MtrSpd", "output", "电机转速 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mechanical input configuration", "机械输入配置", "选择端口配置", "choice", "Torque"),
    ("Simulation type", "仿真类型", "选择仿真类型", "choice", "Continuous"),
    ("Sample time (s)", "采样时间(秒)", "离散积分的采样时间", "value", "25e-6"),
    ("Number of pole pairs", "极对数", "电机的极对", "value", "4"),
    ("Stator resistance per phase (Ohm)", "每相定子电阻(欧姆)", "每相位中的定子电阻", "value", "0.36"),
    ("Stator d-axis inductance (H)", "定子 d 轴电感(H)", "d 轴上的定子电感", "value", "2e-4"),
    ("Stator q-axis inductance (H)", "定子 q 轴电感(H)", "q 轴上的定子电感", "value", "2e-4"),
    ("Permanent flux linkage constant (Wb)", "永磁链常量(Wb)", "磁链常量", "value", "0.0064"),
    ("Inertia (kgm^2)", "惯量(kgm^2)", "转子惯量", "value", "7.0616e-06"),
    ("Viscous damping (Nm/rad/s)", "粘性阻尼(Nm/rad/s)", "粘性阻尼", "value", "2.6369e-06"),
    ("Static friction (Nm)", "静态摩擦(Nm)", "静态摩擦", "value", "0"),
    ("Initial d-axis current (A)", "d 轴初始电流(A)", "d' 轴上的初始电流", "value", "0"),
    ("Initial q-axis current (A)", "q 轴初始电流(A)", "q' 轴上的初始电流", "value", "0"),
    ("Initial rotor mechanical position (rad)", "转子的初始机械位置(rad)", "转子的初始机械位置", "value", "0"),
    ("Initial rotor mechanical speed (rad/s)", "转子的初始机械转速(rad/s)", "转子的初始机械转速", "value", "0"),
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
    # 机械输入配置：选择量，按文档取值分支
    _v = _get(values, "Mechanical input configuration")
    if _v is None:
        parts.append("选择端口配置 = 转矩")
    elif _same(_v, "Torque"):
        parts.append("选择端口配置 = 转矩")
    elif _same(_v, "Speed"):
        parts.append("选择端口配置 = 转速")
    else:
        parts.append("选择端口配置 = " + _one(_v))
    # 仿真类型：选择量，按文档取值分支
    _v = _get(values, "Simulation type")
    if _v is None:
        parts.append("选择仿真类型 = 连续")
    elif _same(_v, "Continuous"):
        parts.append("选择仿真类型 = 连续")
    elif _same(_v, "Discrete"):
        parts.append("选择仿真类型 = 离散")
    else:
        parts.append("选择仿真类型 = " + _one(_v))
    # 采样时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("离散积分的采样时间 = 25e-6")
    else:
        parts.append("离散积分的采样时间 = " + _one(_v))
    # 极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("电机的极对 = 4")
    else:
        parts.append("电机的极对 = " + _one(_v))
    # 每相定子电阻(欧姆)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance per phase (Ohm)")
    if _v in (None, ''):
        parts.append("每相位中的定子电阻 = 0.36")
    else:
        parts.append("每相位中的定子电阻 = " + _one(_v))
    # 定子 d 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("d 轴上的定子电感 = 2e-4")
    else:
        parts.append("d 轴上的定子电感 = " + _one(_v))
    # 定子 q 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("q 轴上的定子电感 = 2e-4")
    else:
        parts.append("q 轴上的定子电感 = " + _one(_v))
    # 永磁链常量(Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent flux linkage constant (Wb)")
    if _v in (None, ''):
        parts.append("磁链常量 = 0.0064")
    else:
        parts.append("磁链常量 = " + _one(_v))
    # 惯量(kgm^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia (kgm^2)")
    if _v in (None, ''):
        parts.append("转子惯量 = 7.0616e-06")
    else:
        parts.append("转子惯量 = " + _one(_v))
    # 粘性阻尼(Nm/rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Viscous damping (Nm/rad/s)")
    if _v in (None, ''):
        parts.append("粘性阻尼 = 2.6369e-06")
    else:
        parts.append("粘性阻尼 = " + _one(_v))
    # 静态摩擦(Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction (Nm)")
    if _v in (None, ''):
        parts.append("静态摩擦 = 0")
    else:
        parts.append("静态摩擦 = " + _one(_v))
    # d 轴初始电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial d-axis current (A)")
    if _v in (None, ''):
        parts.append("d' 轴上的初始电流 = 0")
    else:
        parts.append("d' 轴上的初始电流 = " + _one(_v))
    # q 轴初始电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial q-axis current (A)")
    if _v in (None, ''):
        parts.append("q' 轴上的初始电流 = 0")
    else:
        parts.append("q' 轴上的初始电流 = " + _one(_v))
    # 转子的初始机械位置(rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotor mechanical position (rad)")
    if _v in (None, ''):
        parts.append("转子的初始机械位置 = 0")
    else:
        parts.append("转子的初始机械位置 = " + _one(_v))
    # 转子的初始机械转速(rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotor mechanical speed (rad/s)")
    if _v in (None, ''):
        parts.append("转子的初始机械转速 = 0")
    else:
        parts.append("转子的初始机械转速 = " + _one(_v))

