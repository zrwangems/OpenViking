# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/UAV Toolbox/Algorithms/Multi_Instance_Guidance_Model.md
"""块描述：Multi Instance Guidance Model（UAV Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Multi Instance Guidance Model"
TITLE = "Multi-Instance Guidance Model"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "UAV Toolbox/Algorithms/Multi_Instance_Guidance_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "多个 UAV 的降阶模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Multi-Instance Guidance Model 模块通过使用降阶固定翼 [[1]](multiinstanceguidancemodel.html#mw_de0fb9aa-e89a-4151-96ed-528d3cd70ad4) 或多旋翼 [[2]](multiinstanceguidancemodel.html#mw_e58ea553-31fb-4a14-bb07-30b040f045e6) 运动学模型和自动驾驶仪控制器来仿真多个小型 UAV。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Control", "input", "控制输入 bus"),
    ("Environment", "input", "环境输入 bus"),
    ("State", "output", "仿真的 UAV 状态 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model Type", "Model Type", "UAV 制导模型类型", "choice", "MultirotorGuidance"),
    ("Number of Instances", "Number of Instances", "要仿真的", "value", "UAVs to simulate 5"),
    ("Data Type", "Data Type", "输入和输出数值数据类型", "choice", "double"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Initial State", "Initial State", "Initial UAV state 选项卡 multiple table entries", "value", None),
    ("Configuration", "Configuration", "UAV 控制器配置选项卡 multiple table entries", "value", None),
    ("Input/Output Bus Names", "Input/Output Bus Names", "Simulink 总线信号名称选项卡 bus names", "value", None),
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
    # Model Type：选择量，按文档取值分支
    _v = _get(values, "Model Type")
    if _v is None:
        parts.append("UAV 制导模型类型 = MultirotorGuidance")
    elif _same(_v, "MultirotorGuidance"):
        parts.append("UAV 制导模型类型 = MultirotorGuidance")
    elif _same(_v, "FixedWingGuidance"):
        parts.append("UAV 制导模型类型 = FixedWingGuidance")
    else:
        parts.append("UAV 制导模型类型 = " + _one(_v))
    # Number of Instances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Instances")
    if _v in (None, ''):
        parts.append("要仿真的 = UAV 数量 5")
    else:
        parts.append("要仿真的 = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("输入和输出数值数据类型 = double")
    elif _same(_v, "double"):
        parts.append("输入和输出数值数据类型 = double")
    elif _same(_v, "single"):
        parts.append("输入和输出数值数据类型 = single")
    else:
        parts.append("输入和输出数值数据类型 = " + _one(_v))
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
    # Initial State：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial State")
    if _v not in (None, ''):
        parts.append("Initial UAV state 选项卡 multiple table entries = " + _one(_v))
    # Configuration：要填值或数据，取实例值或占位符
    _v = _get(values, "Configuration")
    if _v not in (None, ''):
        parts.append("UAV 控制器配置选项卡 multiple table entries = " + _one(_v))
    # Input/Output Bus Names：要填值或数据，取实例值或占位符
    _v = _get(values, "Input/Output Bus Names")
    if _v not in (None, ''):
        parts.append("Simulink 总线信号名称选项卡 bus names = " + _one(_v))

