# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Sensor Decoders/Resolver_Decoder.md
"""块描述：Resolver Decoder Phase1（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Resolver Decoder Phase1"
TITLE = "Resolver Decoder"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensor Decoders/Resolver_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算电机机械位置和转速以及电机电气位置的正弦和余弦值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Resolver Decoder 模块为连接到电机轴的旋转变压器计算以下内容： 电机的机械角位置、电机的电角位置的正弦和余弦值、电机的机械转速。 旋转变压器使用初级激励输入信号生成调制的二次正弦和余弦波形，然后由 ADC 进行采样。旋转变压器利用一个绕组到两个绕组的变换。正弦和余弦调制发生在二次绕组中，这是因为这些绕组的设计和构造将它们放置在相隔 90 度的位置。 有关该模块使用的算法的更多详细信息，请参阅。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V Sin", "input", "采样的二次正弦信号 矢量"),
    ("V Cos", "input", "采样的二次余弦信号 矢量"),
    ("Reset", "input", "重置 PLL 标量"),
    ("θ m", "output", "电机机械位置 标量"),
    ("sinθ e", "output", "电机位置的正弦 标量"),
    ("cosθ e", "output", "电机位置的余弦 标量"),
    ("ω m", "output", "电机机械转速 标量"),
    ("PLL En", "output", "PLL 状态 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Computation method", "计算方法", "模块使用的计算方法", "choice", "Arithmetic"),
    ("Block Output", "模块输出", "模块的输出", "choice", "Mechanical position"),
    ("Number of pole-pairs for resolver", "旋转变压器的极对数", "旋转变压器极对计数", "value", "1"),
    ("Type of excitation method", "激励方法的类型", "旋转变压器激励方法", "choice", "Excitation"),
    ("Enable input normalization", "启用输入归一化", "使模块能够归一化输入", "toggle", "off"),
    ("Discrete step size (s)", "离散步长(秒)", "采样时间，在此采样时间过后模块将再次执行", "value", "50e-6"),
    ("Number of pole-pairs for motor", "电机的极对数", "电机极对计数", "value", "3"),
    ("Position offset (mechanical radians)", "位置偏移量(机械弧度)", "旋转变压器机械位置偏移量（以弧度为单位）", "value", "(in radians) 0"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "choice", "Zero"),
    ("Phase delay (electrical radians)", "相位延迟(电弧度)", "输入信号的相位延迟", "value", "0.1746"),
    ("Number of samples per excitation cycle", "每个激励周期的采样数", "输入信号每个周期的采样数", "value", "16"),
    ("Maximum application frequency (Hz)", "最大应用频率(Hz)", "最大应用输入频率", "value", "7500"),
    ("Speed filter cutoff frequency (Hz)", "转速滤波器截止频率(Hz)", "低通滤波器的截止频率", "value", "10"),
    ("Number of data points for lookup table", "查找表的数据点数", "查找表数组的大小", "value", "1024"),
    ("Proportional (P)", "比例(P)", "控制器的比例增益", "value", "942.4778"),
    ("Integral (I)", "积分(I)", "控制器的积分增益", "value", "222066.099"),
    ("Error threshold (Hz)", "误差阈值(Hz)", "PLL 误差阈值", "value", "2e-2"),
    ("Position unit", "位置单位", "位置输出的单位", "choice", "Radians"),
    ("Position data type", "位置数据类型", "角位置输出的数据类型", "choice", "single"),
    ("Table data type", "表数据类型", "正弦-余弦查找表的数据类型", "choice", "single"),
    ("Speed unit", "转速单位", "转速输出单位", "choice", "Degrees/Sec"),
    ("Speed data type", "转速数据类型", "角速度输出的数据类型", "choice", "single"),
    ("Base speed (RPM)", "基转速(RPM)", "电机的基转速", "value", "(RPM) 2000"),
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
    # 计算方法：选择量，按文档取值分支
    _v = _get(values, "Computation method")
    if _v is None:
        parts.append("模块使用的计算方法 = 算术")
    elif _same(_v, "Arithmetic"):
        parts.append("模块使用的计算方法 = 算术")
    elif _same(_v, "PLL"):
        parts.append("模块使用的计算方法 = PLL")
    else:
        parts.append("模块使用的计算方法 = " + _one(_v))
    # 模块输出：选择量，按文档取值分支
    _v = _get(values, "Block Output")
    if _v is None:
        parts.append("模块的输出 = 机械位置")
    elif _same(_v, "Mechanical position"):
        parts.append("模块的输出 = 机械位置")
    elif _same(_v, "Sine and Cosine electrical position"):
        parts.append("模块的输出 = 正弦和余弦电气位置")
    elif _same(_v, "Mechanical speed"):
        parts.append("模块的输出 = 机械转速")
    else:
        parts.append("模块的输出 = " + _one(_v))
    # 旋转变压器的极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole-pairs for resolver")
    if _v in (None, ''):
        parts.append("旋转变压器极对计数 = 1")
    else:
        parts.append("旋转变压器极对计数 = " + _one(_v))
    # 激励方法的类型：选择量，按文档取值分支
    _v = _get(values, "Type of excitation method")
    if _v is None:
        parts.append("旋转变压器激励方法 = 正弦激励")
    elif _same(_v, "Excitation"):
        parts.append("旋转变压器激励方法 = 正弦激励")
    elif _same(_v, "Square Pulse Excitation"):
        parts.append("旋转变压器激励方法 = 方波脉冲激励")
    else:
        parts.append("旋转变压器激励方法 = " + _one(_v))
    # 启用输入归一化：开关量，if/else 分支
    _v = _get(values, "Enable input normalization")
    if _v is None:
        parts.append("使模块能够归一化输入 = 关")
    elif _on(_v):
        parts.append("使模块能够归一化输入 = 开")
    else:
        parts.append("使模块能够归一化输入 = 关")
    # 离散步长(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("采样时间，在此采样时间过后模块将再次执行 = 50e-6")
    else:
        parts.append("采样时间，在此采样时间过后模块将再次执行 = " + _one(_v))
    # 电机的极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole-pairs for motor")
    if _v in (None, ''):
        parts.append("电机极对计数 = 3")
    else:
        parts.append("电机极对计数 = " + _one(_v))
    # 位置偏移量(机械弧度)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position offset (mechanical radians)")
    if _v in (None, ''):
        parts.append("旋转变压器机械位置偏移量（以弧度为单位） = 0")
    else:
        parts.append("旋转变压器机械位置偏移量（以弧度为单位） = " + _one(_v))
    # 整数舍入模式：选择量，按文档取值分支
    _v = _get(values, "Integer rounding mode")
    if _v is None:
        parts.append("定点运算的舍入模式 = 零")
    elif _same(_v, "Zero"):
        parts.append("定点运算的舍入模式 = 零")
    elif _same(_v, "Simplest"):
        parts.append("定点运算的舍入模式 = 最简")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # 相位延迟(电弧度)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase delay (electrical radians)")
    if _v in (None, ''):
        parts.append("输入信号的相位延迟 = 0.1746")
    else:
        parts.append("输入信号的相位延迟 = " + _one(_v))
    # 每个激励周期的采样数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples per excitation cycle")
    if _v in (None, ''):
        parts.append("输入信号每个周期的采样数 = 16")
    else:
        parts.append("输入信号每个周期的采样数 = " + _one(_v))
    # 最大应用频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application frequency (Hz)")
    if _v in (None, ''):
        parts.append("最大应用输入频率 = 7500")
    else:
        parts.append("最大应用输入频率 = " + _one(_v))
    # 转速滤波器截止频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed filter cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("低通滤波器的截止频率 = 10")
    else:
        parts.append("低通滤波器的截止频率 = " + _one(_v))
    # 查找表的数据点数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points for lookup table")
    if _v in (None, ''):
        parts.append("查找表数组的大小 = 1024")
    else:
        parts.append("查找表数组的大小 = " + _one(_v))
    # 比例(P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional (P)")
    if _v in (None, ''):
        parts.append("控制器的比例增益 = 942.4778")
    else:
        parts.append("控制器的比例增益 = " + _one(_v))
    # 积分(I)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I)")
    if _v in (None, ''):
        parts.append("控制器的积分增益 = 222066.099")
    else:
        parts.append("控制器的积分增益 = " + _one(_v))
    # 误差阈值(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error threshold (Hz)")
    if _v in (None, ''):
        parts.append("PLL 误差阈值 = 2e-2")
    else:
        parts.append("PLL 误差阈值 = " + _one(_v))
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("位置输出的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("位置输出的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("位置输出的单位 = 度")
    elif _same(_v, "Per-unit"):
        parts.append("位置输出的单位 = 标幺")
    else:
        parts.append("位置输出的单位 = " + _one(_v))
    # 位置数据类型：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("角位置输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("角位置输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("角位置输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("角位置输出的数据类型 = 定点")
    else:
        parts.append("角位置输出的数据类型 = " + _one(_v))
    # 表数据类型：选择量，按文档取值分支
    _v = _get(values, "Table data type")
    if _v is None:
        parts.append("正弦-余弦查找表的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("正弦-余弦查找表的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("正弦-余弦查找表的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("正弦-余弦查找表的数据类型 = 定点")
    else:
        parts.append("正弦-余弦查找表的数据类型 = " + _one(_v))
    # 转速单位：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("转速输出单位 = 度/秒")
    elif _same(_v, "Degrees/Sec"):
        parts.append("转速输出单位 = 度/秒")
    elif _same(_v, "Radians/Sec"):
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
        parts.append("角速度输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("角速度输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("角速度输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("角速度输出的数据类型 = 定点")
    else:
        parts.append("角速度输出的数据类型 = " + _one(_v))
    # 基转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base speed (RPM)")
    if _v in (None, ''):
        parts.append("电机的基转速 = (RPM) 2000")
    else:
        parts.append("电机的基转速 = " + _one(_v))

