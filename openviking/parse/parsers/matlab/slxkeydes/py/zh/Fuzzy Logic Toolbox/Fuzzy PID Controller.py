# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Fuzzy Logic Toolbox/Fuzzy_PID_Controller.md
"""块描述：Fuzzy PID Controller（Fuzzy Logic Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Fuzzy PID Controller"
TITLE = "Fuzzy PID Controller"
TOOLBOX = "Fuzzy Logic Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Fuzzy Logic Toolbox/Fuzzy_PID_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于模糊逻辑的 PID 控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Fuzzy PID Controller 模块使用单个 Fuzzy Logic Controller 模块和并行结构实现 PID 控制器。控制架构如下图所示。 对于此控制器： 模块的输入为参考信号 (r) 和被控对象输出 (y)、FIS 的输入为误差 (E) 和误差变化 (ΔE)、误差信号按增益因子 Ce 缩放、误差变化按增益因子 Cd 缩放、FIS 具有单个输出，该输出分为 PI 控制分支和 PD 控制分支、PI 控制分支包含增益 C0 和积分器…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("r", "input", "参考 scalar"),
    ("y", "input", "被控对象输出 scalar"),
    ("u", "output", "控制器输出 scalar"),
    ("e", "output", "Error scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time Domain", "Time Domain", "控制器时域", "choice", "Discrete-time"),
    ("Ce", "Ce", "误差增益", "value", "1"),
    ("Cd", "Cd", "导数信号增益", "value", "1"),
    ("C0", "C0", "FIS 输出变化增益", "value", "FIS output 1"),
    ("C1", "C1", "FIS 输出增益", "value", "FIS output 1"),
    ("Integrator method", "Integrator method", "离散时间控制器中计算积分的方法 Forward", "choice", "Euler"),
    ("Use accumulator", "Use accumulator", "在积分器中累积信号", "toggle", "off"),
    ("Derivative signal", "Derivative signal", "用于计算导数的信号 Error", "choice", "(e)"),
    ("Use filtered derivative", "Use filtered derivative", "对导数项应用滤波器", "toggle", "on"),
    ("Filter coefficient", "Filter coefficient", "导数滤波器系数", "value", "100"),
    ("Filter method", "Filter method", "离散时间控制器中计算导数的方法 Forward", "choice", "Euler"),
    ("Add error (e) output", "Add error (e) output", "启用 e 输出端口", "toggle", "off"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "采样时间", "value", "-1"),
    ("FIS name", "FIS name", "模糊推理系统 mamfis", "choice", "object"),
    ("Number of samples for output discretization", "Number of samples for output discretization", "输出模糊集中的点数", "value", "101"),
    ("Implement FIS as lookup table", "Implement FIS as lookup table", "将 FIS 转换为查找表", "toggle", "off"),
    ("Number of input breakpoints (samples)", "Number of input breakpoints (samples)", "查找表断点数量", "value", "10"),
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
    # Time Domain：选择量，按文档取值分支
    _v = _get(values, "Time Domain")
    if _v is None:
        parts.append("控制器时域 = Discrete-time")
    elif _same(_v, "Discrete-time"):
        parts.append("控制器时域 = Discrete-time")
    elif _same(_v, "Continuous-time"):
        parts.append("控制器时域 = Continuous-time")
    else:
        parts.append("控制器时域 = " + _one(_v))
    # Ce：要填值或数据，取实例值或占位符
    _v = _get(values, "Ce")
    if _v in (None, ''):
        parts.append("误差增益 = 1")
    else:
        parts.append("误差增益 = " + _one(_v))
    # Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Cd")
    if _v in (None, ''):
        parts.append("导数信号增益 = 1")
    else:
        parts.append("导数信号增益 = " + _one(_v))
    # C0：要填值或数据，取实例值或占位符
    _v = _get(values, "C0")
    if _v in (None, ''):
        parts.append("FIS 输出变化增益 = 1")
    else:
        parts.append("FIS 输出变化增益 = " + _one(_v))
    # C1：要填值或数据，取实例值或占位符
    _v = _get(values, "C1")
    if _v in (None, ''):
        parts.append("FIS 输出增益 = 1")
    else:
        parts.append("FIS 输出增益 = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("离散时间控制器中计算积分的方法 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("离散时间控制器中计算积分的方法 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("离散时间控制器中计算积分的方法 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散时间控制器中计算积分的方法 Forward = Trapezoidal")
    else:
        parts.append("离散时间控制器中计算积分的方法 Forward = " + _one(_v))
    # Use accumulator：开关量，if/else 分支
    _v = _get(values, "Use accumulator")
    if _v is None:
        parts.append("在积分器中累积信号 = 关")
    elif _on(_v):
        parts.append("在积分器中累积信号 = 开")
    else:
        parts.append("在积分器中累积信号 = 关")
    # Derivative signal：选择量，按文档取值分支
    _v = _get(values, "Derivative signal")
    if _v is None:
        parts.append("用于计算导数的信号 Error = (e)")
    elif _same(_v, "(e)"):
        parts.append("用于计算导数的信号 Error = (e)")
    elif _same(_v, "Process output (y)"):
        parts.append("用于计算导数的信号 Error = Process output (y)")
    else:
        parts.append("用于计算导数的信号 Error = " + _one(_v))
    # Use filtered derivative：开关量，if/else 分支
    _v = _get(values, "Use filtered derivative")
    if _v is None:
        parts.append("对导数项应用滤波器 = 开")
    elif _on(_v):
        parts.append("对导数项应用滤波器 = 开")
    else:
        parts.append("对导数项应用滤波器 = 关")
    # Filter coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficient")
    if _v in (None, ''):
        parts.append("导数滤波器系数 = 100")
    else:
        parts.append("导数滤波器系数 = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("离散时间控制器中计算导数的方法 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("离散时间控制器中计算导数的方法 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("离散时间控制器中计算导数的方法 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散时间控制器中计算导数的方法 Forward = Trapezoidal")
    else:
        parts.append("离散时间控制器中计算导数的方法 Forward = " + _one(_v))
    # Add error (e) output：开关量，if/else 分支
    _v = _get(values, "Add error (e) output")
    if _v is None:
        parts.append("启用 e 输出端口 = 关")
    elif _on(_v):
        parts.append("启用 e 输出端口 = 开")
    else:
        parts.append("启用 e 输出端口 = 关")
    # Sample time (–1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (–1 for inherited)")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # FIS name：选择量，按文档取值分支
    _v = _get(values, "FIS name")
    if _v is None:
        parts.append("模糊推理系统 mamfis = object")
    elif _same(_v, "object"):
        parts.append("模糊推理系统 mamfis = object")
    elif _same(_v, "sugfis object"):
        parts.append("模糊推理系统 mamfis = sugfis object")
    elif _same(_v, "mamfistype2 object"):
        parts.append("模糊推理系统 mamfis = mamfistype2 object")
    elif _same(_v, "sugfistype2 object"):
        parts.append("模糊推理系统 mamfis = sugfistype2 object")
    elif _same(_v, "FIS file name in quotes"):
        parts.append("模糊推理系统 mamfis = FIS file name in quotes")
    elif _same(_v, "MAT file name in quotes"):
        parts.append("模糊推理系统 mamfis = MAT file name in quotes")
    else:
        parts.append("模糊推理系统 mamfis = " + _one(_v))
    # Number of samples for output discretization：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples for output discretization")
    if _v in (None, ''):
        parts.append("输出模糊集中的点数 = 101")
    else:
        parts.append("输出模糊集中的点数 = " + _one(_v))
    # Implement FIS as lookup table：开关量，if/else 分支
    _v = _get(values, "Implement FIS as lookup table")
    if _v is None:
        parts.append("将 FIS 转换为查找表 = 关")
    elif _on(_v):
        parts.append("将 FIS 转换为查找表 = 开")
    else:
        parts.append("将 FIS 转换为查找表 = 关")
    # Number of input breakpoints (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input breakpoints (samples)")
    if _v in (None, ''):
        parts.append("查找表断点数量 = 10")
    else:
        parts.append("查找表断点数量 = " + _one(_v))

