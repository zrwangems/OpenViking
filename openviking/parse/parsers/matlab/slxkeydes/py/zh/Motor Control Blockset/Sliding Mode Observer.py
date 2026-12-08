# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Sensorless Estimators/Sliding_Mode_Observer.md
"""块描述：Sliding Mode Observer（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sliding Mode Observer"
TITLE = "Sliding Mode Observer"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensorless Estimators/Sliding_Mode_Observer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算表贴式 PMSM 的电气位置和机械转速"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sliding Mode Observer 模块通过使用静止 αβ 参考系的 α 轴与 β 轴上的电压和电流值来计算 Surface Mount PMSM 的电气位置和机械转速。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V α", "input", "α 轴电压 标量"),
    ("V β", "input", "β 轴电压 标量"),
    ("I α", "input", "α 轴电流 标量"),
    ("I β", "input", "β 轴电流 标量"),
    ("Rst", "input", "重置模块 标量"),
    ("θ e", "output", "PMSM 的电气位置 标量"),
    ("⍵ m", "output", "PMSM 的机械转速 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input units", "输入单位", "模块输入的单位", "choice", "SI unit"),
    ("Discrete step size (s)", "离散步长(秒)", "采样时间，在此采样时间过后模块将再次执行", "value", "50e-6"),
    ("Stator resistance (ohm)", "定子电阻(欧姆)", "电阻", "value", "0.36"),
    ("Stator inductance (H)", "定子电感(H)", "电感", "value", "0.2e-3"),
    ("Maximum application speed (RPM)", "最大应用转速(RPM)", "支持的最大机械转速", "value", "6000"),
    ("Number of pole pairs", "极对数", "电机中可用的极对数", "value", "4"),
    ("Base voltage (V)", "基电压(V)", "对应于一个标幺的标称电压", "value", "13.8564"),
    ("Base current (A)", "基电流(A)", "对应于一个标幺的标称电流", "value", "21.4286"),
    ("Back-emf observer gain", "反电动势观测器增益", "反电动势的滑动模式观测器增益", "value", "0.9"),
    ("Current observer gain", "电流观测器增益", "电流的滑动模式观测器增益", "value", "0.50881"),
    ("Filter cut-off frequency (Hz)", "滤波器截止频率(Hz)", "内部滤波器的截止频率", "value", "1200"),
    ("Position unit", "位置单位", "位置输出的单位", "choice", "Radians"),
    ("Position data type", "位置数据类型", "位置输出的数据类型", "choice", "single"),
    ("Speed unit", "转速单位", "转速输出单位", "choice", "RPM"),
    ("Speed data type", "转速数据类型", "转速输出的数据类型", "choice", "single"),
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
    # 定子电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator inductance (H)")
    if _v in (None, ''):
        parts.append("电感 = 0.2e-3")
    else:
        parts.append("电感 = " + _one(_v))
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
    # 基电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的标称电压 = 13.8564")
    else:
        parts.append("对应于一个标幺的标称电压 = " + _one(_v))
    # 基电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("对应于一个标幺的标称电流 = 21.4286")
    else:
        parts.append("对应于一个标幺的标称电流 = " + _one(_v))
    # 反电动势观测器增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Back-emf observer gain")
    if _v in (None, ''):
        parts.append("反电动势的滑动模式观测器增益 = 0.9")
    else:
        parts.append("反电动势的滑动模式观测器增益 = " + _one(_v))
    # 电流观测器增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Current observer gain")
    if _v in (None, ''):
        parts.append("电流的滑动模式观测器增益 = 0.50881")
    else:
        parts.append("电流的滑动模式观测器增益 = " + _one(_v))
    # 滤波器截止频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter cut-off frequency (Hz)")
    if _v in (None, ''):
        parts.append("内部滤波器的截止频率 = 1200")
    else:
        parts.append("内部滤波器的截止频率 = " + _one(_v))
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("位置输出的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("位置输出的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("位置输出的单位 = 度")
    elif _same(_v, "Per unit"):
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
        parts.append("转速输出单位 = RPM")
    elif _same(_v, "RPM"):
        parts.append("转速输出单位 = RPM")
    elif _same(_v, "Degrees/sec"):
        parts.append("转速输出单位 = 度/秒")
    elif _same(_v, "Radians/sec"):
        parts.append("转速输出单位 = 弧度/秒")
    elif _same(_v, "Per unit"):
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

