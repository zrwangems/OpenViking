# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Sensorless Estimators/Extended_EMF_Observer.md
"""块描述：Extended EMF Observer（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Extended EMF Observer"
TITLE = "Extended EMF Observer"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensorless Estimators/Extended_EMF_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算永磁同步电机 (PMSM) 的电气位置和机械转速"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Extended EMF Observer 模块会计算电气位置 θe（或 sin θe 和 cos θe），此外还根据静止 αβ 参考系中测得的电压和电流计算 PMSM 的机械转速。 该模块包括线性扩展电动势状态观测器，用于估计扩展反电动势。它使用低通滤波器来去除估计的反电动势值中的任何噪声。此外，该模块还包括一个基于转速前馈的正交锁相环 (PLL)，用作转速观测器。转速观测器使用计算出的扩展反电动势来确定电机转速。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V α", "input", "α 轴电压 标量"),
    ("V β", "input", "β 轴电压 标量"),
    ("I α", "input", "α 轴电流 标量"),
    ("I β", "input", "β 轴电流 标量"),
    ("Rst", "input", "重置模块 标量"),
    ("ParameterBus", "input", "扩展 EMF 观测器的计算参数 总线"),
    ("θ e", "output", "PMSM 的电气位置 标量"),
    ("Sin θ e", "output", "PMSM 电气位置的正弦值 标量"),
    ("Cos θ e", "output", "PMSM 的电气位置的余弦值 标量"),
    ("⍵ m", "output", "PMSM 的机械转速 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use input port for computed parameters (run-time motor swap)", "使用输入端口提供计算参数(运行时电机更换)", "启用输入端口以接受计算参数的选项", "toggle", "off"),
    ("Input units", "输入单位", "模块输入的单位", "choice", "SI unit"),
    ("Position output", "位置输出", "位置输出的类型", "choice", "Electrical position"),
    ("Discrete step size (s)", "离散步长(秒)", "采样时间，在此采样时间过后模块将再次执行", "value", "50e-6"),
    ("Stator resistance (ohm)", "定子电阻(欧姆)", "电阻", "value", "0.36"),
    ("Stator d-axis inductance (H)", "定子 d 轴电感(H)", "D 轴电感", "value", "0.2e-3"),
    ("Maximum application speed (RPM)", "最大应用转速(RPM)", "支持的最大机械转速", "value", "6000"),
    ("Number of pole pairs", "极对数", "电机中可用的极对数", "value", "4"),
    ("Maximum voltage (V)", "最大电压(V)", "对应于一个标幺的标称电压", "value", "13.8564"),
    ("Maximum current (A)", "最大电流(A)", "对应于一个标幺的标称电流", "value", "21.4286"),
    ("EEMF observer gain", "EEMF 观测器增益", "扩展电动势观测器增益", "value", "EMF observer gain 10"),
    ("EEMF filter cutoff frequency (Hz)", "EEMF 滤波器截止频率(Hz)", "EEMF 滤波器的截止频率", "value", "EEMF filter 7500"),
    ("Proportional (P)", "比例(P)", "转速观测器的比例增益", "value", "250"),
    ("Integral (I)", "积分(I)", "转速观测器的积分增益", "value", "200000"),
    ("Number of data points for sine-cosine lookup table", "正弦-余弦查找表的数据点数", "用于转速计算的数据点数", "value", "1024"),
    ("Speed filter cutoff frequency (Hz)", "转速滤波器截止频率(Hz)", "转速滤波器的截止频率", "value", "15"),
    ("Position unit", "位置单位", "位置输出的单位", "choice", "Degrees"),
    ("Position data type", "位置数据类型", "位置输出的数据类型", "choice", "single"),
    ("Speed unit", "转速单位", "转速输出单位", "choice", "Degrees/sec"),
    ("Speed data type", "转速数据类型", "转速输出的数据类型", "choice", "single"),
    ("Table data type", "表数据类型", "表的数据类型", "choice", "single"),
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
    # 使用输入端口提供计算参数(运行时电机更换)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("启用输入端口以接受计算参数的选项 = 关")
    elif _on(_v):
        parts.append("启用输入端口以接受计算参数的选项 = 开")
    else:
        parts.append("启用输入端口以接受计算参数的选项 = 关")
    # 输入单位：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("模块输入的单位 = SI 单位")
    elif _same(_v, "SI unit"):
        parts.append("模块输入的单位 = SI 单位")
    elif _same(_v, "Per-unit"):
        parts.append("模块输入的单位 = 标幺")
    else:
        parts.append("模块输入的单位 = " + _one(_v))
    # 位置输出：选择量，按文档取值分支
    _v = _get(values, "Position output")
    if _v is None:
        parts.append("位置输出的类型 = 电气位置")
    elif _same(_v, "Electrical position"):
        parts.append("位置输出的类型 = 电气位置")
    elif _same(_v, "Sine and Cosine electrical position"):
        parts.append("位置输出的类型 = 正弦和余弦电气位置")
    else:
        parts.append("位置输出的类型 = " + _one(_v))
    # 离散步长(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("采样时间，在此采样时间过后模块将再次执行 = 50e-6")
    else:
        parts.append("采样时间，在此采样时间过后模块将再次执行 = " + _one(_v))
    # 定子电阻(欧姆)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (ohm)")
    if _v in (None, ''):
        parts.append("电阻 = 0.36")
    else:
        parts.append("电阻 = " + _one(_v))
    # 定子 d 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("D 轴电感 = 0.2e-3")
    else:
        parts.append("D 轴电感 = " + _one(_v))
    # 最大应用转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application speed (RPM)")
    if _v in (None, ''):
        parts.append("支持的最大机械转速 = 6000")
    else:
        parts.append("支持的最大机械转速 = " + _one(_v))
    # 极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("电机中可用的极对数 = 4")
    else:
        parts.append("电机中可用的极对数 = " + _one(_v))
    # 最大电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum voltage (V)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的标称电压 = 13.8564")
    else:
        parts.append("对应于一个标幺的标称电压 = " + _one(_v))
    # 最大电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current (A)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的标称电流 = 21.4286")
    else:
        parts.append("对应于一个标幺的标称电流 = " + _one(_v))
    # EEMF 观测器增益：要填值或数据，取实例值或占位符
    _v = _get(values, "EEMF observer gain")
    if _v in (None, ''):
        parts.append("扩展电动势观测器增益 = 10")
    else:
        parts.append("扩展电动势观测器增益 = " + _one(_v))
    # EEMF 滤波器截止频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "EEMF filter cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("EEMF 滤波器的截止频率 = 7500")
    else:
        parts.append("EEMF 滤波器的截止频率 = " + _one(_v))
    # 比例(P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional (P)")
    if _v in (None, ''):
        parts.append("转速观测器的比例增益 = 250")
    else:
        parts.append("转速观测器的比例增益 = " + _one(_v))
    # 积分(I)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I)")
    if _v in (None, ''):
        parts.append("转速观测器的积分增益 = 200000")
    else:
        parts.append("转速观测器的积分增益 = " + _one(_v))
    # 正弦-余弦查找表的数据点数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points for sine-cosine lookup table")
    if _v in (None, ''):
        parts.append("用于转速计算的数据点数 = 1024")
    else:
        parts.append("用于转速计算的数据点数 = " + _one(_v))
    # 转速滤波器截止频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed filter cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("转速滤波器的截止频率 = 15")
    else:
        parts.append("转速滤波器的截止频率 = " + _one(_v))
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("位置输出的单位 = 度")
    elif _same(_v, "Degrees"):
        parts.append("位置输出的单位 = 度")
    elif _same(_v, "Radians"):
        parts.append("位置输出的单位 = 弧度")
    elif _same(_v, "Per-unit"):
        parts.append("位置输出的单位 = 标幺")
    else:
        parts.append("位置输出的单位 = " + _one(_v))
    # 位置数据类型：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("位置输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("位置输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("位置输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("位置输出的数据类型 = 定点")
    else:
        parts.append("位置输出的数据类型 = " + _one(_v))
    # 转速单位：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("转速输出单位 = 度/秒")
    elif _same(_v, "Degrees/sec"):
        parts.append("转速输出单位 = 度/秒")
    elif _same(_v, "Radians/sec"):
        parts.append("转速输出单位 = 弧度/秒")
    elif _same(_v, "RPM"):
        parts.append("转速输出单位 = RPM")
    elif _same(_v, "Per-unit"):
        parts.append("转速输出单位 = 标幺")
    else:
        parts.append("转速输出单位 = " + _one(_v))
    # 转速数据类型：选择量，按文档取值分支
    _v = _get(values, "Speed data type")
    if _v is None:
        parts.append("转速输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("转速输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("转速输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("转速输出的数据类型 = 定点")
    else:
        parts.append("转速输出的数据类型 = " + _one(_v))
    # 表数据类型：选择量，按文档取值分支
    _v = _get(values, "Table data type")
    if _v is None:
        parts.append("表的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("表的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("表的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("表的数据类型 = 定点")
    else:
        parts.append("表的数据类型 = " + _one(_v))

