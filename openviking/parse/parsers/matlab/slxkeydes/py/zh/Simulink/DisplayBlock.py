# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Dashboard/Display.md
"""块描述：DisplayBlock（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DisplayBlock"
TITLE = "Display"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Dashboard/Display.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在仿真期间显示信号值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Display 模块连接到模型中的信号，并在仿真期间显示信号值。您可以配置 Display 模块的外观和格式，以直观显示数据值。您可以在仿真过程中编辑 Display 模块的参数。Display 模块可以显示复信号、向量信号和二维矩阵信号。将 Display 模块与其他 Dashboard 模块结合使用，为您的模型构建包含各种控件和指示器的交互式仪表板。 Dashboard 模块不使用端口来连接到模型元素。要连接 Dashboard 模块，请使用连接模式。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "连接", "要连接和显示的信号 信号连接选项", "value", None),
    ("Format", "格式", "用于显示信号值的格式", "choice", "short"),
    ("Format String", "格式字符串", "用于格式化数据的自定义字符串", "choice", "'%d'"),
    ("Alignment", "对齐", "模块中的文本对齐方式", "choice", "Center"),
    ("Label", "标签", "模块标签位置", "choice", "Hide"),
    ("Layout", "布局", "如何排列非标量数据的元素", "choice", "Preserve dimensions"),
    ("Show grid for non-scalar signals", "显示非标量信号的网格", "是否显示网格", "toggle", "on"),
    ("Opacity", "不透明度", "模块背景不透明度", "value", "1"),
    ("Foreground Color", "前景颜色", "模块前景颜色 [r g b] 向量", "value", None),
    ("Grid Color", "网格颜色", "模块网格颜色 [r g b] 向量", "value", None),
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
    # 连接：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("要连接和显示的信号 信号连接选项 = " + _one(_v))
    # 格式：选择量，按文档取值分支
    _v = _get(values, "Format")
    if _v is None:
        parts.append("用于显示信号值的格式 = short")
    elif _same(_v, "short"):
        parts.append("用于显示信号值的格式 = short")
    elif _same(_v, "long"):
        parts.append("用于显示信号值的格式 = long")
    elif _same(_v, "shortE"):
        parts.append("用于显示信号值的格式 = shortE")
    elif _same(_v, "longE"):
        parts.append("用于显示信号值的格式 = longE")
    else:
        parts.append("用于显示信号值的格式 = " + _one(_v))
    # 格式字符串：选择量，按文档取值分支
    _v = _get(values, "Format String")
    if _v is None:
        parts.append("用于格式化数据的自定义字符串 = '%d'")
    elif _same(_v, "'%d'"):
        parts.append("用于格式化数据的自定义字符串 = '%d'")
    elif _same(_v, "string"):
        parts.append("用于格式化数据的自定义字符串 = 字符串")
    else:
        parts.append("用于格式化数据的自定义字符串 = " + _one(_v))
    # 对齐：选择量，按文档取值分支
    _v = _get(values, "Alignment")
    if _v is None:
        parts.append("模块中的文本对齐方式 = Center")
    elif _same(_v, "Center"):
        parts.append("模块中的文本对齐方式 = Center")
    elif _same(_v, "Left"):
        parts.append("模块中的文本对齐方式 = Left")
    elif _same(_v, "Right"):
        parts.append("模块中的文本对齐方式 = Right")
    else:
        parts.append("模块中的文本对齐方式 = " + _one(_v))
    # 标签：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("模块标签位置 = Hide")
    elif _same(_v, "Hide"):
        parts.append("模块标签位置 = Hide")
    elif _same(_v, "Bottom"):
        parts.append("模块标签位置 = Bottom")
    elif _same(_v, "Top"):
        parts.append("模块标签位置 = Top")
    else:
        parts.append("模块标签位置 = " + _one(_v))
    # 布局：选择量，按文档取值分支
    _v = _get(values, "Layout")
    if _v is None:
        parts.append("如何排列非标量数据的元素 = Preserve dimensions")
    elif _same(_v, "Preserve dimensions"):
        parts.append("如何排列非标量数据的元素 = Preserve dimensions")
    elif _same(_v, "Fill available space"):
        parts.append("如何排列非标量数据的元素 = Fill available space")
    else:
        parts.append("如何排列非标量数据的元素 = " + _one(_v))
    # 显示非标量信号的网格：开关量，if/else 分支
    _v = _get(values, "Show grid for non-scalar signals")
    if _v is None:
        parts.append("是否显示网格 = 开")
    elif _on(_v):
        parts.append("是否显示网格 = 开")
    else:
        parts.append("是否显示网格 = 关")
    # 不透明度：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("模块背景不透明度 = 1")
    else:
        parts.append("模块背景不透明度 = " + _one(_v))
    # 前景颜色：要填值或数据，取实例值或占位符
    _v = _get(values, "Foreground Color")
    if _v not in (None, ''):
        parts.append("模块前景颜色 [r g b] 向量 = " + _one(_v))
    # 网格颜色：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid Color")
    if _v not in (None, ''):
        parts.append("模块网格颜色 [r g b] 向量 = " + _one(_v))

