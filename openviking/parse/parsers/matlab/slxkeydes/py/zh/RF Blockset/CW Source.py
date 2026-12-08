# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Sources/Continuous_Wave.md
"""块描述：CW Source（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CW Source"
TITLE = "Continuous Wave"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Sources/Continuous_Wave.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "恒定包络源建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Continuous Wave 模块在 RF Blockset™ 电路包络仿真环境中对载波上的恒定调制进行建模。有关 RF 仿真的介绍，请参阅示例 Simulate High Frequency Components。 该模块根据源类型实现载波 ωk 处的以下关系 v(t)=v0ejωkt 或 i(t)=i0ejωkt 。 Continuous Wave 模块封装图标是动态的，并显示所应用噪声参数的当前状态。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source type", "Source type", "波类型", "choice", "Ideal voltage"),
    ("Constant in-phase value", "Constant in-phase value", "载波频率的同相调制 0", "value", "V"),
    ("Constant quadrature value", "Constant quadrature value", "载波频率的正交调制 0", "value", "V"),
    ("Source impedance(Ohm)", "Source impedance(Ohm)", "源的输入阻抗", "value", "50"),
    ("Available power", "Available power", "载波频率的可用功率 0", "value", "W"),
    ("Angle(degrees)", "Angle(degrees)", "功率波的相位角", "value", "0"),
    ("Carrier frequencies", "Carrier frequencies", "载波频率", "value", "0"),
    ("Add phase noise", "Add phase noise", "添加相位噪声", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声频率偏移", "value", "0"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "相位噪声电平", "value", "0"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "自动估计冲激响应持续时间", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "冲激响应持续时间 1e-10", "value", "s"),
    ("Plot phase noise characteristics", "Plot phase noise characteristics", "相位噪声幅值响应 button", "action", None),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "RF 电路端子接地", "toggle", "on"),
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
    # Source type：选择量，按文档取值分支
    _v = _get(values, "Source type")
    if _v is None:
        parts.append("波类型 = Ideal voltage")
    elif _same(_v, "Ideal voltage"):
        parts.append("波类型 = Ideal voltage")
    elif _same(_v, "Ideal current"):
        parts.append("波类型 = Ideal current")
    elif _same(_v, "Power"):
        parts.append("波类型 = Power")
    else:
        parts.append("波类型 = " + _one(_v))
    # Constant in-phase value：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant in-phase value")
    if _v in (None, ''):
        parts.append("载波频率的同相调制 0 = V")
    else:
        parts.append("载波频率的同相调制 0 = " + _one(_v))
    # Constant quadrature value：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant quadrature value")
    if _v in (None, ''):
        parts.append("载波频率的正交调制 0 = V")
    else:
        parts.append("载波频率的正交调制 0 = " + _one(_v))
    # Source impedance(Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source impedance(Ohm)")
    if _v in (None, ''):
        parts.append("源的输入阻抗 = 50")
    else:
        parts.append("源的输入阻抗 = " + _one(_v))
    # Available power：要填值或数据，取实例值或占位符
    _v = _get(values, "Available power")
    if _v in (None, ''):
        parts.append("载波频率的可用功率 0 = W")
    else:
        parts.append("载波频率的可用功率 0 = " + _one(_v))
    # Angle(degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle(degrees)")
    if _v in (None, ''):
        parts.append("功率波的相位角 = 0")
    else:
        parts.append("功率波的相位角 = " + _one(_v))
    # Carrier frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier frequencies")
    if _v in (None, ''):
        parts.append("载波频率 = 0")
    else:
        parts.append("载波频率 = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("添加相位噪声 = 关")
    elif _on(_v):
        parts.append("添加相位噪声 = 开")
    else:
        parts.append("添加相位噪声 = 关")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("相位噪声频率偏移 = 0")
    else:
        parts.append("相位噪声频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("相位噪声电平 = 0")
    else:
        parts.append("相位噪声电平 = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("自动估计冲激响应持续时间 = 开")
    elif _on(_v):
        parts.append("自动估计冲激响应持续时间 = 开")
    else:
        parts.append("自动估计冲激响应持续时间 = 关")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("冲激响应持续时间 1e-10 = s")
    else:
        parts.append("冲激响应持续时间 1e-10 = " + _one(_v))
    # Plot phase noise characteristics：按钮型，只有帮助说明
    parts.append("相位噪声幅值响应")
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 开")
    elif _on(_v):
        parts.append("RF 电路端子接地 = 开")
    else:
        parts.append("RF 电路端子接地 = 关")

