# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Signal Management/Vector_plot.md
"""块描述：mcb_vectorplot（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "mcb_vectorplot"
TITLE = "Vector plot"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Signal Management/Vector_plot.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "绘制空间域中的矢量"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Vector Plot 模块可绘制空间域中的矢量并跟踪其变化。您可以使用该模块来可视化电气量（如电压和电流）的矢量，并通过使用矢量端点留下的轨迹来实时跟踪其变化。 该模块接受矢量幅值及其角度（以弧度、标幺或度为单位）作为输入，并提供矢量的图形表示。该模块还根据所选点数跟踪矢量端点的绘图历史记录。 有关如何使用 Vector Plot 模块的详细信息，请参阅使用正交编码器的 PMSM 磁场定向控制中的模型 mcb_pmsm_foc_qep_f28379d。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Vabc", "input", "三相电压 矢量"),
    ("Iabc", "input", "三相电流 矢量"),
    ("Theta", "input", "变换的角度 标量"),
    ("Vdq", "input", "dq 参考系中的电压 矢量"),
    ("Idq", "input", "dq 参考系中的电流 矢量"),
    ("Magnitude", "input", "矢量幅值 矢量"),
    ("Angle", "input", "矢量角 矢量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select input types", "选择输入类型", "输入端口类型 Vabc Iabc", "choice", "Theta"),
    ("Select reference frame", "选择参考系", "矢量的参考系", "choice", "Frame"),
    ("Alpha (phase-a) axis alignment", "alpha (a 相)轴对齐", "dq 参考系对齐", "choice", "D-axis"),
    ("Theta units", "Theta 单位", "Theta 输入的单位", "choice", "Radians"),
    ("Angle units", "角度单位", "角度输入的单位", "choice", "Radians"),
    ("Open plot at simulation start", "在仿真开始时打开绘图", "在仿真开始时打开矢量图", "toggle", "on"),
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
    # 选择输入类型：选择量，按文档取值分支
    _v = _get(values, "Select input types")
    if _v is None:
        parts.append("输入端口类型 Vabc Iabc = Theta")
    elif _same(_v, "Theta"):
        parts.append("输入端口类型 Vabc Iabc = Theta")
    elif _same(_v, "Vdq Idq"):
        parts.append("输入端口类型 Vabc Iabc = Vdq Idq")
    elif _same(_v, "Mag Angle"):
        parts.append("输入端口类型 Vabc Iabc = Mag Angle")
    else:
        parts.append("输入端口类型 Vabc Iabc = " + _one(_v))
    # 选择参考系：选择量，按文档取值分支
    _v = _get(values, "Select reference frame")
    if _v is None:
        parts.append("矢量的参考系 = 旋转参考系")
    elif _same(_v, "Frame"):
        parts.append("矢量的参考系 = 旋转参考系")
    elif _same(_v, "Stationary Reference Frame"):
        parts.append("矢量的参考系 = 静止参考系")
    else:
        parts.append("矢量的参考系 = " + _one(_v))
    # alpha (a 相)轴对齐：选择量，按文档取值分支
    _v = _get(values, "Alpha (phase-a) axis alignment")
    if _v is None:
        parts.append("dq 参考系对齐 = D 轴")
    elif _same(_v, "D-axis"):
        parts.append("dq 参考系对齐 = D 轴")
    elif _same(_v, "Q-axis"):
        parts.append("dq 参考系对齐 = Q 轴")
    else:
        parts.append("dq 参考系对齐 = " + _one(_v))
    # Theta 单位：选择量，按文档取值分支
    _v = _get(values, "Theta units")
    if _v is None:
        parts.append("Theta 输入的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("Theta 输入的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("Theta 输入的单位 = 度")
    elif _same(_v, "Per-unit"):
        parts.append("Theta 输入的单位 = 标幺")
    else:
        parts.append("Theta 输入的单位 = " + _one(_v))
    # 角度单位：选择量，按文档取值分支
    _v = _get(values, "Angle units")
    if _v is None:
        parts.append("角度输入的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("角度输入的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("角度输入的单位 = 度")
    elif _same(_v, "Per-unit"):
        parts.append("角度输入的单位 = 标幺")
    else:
        parts.append("角度输入的单位 = " + _one(_v))
    # 在仿真开始时打开绘图：开关量，if/else 分支
    _v = _get(values, "Open plot at simulation start")
    if _v is None:
        parts.append("在仿真开始时打开矢量图 = 开")
    elif _on(_v):
        parts.append("在仿真开始时打开矢量图 = 开")
    else:
        parts.append("在仿真开始时打开矢量图 = 关")

