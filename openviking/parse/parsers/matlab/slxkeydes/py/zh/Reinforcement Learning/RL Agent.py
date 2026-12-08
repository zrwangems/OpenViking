# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Reinforcement Learning/RL_Agent.md
"""块描述：RL Agent（Reinforcement Learning，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RL Agent"
TITLE = "RL Agent"
TOOLBOX = "Reinforcement Learning"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Reinforcement Learning/RL_Agent.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "强化学习智能体"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 RL Agent 模块可在 Simulink® 中仿真并训练强化学习智能体。将模块与存储在 MATLAB® 工作区或数据字典中的智能体（例如 rlACAgent 或 rlDDPGAgent 对象）关联。连接模块，使其接收观测值和计算得到的奖励。例如，考虑 rlSimplePendulumModel 模型的以下模块图。 RL Agent 模块的 observation 输入端口接收由摆的瞬时角度和角速度导出的信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("observation", "input", "环境观测值 scalar | vector | nonvirtual bus"),
    ("reward", "input", "来自环境的奖励 scalar"),
    ("isdone", "input", "用于终止回合仿真的标志 logical"),
    ("external action", "input", "外部动作信号 scalar | vector"),
    ("last action", "input", "应用于环境的最后一个动作信号 scalar | vector"),
    ("use external action", "input", "使用外部动作信号 0 | 1"),
    ("action", "output", "智能体动作 scalar | vector | nonvirtual bus"),
    ("cumulative reward", "output", "累积未折扣奖励 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Agent object", "Agent object", "要训练的智能体", "choice", "agentObj"),
    ("Generate greedy policy block", "Generate greedy policy block", "生成贪婪策略模块控制器 button", "action", None),
    ("External action inputs", "External action inputs", "添加外部动作的输入端口", "toggle", "off"),
    ("Last action input", "Last action input", "添加应用于环境的最后一个动作的输入端口", "toggle", "off"),
    ("Cumulative reward output", "Cumulative reward output", "添加累积奖励输出端口", "toggle", "off"),
    ("Use strict observation data types", "Use strict observation data types", "对观测强制实施严格数据类型", "toggle", "off"),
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
    # Agent object：选择量，按文档取值分支
    _v = _get(values, "Agent object")
    if _v is None:
        parts.append("要训练的智能体 = agentObj")
    elif _same(_v, "agentObj"):
        parts.append("要训练的智能体 = agentObj")
    elif _same(_v, "agent object"):
        parts.append("要训练的智能体 = agent object")
    else:
        parts.append("要训练的智能体 = " + _one(_v))
    # Generate greedy policy block：按钮型，只有帮助说明
    parts.append("生成贪婪策略模块控制器")
    # External action inputs：开关量，if/else 分支
    _v = _get(values, "External action inputs")
    if _v is None:
        parts.append("添加外部动作的输入端口 = 关")
    elif _on(_v):
        parts.append("添加外部动作的输入端口 = 开")
    else:
        parts.append("添加外部动作的输入端口 = 关")
    # Last action input：开关量，if/else 分支
    _v = _get(values, "Last action input")
    if _v is None:
        parts.append("添加应用于环境的最后一个动作的输入端口 = 关")
    elif _on(_v):
        parts.append("添加应用于环境的最后一个动作的输入端口 = 开")
    else:
        parts.append("添加应用于环境的最后一个动作的输入端口 = 关")
    # Cumulative reward output：开关量，if/else 分支
    _v = _get(values, "Cumulative reward output")
    if _v is None:
        parts.append("添加累积奖励输出端口 = 关")
    elif _on(_v):
        parts.append("添加累积奖励输出端口 = 开")
    else:
        parts.append("添加累积奖励输出端口 = 关")
    # Use strict observation data types：开关量，if/else 分支
    _v = _get(values, "Use strict observation data types")
    if _v is None:
        parts.append("对观测强制实施严格数据类型 = 关")
    elif _on(_v):
        parts.append("对观测强制实施严格数据类型 = 开")
    else:
        parts.append("对观测强制实施严格数据类型 = 关")

