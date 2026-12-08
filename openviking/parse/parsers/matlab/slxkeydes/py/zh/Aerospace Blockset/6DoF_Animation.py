# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Animation/MATLAB-Based Animation/b_6DoF_Animation.md
"""块描述：6DoF_Animation（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "6DoF_Animation"
TITLE = "6DoF Animation"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/MATLAB-Based Animation/b_6DoF_Animation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "创建六自由度对象的三维 MATLAB Graphics 动画"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "6DoF Animation 模块使用 MATLAB® Graphics 显示六自由度 (6DoF) 飞行器、其轨迹及其目标的三维动画视图。 6DoF Animation 模块使用输入值和模块参数创建并显示动画。坐标轴范围、静态对象位置 和 相机位置 参数的长度单位与输入参数相同。 此模块不生成可部署代码，但可以将其与 Simulink® Coder™ 外部模式一起用作 SimViewingDevice。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x e", "input", "下程位置、横向位置和高度（向下为正） three-element vector"),
    ("φ θ ψ", "input", "欧拉角 three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Axes limits [xmin xmax ymin ymax zmin zmax]", "Axes limits [xmin xmax ymin ymax zmin zmax]", "坐标轴范围", "value", "[0 4000 -2000 2000 -5000 -3000]"),
    ("Time interval between updates", "Time interval between updates", "时间间隔", "value", "0.1"),
    ("Size of craft displayed", "Size of craft displayed", "比例因子", "value", "1.0"),
    ("Static object position [xp yp zp]", "Static object position [xp yp zp]", "静态对象位置", "value", "[4000 0 -5000]"),
    ("Enter view", "Enter view", "入场视图", "choice", "Fixed position"),
    ("Position of camera [xc yc zc]", "Position of camera [xc yc zc]", "相机位置", "value", "[2000 500 -3150]"),
    ("View angle", "View angle", "视角", "value", "10"),
    ("Enable animation", "Enable animation", "显示动画", "toggle", "on"),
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
    # Axes limits [xmin xmax ymin ymax zmin zmax]：要填值或数据，取实例值或占位符
    _v = _get(values, "Axes limits [xmin xmax ymin ymax zmin zmax]")
    if _v in (None, ''):
        parts.append("坐标轴范围 = [0 4000 -2000 2000 -5000 -3000]")
    else:
        parts.append("坐标轴范围 = " + _one(_v))
    # Time interval between updates：要填值或数据，取实例值或占位符
    _v = _get(values, "Time interval between updates")
    if _v in (None, ''):
        parts.append("时间间隔 = 0.1")
    else:
        parts.append("时间间隔 = " + _one(_v))
    # Size of craft displayed：要填值或数据，取实例值或占位符
    _v = _get(values, "Size of craft displayed")
    if _v in (None, ''):
        parts.append("比例因子 = 1.0")
    else:
        parts.append("比例因子 = " + _one(_v))
    # Static object position [xp yp zp]：要填值或数据，取实例值或占位符
    _v = _get(values, "Static object position [xp yp zp]")
    if _v in (None, ''):
        parts.append("静态对象位置 = [4000 0 -5000]")
    else:
        parts.append("静态对象位置 = " + _one(_v))
    # Enter view：选择量，按文档取值分支
    _v = _get(values, "Enter view")
    if _v is None:
        parts.append("入场视图 = Fixed position")
    elif _same(_v, "Fixed position"):
        parts.append("入场视图 = Fixed position")
    elif _same(_v, "Cockpit"):
        parts.append("入场视图 = Cockpit")
    elif _same(_v, "Fly alongside"):
        parts.append("入场视图 = Fly alongside")
    else:
        parts.append("入场视图 = " + _one(_v))
    # Position of camera [xc yc zc]：要填值或数据，取实例值或占位符
    _v = _get(values, "Position of camera [xc yc zc]")
    if _v in (None, ''):
        parts.append("相机位置 = [2000 500 -3150]")
    else:
        parts.append("相机位置 = " + _one(_v))
    # View angle：要填值或数据，取实例值或占位符
    _v = _get(values, "View angle")
    if _v in (None, ''):
        parts.append("视角 = 10")
    else:
        parts.append("视角 = " + _one(_v))
    # Enable animation：开关量，if/else 分支
    _v = _get(values, "Enable animation")
    if _v is None:
        parts.append("显示动画 = 开")
    elif _on(_v):
        parts.append("显示动画 = 开")
    else:
        parts.append("显示动画 = 关")

