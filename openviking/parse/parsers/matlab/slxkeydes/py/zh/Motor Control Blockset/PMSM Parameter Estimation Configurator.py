# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Parameter Estimation/PMSM Parameter Estimation/Parameter_Estimation_Configurator.md
"""块描述：PMSM Parameter Estimation Configurator（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PMSM Parameter Estimation Configurator"
TITLE = "Parameter Estimation Configurator"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Parameter Estimation/PMSM Parameter Estimation/Parameter_Estimation_Configurator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为 PMSM 参数估计生成配置元素"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PMSM Parameter Estimation Configurator 模块生成以下配置元素，用于估计永磁同步电机 (PMSM) 的参数： 电机和逆变器硬件元素、用于估计电机电阻 (Rs) 的元素、用于估计电机电感（Ld 和 Lq）的元素、用于估计反电动势常量 (Ke)、电机惯量 (J) 和摩擦常量 (B) 的元素。 该模块使用参数设置来生成包含配置元素的输出总线。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Config", "output", "总线信号 总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of pole pairs", "极对数", "电机极对数", "value", "4"),
    ("Rated speed (RPM)", "额定转速(RPM)", "电机额定转速", "value", "4000"),
    ("Rated motor current (A)", "额定电机电流(A)", "电机额定电流", "value", "7"),
    ("Maximum inverter current (A)", "最大逆变器电流(A)", "最大可测量电流", "value", "21"),
    ("Board resistance (ohm)", "板电阻(欧姆)", "逆变器电桥电阻", "value", "0.0043"),
    ("Current sense gain (A/ADC Count)", "电流感测增益(A/ADC 计数)", "每个", "value", "ADC count 0.0105"),
    ("Voltage sense gain (V/ADC Count)", "电压感测增益(V/ADC 计数)", "每个", "value", "ADC count 0.0098"),
    ("Maximum frequency (Hz)", "最高频率(Hz)", "频率扫描的最大注入频率", "value", "1000"),
    ("Minimum frequency (Hz)", "最低频率(Hz)", "频率扫描的最小注入频率", "value", "400"),
    ("Step for frequency sweep (Hz)", "频率扫描步长(Hz)", "频率扫描的步长", "value", "100"),
    ("Frequency step size for estimation (Hz)", "估计时所用频率步长(Hz)", "L d 和", "value", "L q estimation 10"),
    ("Number of frequencies for estimation", "估计时所用频率数", "为 L d 和", "value", "L q estimation 10"),
    ("Current measurement delay (s)", "电流测量延迟(秒)", "电流测量延迟 2 *", "value", "50e-6"),
    ("Back EMF estimation time (s)", "反电动势估计时间(秒)", "估计反电动势时的电机运行持续时间", "value", "5"),
    ("Back EMF estimation maximum speed limit (RPM)", "反电动势估计最大转速限值(RPM)", "估计反电动势时的电机转速", "value", "3500"),
    ("Iq reference current as a ratio of rated motor current", "Iq 参考电流(相对于电机额定电流的比率)", "估计 K e 、 J 和 B 时", "value", "B 0.2"),
    ("Specify current controller gains", "指定电流控制器增益", "指定 PI 电流控制器增益", "toggle", "off"),
    ("Proportional gain", "比例增益", "PI 控制器的比例增益", "value", "PI controller 1"),
    ("Integral gain", "积分增益", "PI 控制器的积分增益", "value", "PI controller 1000"),
    ("Speed lower limit for inertia estimation (RPM)", "惯量估计的转速下限(RPM)", "减速期间的转速下限", "value", "1000"),
    ("Parameter estimation sample time (s)", "参数估计采样时间(秒)", "参数估计的采样时间", "value", "50e-6"),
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
        parts.append("电机极对数 = 4")
    else:
        parts.append("电机极对数 = " + _one(_v))
    # 额定转速(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated speed (RPM)")
    if _v in (None, ''):
        parts.append("电机额定转速 = 4000")
    else:
        parts.append("电机额定转速 = " + _one(_v))
    # 额定电机电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated motor current (A)")
    if _v in (None, ''):
        parts.append("电机额定电流 = 7")
    else:
        parts.append("电机额定电流 = " + _one(_v))
    # 最大逆变器电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum inverter current (A)")
    if _v in (None, ''):
        parts.append("最大可测量电流 = 21")
    else:
        parts.append("最大可测量电流 = " + _one(_v))
    # 板电阻(欧姆)：要填值或数据，取实例值或占位符
    _v = _get(values, "Board resistance (ohm)")
    if _v in (None, ''):
        parts.append("逆变器电桥电阻 = 0.0043")
    else:
        parts.append("逆变器电桥电阻 = " + _one(_v))
    # 电流感测增益(A/ADC 计数)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current sense gain (A/ADC Count)")
    if _v in (None, ''):
        parts.append("每个 = ADC 计数的电流 0.0105")
    else:
        parts.append("每个 = " + _one(_v))
    # 电压感测增益(V/ADC 计数)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sense gain (V/ADC Count)")
    if _v in (None, ''):
        parts.append("每个 = ADC 计数的电压 0.0098")
    else:
        parts.append("每个 = " + _one(_v))
    # 最高频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum frequency (Hz)")
    if _v in (None, ''):
        parts.append("频率扫描的最大注入频率 = 1000")
    else:
        parts.append("频率扫描的最大注入频率 = " + _one(_v))
    # 最低频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum frequency (Hz)")
    if _v in (None, ''):
        parts.append("频率扫描的最小注入频率 = 400")
    else:
        parts.append("频率扫描的最小注入频率 = " + _one(_v))
    # 频率扫描步长(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step for frequency sweep (Hz)")
    if _v in (None, ''):
        parts.append("频率扫描的步长 = 100")
    else:
        parts.append("频率扫描的步长 = " + _one(_v))
    # 估计时所用频率步长(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency step size for estimation (Hz)")
    if _v in (None, ''):
        parts.append("L d 和 = L q 估计的频率步长 10")
    else:
        parts.append("L d 和 = " + _one(_v))
    # 估计时所用频率数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of frequencies for estimation")
    if _v in (None, ''):
        parts.append("为 L d 和 = L q 估计注入的频率数 10")
    else:
        parts.append("为 L d 和 = " + _one(_v))
    # 电流测量延迟(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current measurement delay (s)")
    if _v in (None, ''):
        parts.append("电流测量延迟 2 * = 50e-6")
    else:
        parts.append("电流测量延迟 2 * = " + _one(_v))
    # 反电动势估计时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Back EMF estimation time (s)")
    if _v in (None, ''):
        parts.append("估计反电动势时的电机运行持续时间 = 5")
    else:
        parts.append("估计反电动势时的电机运行持续时间 = " + _one(_v))
    # 反电动势估计最大转速限值(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Back EMF estimation maximum speed limit (RPM)")
    if _v in (None, ''):
        parts.append("估计反电动势时的电机转速 = 3500")
    else:
        parts.append("估计反电动势时的电机转速 = " + _one(_v))
    # Iq 参考电流(相对于电机额定电流的比率)：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq reference current as a ratio of rated motor current")
    if _v in (None, ''):
        parts.append("估计 K e 、 J 和 B 时 = FOC 的基电流 0.2")
    else:
        parts.append("估计 K e 、 J 和 B 时 = " + _one(_v))
    # 指定电流控制器增益：开关量，if/else 分支
    _v = _get(values, "Specify current controller gains")
    if _v is None:
        parts.append("指定 PI 电流控制器增益 = 关")
    elif _on(_v):
        parts.append("指定 PI 电流控制器增益 = 开")
    else:
        parts.append("指定 PI 电流控制器增益 = 关")
    # 比例增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("PI 控制器的比例增益 = 1")
    else:
        parts.append("PI 控制器的比例增益 = " + _one(_v))
    # 积分增益：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("PI 控制器的积分增益 = 1000")
    else:
        parts.append("PI 控制器的积分增益 = " + _one(_v))
    # 惯量估计的转速下限(RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed lower limit for inertia estimation (RPM)")
    if _v in (None, ''):
        parts.append("减速期间的转速下限 = 1000")
    else:
        parts.append("减速期间的转速下限 = " + _one(_v))
    # 参数估计采样时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter estimation sample time (s)")
    if _v in (None, ''):
        parts.append("参数估计的采样时间 = 50e-6")
    else:
        parts.append("参数估计的采样时间 = " + _one(_v))

