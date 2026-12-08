# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Adaptive Filters/LMS_Update.md
"""块描述：dsp.simulink.LMSUpdate（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.LMSUpdate"
TITLE = "LMS Update"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Adaptive Filters/LMS_Update.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计最小均方 (LMS) 自适应滤波器的权重"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "LMS Update 模块估计最小均方 (LMS) 自适应滤波器的权重。将 data 和 error 指定为输入，模块基于 Algorithm 参数中指定的算法计算滤波器权重。有关算法的更多详细信息，请参阅算法。 可以使用 Adaptive filter mode 参数将模块配置为作为抽头延迟线 FIR 滤波器或自适应线性组合器运行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "数据输入 scalar | column vector"),
    ("Error", "input", "Error scalar | column vector"),
    ("Mu", "input", "滤波器自适应步长 0.1 | scalar in the range [0,1]"),
    ("Adapt", "input", "更新滤波器权重 real scalar | vector"),
    ("Reset", "input", "重置滤波器权重 real scalar"),
    ("Wts", "output", "滤波器权重 row vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Algorithm", "Algorithm", "LMS 自适应算法", "choice", "LMS"),
    ("Filter length", "Filter length", "将每个自适应滤波器的长度 L 指定为正整数。 当有 N 个自适应滤波器时，模块通过 Wts 输出端口生成的权重向量是", "value", "32"),
    ("Number of adaptive filters", "Number of adaptive filters", "将模块支持的自适应滤波器数量 N 指定为正整数。 当将此值指定为大于 1 的整数时，可以通过提供长度为 N 的逻辑向量作为 Adapt 输入，在运行期间选择每个滤波器独立进行自适应。假定所有滤波器都在同一输入上运行，并具有公共步长、泄漏因子和重置输入。 模块通过 Wts 输出端口生成的权重为 N×L 矩阵，其中 L 是每个滤波器的长度。 有关显示如何自适应多个滤波器的示例，请参阅使用 LMS", "value", "1"),
    ("Step size source", "Step size source", "Property — 使用 Step size", "choice", "Property"),
    ("Step size (mu)", "Step size (mu)", "Leakage factor", "value", "0.1"),
    ("Leakage factor (0 to 1)", "Leakage factor (0 to 1)", "泄漏因子", "value", "1.0"),
    ("Initial value of filter weights", "Initial value of filter weights", "滤波器权重的初始值", "value", "0"),
    ("Adaptive filter mode", "Adaptive filter mode", "将自适应滤波器模式指定为以下之一： Tapped delay-line FIR filter –– 模块将自适应滤波器的可变部分假定为抽头延迟线 FIR 滤波器。在此模式下，输入采样使用以下方程相关联： u", "choice", "FIR filter"),
    ("Enable adapt input", "Enable adapt input", "更新滤波器权重", "toggle", "off"),
    ("Enable reset input", "Enable reset input", "重置滤波器权重", "toggle", "off"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("LMS 自适应算法 = LMS")
    elif _same(_v, "LMS"):
        parts.append("LMS 自适应算法 = LMS")
    elif _same(_v, "Normalized LMS"):
        parts.append("LMS 自适应算法 = Normalized LMS")
    elif _same(_v, "Sign—Error LMS"):
        parts.append("LMS 自适应算法 = Sign—Error LMS")
    elif _same(_v, "Sign—Data LMS"):
        parts.append("LMS 自适应算法 = Sign—Data LMS")
    elif _same(_v, "Sign—Sign LMS"):
        parts.append("LMS 自适应算法 = Sign—Sign LMS")
    else:
        parts.append("LMS 自适应算法 = " + _one(_v))
    # Filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter length")
    if _v in (None, ''):
        parts.append("将每个自适应滤波器的长度 L 指定为正整数。 当有 N 个自适应滤波器时，模块通过 Wts 输出端口生成的权重向量是 = N×L 矩阵。 32")
    else:
        parts.append("将每个自适应滤波器的长度 L 指定为正整数。 当有 N 个自适应滤波器时，模块通过 Wts 输出端口生成的权重向量是 = " + _one(_v))
    # Number of adaptive filters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of adaptive filters")
    if _v in (None, ''):
        parts.append("将模块支持的自适应滤波器数量 N 指定为正整数。 当将此值指定为大于 1 的整数时，可以通过提供长度为 N 的逻辑向量作为 Adapt 输入，在运行期间选择每个滤波器独立进行自适应。假定所有滤波器都在同一输入上运行，并具有公共步长、泄漏因子和重置输入。 模块通过 Wts 输出端口生成的权重为 N×L 矩阵，其中 L 是每个滤波器的长度。 有关显示如何自适应多个滤波器的示例，请参阅使用 LMS = Update 模块自适应多个滤波器。 1")
    else:
        parts.append("将模块支持的自适应滤波器数量 N 指定为正整数。 当将此值指定为大于 1 的整数时，可以通过提供长度为 N 的逻辑向量作为 Adapt 输入，在运行期间选择每个滤波器独立进行自适应。假定所有滤波器都在同一输入上运行，并具有公共步长、泄漏因子和重置输入。 模块通过 Wts 输出端口生成的权重为 N×L 矩阵，其中 L 是每个滤波器的长度。 有关显示如何自适应多个滤波器的示例，请参阅使用 LMS = " + _one(_v))
    # Step size source：选择量，按文档取值分支
    _v = _get(values, "Step size source")
    if _v is None:
        parts.append("Property — 使用 Step size = (mu) 参数指定滤波器自适应大小。 Input port — 使用 Mu 输入端口传递滤波器自适应大小。 Property")
    elif _same(_v, "Property"):
        parts.append("Property — 使用 Step size = (mu) 参数指定滤波器自适应大小。 Input port — 使用 Mu 输入端口传递滤波器自适应大小。 Property")
    elif _same(_v, "Input port"):
        parts.append("Property — 使用 Step size = Input port")
    else:
        parts.append("Property — 使用 Step size = " + _one(_v))
    # Step size (mu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size (mu)")
    if _v in (None, ''):
        parts.append("Leakage factor = (0 到 1) 通过减少滤波器系数偏离其最优值的漂移，防止滤波器系数无界增长。Leakage factor 为 1.0 表示无泄漏。如果遇到系数漂移，即围绕最优解的较大波动，请减小 Leakage factor，直到系数波动变小。 此参数可调。即使在仿真期间也可以更改其值。 0.1")
    else:
        parts.append("Leakage factor = " + _one(_v))
    # Leakage factor (0 to 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Leakage factor (0 to 1)")
    if _v in (None, ''):
        parts.append("泄漏因子 = 1.0")
    else:
        parts.append("泄漏因子 = " + _one(_v))
    # Initial value of filter weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value of filter weights")
    if _v in (None, ''):
        parts.append("滤波器权重的初始值 = 0")
    else:
        parts.append("滤波器权重的初始值 = " + _one(_v))
    # Adaptive filter mode：选择量，按文档取值分支
    _v = _get(values, "Adaptive filter mode")
    if _v is None:
        parts.append("将自适应滤波器模式指定为以下之一： Tapped delay-line FIR filter –– 模块将自适应滤波器的可变部分假定为抽头延迟线 FIR 滤波器。在此模式下，输入采样使用以下方程相关联： u = ( n ) = [ u ( n ), u ( n − 1 ),..., u ( n − L + 1 ) ] 其中 n 是当前时间索引，L 是 Filter length 参数中指定的自适应滤波器长度。 在此模式下，模块接受标量输入采样。模块算法会缓冲这些采样以形成 u ( n ) 向量。 Adaptive linear combiner –– 模块不会缓冲输入采样，并且提供给模块的输入必须是与 Filter length 参数长度相等的列向量。在这种情况下，输入采样之间没有关系。 有关更多详细信息，请参阅算法。 Tapped delay-line FIR filter")
    elif _same(_v, "FIR filter"):
        parts.append("将自适应滤波器模式指定为以下之一： Tapped delay-line FIR filter –– 模块将自适应滤波器的可变部分假定为抽头延迟线 FIR 滤波器。在此模式下，输入采样使用以下方程相关联： u = ( n ) = [ u ( n ), u ( n − 1 ),..., u ( n − L + 1 ) ] 其中 n 是当前时间索引，L 是 Filter length 参数中指定的自适应滤波器长度。 在此模式下，模块接受标量输入采样。模块算法会缓冲这些采样以形成 u ( n ) 向量。 Adaptive linear combiner –– 模块不会缓冲输入采样，并且提供给模块的输入必须是与 Filter length 参数长度相等的列向量。在这种情况下，输入采样之间没有关系。 有关更多详细信息，请参阅算法。 Tapped delay-line FIR filter")
    elif _same(_v, "Adaptive linear combiner"):
        parts.append("将自适应滤波器模式指定为以下之一： Tapped delay-line FIR filter –– 模块将自适应滤波器的可变部分假定为抽头延迟线 FIR 滤波器。在此模式下，输入采样使用以下方程相关联： u = Adaptive linear combiner")
    else:
        parts.append("将自适应滤波器模式指定为以下之一： Tapped delay-line FIR filter –– 模块将自适应滤波器的可变部分假定为抽头延迟线 FIR 滤波器。在此模式下，输入采样使用以下方程相关联： u = " + _one(_v))
    # Enable adapt input：开关量，if/else 分支
    _v = _get(values, "Enable adapt input")
    if _v is None:
        parts.append("更新滤波器权重 = 关")
    elif _on(_v):
        parts.append("更新滤波器权重 = 开")
    else:
        parts.append("更新滤波器权重 = 关")
    # Enable reset input：开关量，if/else 分支
    _v = _get(values, "Enable reset input")
    if _v is None:
        parts.append("重置滤波器权重 = 关")
    elif _on(_v):
        parts.append("重置滤波器权重 = 开")
    else:
        parts.append("重置滤波器权重 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

