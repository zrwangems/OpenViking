# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Elements/Antenna.md
"""块描述：Antenna（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Antenna"
TITLE = "Antenna"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/Antenna.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对天线或天线阵列建模，考虑入射功率波 (RX) 和辐射功率波 (TX)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Antenna 模块对天线或天线阵列建模。使用此模块可以： 将入射功率波向量的 Simulink® 输入转换为天线或天线阵列端口处的 RF Blockset™ 电压信号、将 RF Blockset 天线或天线阵列端口处的电流转换为辐射功率波向量的 Simulink 输出、将天线阻抗引入 RF 系统。 默认情况下，Antenna 模块是各向同性辐射体，会生成 Simulink 输出信号。对于各向同性辐射体，请在模块参数中指定天线的增益和阻抗。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("RX", "input", "接收信号 scalar | vector | matrix | m -by- n -by- k array"),
    ("TX", "output", "发射信号 scalar | vector | matrix | m -by- n -by- k array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of antenna model", "Source of antenna model", "天线模型", "choice", "Isotropic radiator"),
    ("Create Antenna", "Create Antenna", "打开 Antenna Toolbox 的 Antenna Designer 应用 button", "action", None),
    ("Antenna object", "Antenna object", "来自工作区的天线或阵列元素输入 antenna catalog", "value", "object"),
    ("Antenna Gain", "Antenna Gain", "天线增益 0", "value", "dBi"),
    ("Impedance (Ohm)", "Impedance (Ohm)", "输入阻抗", "value", "50"),
    ("Input incident wave", "Input incident wave", "用于模拟接收天线的输入入射波", "choice", "'off'"),
    ("Output radiated wave", "Output radiated wave", "用于发射天线的输出辐射波", "choice", "'on'"),
    ("Incident carrier frequencies", "Incident carrier frequencies", "接收信号的载波频率 2.1", "value", "GHz"),
    ("Radiated carrier frequencies", "Radiated carrier frequencies", "发射信号的载波频率 2.1", "value", "GHz"),
    ("Direction of departure", "Direction of departure", "输出信号功率波辐射所朝向的方位角和仰角", "value", "[0 0] deg"),
    ("Direction of arrival", "Direction of arrival", "输入信号功率波到达所对应的方位角和仰角", "value", "[180 0] deg"),
    ("Simulate noise", "Simulate noise", "模拟热噪声", "choice", "'on'"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "RF 电路端子接地", "choice", "'on'"),
    ("Modeling options", "Modeling options", "对频率相关天线参数建模", "choice", "Time domain"),
    ("Relative error desired (dB)", "Relative error desired (dB)", "有理拟合可接受的相对误差", "value", "-40"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "自动计算冲激响应", "choice", "'on'"),
    ("Impulse response duration", "Impulse response duration", "冲激响应持续时间 1e-10", "value", "s"),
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
    # Source of antenna model：选择量，按文档取值分支
    _v = _get(values, "Source of antenna model")
    if _v is None:
        parts.append("天线模型 = Isotropic radiator")
    elif _same(_v, "Isotropic radiator"):
        parts.append("天线模型 = Isotropic radiator")
    elif _same(_v, "Antenna Designer"):
        parts.append("天线模型 = Antenna Designer")
    elif _same(_v, "Antenna object"):
        parts.append("天线模型 = Antenna object")
    else:
        parts.append("天线模型 = " + _one(_v))
    # Create Antenna：按钮型，只有帮助说明
    parts.append("打开 Antenna Toolbox 的 Antenna Designer 应用")
    # Antenna object：要填值或数据，取实例值或占位符
    _v = _get(values, "Antenna object")
    if _v in (None, ''):
        parts.append("来自工作区的天线或阵列元素输入 antenna catalog = object")
    else:
        parts.append("来自工作区的天线或阵列元素输入 antenna catalog = " + _one(_v))
    # Antenna Gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Antenna Gain")
    if _v in (None, ''):
        parts.append("天线增益 0 = dBi")
    else:
        parts.append("天线增益 0 = " + _one(_v))
    # Impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Impedance (Ohm)")
    if _v in (None, ''):
        parts.append("输入阻抗 = 50")
    else:
        parts.append("输入阻抗 = " + _one(_v))
    # Input incident wave：选择量，按文档取值分支
    _v = _get(values, "Input incident wave")
    if _v is None:
        parts.append("用于模拟接收天线的输入入射波 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("用于模拟接收天线的输入入射波 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("用于模拟接收天线的输入入射波 = 'on'")
    else:
        parts.append("用于模拟接收天线的输入入射波 = " + _one(_v))
    # Output radiated wave：选择量，按文档取值分支
    _v = _get(values, "Output radiated wave")
    if _v is None:
        parts.append("用于发射天线的输出辐射波 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("用于发射天线的输出辐射波 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("用于发射天线的输出辐射波 = 'off'")
    else:
        parts.append("用于发射天线的输出辐射波 = " + _one(_v))
    # Incident carrier frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Incident carrier frequencies")
    if _v in (None, ''):
        parts.append("接收信号的载波频率 2.1 = GHz")
    else:
        parts.append("接收信号的载波频率 2.1 = " + _one(_v))
    # Radiated carrier frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Radiated carrier frequencies")
    if _v in (None, ''):
        parts.append("发射信号的载波频率 2.1 = GHz")
    else:
        parts.append("发射信号的载波频率 2.1 = " + _one(_v))
    # Direction of departure：要填值或数据，取实例值或占位符
    _v = _get(values, "Direction of departure")
    if _v in (None, ''):
        parts.append("输出信号功率波辐射所朝向的方位角和仰角 = [0 0] deg")
    else:
        parts.append("输出信号功率波辐射所朝向的方位角和仰角 = " + _one(_v))
    # Direction of arrival：要填值或数据，取实例值或占位符
    _v = _get(values, "Direction of arrival")
    if _v in (None, ''):
        parts.append("输入信号功率波到达所对应的方位角和仰角 = [180 0] deg")
    else:
        parts.append("输入信号功率波到达所对应的方位角和仰角 = " + _one(_v))
    # Simulate noise：选择量，按文档取值分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("模拟热噪声 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("模拟热噪声 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("模拟热噪声 = 'off'")
    else:
        parts.append("模拟热噪声 = " + _one(_v))
    # Ground and hide negative terminals：选择量，按文档取值分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("RF 电路端子接地 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("RF 电路端子接地 = 'off'")
    else:
        parts.append("RF 电路端子接地 = " + _one(_v))
    # Modeling options：选择量，按文档取值分支
    _v = _get(values, "Modeling options")
    if _v is None:
        parts.append("对频率相关天线参数建模 = Time domain")
    elif _same(_v, "Time domain"):
        parts.append("对频率相关天线参数建模 = Time domain")
    elif _same(_v, "Frequency domain"):
        parts.append("对频率相关天线参数建模 = Frequency domain")
    else:
        parts.append("对频率相关天线参数建模 = " + _one(_v))
    # Relative error desired (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative error desired (dB)")
    if _v in (None, ''):
        parts.append("有理拟合可接受的相对误差 = -40")
    else:
        parts.append("有理拟合可接受的相对误差 = " + _one(_v))
    # Automatically estimate impulse response duration：选择量，按文档取值分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("自动计算冲激响应 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("自动计算冲激响应 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("自动计算冲激响应 = 'off'")
    else:
        parts.append("自动计算冲激响应 = " + _one(_v))
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("冲激响应持续时间 1e-10 = s")
    else:
        parts.append("冲激响应持续时间 1e-10 = " + _one(_v))

