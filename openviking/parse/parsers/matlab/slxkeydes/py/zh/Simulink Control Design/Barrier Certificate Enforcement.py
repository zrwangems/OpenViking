# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Constraint Control/Barrier_Certificate_Enforcement.md
"""块描述：Barrier Certificate Enforcement（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Barrier Certificate Enforcement"
TITLE = "Barrier Certificate Enforcement"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Constraint Control/Barrier_Certificate_Enforcement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "修改控制动作以满足屏障证书约束和动作边界"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Barrier Certificate Enforcement 模块计算在满足屏障证书约束和动作边界的情况下，最接近指定控制动作的修改后控制动作。 该模块使用二次规划 (QP) 求解器来寻找使函数 |u−u0|2 最小化的控制动作 u。此处，*u*0 为未修改的控制动作。 求解器对优化问题应用以下约束。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u0", "input", "控制动作 scalar | vector"),
    ("fx", "input", "状态函数 scalar | vector"),
    ("gx", "input", "输入函数 scalar | vector | matrix"),
    ("hx", "input", "控制屏障函数 scalar | vector"),
    ("qx", "input", "控制屏障函数的偏导数 scalar | vector | matrix"),
    ("umax", "input", "动作信号上界 scalar | vector"),
    ("umin", "input", "动作信号下界 scalar | vector"),
    ("u*", "output", "修改后的控制动作 scalar | vector"),
    ("exitflag", "output", "优化状态 1 | 0 | negative integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of states", "Number of states", "被控对象状态数量", "value", "1"),
    ("Number of actions", "Number of actions", "控制动作数量", "value", "1"),
    ("Number of barrier certificates", "Number of barrier certificates", "屏障证书约束数量", "value", "1"),
    ("Constraint factor", "Constraint factor", "约束因子", "value", "10"),
    ("Constraint power", "Constraint power", "约束幂", "value", "1"),
    ("Use external source for upper bound", "Use external source for upper bound", "添加动作上界输入端口", "toggle", "off"),
    ("Use external source for lower bound", "Use external source for lower bound", "添加动作下界输入端口", "toggle", "off"),
    ("Sample time", "Sample time", "优化采样时间", "value", "0.1"),
    ("Maximum iterations", "Maximum iterations", "最大优化迭代次数", "value", "200"),
    ("Constraint tolerance", "Constraint tolerance", "约束违反容差", "value", "1e-6"),
    ("Optimization status", "Optimization status", "添加退出标志输出端口", "toggle", "off"),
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
    # Number of states：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of states")
    if _v in (None, ''):
        parts.append("被控对象状态数量 = 1")
    else:
        parts.append("被控对象状态数量 = " + _one(_v))
    # Number of actions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of actions")
    if _v in (None, ''):
        parts.append("控制动作数量 = 1")
    else:
        parts.append("控制动作数量 = " + _one(_v))
    # Number of barrier certificates：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of barrier certificates")
    if _v in (None, ''):
        parts.append("屏障证书约束数量 = 1")
    else:
        parts.append("屏障证书约束数量 = " + _one(_v))
    # Constraint factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint factor")
    if _v in (None, ''):
        parts.append("约束因子 = 10")
    else:
        parts.append("约束因子 = " + _one(_v))
    # Constraint power：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint power")
    if _v in (None, ''):
        parts.append("约束幂 = 1")
    else:
        parts.append("约束幂 = " + _one(_v))
    # Use external source for upper bound：开关量，if/else 分支
    _v = _get(values, "Use external source for upper bound")
    if _v is None:
        parts.append("添加动作上界输入端口 = 关")
    elif _on(_v):
        parts.append("添加动作上界输入端口 = 开")
    else:
        parts.append("添加动作上界输入端口 = 关")
    # Use external source for lower bound：开关量，if/else 分支
    _v = _get(values, "Use external source for lower bound")
    if _v is None:
        parts.append("添加动作下界输入端口 = 关")
    elif _on(_v):
        parts.append("添加动作下界输入端口 = 开")
    else:
        parts.append("添加动作下界输入端口 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("优化采样时间 = 0.1")
    else:
        parts.append("优化采样时间 = " + _one(_v))
    # Maximum iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iterations")
    if _v in (None, ''):
        parts.append("最大优化迭代次数 = 200")
    else:
        parts.append("最大优化迭代次数 = " + _one(_v))
    # Constraint tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint tolerance")
    if _v in (None, ''):
        parts.append("约束违反容差 = 1e-6")
    else:
        parts.append("约束违反容差 = " + _one(_v))
    # Optimization status：开关量，if/else 分支
    _v = _get(values, "Optimization status")
    if _v is None:
        parts.append("添加退出标志输出端口 = 关")
    elif _on(_v):
        parts.append("添加退出标志输出端口 = 开")
    else:
        parts.append("添加退出标志输出端口 = 关")

