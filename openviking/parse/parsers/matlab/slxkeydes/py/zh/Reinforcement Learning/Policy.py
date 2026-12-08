# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Reinforcement Learning/Policy.md
"""块描述：Policy（Reinforcement Learning，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Policy"
TITLE = "Policy"
TOOLBOX = "Reinforcement Learning"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Reinforcement Learning/Policy.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "强化学习策略"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Policy 模块可在 Simulink® 中仿真强化学习策略，并（使用 Simulink Coder™）生成用于部署的代码。此模块以观测值作为输入，并返回动作作为输出。将模块与包含完整表征该策略所需信息的 MAT 文件关联。该 MAT 文件可由 generatePolicyFunction 或 generatePolicyBlock 函数生成。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("observation", "input", "环境观测值 scalar | vector | nonvirtual bus"),
    ("update parameters", "input", "启用策略参数更新 scalar"),
    ("parameters", "input", "输入 bus"),
    ("action", "output", "策略动作 scalar | vector | nonvirtual bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Policy block data MAT file", "Policy block data MAT file", "Policy 模块数据", "choice", "MAT file blockAgentData.mat"),
    ("Policy parameter inputs", "Policy parameter inputs", "添加策略参数输入端口并创建总线对象和参数结构体", "toggle", "off"),
    ("Policy parameter bus name", "Policy parameter bus name", "策略参数总线对象的名称", "choice", "policy_param_bus"),
    ("Generate IC blocks", "Generate IC blocks", "生成包含策略参数初始条件的模块 button", "action", None),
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
    # Policy block data MAT file：选择量，按文档取值分支
    _v = _get(values, "Policy block data MAT file")
    if _v is None:
        parts.append("Policy 模块数据 = MAT 文件 blockAgentData.mat")
    elif _same(_v, "MAT file blockAgentData.mat"):
        parts.append("Policy 模块数据 = MAT 文件 blockAgentData.mat")
    elif _same(_v, "file name"):
        parts.append("Policy 模块数据 = file name")
    else:
        parts.append("Policy 模块数据 = " + _one(_v))
    # Policy parameter inputs：开关量，if/else 分支
    _v = _get(values, "Policy parameter inputs")
    if _v is None:
        parts.append("添加策略参数输入端口并创建总线对象和参数结构体 = 关")
    elif _on(_v):
        parts.append("添加策略参数输入端口并创建总线对象和参数结构体 = 开")
    else:
        parts.append("添加策略参数输入端口并创建总线对象和参数结构体 = 关")
    # Policy parameter bus name：选择量，按文档取值分支
    _v = _get(values, "Policy parameter bus name")
    if _v is None:
        parts.append("策略参数总线对象的名称 = policy_param_bus")
    elif _same(_v, "policy_param_bus"):
        parts.append("策略参数总线对象的名称 = policy_param_bus")
    elif _same(_v, "file name"):
        parts.append("策略参数总线对象的名称 = file name")
    else:
        parts.append("策略参数总线对象的名称 = " + _one(_v))
    # Generate IC blocks：按钮型，只有帮助说明
    parts.append("生成包含策略参数初始条件的模块")

