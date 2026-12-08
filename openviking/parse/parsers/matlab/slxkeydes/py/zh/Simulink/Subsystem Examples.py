# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Ports & Subsystems/Subsystem_Examples.md
"""块描述：Subsystem Examples（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Subsystem Examples"
TITLE = "Subsystem Examples"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Ports & Subsystems/Subsystem_Examples.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对各模块进行分组以创建模型层次结构"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Subsystem 模块包含模型或系统中的一组模块。Subsystem 模块可以表示虚拟子系统或非虚拟子系统。 *虚拟子系统*有助于直观地组织模块图。当您对虚拟子系统中的模块进行组合或扩展虚拟子系统时，因为模块路径的更改，您可能会影响模块的执行顺序。虚拟子系统既不以原子方式执行也不自动执行。虚拟子系统没有校验和、非虚拟子系统，亦称*原子子系统*，有助于在功能上组织模块图。当您对一个非虚拟子系统中的模块进行组合或展开一个非虚拟子系统时，您会更改模型行为。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "子系统的信号输入 标量 | 向量 | 矩阵 | 数组 | 总线"),
    ("reinit", "input", "子系统重新初始化事件的控制信号 标量"),
    ("Out", "output", "子系统的信号输出 标量 | 向量 | 矩阵 | 数组 | 总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Read/Write permissions", "读取/写入权限", "子系统内容的访问级别", "choice", "ReadWrite"),
    ("Name of error callback function", "错误回调函数的名称", "发生错误时要调用的函数的名称 无默认值", "value", None),
    ("Permit hierarchical resolution", "允许层次解析", "工作区变量名称解析", "choice", "All"),
    ("Treat as atomic unit", "视为原子单元", "将子系统作为整个单元执行的选项", "toggle", "off"),
    ("Show subsystem reinitialize ports", "显示子系统重新初始化端口", "显示重新初始化事件端口的选项", "toggle", "off"),
    ("Minimize algebraic loop occurrences", "尽量减少出现代数环", "消除人为代数环的选项", "toggle", "off"),
    ("Schedule as", "调度类型", "调度类型", "choice", "Sample time"),
    ("Partition name", "分区名称", "分区名称 无默认值", "value", None),
    ("Sample time", "采样时间", "时间间隔", "choice", "-1"),
    ("Treat as grouped when propagating variant conditions", "传播变体条件时视为组合单元", "传播变体条件时将子系统视为单元的选项", "toggle", "on"),
    ("Function packaging", "函数打包", "代码格式", "choice", "Auto"),
    ("Function name options", "函数名称选项", "如何命名生成的函数", "choice", "Auto"),
    ("Function name", "函数名称", "子系统代码的函数名称 无默认值", "value", None),
    ("File name options", "文件名选项", "如何命名生成的文件", "choice", "Auto"),
    ("File name (no extension)", "文件名(无扩展名)", "所生成文件的名称 无默认值", "value", None),
    ("Function interface", "函数接口", "如何将参量与生成的函数结合使用", "choice", "void_void"),
    ("Function with separate data", "具有独立数据的函数", "控制子系统的代码生成", "toggle", "off"),
    ("Memory section for initialize/terminate functions", "用于初始化/终止函数的内存段", "如何应用内存段", "choice", "Inherit from model"),
    ("Memory section for execution functions", "用于执行函数的内存段", "如何应用内存段", "choice", "Inherit from model"),
    ("Memory section for constants", "用于常量的内存段", "如何应用内存段", "choice", "Inherit from model"),
    ("Memory section for internal data", "用于内部数据的内存段", "如何应用内存段", "choice", "Inherit from model"),
    ("Memory section for parameters", "用于参数的内存段", "如何应用内存段", "choice", "Inherit from model"),
    ("Subsystem file name", "子系统文件名", "引用子系统的文件名 无默认值", "value", None),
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
    # 读取/写入权限：选择量，按文档取值分支
    _v = _get(values, "Read/Write permissions")
    if _v is None:
        parts.append("子系统内容的访问级别 = ReadWrite")
    elif _same(_v, "ReadWrite"):
        parts.append("子系统内容的访问级别 = ReadWrite")
    elif _same(_v, "ReadOnly"):
        parts.append("子系统内容的访问级别 = ReadOnly")
    elif _same(_v, "NoReadOrWrite"):
        parts.append("子系统内容的访问级别 = NoReadOrWrite")
    else:
        parts.append("子系统内容的访问级别 = " + _one(_v))
    # 错误回调函数的名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Name of error callback function")
    if _v not in (None, ''):
        parts.append("发生错误时要调用的函数的名称 无默认值 = " + _one(_v))
    # 允许层次解析：选择量，按文档取值分支
    _v = _get(values, "Permit hierarchical resolution")
    if _v is None:
        parts.append("工作区变量名称解析 = 全部")
    elif _same(_v, "All"):
        parts.append("工作区变量名称解析 = 全部")
    elif _same(_v, "ExplicitOnly"):
        parts.append("工作区变量名称解析 = ExplicitOnly")
    elif _same(_v, "None"):
        parts.append("工作区变量名称解析 = 无")
    else:
        parts.append("工作区变量名称解析 = " + _one(_v))
    # 视为原子单元：开关量，if/else 分支
    _v = _get(values, "Treat as atomic unit")
    if _v is None:
        parts.append("将子系统作为整个单元执行的选项 = 关")
    elif _on(_v):
        parts.append("将子系统作为整个单元执行的选项 = 开")
    else:
        parts.append("将子系统作为整个单元执行的选项 = 关")
    # 显示子系统重新初始化端口：开关量，if/else 分支
    _v = _get(values, "Show subsystem reinitialize ports")
    if _v is None:
        parts.append("显示重新初始化事件端口的选项 = 关")
    elif _on(_v):
        parts.append("显示重新初始化事件端口的选项 = 开")
    else:
        parts.append("显示重新初始化事件端口的选项 = 关")
    # 尽量减少出现代数环：开关量，if/else 分支
    _v = _get(values, "Minimize algebraic loop occurrences")
    if _v is None:
        parts.append("消除人为代数环的选项 = 关")
    elif _on(_v):
        parts.append("消除人为代数环的选项 = 开")
    else:
        parts.append("消除人为代数环的选项 = 关")
    # 调度类型：选择量，按文档取值分支
    _v = _get(values, "Schedule as")
    if _v is None:
        parts.append("调度类型 = 采样时间")
    elif _same(_v, "Sample time"):
        parts.append("调度类型 = 采样时间")
    elif _same(_v, "Periodic partition"):
        parts.append("调度类型 = 周期性分区")
    elif _same(_v, "Aperiodic partition"):
        parts.append("调度类型 = 非周期性分区")
    else:
        parts.append("调度类型 = " + _one(_v))
    # 分区名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Partition name")
    if _v not in (None, ''):
        parts.append("分区名称 无默认值 = " + _one(_v))
    # 采样时间：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("时间间隔 = -1")
    elif _same(_v, "-1"):
        parts.append("时间间隔 = -1")
    elif _same(_v, "[Ts 0]"):
        parts.append("时间间隔 = [Ts 0]")
    else:
        parts.append("时间间隔 = " + _one(_v))
    # 传播变体条件时视为组合单元：开关量，if/else 分支
    _v = _get(values, "Treat as grouped when propagating variant conditions")
    if _v is None:
        parts.append("传播变体条件时将子系统视为单元的选项 = 开")
    elif _on(_v):
        parts.append("传播变体条件时将子系统视为单元的选项 = 开")
    else:
        parts.append("传播变体条件时将子系统视为单元的选项 = 关")
    # 函数打包：选择量，按文档取值分支
    _v = _get(values, "Function packaging")
    if _v is None:
        parts.append("代码格式 = 自动")
    elif _same(_v, "Auto"):
        parts.append("代码格式 = 自动")
    elif _same(_v, "Inline"):
        parts.append("代码格式 = 内联")
    elif _same(_v, "Nonreusable function"):
        parts.append("代码格式 = 不可重用函数")
    elif _same(_v, "Reusable function"):
        parts.append("代码格式 = 可重用函数")
    else:
        parts.append("代码格式 = " + _one(_v))
    # 函数名称选项：选择量，按文档取值分支
    _v = _get(values, "Function name options")
    if _v is None:
        parts.append("如何命名生成的函数 = 自动")
    elif _same(_v, "Auto"):
        parts.append("如何命名生成的函数 = 自动")
    elif _same(_v, "Use subsystem name"):
        parts.append("如何命名生成的函数 = 使用子系统名称")
    elif _same(_v, "User specified"):
        parts.append("如何命名生成的函数 = 用户指定")
    else:
        parts.append("如何命名生成的函数 = " + _one(_v))
    # 函数名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Function name")
    if _v not in (None, ''):
        parts.append("子系统代码的函数名称 无默认值 = " + _one(_v))
    # 文件名选项：选择量，按文档取值分支
    _v = _get(values, "File name options")
    if _v is None:
        parts.append("如何命名生成的文件 = 自动")
    elif _same(_v, "Auto"):
        parts.append("如何命名生成的文件 = 自动")
    elif _same(_v, "Use subsystem name"):
        parts.append("如何命名生成的文件 = 使用子系统名称")
    elif _same(_v, "Use function name"):
        parts.append("如何命名生成的文件 = 使用函数名称")
    elif _same(_v, "User specified"):
        parts.append("如何命名生成的文件 = 用户指定")
    else:
        parts.append("如何命名生成的文件 = " + _one(_v))
    # 文件名(无扩展名)：要填值或数据，取实例值或占位符
    _v = _get(values, "File name (no extension)")
    if _v not in (None, ''):
        parts.append("所生成文件的名称 无默认值 = " + _one(_v))
    # 函数接口：选择量，按文档取值分支
    _v = _get(values, "Function interface")
    if _v is None:
        parts.append("如何将参量与生成的函数结合使用 = void_void")
    elif _same(_v, "void_void"):
        parts.append("如何将参量与生成的函数结合使用 = void_void")
    elif _same(_v, "Allow arguments (Optimized)"):
        parts.append("如何将参量与生成的函数结合使用 = 允许参量(优化)")
    elif _same(_v, "Allow arguments (Match graphical interface)"):
        parts.append("如何将参量与生成的函数结合使用 = 允许参量(匹配图形接口)")
    else:
        parts.append("如何将参量与生成的函数结合使用 = " + _one(_v))
    # 具有独立数据的函数：开关量，if/else 分支
    _v = _get(values, "Function with separate data")
    if _v is None:
        parts.append("控制子系统的代码生成 = 关")
    elif _on(_v):
        parts.append("控制子系统的代码生成 = 开")
    else:
        parts.append("控制子系统的代码生成 = 关")
    # 用于初始化/终止函数的内存段：选择量，按文档取值分支
    _v = _get(values, "Memory section for initialize/terminate functions")
    if _v is None:
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Inherit from model"):
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Default"):
        parts.append("如何应用内存段 = 默认")
    elif _same(_v, "model memory section"):
        parts.append("如何应用内存段 = 模型内存段")
    else:
        parts.append("如何应用内存段 = " + _one(_v))
    # 用于执行函数的内存段：选择量，按文档取值分支
    _v = _get(values, "Memory section for execution functions")
    if _v is None:
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Inherit from model"):
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Default"):
        parts.append("如何应用内存段 = 默认")
    elif _same(_v, "model memory section"):
        parts.append("如何应用内存段 = 模型内存段")
    else:
        parts.append("如何应用内存段 = " + _one(_v))
    # 用于常量的内存段：选择量，按文档取值分支
    _v = _get(values, "Memory section for constants")
    if _v is None:
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Inherit from model"):
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Default"):
        parts.append("如何应用内存段 = 默认")
    elif _same(_v, "model memory section"):
        parts.append("如何应用内存段 = 模型内存段")
    else:
        parts.append("如何应用内存段 = " + _one(_v))
    # 用于内部数据的内存段：选择量，按文档取值分支
    _v = _get(values, "Memory section for internal data")
    if _v is None:
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Inherit from model"):
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Default"):
        parts.append("如何应用内存段 = 默认")
    elif _same(_v, "model memory section"):
        parts.append("如何应用内存段 = 模型内存段")
    else:
        parts.append("如何应用内存段 = " + _one(_v))
    # 用于参数的内存段：选择量，按文档取值分支
    _v = _get(values, "Memory section for parameters")
    if _v is None:
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Inherit from model"):
        parts.append("如何应用内存段 = 从模型继承")
    elif _same(_v, "Default"):
        parts.append("如何应用内存段 = 默认")
    elif _same(_v, "model memory section"):
        parts.append("如何应用内存段 = 模型内存段")
    else:
        parts.append("如何应用内存段 = " + _one(_v))
    # 子系统文件名：要填值或数据，取实例值或占位符
    _v = _get(values, "Subsystem file name")
    if _v not in (None, ''):
        parts.append("引用子系统的文件名 无默认值 = " + _one(_v))

