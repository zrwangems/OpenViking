# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/Converter Control/PFC_Rectifier_Controller_Three_Phase.md
"""块描述：PFC Rectifier Controller (Three-Phase)（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PFC Rectifier Controller (Three-Phase)"
TITLE = "PFC Rectifier Controller (Three-Phase)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Converter Control/PFC_Rectifier_Controller_Three_Phase.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于 PID 的功率因数校正 (PFC) 整流器控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PFC Rectifier Controller (Three-Phase) 模块实现基于比例积分微分 (PID) 的功率因数校正 (PFC) 整流器控制器。此模块将三相交流电源转换为所需的稳定直流母线电压，并控制从电源汲取的无功功率。为减少谐波，该模块汲取正弦电流。该模块具有内置锁相环 (PLL)，可跟踪电源电压的角度和幅值。 对于离散时间仿真，请将 Sample time (-1 for inherited) 设置为正值，或设置为 -1 以继承采样时间。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("VdcRef (V)", "input", "输出直流母线电压参考值，V scalar"),
    ("QRef (pu)", "input", "无功功率参考值，pu scalar"),
    ("VdcSens (V)", "input", "直流母线电压，V scalar"),
    ("VabcSens (pu)", "input", "测量的交流相电压，pu vector"),
    ("IabcSens (pu)", "input", "测量的交流相电流，pu vector"),
    ("VabcRef (pu)", "output", "参考电压，pu vector"),
    ("Visualization", "output", "可视化总线 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("System frequency (Hz)", "System frequency (Hz)", "系统频率", "value", "60"),
    ("AC filter inductance (H)", "AC filter inductance (H)", "交流滤波器电感", "value", "1e-4"),
    ("AC side base impedance (Ohm)", "AC side base impedance (Ohm)", "交流侧基准阻抗", "value", "1.722"),
    ("PLL proportional gain", "PLL proportional gain", "比例增益", "value", "0.05"),
    ("PLL integral gain", "PLL integral gain", "积分增益", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Proportional gain", "Proportional gain", "比例增益", "value", "0.4"),
    ("Integral gain", "Integral gain", "积分增益", "value", "3"),
    ("Derivative gain", "Derivative gain", "微分增益", "value", "0"),
    ("Derivative controller filter coefficient (N)", "Derivative controller filter coefficient (N)", "微分控制器滤波系数", "value", "3"),
    ("DC bus base voltage (V)", "DC bus base voltage (V)", "直流母线基准电压", "value", "700"),
    ("Controller output upper limit (pu)", "Controller output upper limit (pu)", "控制器输出上限", "value", "1.5"),
    ("Controller output lower limit (pu)", "Controller output lower limit (pu)", "控制器输出下限", "value", "-1.5"),
    ("Id proportional gain", "Id proportional gain", "Id 比例增益", "value", "10"),
    ("Id integral gain", "Id integral gain", "Id 积分增益", "value", "350"),
    ("Id derivative gain", "Id derivative gain", "Id 微分增益", "value", "0"),
    ("Id controller output upper limit (pu)", "Id controller output upper limit (pu)", "Id 控制器输出上限", "value", "1.2"),
    ("Id controller output lower limit (pu)", "Id controller output lower limit (pu)", "Id 控制器输出下限", "value", "-1.2"),
    ("Iq proportional gain", "Iq proportional gain", "Iq 比例增益", "value", "10"),
    ("Iq integral gain", "Iq integral gain", "Iq 积分增益", "value", "350"),
    ("Iq derivative gain", "Iq derivative gain", "Iq 微分增益", "value", "0"),
    ("Derivative current controller filter coefficient (N)", "Derivative current controller filter coefficient (N)", "微分电流控制器滤波系数", "value", "100"),
    ("Iq controller output upper limit (pu)", "Iq controller output upper limit (pu)", "Iq 控制器输出上限", "value", "1.2"),
    ("Iq controller output lower limit (pu)", "Iq controller output lower limit (pu)", "Iq 控制器输出下限", "value", "-1.2"),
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
    # System frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "System frequency (Hz)")
    if _v in (None, ''):
        parts.append("系统频率 = 60")
    else:
        parts.append("系统频率 = " + _one(_v))
    # AC filter inductance (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC filter inductance (H)")
    if _v in (None, ''):
        parts.append("交流滤波器电感 = 1e-4")
    else:
        parts.append("交流滤波器电感 = " + _one(_v))
    # AC side base impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC side base impedance (Ohm)")
    if _v in (None, ''):
        parts.append("交流侧基准阻抗 = 1.722")
    else:
        parts.append("交流侧基准阻抗 = " + _one(_v))
    # PLL proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "PLL proportional gain")
    if _v in (None, ''):
        parts.append("比例增益 = 0.05")
    else:
        parts.append("比例增益 = " + _one(_v))
    # PLL integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "PLL integral gain")
    if _v in (None, ''):
        parts.append("积分增益 = 1")
    else:
        parts.append("积分增益 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("比例增益 = 0.4")
    else:
        parts.append("比例增益 = " + _one(_v))
    # Integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("积分增益 = 3")
    else:
        parts.append("积分增益 = " + _one(_v))
    # Derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain")
    if _v in (None, ''):
        parts.append("微分增益 = 0")
    else:
        parts.append("微分增益 = " + _one(_v))
    # Derivative controller filter coefficient (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative controller filter coefficient (N)")
    if _v in (None, ''):
        parts.append("微分控制器滤波系数 = 3")
    else:
        parts.append("微分控制器滤波系数 = " + _one(_v))
    # DC bus base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC bus base voltage (V)")
    if _v in (None, ''):
        parts.append("直流母线基准电压 = 700")
    else:
        parts.append("直流母线基准电压 = " + _one(_v))
    # Controller output upper limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller output upper limit (pu)")
    if _v in (None, ''):
        parts.append("控制器输出上限 = 1.5")
    else:
        parts.append("控制器输出上限 = " + _one(_v))
    # Controller output lower limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller output lower limit (pu)")
    if _v in (None, ''):
        parts.append("控制器输出下限 = -1.5")
    else:
        parts.append("控制器输出下限 = " + _one(_v))
    # Id proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Id proportional gain")
    if _v in (None, ''):
        parts.append("Id 比例增益 = 10")
    else:
        parts.append("Id 比例增益 = " + _one(_v))
    # Id integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Id integral gain")
    if _v in (None, ''):
        parts.append("Id 积分增益 = 350")
    else:
        parts.append("Id 积分增益 = " + _one(_v))
    # Id derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Id derivative gain")
    if _v in (None, ''):
        parts.append("Id 微分增益 = 0")
    else:
        parts.append("Id 微分增益 = " + _one(_v))
    # Id controller output upper limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Id controller output upper limit (pu)")
    if _v in (None, ''):
        parts.append("Id 控制器输出上限 = 1.2")
    else:
        parts.append("Id 控制器输出上限 = " + _one(_v))
    # Id controller output lower limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Id controller output lower limit (pu)")
    if _v in (None, ''):
        parts.append("Id 控制器输出下限 = -1.2")
    else:
        parts.append("Id 控制器输出下限 = " + _one(_v))
    # Iq proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq proportional gain")
    if _v in (None, ''):
        parts.append("Iq 比例增益 = 10")
    else:
        parts.append("Iq 比例增益 = " + _one(_v))
    # Iq integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq integral gain")
    if _v in (None, ''):
        parts.append("Iq 积分增益 = 350")
    else:
        parts.append("Iq 积分增益 = " + _one(_v))
    # Iq derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq derivative gain")
    if _v in (None, ''):
        parts.append("Iq 微分增益 = 0")
    else:
        parts.append("Iq 微分增益 = " + _one(_v))
    # Derivative current controller filter coefficient (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative current controller filter coefficient (N)")
    if _v in (None, ''):
        parts.append("微分电流控制器滤波系数 = 100")
    else:
        parts.append("微分电流控制器滤波系数 = " + _one(_v))
    # Iq controller output upper limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq controller output upper limit (pu)")
    if _v in (None, ''):
        parts.append("Iq 控制器输出上限 = 1.2")
    else:
        parts.append("Iq 控制器输出上限 = " + _one(_v))
    # Iq controller output lower limit (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq controller output lower limit (pu)")
    if _v in (None, ''):
        parts.append("Iq 控制器输出下限 = -1.2")
    else:
        parts.append("Iq 控制器输出下限 = " + _one(_v))

