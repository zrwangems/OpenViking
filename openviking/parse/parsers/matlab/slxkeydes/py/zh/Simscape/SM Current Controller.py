# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_Current_Controller.md
"""块描述：SM Current Controller（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM Current Controller"
TITLE = "SM Current Controller"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_Current_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "离散时间同步电机电流 PI 控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM Current Controller 模块在转子 d-q 参考坐标系中实现离散时间基于 PI 的同步电机 (SM) 电流控制器。 该模块使用后向欧拉法进行离散化，因为该方法具有一阶简单性和稳定性。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("idqfRef", "input", "参考电流，A vector"),
    ("idqf", "input", "测量电流，A vector"),
    ("vdqFF", "input", "用途，V vector"),
    ("VphMax", "input", "最大相电压，V scalar"),
    ("VfMax", "input", "最大励磁电压，V scalar"),
    ("Reset", "input", "外部复位 scalar"),
    ("vdqfRef", "output", "参考电压，V vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Discretization sample time", "Discretization sample time", "模块离散化采样时间", "value", "0.001"),
    ("Axis prioritization", "Axis prioritization", "电压限幅器的轴优先级", "choice", "q-axis"),
    ("Enable zero cancellation", "Enable zero cancellation", "前馈零点对消", "toggle", "off"),
    ("Enable pre-control voltage", "Enable pre-control voltage", "预控制电压", "toggle", "on"),
    ("D-axis current proportional gain", "D-axis current proportional gain", "D 轴比例增益", "value", "1"),
    ("D-axis current integral gain", "D-axis current integral gain", "D 轴积分增益", "value", "100"),
    ("D-axis current anti-windup gain", "D-axis current anti-windup gain", "D 轴抗积分饱和增益", "value", "1"),
    ("Q-axis current proportional gain", "Q-axis current proportional gain", "Q 轴比例增益", "value", "1"),
    ("Q-axis current integral gain", "Q-axis current integral gain", "Q 轴积分增益", "value", "100"),
    ("Q-axis current anti-windup gain", "Q-axis current anti-windup gain", "Q 轴抗积分饱和增益", "value", "1"),
    ("Field current proportional gain", "Field current proportional gain", "励磁电流比例增益", "value", "9"),
    ("Field current integral gain", "Field current integral gain", "励磁电流积分增益", "value", "350"),
    ("Field current anti-windup gain", "Field current anti-windup gain", "励磁电流抗饱和增益", "value", "1"),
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
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Discretization sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Discretization sample time")
    if _v in (None, ''):
        parts.append("模块离散化采样时间 = 0.001")
    else:
        parts.append("模块离散化采样时间 = " + _one(_v))
    # Axis prioritization：选择量，按文档取值分支
    _v = _get(values, "Axis prioritization")
    if _v is None:
        parts.append("电压限幅器的轴优先级 = q-axis")
    elif _same(_v, "q-axis"):
        parts.append("电压限幅器的轴优先级 = q-axis")
    elif _same(_v, "d-axis"):
        parts.append("电压限幅器的轴优先级 = d-axis")
    elif _same(_v, "d-q equivalence"):
        parts.append("电压限幅器的轴优先级 = d-q equivalence")
    else:
        parts.append("电压限幅器的轴优先级 = " + _one(_v))
    # Enable zero cancellation：开关量，if/else 分支
    _v = _get(values, "Enable zero cancellation")
    if _v is None:
        parts.append("前馈零点对消 = 关")
    elif _on(_v):
        parts.append("前馈零点对消 = 开")
    else:
        parts.append("前馈零点对消 = 关")
    # Enable pre-control voltage：开关量，if/else 分支
    _v = _get(values, "Enable pre-control voltage")
    if _v is None:
        parts.append("预控制电压 = 开")
    elif _on(_v):
        parts.append("预控制电压 = 开")
    else:
        parts.append("预控制电压 = 关")
    # D-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current proportional gain")
    if _v in (None, ''):
        parts.append("D 轴比例增益 = 1")
    else:
        parts.append("D 轴比例增益 = " + _one(_v))
    # D-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current integral gain")
    if _v in (None, ''):
        parts.append("D 轴积分增益 = 100")
    else:
        parts.append("D 轴积分增益 = " + _one(_v))
    # D-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("D 轴抗积分饱和增益 = 1")
    else:
        parts.append("D 轴抗积分饱和增益 = " + _one(_v))
    # Q-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current proportional gain")
    if _v in (None, ''):
        parts.append("Q 轴比例增益 = 1")
    else:
        parts.append("Q 轴比例增益 = " + _one(_v))
    # Q-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current integral gain")
    if _v in (None, ''):
        parts.append("Q 轴积分增益 = 100")
    else:
        parts.append("Q 轴积分增益 = " + _one(_v))
    # Q-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("Q 轴抗积分饱和增益 = 1")
    else:
        parts.append("Q 轴抗积分饱和增益 = " + _one(_v))
    # Field current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current proportional gain")
    if _v in (None, ''):
        parts.append("励磁电流比例增益 = 9")
    else:
        parts.append("励磁电流比例增益 = " + _one(_v))
    # Field current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current integral gain")
    if _v in (None, ''):
        parts.append("励磁电流积分增益 = 350")
    else:
        parts.append("励磁电流积分增益 = " + _one(_v))
    # Field current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current anti-windup gain")
    if _v in (None, ''):
        parts.append("励磁电流抗饱和增益 = 1")
    else:
        parts.append("励磁电流抗饱和增益 = " + _one(_v))

