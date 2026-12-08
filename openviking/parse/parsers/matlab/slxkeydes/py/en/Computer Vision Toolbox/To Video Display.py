# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Sinks/To_Video_Display.md
"""块描述：To Video Display（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "To Video Display"
TITLE = "To Video Display"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sinks/To_Video_Display.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display images or video frames"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The To Video Display block displays RGB or YCbCr formatted images and video frames. The display created by the block is lightweight and high performance, capable of displaying high definition video at high frame rates."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Input image matrix | array"),
    ("R", "input", "Red color component of image matrix | array"),
    ("G", "input", "Green color component of image matrix | array"),
    ("B", "input", "Blue color component of image matrix | array"),
    ("Y", "input", "Luma component of image matrix | array"),
    ("Cb", "input", "Blue-difference chroma component of image matrix | array"),
    ("Cr", "input", "Red-difference chroma component of image matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Window size", "Window size", "Display window size", "choice", "Normal"),
    ("Open at Start of Simulation", "Open at Start of Simulation", "Open window at start of simulation", "toggle", "on"),
    ("Input Color Format", "Input Color Format", "Input color format", "choice", "RGB"),
    ("Image signal", "Image signal", "Configure input port", "choice", "One multidimensional signal"),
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
    # Window size：选择量，按文档取值分支
    _v = _get(values, "Window size")
    if _v is None:
        parts.append("Display window size = Normal")
    elif _same(_v, "Normal"):
        parts.append("Display window size = Normal")
    elif _same(_v, "Full-screen (Esc to exit)"):
        parts.append("Display window size = Full-screen (Esc to exit)")
    elif _same(_v, "True size (1:1)"):
        parts.append("Display window size = True size (1:1)")
    else:
        parts.append("Display window size = " + _one(_v))
    # Open at Start of Simulation：开关量，if/else 分支
    _v = _get(values, "Open at Start of Simulation")
    if _v is None:
        parts.append("Open window at start of simulation = on")
    elif _on(_v):
        parts.append("Open window at start of simulation = on")
    else:
        parts.append("Open window at start of simulation = off")
    # Input Color Format：选择量，按文档取值分支
    _v = _get(values, "Input Color Format")
    if _v is None:
        parts.append("Input color format = RGB")
    elif _same(_v, "RGB"):
        parts.append("Input color format = RGB")
    elif _same(_v, "YCbCr 4:2:2"):
        parts.append("Input color format = YCbCr 4:2:2")
    else:
        parts.append("Input color format = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("Configure input port = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("Configure input port = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("Configure input port = Separate color signals")
    else:
        parts.append("Configure input port = " + _one(_v))

