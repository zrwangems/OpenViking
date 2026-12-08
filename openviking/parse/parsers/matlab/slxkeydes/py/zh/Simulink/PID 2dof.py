# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Continuous/PID_Controller_2DOF.md
"""块描述：PID 2dof（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PID 2dof"
TITLE = "PID Controller (2DOF)"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Continuous/PID_Controller_2DOF.md",
    "Simulink/Discrete/Discrete_PID_Controller_2DOF.md",
    "Control System Toolbox/Linear Parameter Varying/Discrete_Varying_2DOF_PID.md",
    "Control System Toolbox/Linear Parameter Varying/Varying_2DOF_PID.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "连续时间或离散时间二自由度 PID 控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PID Controller (2DOF) 模块实现一个二自由度 PID 控制器（PID、PI 或 PD）。该模块与时域参数设置为连续时间的 Discrete PID Controller (2DOF) 模块相同。 该模块基于参考信号与测得的系统输出之间的差异来生成输出信号。此模块根据您指定的设定点权重（b 和 c）来计算比例和导数作用的加权差异信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ref", "input", "参考信号 标量 | 向量"),
    ("Port_1( y )", "input", "测得的系统输出 标量 | 向量"),
    ("ydot", "input", "外部源的导数 标量 | 向量"),
    ("P", "input", "比例增益 标量 | 向量"),
    ("I", "input", "积分增益 标量 | 向量"),
    ("I*T s", "input", "积分增益乘以采样时间 标量 | 向量"),
    ("D", "input", "导数增益 标量 | 向量"),
    ("N", "input", "滤波器系数 标量 | 向量"),
    ("b", "input", "比例设定点权重 标量 | 向量"),
    ("c", "input", "导数设定点权重 标量 | 向量"),
    ("Reset", "input", "外部重置触发器 标量"),
    ("I 0", "input", "积分器初始条件 标量 | 向量"),
    ("D 0", "input", "滤波器初始条件 标量 | 向量"),
    ("up", "input", "输出饱和上限 标量 | 向量"),
    ("lo", "input", "输出饱和下限 标量 | 向量"),
    ("TR", "input", "跟踪信号 标量 | 向量"),
    ("T DTI", "input", "离散积分器时间 标量"),
    ("extAW", "input", "外部抗积分饱和算法 标量 | 向量"),
    ("Port_1( u )", "output", "控制器输出 标量 | 向量"),
    ("preInt", "output", "积分器之前的信号 标量 | 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Controller", "控制器", "控制器类型", "choice", "PID"),
    ("Form", "形式", "控制器结构", "choice", "Parallel"),
    ("Time domain", "时域", "指定连续时间或离散时间控制器", "choice", "Continuous-time"),
    ("PID Controller is inside a conditionally executed subsystem", "PID 控制器位于条件执行子系统内", "启用离散积分器时间端口", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的离散间隔", "value", "–1"),
    ("Integrator method", "积分器方法", "离散时间控制器中积分的计算方法", "choice", "Euler"),
    ("Filter method", "滤波器方法", "离散时间控制器中导数的计算方法", "choice", "Euler"),
    ("Source", "源", "控制器增益和滤波器系数的信源", "choice", "internal"),
    ("Proportional (P)", "比例(P)", "比例增益", "value", "1"),
    ("Integral (I)", "积分(I)", "积分增益", "value", "1"),
    ("Integral (I*Ts)", "积分 (I*Ts)", "积分增益乘以采样时间", "value", "1"),
    ("Use I*Ts", "使用 I*Ts", "使用积分增益乘以采样时间", "toggle", "off"),
    ("Derivative (D)", "导数(D)", "导数增益", "value", "0"),
    ("Use externally sourced derivative", "使用来自外部的导数", "指定在模块输入端口上的导数", "toggle", "off"),
    ("Use filtered derivative", "使用滤波导数", "将滤波器应用于导数项", "toggle", "on"),
    ("Filter coefficient (N)", "滤波器系数(N)", "导数滤波器系数", "value", "100"),
    ("Setpoint weight (b)", "设定点权重(b)", "比例设定点权重", "value", "1"),
    ("Setpoint weight (c)", "设定点权重(c)", "导数设定点权重", "value", "1"),
    ("Select tuning method", "选择调节方法", "用来自动调整控制器系数的工具 基于传递函数(PID", "choice", "(PID Tuner App)"),
    ("Enable zero-crossing detection", "启用过零检测", "在重置时以及在进入或退出饱和状态时检测过零点", "toggle", "on"),
    ("Integrator", "积分器", "积分器初始条件", "value", "0"),
    ("Filter", "滤波器", "滤波器初始条件", "value", "0"),
    ("Differentiator", "微分器", "未滤波的导数的初始条件", "value", "0"),
    ("Initial condition setting", "初始条件设置", "应用初始条件的位置", "choice", "Auto"),
    ("External reset", "外部重置", "用于重置积分器和滤波器值的触发器", "choice", "none"),
    ("Ignore reset when linearizing", "线性化时忽略重置", "强制线性化以忽略重置", "toggle", "off"),
    ("Enable tracking mode", "启用跟踪模式", "激活信号跟踪", "toggle", "off"),
    ("Tracking coefficient (Kt)", "跟踪系数(Kt)", "信号跟踪反馈环的增益", "value", "1"),
    ("Limit Output", "限制输出", "将模块输出限制为指定的饱和值", "toggle", "off"),
    ("Upper limit", "上限", "模块输出的饱和上限", "value", "Inf"),
    ("Lower limit", "下限", "模块输出的饱和下限", "value", "-Inf"),
    ("Ignore saturation when linearizing", "线性化时忽略饱和界限", "强制线性化以忽略输出限制", "toggle", "off"),
    ("Anti-windup method", "抗积分饱和方法", "积分器抗积分饱和方法", "choice", "none"),
    ("Back-calculation coefficient (Kb)", "反算系数(Kb)", "抗积分饱和反馈环的增益系数", "value", "1"),
    ("Integer rounding mode", "整数舍入模式", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("State name (e.g., 'position')", "状态名称(例如，'position')", "连续时间滤波器和积分器状态的名称", "value", "''"),
    ("State name", "状态名称", "离散时间滤波器和积分器状态的名称", "value", "string"),
    ("State name must resolve to Simulink signal object", "状态名称必须解析为 Simulink 信号对象", "要求将状态名称解析为信号对象", "toggle", "off"),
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
    # 控制器：选择量，按文档取值分支
    _v = _get(values, "Controller")
    if _v is None:
        parts.append("控制器类型 = PID")
    elif _same(_v, "PID"):
        parts.append("控制器类型 = PID")
    elif _same(_v, "PI"):
        parts.append("控制器类型 = PI")
    elif _same(_v, "PD"):
        parts.append("控制器类型 = PD")
    else:
        parts.append("控制器类型 = " + _one(_v))
    # 形式：选择量，按文档取值分支
    _v = _get(values, "Form")
    if _v is None:
        parts.append("控制器结构 = 并行")
    elif _same(_v, "Parallel"):
        parts.append("控制器结构 = 并行")
    elif _same(_v, "Ideal"):
        parts.append("控制器结构 = 理想")
    else:
        parts.append("控制器结构 = " + _one(_v))
    # 时域：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("指定连续时间或离散时间控制器 = 连续时间")
    elif _same(_v, "Continuous-time"):
        parts.append("指定连续时间或离散时间控制器 = 连续时间")
    elif _same(_v, "Discrete-time"):
        parts.append("指定连续时间或离散时间控制器 = 离散时间")
    else:
        parts.append("指定连续时间或离散时间控制器 = " + _one(_v))
    # PID 控制器位于条件执行子系统内：开关量，if/else 分支
    _v = _get(values, "PID Controller is inside a conditionally executed subsystem")
    if _v is None:
        parts.append("启用离散积分器时间端口 = 关")
    elif _on(_v):
        parts.append("启用离散积分器时间端口 = 开")
    else:
        parts.append("启用离散积分器时间端口 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的离散间隔 = -1")
    else:
        parts.append("采样之间的离散间隔 = " + _one(_v))
    # 积分器方法：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("离散时间控制器中积分的计算方法 = 前向欧拉")
    elif _same(_v, "Euler"):
        parts.append("离散时间控制器中积分的计算方法 = 前向欧拉")
    elif _same(_v, "Backward Euler"):
        parts.append("离散时间控制器中积分的计算方法 = 后向欧拉")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散时间控制器中积分的计算方法 = 梯形")
    else:
        parts.append("离散时间控制器中积分的计算方法 = " + _one(_v))
    # 滤波器方法：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("离散时间控制器中导数的计算方法 = 前向欧拉")
    elif _same(_v, "Euler"):
        parts.append("离散时间控制器中导数的计算方法 = 前向欧拉")
    elif _same(_v, "Backward Euler"):
        parts.append("离散时间控制器中导数的计算方法 = 后向欧拉")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散时间控制器中导数的计算方法 = 梯形")
    else:
        parts.append("离散时间控制器中导数的计算方法 = " + _one(_v))
    # 源：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("控制器增益和滤波器系数的信源 = 内部")
    elif _same(_v, "internal"):
        parts.append("控制器增益和滤波器系数的信源 = 内部")
    elif _same(_v, "external"):
        parts.append("控制器增益和滤波器系数的信源 = 外部")
    else:
        parts.append("控制器增益和滤波器系数的信源 = " + _one(_v))
    # 比例(P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional (P)")
    if _v in (None, ''):
        parts.append("比例增益 = 1")
    else:
        parts.append("比例增益 = " + _one(_v))
    # 积分(I)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I)")
    if _v in (None, ''):
        parts.append("积分增益 = 1")
    else:
        parts.append("积分增益 = " + _one(_v))
    # 积分 (I*Ts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I*Ts)")
    if _v in (None, ''):
        parts.append("积分增益乘以采样时间 = 1")
    else:
        parts.append("积分增益乘以采样时间 = " + _one(_v))
    # 使用 I*Ts：开关量，if/else 分支
    _v = _get(values, "Use I*Ts")
    if _v is None:
        parts.append("使用积分增益乘以采样时间 = 关")
    elif _on(_v):
        parts.append("使用积分增益乘以采样时间 = 开")
    else:
        parts.append("使用积分增益乘以采样时间 = 关")
    # 导数(D)：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative (D)")
    if _v in (None, ''):
        parts.append("导数增益 = 0")
    else:
        parts.append("导数增益 = " + _one(_v))
    # 使用来自外部的导数：开关量，if/else 分支
    _v = _get(values, "Use externally sourced derivative")
    if _v is None:
        parts.append("指定在模块输入端口上的导数 = 关")
    elif _on(_v):
        parts.append("指定在模块输入端口上的导数 = 开")
    else:
        parts.append("指定在模块输入端口上的导数 = 关")
    # 使用滤波导数：开关量，if/else 分支
    _v = _get(values, "Use filtered derivative")
    if _v is None:
        parts.append("将滤波器应用于导数项 = 开")
    elif _on(_v):
        parts.append("将滤波器应用于导数项 = 开")
    else:
        parts.append("将滤波器应用于导数项 = 关")
    # 滤波器系数(N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficient (N)")
    if _v in (None, ''):
        parts.append("导数滤波器系数 = 100")
    else:
        parts.append("导数滤波器系数 = " + _one(_v))
    # 设定点权重(b)：要填值或数据，取实例值或占位符
    _v = _get(values, "Setpoint weight (b)")
    if _v in (None, ''):
        parts.append("比例设定点权重 = 1")
    else:
        parts.append("比例设定点权重 = " + _one(_v))
    # 设定点权重(c)：要填值或数据，取实例值或占位符
    _v = _get(values, "Setpoint weight (c)")
    if _v in (None, ''):
        parts.append("导数设定点权重 = 1")
    else:
        parts.append("导数设定点权重 = " + _one(_v))
    # 选择调节方法：选择量，按文档取值分支
    _v = _get(values, "Select tuning method")
    if _v is None:
        parts.append("用来自动调整控制器系数的工具 基于传递函数(PID = 调节器)")
    elif _same(_v, "(PID Tuner App)"):
        parts.append("用来自动调整控制器系数的工具 基于传递函数(PID = 调节器)")
    elif _same(_v, "Frequency Response Based"):
        parts.append("用来自动调整控制器系数的工具 基于传递函数(PID = 基于频率响应")
    else:
        parts.append("用来自动调整控制器系数的工具 基于传递函数(PID = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("在重置时以及在进入或退出饱和状态时检测过零点 = 开")
    elif _on(_v):
        parts.append("在重置时以及在进入或退出饱和状态时检测过零点 = 开")
    else:
        parts.append("在重置时以及在进入或退出饱和状态时检测过零点 = 关")
    # 积分器：要填值或数据，取实例值或占位符
    _v = _get(values, "Integrator")
    if _v in (None, ''):
        parts.append("积分器初始条件 = 0")
    else:
        parts.append("积分器初始条件 = " + _one(_v))
    # 滤波器：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter")
    if _v in (None, ''):
        parts.append("滤波器初始条件 = 0")
    else:
        parts.append("滤波器初始条件 = " + _one(_v))
    # 微分器：要填值或数据，取实例值或占位符
    _v = _get(values, "Differentiator")
    if _v in (None, ''):
        parts.append("未滤波的导数的初始条件 = 0")
    else:
        parts.append("未滤波的导数的初始条件 = " + _one(_v))
    # 初始条件设置：选择量，按文档取值分支
    _v = _get(values, "Initial condition setting")
    if _v is None:
        parts.append("应用初始条件的位置 = 自动")
    elif _same(_v, "Auto"):
        parts.append("应用初始条件的位置 = 自动")
    elif _same(_v, "Output"):
        parts.append("应用初始条件的位置 = 输出")
    else:
        parts.append("应用初始条件的位置 = " + _one(_v))
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("用于重置积分器和滤波器值的触发器 = 无")
    elif _same(_v, "none"):
        parts.append("用于重置积分器和滤波器值的触发器 = 无")
    elif _same(_v, "rising"):
        parts.append("用于重置积分器和滤波器值的触发器 = 上升沿")
    elif _same(_v, "falling"):
        parts.append("用于重置积分器和滤波器值的触发器 = 下降沿")
    elif _same(_v, "either"):
        parts.append("用于重置积分器和滤波器值的触发器 = 任一沿")
    elif _same(_v, "level"):
        parts.append("用于重置积分器和滤波器值的触发器 = 电平")
    else:
        parts.append("用于重置积分器和滤波器值的触发器 = " + _one(_v))
    # 线性化时忽略重置：开关量，if/else 分支
    _v = _get(values, "Ignore reset when linearizing")
    if _v is None:
        parts.append("强制线性化以忽略重置 = 关")
    elif _on(_v):
        parts.append("强制线性化以忽略重置 = 开")
    else:
        parts.append("强制线性化以忽略重置 = 关")
    # 启用跟踪模式：开关量，if/else 分支
    _v = _get(values, "Enable tracking mode")
    if _v is None:
        parts.append("激活信号跟踪 = 关")
    elif _on(_v):
        parts.append("激活信号跟踪 = 开")
    else:
        parts.append("激活信号跟踪 = 关")
    # 跟踪系数(Kt)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tracking coefficient (Kt)")
    if _v in (None, ''):
        parts.append("信号跟踪反馈环的增益 = 1")
    else:
        parts.append("信号跟踪反馈环的增益 = " + _one(_v))
    # 限制输出：开关量，if/else 分支
    _v = _get(values, "Limit Output")
    if _v is None:
        parts.append("将模块输出限制为指定的饱和值 = 关")
    elif _on(_v):
        parts.append("将模块输出限制为指定的饱和值 = 开")
    else:
        parts.append("将模块输出限制为指定的饱和值 = 关")
    # 上限：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit")
    if _v in (None, ''):
        parts.append("模块输出的饱和上限 = Inf")
    else:
        parts.append("模块输出的饱和上限 = " + _one(_v))
    # 下限：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit")
    if _v in (None, ''):
        parts.append("模块输出的饱和下限 = -Inf")
    else:
        parts.append("模块输出的饱和下限 = " + _one(_v))
    # 线性化时忽略饱和界限：开关量，if/else 分支
    _v = _get(values, "Ignore saturation when linearizing")
    if _v is None:
        parts.append("强制线性化以忽略输出限制 = 关")
    elif _on(_v):
        parts.append("强制线性化以忽略输出限制 = 开")
    else:
        parts.append("强制线性化以忽略输出限制 = 关")
    # 抗积分饱和方法：选择量，按文档取值分支
    _v = _get(values, "Anti-windup method")
    if _v is None:
        parts.append("积分器抗积分饱和方法 = 无")
    elif _same(_v, "none"):
        parts.append("积分器抗积分饱和方法 = 无")
    elif _same(_v, "back-calculation"):
        parts.append("积分器抗积分饱和方法 = 反算")
    elif _same(_v, "clamping"):
        parts.append("积分器抗积分饱和方法 = 钳位")
    elif _same(_v, "external"):
        parts.append("积分器抗积分饱和方法 = 外部")
    else:
        parts.append("积分器抗积分饱和方法 = " + _one(_v))
    # 反算系数(Kb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Back-calculation coefficient (Kb)")
    if _v in (None, ''):
        parts.append("抗积分饱和反馈环的增益系数 = 1")
    else:
        parts.append("抗积分饱和反馈环的增益系数 = " + _one(_v))
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = 向下")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # 锁定数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # 状态名称(例如，'position')：要填值或数据，取实例值或占位符
    _v = _get(values, "State name (e.g., 'position')")
    if _v in (None, ''):
        parts.append("连续时间滤波器和积分器状态的名称 = ''")
    else:
        parts.append("连续时间滤波器和积分器状态的名称 = " + _one(_v))
    # 状态名称：要填值或数据，取实例值或占位符
    _v = _get(values, "State name")
    if _v in (None, ''):
        parts.append("离散时间滤波器和积分器状态的名称 = 空字符串")
    else:
        parts.append("离散时间滤波器和积分器状态的名称 = " + _one(_v))
    # 状态名称必须解析为 Simulink 信号对象：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("要求将状态名称解析为信号对象 = 关")
    elif _on(_v):
        parts.append("要求将状态名称解析为信号对象 = 开")
    else:
        parts.append("要求将状态名称解析为信号对象 = 关")

