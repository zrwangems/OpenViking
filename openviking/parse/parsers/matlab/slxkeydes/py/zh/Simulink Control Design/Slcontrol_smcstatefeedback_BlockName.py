# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Sliding Mode/Linear_Sliding_Mode_Controller_State_Feedback.md
"""块描述：Slcontrol:smcstatefeedback:BlockName（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Slcontrol:smcstatefeedback:BlockName"
TITLE = "Linear Sliding Mode Controller (State Feedback)"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Sliding Mode/Linear_Sliding_Mode_Controller_State_Feedback.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "利用线性系统知识并使用状态反馈设计滑模控制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Linear Sliding Mode Controller (State Feedback) 模块，基于一类不确定线性系统，使用状态反馈方法实现滑模控制（SMC）。此模块的主要优势是提供两种基于线性被控对象模型自动设计滑模面的方法。您可以使用 Sliding Mode Controller (Reaching Law) 模块支持一般的非线性被控对象模型 (x˙=f(x)+g(x)u)，但需要自行设计滑模面 C。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "系统状态 scalar | vector"),
    ("r", "input", "参考信号 scalar | vector"),
    ("r.dot", "input", "参考信号的导数 scalar | vector"),
    ("u", "output", "控制作用 scalar | vector"),
    ("s(x)", "output", "切换函数值 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("A", "A", "状态矩阵", "value", "[0 1; 0 0]"),
    ("B", "B", "输入矩阵", "value", "[0; 1]"),
    ("C", "C", "输出矩阵", "value", "[1 0]"),
    ("Am", "Am", "参考模型状态矩阵", "value", "[0 1; 0 0]"),
    ("Bm", "Bm", "参考模型输入矩阵", "value", "[0; 1]"),
    ("Task Mode", "Task Mode", "操作模式", "choice", "Regulation"),
    ("Output Switching Function", "Output Switching Function", "输出切换函数", "toggle", "off"),
    ("Include derivative reference signal", "Include derivative reference signal", "从外部指定参考信号的导数", "toggle", "off"),
    ("Sr", "Sr", "用于参考跟踪的设计矩阵", "value", "0.1"),
    ("Tuning Method", "Tuning Method", "滑模面设计方法 Pole", "value", "Placement"),
    ("Pole Location", "Pole Location", "极点配置方法的极点位置", "value", "-1"),
    ("Weighted Matrix", "Weighted Matrix", "二次性能指标的加权矩阵", "value", "eye(2)"),
    ("Export Hyperplane Matrix S", "Export Hyperplane Matrix S", "将设计好的超平面矩阵发送到 MATLAB ® 工作区 button", "action", None),
    ("S", "S", "用户定义超平面矩阵", "value", "[1 1]"),
    ("Reaching Law", "Reaching Law", "趋近律 Constant", "value", "Rate"),
    ("Reaching Rate (η)", "Reaching Rate (η)", "趋近速率", "value", "0.01"),
    ("Control Gain (K)", "Control Gain (K)", "控制增益", "value", "0.01"),
    ("Power Rate Exponent (α)", "Power Rate Exponent (α)", "幂次趋近律指数", "value", "0.01"),
    ("Select Boundary Layer", "Select Boundary Layer", "边界层函数", "choice", "Sign"),
    ("Phi", "Phi", "边界层厚度", "value", "0.01"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "启用过零检测", "toggle", "off"),
    ("Time domain", "Time domain", "控制器时域", "choice", "Continuous-Time"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
    ("Integrator method", "Integrator method", "离散时间积分方法 Forward", "choice", "Euler"),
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
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v in (None, ''):
        parts.append("状态矩阵 = [0 1; 0 0]")
    else:
        parts.append("状态矩阵 = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v in (None, ''):
        parts.append("输入矩阵 = [0; 1]")
    else:
        parts.append("输入矩阵 = " + _one(_v))
    # C：要填值或数据，取实例值或占位符
    _v = _get(values, "C")
    if _v in (None, ''):
        parts.append("输出矩阵 = [1 0]")
    else:
        parts.append("输出矩阵 = " + _one(_v))
    # Am：要填值或数据，取实例值或占位符
    _v = _get(values, "Am")
    if _v in (None, ''):
        parts.append("参考模型状态矩阵 = [0 1; 0 0]")
    else:
        parts.append("参考模型状态矩阵 = " + _one(_v))
    # Bm：要填值或数据，取实例值或占位符
    _v = _get(values, "Bm")
    if _v in (None, ''):
        parts.append("参考模型输入矩阵 = [0; 1]")
    else:
        parts.append("参考模型输入矩阵 = " + _one(_v))
    # Task Mode：选择量，按文档取值分支
    _v = _get(values, "Task Mode")
    if _v is None:
        parts.append("操作模式 = Regulation")
    elif _same(_v, "Regulation"):
        parts.append("操作模式 = Regulation")
    elif _same(_v, "Reference Tracking"):
        parts.append("操作模式 = Reference Tracking")
    elif _same(_v, "Model-Reference Tracking"):
        parts.append("操作模式 = Model-Reference Tracking")
    else:
        parts.append("操作模式 = " + _one(_v))
    # Output Switching Function：开关量，if/else 分支
    _v = _get(values, "Output Switching Function")
    if _v is None:
        parts.append("输出切换函数 = 关")
    elif _on(_v):
        parts.append("输出切换函数 = 开")
    else:
        parts.append("输出切换函数 = 关")
    # Include derivative reference signal：开关量，if/else 分支
    _v = _get(values, "Include derivative reference signal")
    if _v is None:
        parts.append("从外部指定参考信号的导数 = 关")
    elif _on(_v):
        parts.append("从外部指定参考信号的导数 = 开")
    else:
        parts.append("从外部指定参考信号的导数 = 关")
    # Sr：要填值或数据，取实例值或占位符
    _v = _get(values, "Sr")
    if _v in (None, ''):
        parts.append("用于参考跟踪的设计矩阵 = 0.1")
    else:
        parts.append("用于参考跟踪的设计矩阵 = " + _one(_v))
    # Tuning Method：要填值或数据，取实例值或占位符
    _v = _get(values, "Tuning Method")
    if _v in (None, ''):
        parts.append("滑模面设计方法 Pole = Placement")
    else:
        parts.append("滑模面设计方法 Pole = " + _one(_v))
    # Pole Location：要填值或数据，取实例值或占位符
    _v = _get(values, "Pole Location")
    if _v in (None, ''):
        parts.append("极点配置方法的极点位置 = -1")
    else:
        parts.append("极点配置方法的极点位置 = " + _one(_v))
    # Weighted Matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Weighted Matrix")
    if _v in (None, ''):
        parts.append("二次性能指标的加权矩阵 = eye(2)")
    else:
        parts.append("二次性能指标的加权矩阵 = " + _one(_v))
    # Export Hyperplane Matrix S：按钮型，只有帮助说明
    parts.append("将设计好的超平面矩阵发送到 MATLAB ® 工作区")
    # S：要填值或数据，取实例值或占位符
    _v = _get(values, "S")
    if _v in (None, ''):
        parts.append("用户定义超平面矩阵 = [1 1]")
    else:
        parts.append("用户定义超平面矩阵 = " + _one(_v))
    # Reaching Law：要填值或数据，取实例值或占位符
    _v = _get(values, "Reaching Law")
    if _v in (None, ''):
        parts.append("趋近律 Constant = Rate")
    else:
        parts.append("趋近律 Constant = " + _one(_v))
    # Reaching Rate (η)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reaching Rate (η)")
    if _v in (None, ''):
        parts.append("趋近速率 = 0.01")
    else:
        parts.append("趋近速率 = " + _one(_v))
    # Control Gain (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control Gain (K)")
    if _v in (None, ''):
        parts.append("控制增益 = 0.01")
    else:
        parts.append("控制增益 = " + _one(_v))
    # Power Rate Exponent (α)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power Rate Exponent (α)")
    if _v in (None, ''):
        parts.append("幂次趋近律指数 = 0.01")
    else:
        parts.append("幂次趋近律指数 = " + _one(_v))
    # Select Boundary Layer：选择量，按文档取值分支
    _v = _get(values, "Select Boundary Layer")
    if _v is None:
        parts.append("边界层函数 = Sign")
    elif _same(_v, "Sign"):
        parts.append("边界层函数 = Sign")
    elif _same(_v, "Relay"):
        parts.append("边界层函数 = Relay")
    elif _same(_v, "Hyperbolic Tangent"):
        parts.append("边界层函数 = Hyperbolic Tangent")
    elif _same(_v, "Saturation"):
        parts.append("边界层函数 = Saturation")
    else:
        parts.append("边界层函数 = " + _one(_v))
    # Phi：要填值或数据，取实例值或占位符
    _v = _get(values, "Phi")
    if _v in (None, ''):
        parts.append("边界层厚度 = 0.01")
    else:
        parts.append("边界层厚度 = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 关")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # Time domain：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("控制器时域 = Continuous-Time")
    elif _same(_v, "Continuous-Time"):
        parts.append("控制器时域 = Continuous-Time")
    elif _same(_v, "Discrete-Time"):
        parts.append("控制器时域 = Discrete-Time")
    else:
        parts.append("控制器时域 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("离散时间积分方法 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("离散时间积分方法 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("离散时间积分方法 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散时间积分方法 Forward = Trapezoidal")
    else:
        parts.append("离散时间积分方法 Forward = " + _one(_v))

