# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Autotuning/Change_Operating_Points.md
"""块描述：ChangeOperatingPoint（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ChangeOperatingPoint"
TITLE = "Change Operating Points"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Change_Operating_Points.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "仿真期间在工作点之间切换"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Change Operating Points 模块允许您在仿真期间管理和切换工作点。您可以在以下配置之一中使用该模块： 从工作区导入预定义的工作数据，并在仿真期间在工作范围之间切换、在仿真期间在指定的时间或事件处自动创建快照，以获取指定范围内的工作点数据。例如，对于电机模型，您可以在以下位置创建快照：、3 秒、5 秒和 7 秒处（基于时间）、2000、5000 和 8000 rpm 处（基于事件）。 当您有预定义的工作点数据时，您可以在增益调度控制器调节工作流中使用此模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("systeminputs_in", "input", "系统输入 数组"),
    ("enable/disable", "input", "启用和禁用更改工作点 标量"),
    ("autotuning times", "input", "用于启动自动调节的时间向量 向量"),
    ("next OP", "input", "下一个工作点 标量"),
    ("y", "input", "被控对象输出 标量 | 向量"),
    ("enable autotuning", "input", "启用或禁用自动调节 标量"),
    ("snapshot trigger", "input", "快照触发器 向量"),
    ("systeminputs_out", "output", "工作点输出 总线"),
    ("start_stop", "output", "启动和停止自动调节的信号 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operating mode", "工作模式", "工作点数据的模式", "choice", "Import operating points"),
    ("Input method", "输入方法", "工作点数据的输入方法", "choice", "Manually edit table"),
    ("Number of inputs", "输入数目", "模型输入的数目", "value", "3"),
    ("Workspace", "工作区", "要导入工作点数据的工作区", "choice", "Base workspace"),
    ("Data dictionary name", "数据字典名称", "数据字典名称", "choice", "myDataDictionary.sldd"),
    ("Operating point variable", "工作点变量", "工作点变量的名称", "choice", "myOperatingPoint"),
    ("Snapshot mode", "快照模式", "工作点快照模式", "choice", "Time-based"),
    ("Snapshot times (sec)", "快照时间(秒)", "仿真快照时间", "value", "[0 1 2]"),
    ("Use external source", "使用外部源", "对快照时间使用输入端口", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样时间", "value", "-1"),
    ("Operating point definitions", "工作点定义", "工作点数据 多个表条目", "value", None),
    ("Bus name", "总线名称", "总线对象的名称", "choice", "scdPlantOPsBusObject"),
    ("Specify bus name", "指定总线名称", "指定总线名称", "toggle", "off"),
    ("Data Type", "数据类型", "浮点精度", "choice", "Double"),
    ("Use block for autotuning", "使用模块进行自动调节", "使用模块进行 PID 自动调节的工作流", "toggle", "on"),
    ("Method for starting autotuning", "启动自动调节的方法", "启动自动调节的方法", "value", None),
    ("Add enable/disable port for autotuning", "为自动调节添加启用/禁用端口", "为自动调节添加启用/禁用端口", "toggle", "off"),
    ("Autotuning time span (sec)", "自动调节时间跨度(秒)", "自动调节试验持续时间", "value", "10"),
    ("Number of samples to start autotuning after reaching steady-state", "达到稳态后开始自动调节所需的采样数", "启动自动调节的延迟", "value", "2"),
    ("Transition method", "过渡方法", "工作点过渡方法", "choice", "(from operating point table)"),
    ("Change operating point algorithm", "更改工作点算法", "工作点过渡算法", "choice", "Step"),
    ("Rising slew rate (/sec)", "上升沿压摆率(/秒)", "递增输入的导数的限制", "value", "1"),
    ("Falling slew rate (/sec)", "下降沿压摆率(/秒)", "递减输入的导数的限制", "value", "-1"),
    ("Number of samples to transition after reaching steady-state", "达到稳态后过渡采样数", "过渡工作点的延迟", "value", "2"),
    ("Number of samples to transition after completing autotuning", "完成自动调节后过渡采样数", "过渡工作点的延迟", "value", "2"),
    ("Settling time upper bounds", "稳定时间上界", "稳定时间的上界", "value", "[1.1 2.1 3.1]"),
    ("Settling time lower bounds", "稳定时间下界", "稳定时间的下界", "value", "[0.9 1.9 2.9]"),
    ("Settling time interval", "稳定时间间隔", "稳定时间间隔", "value", "5"),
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
    # 工作模式：选择量，按文档取值分支
    _v = _get(values, "Operating mode")
    if _v is None:
        parts.append("工作点数据的模式 = 导入工作点")
    elif _same(_v, "Import operating points"):
        parts.append("工作点数据的模式 = 导入工作点")
    elif _same(_v, "Snapshot operating points"):
        parts.append("工作点数据的模式 = 创建工作点快照")
    else:
        parts.append("工作点数据的模式 = " + _one(_v))
    # 输入方法：选择量，按文档取值分支
    _v = _get(values, "Input method")
    if _v is None:
        parts.append("工作点数据的输入方法 = 手动编辑表")
    elif _same(_v, "Manually edit table"):
        parts.append("工作点数据的输入方法 = 手动编辑表")
    elif _same(_v, "Automatically fill Table"):
        parts.append("工作点数据的输入方法 = 自动填充表")
    else:
        parts.append("工作点数据的输入方法 = " + _one(_v))
    # 输入数目：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("模型输入的数目 = 3")
    else:
        parts.append("模型输入的数目 = " + _one(_v))
    # 工作区：选择量，按文档取值分支
    _v = _get(values, "Workspace")
    if _v is None:
        parts.append("要导入工作点数据的工作区 = 基础工作区")
    elif _same(_v, "Base workspace"):
        parts.append("要导入工作点数据的工作区 = 基础工作区")
    elif _same(_v, "Model workspace"):
        parts.append("要导入工作点数据的工作区 = 模型工作区")
    elif _same(_v, "Data dictionary"):
        parts.append("要导入工作点数据的工作区 = 数据字典")
    else:
        parts.append("要导入工作点数据的工作区 = " + _one(_v))
    # 数据字典名称：选择量，按文档取值分支
    _v = _get(values, "Data dictionary name")
    if _v is None:
        parts.append("数据字典名称 = myDataDictionary.sldd")
    elif _same(_v, "myDataDictionary.sldd"):
        parts.append("数据字典名称 = myDataDictionary.sldd")
    elif _same(_v, "string"):
        parts.append("数据字典名称 = 字符串")
    else:
        parts.append("数据字典名称 = " + _one(_v))
    # 工作点变量：选择量，按文档取值分支
    _v = _get(values, "Operating point variable")
    if _v is None:
        parts.append("工作点变量的名称 = myOperatingPoint")
    elif _same(_v, "myOperatingPoint"):
        parts.append("工作点变量的名称 = myOperatingPoint")
    elif _same(_v, "string"):
        parts.append("工作点变量的名称 = 字符串")
    else:
        parts.append("工作点变量的名称 = " + _one(_v))
    # 快照模式：选择量，按文档取值分支
    _v = _get(values, "Snapshot mode")
    if _v is None:
        parts.append("工作点快照模式 = 基于时间")
    elif _same(_v, "Time-based"):
        parts.append("工作点快照模式 = 基于时间")
    elif _same(_v, "Event-based"):
        parts.append("工作点快照模式 = 基于事件")
    else:
        parts.append("工作点快照模式 = " + _one(_v))
    # 快照时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Snapshot times (sec)")
    if _v in (None, ''):
        parts.append("仿真快照时间 = [0 1 2]")
    else:
        parts.append("仿真快照时间 = " + _one(_v))
    # 使用外部源：开关量，if/else 分支
    _v = _get(values, "Use external source")
    if _v is None:
        parts.append("对快照时间使用输入端口 = 关")
    elif _on(_v):
        parts.append("对快照时间使用输入端口 = 开")
    else:
        parts.append("对快照时间使用输入端口 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # 工作点定义：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating point definitions")
    if _v not in (None, ''):
        parts.append("工作点数据 多个表条目 = " + _one(_v))
    # 总线名称：选择量，按文档取值分支
    _v = _get(values, "Bus name")
    if _v is None:
        parts.append("总线对象的名称 = scdPlantOPsBusObject")
    elif _same(_v, "scdPlantOPsBusObject"):
        parts.append("总线对象的名称 = scdPlantOPsBusObject")
    elif _same(_v, "string"):
        parts.append("总线对象的名称 = 字符串")
    else:
        parts.append("总线对象的名称 = " + _one(_v))
    # 指定总线名称：开关量，if/else 分支
    _v = _get(values, "Specify bus name")
    if _v is None:
        parts.append("指定总线名称 = 关")
    elif _on(_v):
        parts.append("指定总线名称 = 开")
    else:
        parts.append("指定总线名称 = 关")
    # 数据类型：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("浮点精度 = Double")
    elif _same(_v, "Double"):
        parts.append("浮点精度 = Double")
    elif _same(_v, "Single"):
        parts.append("浮点精度 = Single")
    else:
        parts.append("浮点精度 = " + _one(_v))
    # 使用模块进行自动调节：开关量，if/else 分支
    _v = _get(values, "Use block for autotuning")
    if _v is None:
        parts.append("使用模块进行 PID 自动调节的工作流 = 开")
    elif _on(_v):
        parts.append("使用模块进行 PID 自动调节的工作流 = 开")
    else:
        parts.append("使用模块进行 PID 自动调节的工作流 = 关")
    # 启动自动调节的方法：要填值或数据，取实例值或占位符
    _v = _get(values, "Method for starting autotuning")
    if _v not in (None, ''):
        parts.append("启动自动调节的方法 = " + _one(_v))
    # 为自动调节添加启用/禁用端口：开关量，if/else 分支
    _v = _get(values, "Add enable/disable port for autotuning")
    if _v is None:
        parts.append("为自动调节添加启用/禁用端口 = 关")
    elif _on(_v):
        parts.append("为自动调节添加启用/禁用端口 = 开")
    else:
        parts.append("为自动调节添加启用/禁用端口 = 关")
    # 自动调节时间跨度(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Autotuning time span (sec)")
    if _v in (None, ''):
        parts.append("自动调节试验持续时间 = 10")
    else:
        parts.append("自动调节试验持续时间 = " + _one(_v))
    # 达到稳态后开始自动调节所需的采样数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to start autotuning after reaching steady-state")
    if _v in (None, ''):
        parts.append("启动自动调节的延迟 = 2")
    else:
        parts.append("启动自动调节的延迟 = " + _one(_v))
    # 过渡方法：选择量，按文档取值分支
    _v = _get(values, "Transition method")
    if _v is None:
        parts.append("工作点过渡方法 = 内部时间向量(来自工作点表)")
    elif _same(_v, "(from operating point table)"):
        parts.append("工作点过渡方法 = 内部时间向量(来自工作点表)")
    elif _same(_v, "Time after reaching steady-state"):
        parts.append("工作点过渡方法 = 达到稳态后时间")
    elif _same(_v, "Time after completing autotuning"):
        parts.append("工作点过渡方法 = 完成自动调节后时间")
    elif _same(_v, "External trigger"):
        parts.append("工作点过渡方法 = 外部触发器")
    else:
        parts.append("工作点过渡方法 = " + _one(_v))
    # 更改工作点算法：选择量，按文档取值分支
    _v = _get(values, "Change operating point algorithm")
    if _v is None:
        parts.append("工作点过渡算法 = 阶跃")
    elif _same(_v, "Step"):
        parts.append("工作点过渡算法 = 阶跃")
    elif _same(_v, "Ramp"):
        parts.append("工作点过渡算法 = 斜坡")
    else:
        parts.append("工作点过渡算法 = " + _one(_v))
    # 上升沿压摆率(/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rising slew rate (/sec)")
    if _v in (None, ''):
        parts.append("递增输入的导数的限制 = 1")
    else:
        parts.append("递增输入的导数的限制 = " + _one(_v))
    # 下降沿压摆率(/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Falling slew rate (/sec)")
    if _v in (None, ''):
        parts.append("递减输入的导数的限制 = -1")
    else:
        parts.append("递减输入的导数的限制 = " + _one(_v))
    # 达到稳态后过渡采样数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to transition after reaching steady-state")
    if _v in (None, ''):
        parts.append("过渡工作点的延迟 = 2")
    else:
        parts.append("过渡工作点的延迟 = " + _one(_v))
    # 完成自动调节后过渡采样数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to transition after completing autotuning")
    if _v in (None, ''):
        parts.append("过渡工作点的延迟 = 2")
    else:
        parts.append("过渡工作点的延迟 = " + _one(_v))
    # 稳定时间上界：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time upper bounds")
    if _v in (None, ''):
        parts.append("稳定时间的上界 = [1.1 2.1 3.1]")
    else:
        parts.append("稳定时间的上界 = " + _one(_v))
    # 稳定时间下界：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time lower bounds")
    if _v in (None, ''):
        parts.append("稳定时间的下界 = [0.9 1.9 2.9]")
    else:
        parts.append("稳定时间的下界 = " + _one(_v))
    # 稳定时间间隔：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time interval")
    if _v in (None, ''):
        parts.append("稳定时间间隔 = 5")
    else:
        parts.append("稳定时间间隔 = " + _one(_v))

