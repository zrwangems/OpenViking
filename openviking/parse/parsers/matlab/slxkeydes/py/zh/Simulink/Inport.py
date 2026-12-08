# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Quick Insert/Ports & Subsystems/Inport.md
"""块描述：Inport（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Inport"
TITLE = "Inport"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Quick Insert/Ports & Subsystems/Inport.md",
    "Simulink/Ports & Subsystems/In_Bus_Element.md",
    "Simulink/Signal Routing/Bus_Element_In.md",
    "Simulink/Sources/In_Bus_Element.md",
    "Simulink/Commonly Used Blocks/In1.md",
    "Simulink/Ports & Subsystems/In1.md",
    "Simulink/Sources/In1.md",
    "Simulink/Quick Insert/Ports & Subsystems/Input.md",
    "Simulink/Ports & Subsystems/Function_Element_Call.md",
    "RF Blockset/Circuit Envelope/Utilities/Inport.md",
    "HDL Coder/Ports & Subsystems/In_Bus_Element.md",
    "HDL Coder/Signal Routing/Bus_Element_In.md",
    "HDL Coder/Sources/In_Bus_Element.md",
    "HDL Coder/Commonly Used Blocks/In1.md",
    "HDL Coder/Ports & Subsystems/In1.md",
    "HDL Coder/Sources/In1.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为子系统或外部输入创建输入端口"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Inport 模块将信号从系统外部链接到系统内。 软件根据以下规则分配 Inport 模块端口号： 根级系统或子系统中的 Inport 模块按顺序编号，从 1 开始、如果添加 Inport 模块，标签将是下一个可用的编号、如果您删除一个 Inport 模块，其他端口号会重新编号，以确保 Inport 模块的连续的且没有遗漏任何编号、如果将 Inport 模块复制到系统中，其端口号不会重新编号，除非当前编号与系统中已存在的输入端口发生冲突。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "输入信号 标量 | 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port number", "端口号", "端口在父模块上的位置", "value", "1"),
    ("Icon display", "图标显示", "图标显示", "choice", "Port number"),
    ("Latch input by delaying outside signal", "通过延迟外部信号锁存输入", "通过延迟锁存信号的选项", "toggle", "off"),
    ("Latch input for feedback signals of function-call subsystem outputs", "针对函数调用子系统输出的反馈信号锁存输入", "锁存信号以防止更改", "toggle", "off"),
    ("Connect Inputs", "连接输入", "打开根输入端口映射器工具的选项 按钮", "action", None),
    ("Output function call", "输出函数调用", "产生函数调用事件的选项", "toggle", "off"),
    ("Minimum", "最小", "最小输出值", "value", "[]"),
    ("Maximum", "最大", "最大输出值", "value", "[]"),
    ("Data type", "数据类型", "输出数据类型", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "锁定输出数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型的选项", "toggle", "off"),
    ("Output as nonvirtual bus", "以非虚拟总线输出", "指定总线输出的虚拟性的选项", "toggle", "off"),
    ("Unit (e.g., m, m/s^2, N*m)", "单位(例如，m、m/s^2、N*m)", "模块的输入信号的物理单位", "choice", "inherit"),
    ("Port dimensions (-1 for inherited)", "端口维度(-1 表示继承)", "端口维度", "value", "-1"),
    ("Variable-size signal", "可变大小信号", "允许或不允许可变大小信号的选项", "choice", "Inherit"),
    ("Signal type", "信号类型", "输出信号类型", "choice", "auto"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "指定采样时间的选项", "value", "-1"),
    ("Interpolate data", "数据插值", "对输出数据进行线性插值的选项", "toggle", "on"),
    ("Events", "事件", "根据流入端口的数据流触发模型分区的选项 事件触发器对象的元胞数组", "value", None),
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
    # 端口号：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number")
    if _v in (None, ''):
        parts.append("端口在父模块上的位置 = 1")
    else:
        parts.append("端口在父模块上的位置 = " + _one(_v))
    # 图标显示：选择量，按文档取值分支
    _v = _get(values, "Icon display")
    if _v is None:
        parts.append("图标显示 = 端口号")
    elif _same(_v, "Port number"):
        parts.append("图标显示 = 端口号")
    elif _same(_v, "Signal name"):
        parts.append("图标显示 = 信号名称")
    elif _same(_v, "Port number and signal name"):
        parts.append("图标显示 = 端口号和信号名称")
    else:
        parts.append("图标显示 = " + _one(_v))
    # 通过延迟外部信号锁存输入：开关量，if/else 分支
    _v = _get(values, "Latch input by delaying outside signal")
    if _v is None:
        parts.append("通过延迟锁存信号的选项 = 关")
    elif _on(_v):
        parts.append("通过延迟锁存信号的选项 = 开")
    else:
        parts.append("通过延迟锁存信号的选项 = 关")
    # 针对函数调用子系统输出的反馈信号锁存输入：开关量，if/else 分支
    _v = _get(values, "Latch input for feedback signals of function-call subsystem outputs")
    if _v is None:
        parts.append("锁存信号以防止更改 = 关")
    elif _on(_v):
        parts.append("锁存信号以防止更改 = 开")
    else:
        parts.append("锁存信号以防止更改 = 关")
    # 连接输入：按钮型，只有帮助说明
    parts.append("打开根输入端口映射器工具的选项")
    # 输出函数调用：开关量，if/else 分支
    _v = _get(values, "Output function call")
    if _v is None:
        parts.append("产生函数调用事件的选项 = 关")
    elif _on(_v):
        parts.append("产生函数调用事件的选项 = 开")
    else:
        parts.append("产生函数调用事件的选项 = 关")
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("最小输出值 = []")
    else:
        parts.append("最小输出值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("最大输出值 = []")
    else:
        parts.append("最大输出值 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: auto")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 锁定输出数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型的选项 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型的选项 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型的选项 = 关")
    # 以非虚拟总线输出：开关量，if/else 分支
    _v = _get(values, "Output as nonvirtual bus")
    if _v is None:
        parts.append("指定总线输出的虚拟性的选项 = 关")
    elif _on(_v):
        parts.append("指定总线输出的虚拟性的选项 = 开")
    else:
        parts.append("指定总线输出的虚拟性的选项 = 关")
    # 单位(例如，m、m/s^2、N*m)：选择量，按文档取值分支
    _v = _get(values, "Unit (e.g., m, m/s^2, N*m)")
    if _v is None:
        parts.append("模块的输入信号的物理单位 = inherit")
    elif _same(_v, "inherit"):
        parts.append("模块的输入信号的物理单位 = inherit")
    else:
        parts.append("模块的输入信号的物理单位 = " + _one(_v))
    # 端口维度(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Port dimensions (-1 for inherited)")
    if _v in (None, ''):
        parts.append("端口维度 = -1")
    else:
        parts.append("端口维度 = " + _one(_v))
    # 可变大小信号：选择量，按文档取值分支
    _v = _get(values, "Variable-size signal")
    if _v is None:
        parts.append("允许或不允许可变大小信号的选项 = 继承")
    elif _same(_v, "Inherit"):
        parts.append("允许或不允许可变大小信号的选项 = 继承")
    elif _same(_v, "No"):
        parts.append("允许或不允许可变大小信号的选项 = 否")
    elif _same(_v, "Yes"):
        parts.append("允许或不允许可变大小信号的选项 = 是")
    else:
        parts.append("允许或不允许可变大小信号的选项 = " + _one(_v))
    # 信号类型：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("输出信号类型 = 自动")
    elif _same(_v, "auto"):
        parts.append("输出信号类型 = 自动")
    elif _same(_v, "real"):
        parts.append("输出信号类型 = 实数")
    elif _same(_v, "complex"):
        parts.append("输出信号类型 = 复")
    else:
        parts.append("输出信号类型 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("指定采样时间的选项 = -1")
    else:
        parts.append("指定采样时间的选项 = " + _one(_v))
    # 数据插值：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("对输出数据进行线性插值的选项 = 开")
    elif _on(_v):
        parts.append("对输出数据进行线性插值的选项 = 开")
    else:
        parts.append("对输出数据进行线性插值的选项 = 关")
    # 事件：要填值或数据，取实例值或占位符
    _v = _get(values, "Events")
    if _v not in (None, ''):
        parts.append("根据流入端口的数据流触发模型分区的选项 事件触发器对象的元胞数组 = " + _one(_v))

