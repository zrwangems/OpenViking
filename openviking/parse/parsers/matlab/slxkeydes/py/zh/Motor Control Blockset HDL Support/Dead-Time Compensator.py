# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Signal Management/Dead_Time_Compensator.md
"""块描述：Dead-Time Compensator（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Dead-Time Compensator"
TITLE = "Dead-Time Compensator"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Signal Management/Dead_Time_Compensator.md",
    "Motor Control Blockset/Signal Management/Dead_Time_Compensator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过修改参考电压克服死区时间效应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Dead-Time Compensator 模块用于补偿逆变器死区。 使用此模块可补偿三相逆变器的死区效应。 用于电机驱动应用的三相逆变器本质上具有非线性。逆变器中的死区（添加该死区是为了避免逆变器桥臂短路）会显著加剧这种非线性。尽管死区可确保逆变器安全运行，但它可能对逆变器性能产生不利影响。这会使逆变器输出电压波形偏离其原本预期的形式。 该模块接受三相参考电压、测得电机电流、PWM 频率和逆变器直流电压作为输入。它提供三相电压输出，以补偿逆变器的死区效应。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V abc", "input", "参考电压 scalar"),
    ("I ab", "input", "测得的电机电流 scalar"),
    ("f PWM", "input", "PWM 频率 scalar"),
    ("V dc", "input", "逆变器直流电压 scalar"),
    ("Enable", "input", "用于使能模块输出的信号 scalar"),
    ("V abc ± Δ", "output", "补偿后的三相电压 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Dead time (s)", "Dead time (s)", "逆变器开关死区时间", "value", "1e-6"),
    ("Enable hysteresis for currents near zero-crossing", "Enable hysteresis for currents near zero-crossing", "为过零附近电流启用滞环算法的选项", "toggle", "off"),
    ("Current hysteresis band (A)", "Current hysteresis band (A)", "过零附近的电流滞环带", "value", "0.1"),
    ("Motor current input", "Motor current input", "电机电流输入的类型 Two currents", "choice", "(Ia,Ib)"),
    ("Show enable port", "Show enable port", "启用输入端口的选项", "toggle", "off"),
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
    # Dead time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dead time (s)")
    if _v in (None, ''):
        parts.append("逆变器开关死区时间 = 1e-6")
    else:
        parts.append("逆变器开关死区时间 = " + _one(_v))
    # Enable hysteresis for currents near zero-crossing：开关量，if/else 分支
    _v = _get(values, "Enable hysteresis for currents near zero-crossing")
    if _v is None:
        parts.append("为过零附近电流启用滞环算法的选项 = 关")
    elif _on(_v):
        parts.append("为过零附近电流启用滞环算法的选项 = 开")
    else:
        parts.append("为过零附近电流启用滞环算法的选项 = 关")
    # Current hysteresis band (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current hysteresis band (A)")
    if _v in (None, ''):
        parts.append("过零附近的电流滞环带 = 0.1")
    else:
        parts.append("过零附近的电流滞环带 = " + _one(_v))
    # Motor current input：选择量，按文档取值分支
    _v = _get(values, "Motor current input")
    if _v is None:
        parts.append("电机电流输入的类型 Two currents = (Ia,Ib)")
    elif _same(_v, "(Ia,Ib)"):
        parts.append("电机电流输入的类型 Two currents = (Ia,Ib)")
    elif _same(_v, "Three currents (Ia,Ib,Ic)"):
        parts.append("电机电流输入的类型 Two currents = Three currents (Ia,Ib,Ic)")
    else:
        parts.append("电机电流输入的类型 Two currents = " + _one(_v))
    # Show enable port：开关量，if/else 分支
    _v = _get(values, "Show enable port")
    if _v is None:
        parts.append("启用输入端口的选项 = 关")
    elif _on(_v):
        parts.append("启用输入端口的选项 = 开")
    else:
        parts.append("启用输入端口的选项 = 关")

