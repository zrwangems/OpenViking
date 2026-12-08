# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Sensorless Estimators/Flux_Observer.md
"""块描述：Flux Observer（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Flux Observer"
TITLE = "Flux Observer"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Sensorless Estimators/Flux_Observer.md",
    "Motor Control Blockset/Sensorless Estimators/Flux_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算转子的电气位置、磁通量和电转矩"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Flux Observer 模块使用静止 αβ 参考系中沿 α- 轴和 β 轴的标幺单位电压和电流值，计算表贴式永磁同步电机 (SPMSM) 或感应电机的电气位置、磁通量和电转矩。 该模块还接受 16 位定点数据类型输入。为了对 16 位定点数据类型信号执行数学运算，该模块使用优化的方程实现来保持最佳精度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V α", "input", "α 轴电压 标量"),
    ("V β", "input", "β 轴电压 标量"),
    ("I α", "input", "α 轴电流 标量"),
    ("I β", "input", "β 轴电流 标量"),
    ("Rst", "input", "重置模块 标量"),
    ("ParameterBus", "input", "磁通观测器的计算参数 总线"),
    ("θ e", "output", "电机的电气位置 标量"),
    ("Ψ", "output", "电机的转子磁通 标量"),
    ("T e", "output", "电机的电转矩 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor selection", "电机选择", "电机类型", "choice", "PMSM"),
    ("Support 16-bit fixedpoint datatype", "支持 16 位定点数据类型", "支持 16 位定点数据类型", "toggle", "off"),
    ("Input unit", "输入单位", "电压和电流输入的单位", "choice", "SI unit"),
    ("Base voltage (V)", "基电压(V)", "对应于一个标幺的标称电压", "value", "13.86"),
    ("Base current (A)", "基电流(A)", "对应于一个标幺的标称电流", "value", "19.3"),
    ("Block output", "模块输出", "模块输出选项", "choice", "Position"),
    ("Pole pairs", "极对", "电机中可用的极对数", "value", "4"),
    ("Stator resistance (ohm)", "定子电阻(欧姆)", "定子绕组电阻", "value", "0.36"),
    ("Stator d-axis inductance (H)", "定子 d 轴电感(H)", "沿 d 轴的定子绕组电感", "value", "0.2e-3"),
    ("Stator leakage inductance (H)", "定子泄漏电感(H)", "定子绕组的泄漏电感", "value", "0.0068"),
    ("Rotor leakage inductance (H)", "转子泄漏电感(H)", "转子绕组的漏感", "value", "0.0068"),
    ("Magnetizing inductance (H)", "磁化电感(H)", "感应电机的磁化电感", "value", "0.0300"),
    ("Cutoff frequency (Hz)", "截止频率(Hz)", "内部高通滤波器的截止频率", "value", "3.1863"),
    ("Discrete step size (s)", "离散步长(秒)", "连续模块执行之间的间隔", "value", "50e-6"),
    ("Use input port for computed parameters (run-time motor swap)", "使用输入端口提供计算参数(运行时电机更换)", "启用输入端口以接受计算参数的选项", "toggle", "off"),
    ("Position unit", "位置单位", "电气位置输出的单位", "choice", "Radians"),
    ("Position datatype", "位置数据类型", "电气位置输出的数据类型", "choice", "single"),
    ("Flux unit", "通量单位", "磁通量输出的单位", "choice", "Weber"),
    ("Per unit flux (Wb)", "标幺通量(Wb)", "对应于一个标幺的通量", "value", "0.1"),
    ("Flux datatype", "通量数据类型", "磁通量输出的数据类型", "choice", "single"),
    ("Torque unit", "转矩单位", "电转矩输出的单位", "choice", "Nm"),
    ("Per unit torque (Nm)", "标幺转矩(Nm)", "对应于一个标幺的转矩", "value", "100"),
    ("Torque datatype", "转矩数据类型", "电转矩输出的数据类型", "choice", "single"),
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
    # 电机选择：选择量，按文档取值分支
    _v = _get(values, "Motor selection")
    if _v is None:
        parts.append("电机类型 = PMSM")
    elif _same(_v, "PMSM"):
        parts.append("电机类型 = PMSM")
    elif _same(_v, "ACIM"):
        parts.append("电机类型 = ACIM")
    else:
        parts.append("电机类型 = " + _one(_v))
    # 支持 16 位定点数据类型：开关量，if/else 分支
    _v = _get(values, "Support 16-bit fixedpoint datatype")
    if _v is None:
        parts.append("支持 16 位定点数据类型 = 关")
    elif _on(_v):
        parts.append("支持 16 位定点数据类型 = 开")
    else:
        parts.append("支持 16 位定点数据类型 = 关")
    # 输入单位：选择量，按文档取值分支
    _v = _get(values, "Input unit")
    if _v is None:
        parts.append("电压和电流输入的单位 = SI 单位")
    elif _same(_v, "SI unit"):
        parts.append("电压和电流输入的单位 = SI 单位")
    elif _same(_v, "Per-unit"):
        parts.append("电压和电流输入的单位 = 标幺")
    else:
        parts.append("电压和电流输入的单位 = " + _one(_v))
    # 基电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的标称电压 = 13.86")
    else:
        parts.append("对应于一个标幺的标称电压 = " + _one(_v))
    # 基电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的标称电流 = 19.3")
    else:
        parts.append("对应于一个标幺的标称电流 = " + _one(_v))
    # 模块输出：选择量，按文档取值分支
    _v = _get(values, "Block output")
    if _v is None:
        parts.append("模块输出选项 = 位置")
    elif _same(_v, "Position"):
        parts.append("模块输出选项 = 位置")
    elif _same(_v, "Flux"):
        parts.append("模块输出选项 = 磁通")
    elif _same(_v, "Torque"):
        parts.append("模块输出选项 = 转矩")
    else:
        parts.append("模块输出选项 = " + _one(_v))
    # 极对：要填值或数据，取实例值或占位符
    _v = _get(values, "Pole pairs")
    if _v in (None, ''):
        parts.append("电机中可用的极对数 = 4")
    else:
        parts.append("电机中可用的极对数 = " + _one(_v))
    # 定子电阻(欧姆)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (ohm)")
    if _v in (None, ''):
        parts.append("定子绕组电阻 = 0.36")
    else:
        parts.append("定子绕组电阻 = " + _one(_v))
    # 定子 d 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("沿 d 轴的定子绕组电感 = 0.2e-3")
    else:
        parts.append("沿 d 轴的定子绕组电感 = " + _one(_v))
    # 定子泄漏电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator leakage inductance (H)")
    if _v in (None, ''):
        parts.append("定子绕组的泄漏电感 = 0.0068")
    else:
        parts.append("定子绕组的泄漏电感 = " + _one(_v))
    # 转子泄漏电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor leakage inductance (H)")
    if _v in (None, ''):
        parts.append("转子绕组的漏感 = 0.0068")
    else:
        parts.append("转子绕组的漏感 = " + _one(_v))
    # 磁化电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing inductance (H)")
    if _v in (None, ''):
        parts.append("感应电机的磁化电感 = 0.0300")
    else:
        parts.append("感应电机的磁化电感 = " + _one(_v))
    # 截止频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("内部高通滤波器的截止频率 = 3.1863")
    else:
        parts.append("内部高通滤波器的截止频率 = " + _one(_v))
    # 离散步长(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("连续模块执行之间的间隔 = 50e-6")
    else:
        parts.append("连续模块执行之间的间隔 = " + _one(_v))
    # 使用输入端口提供计算参数(运行时电机更换)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("启用输入端口以接受计算参数的选项 = 关")
    elif _on(_v):
        parts.append("启用输入端口以接受计算参数的选项 = 开")
    else:
        parts.append("启用输入端口以接受计算参数的选项 = 关")
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("电气位置输出的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("电气位置输出的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("电气位置输出的单位 = 度")
    elif _same(_v, "Per-unit"):
        parts.append("电气位置输出的单位 = 标幺")
    else:
        parts.append("电气位置输出的单位 = " + _one(_v))
    # 位置数据类型：选择量，按文档取值分支
    _v = _get(values, "Position datatype")
    if _v is None:
        parts.append("电气位置输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("电气位置输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("电气位置输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("电气位置输出的数据类型 = 定点")
    else:
        parts.append("电气位置输出的数据类型 = " + _one(_v))
    # 通量单位：选择量，按文档取值分支
    _v = _get(values, "Flux unit")
    if _v is None:
        parts.append("磁通量输出的单位 = 韦伯")
    elif _same(_v, "Weber"):
        parts.append("磁通量输出的单位 = 韦伯")
    elif _same(_v, "Per-unit"):
        parts.append("磁通量输出的单位 = 标幺")
    else:
        parts.append("磁通量输出的单位 = " + _one(_v))
    # 标幺通量(Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit flux (Wb)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的通量 = 0.1")
    else:
        parts.append("对应于一个标幺的通量 = " + _one(_v))
    # 通量数据类型：选择量，按文档取值分支
    _v = _get(values, "Flux datatype")
    if _v is None:
        parts.append("磁通量输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("磁通量输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("磁通量输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("磁通量输出的数据类型 = 定点")
    else:
        parts.append("磁通量输出的数据类型 = " + _one(_v))
    # 转矩单位：选择量，按文档取值分支
    _v = _get(values, "Torque unit")
    if _v is None:
        parts.append("电转矩输出的单位 = Nm")
    elif _same(_v, "Nm"):
        parts.append("电转矩输出的单位 = Nm")
    elif _same(_v, "Per-unit"):
        parts.append("电转矩输出的单位 = 标幺")
    else:
        parts.append("电转矩输出的单位 = " + _one(_v))
    # 标幺转矩(Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit torque (Nm)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的转矩 = 100")
    else:
        parts.append("对应于一个标幺的转矩 = " + _one(_v))
    # 转矩数据类型：选择量，按文档取值分支
    _v = _get(values, "Torque datatype")
    if _v is None:
        parts.append("电转矩输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("电转矩输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("电转矩输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("电转矩输出的数据类型 = 定点")
    else:
        parts.append("电转矩输出的数据类型 = " + _one(_v))

