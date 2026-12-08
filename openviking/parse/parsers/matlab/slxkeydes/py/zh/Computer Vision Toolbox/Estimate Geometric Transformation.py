# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Geometric Transformations/Estimate_Geometric_Transformation.md
"""块描述：Estimate Geometric Transformation（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Estimate Geometric Transformation"
TITLE = "Estimate Geometric Transformation"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Geometric Transformations/Estimate_Geometric_Transformation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据匹配点对估计几何变换"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Estimate Geometric Transformation 模块查找变换矩阵，该矩阵映射两幅图像之间数量最多的点对。点对 是指输入图像中的一个点以及使用该变换矩阵创建的图像上与其相关的点。您可以选择使用随机抽样一致性 (RANSAC) 或 Least Median Squares 算法来排除离群值并计算变换矩阵。您也可以使用所有输入点来计算变换矩阵。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pts1", "input", "点坐标 M -by-2 matrix"),
    ("Pts2", "input", "点坐标 M -by-2 matrix"),
    ("Num", "input", "有效点数 scalar"),
    ("TForm", "output", "变换 3-by-2 matrix | 3-by-3 matrix"),
    ("Inlier", "output", "使用的点 M -by-1 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Transformation type", "Transformation type", "变换类型", "choice", "Affine"),
    ("Find and exclude outliers", "Find and exclude outliers", "查找并排除离群点", "toggle", "on"),
    ("Method", "Method", "查找离群点的方法 RANdom SAmple Consensus", "choice", "(RANSAC)"),
    ("Algebraic distance threshold for determining inliers", "Algebraic distance threshold for determining inliers", "用于确定内点的代数距离阈值", "value", "1.5"),
    ("Distance threshold for determining inliers (in pixels)", "Distance threshold for determining inliers (in pixels)", "用于确定内点的距离阈值（以像素为单位）", "value", "(in pixels) 1.5"),
    ("Determine number of random samplings using", "Determine number of random samplings using", "使用以下项确定随机采样数", "choice", "Specified value"),
    ("Number of random samplings", "Number of random samplings", "随机采样数", "value", "500"),
    ("Desired confidence (in %)", "Desired confidence (in %)", "期望置信度（%）", "value", "(in %) 99"),
    ("Maximum number of random samplings", "Maximum number of random samplings", "最大随机采样数", "value", "1000"),
    ("Stop sampling earlier when a specified percentage of point pairs are determined to be inlier", "Stop sampling earlier when a specified percentage of point pairs are determined to be inlier", "停止采样", "toggle", "off"),
    ("Perform additional iterative refinement of the transformation matrix", "Perform additional iterative refinement of the transformation matrix", "执行额外的迭代细化", "toggle", "off"),
    ("Output Boolean signal indicating which point pairs are inliers", "Output Boolean signal indicating which point pairs are inliers", "输出布尔信号", "toggle", "off"),
    ("When Pts1 and Pts2 are built-in integers, set transformation matrix date type to", "When Pts1 and Pts2 are built-in integers, set transformation matrix date type to", "设置变换矩阵数据类型", "choice", "Single"),
    ("Allow variable-sized signal input", "Allow variable-sized signal input", "允许可变大小信号输入", "toggle", "on"),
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
    # Transformation type：选择量，按文档取值分支
    _v = _get(values, "Transformation type")
    if _v is None:
        parts.append("变换类型 = Affine")
    elif _same(_v, "Affine"):
        parts.append("变换类型 = Affine")
    elif _same(_v, "Nonreflective similarity"):
        parts.append("变换类型 = Nonreflective similarity")
    elif _same(_v, "Projective"):
        parts.append("变换类型 = Projective")
    else:
        parts.append("变换类型 = " + _one(_v))
    # Find and exclude outliers：开关量，if/else 分支
    _v = _get(values, "Find and exclude outliers")
    if _v is None:
        parts.append("查找并排除离群点 = 开")
    elif _on(_v):
        parts.append("查找并排除离群点 = 开")
    else:
        parts.append("查找并排除离群点 = 关")
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("查找离群点的方法 RANdom SAmple Consensus = (RANSAC)")
    elif _same(_v, "(RANSAC)"):
        parts.append("查找离群点的方法 RANdom SAmple Consensus = (RANSAC)")
    elif _same(_v, "Least Median of Squares"):
        parts.append("查找离群点的方法 RANdom SAmple Consensus = Least Median of Squares")
    else:
        parts.append("查找离群点的方法 RANdom SAmple Consensus = " + _one(_v))
    # Algebraic distance threshold for determining inliers：要填值或数据，取实例值或占位符
    _v = _get(values, "Algebraic distance threshold for determining inliers")
    if _v in (None, ''):
        parts.append("用于确定内点的代数距离阈值 = 1.5")
    else:
        parts.append("用于确定内点的代数距离阈值 = " + _one(_v))
    # Distance threshold for determining inliers (in pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance threshold for determining inliers (in pixels)")
    if _v in (None, ''):
        parts.append("用于确定内点的距离阈值（以像素为单位） = 1.5")
    else:
        parts.append("用于确定内点的距离阈值（以像素为单位） = " + _one(_v))
    # Determine number of random samplings using：选择量，按文档取值分支
    _v = _get(values, "Determine number of random samplings using")
    if _v is None:
        parts.append("使用以下项确定随机采样数 = Specified value")
    elif _same(_v, "Specified value"):
        parts.append("使用以下项确定随机采样数 = Specified value")
    elif _same(_v, "Desired confidence"):
        parts.append("使用以下项确定随机采样数 = Desired confidence")
    else:
        parts.append("使用以下项确定随机采样数 = " + _one(_v))
    # Number of random samplings：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of random samplings")
    if _v in (None, ''):
        parts.append("随机采样数 = 500")
    else:
        parts.append("随机采样数 = " + _one(_v))
    # Desired confidence (in %)：要填值或数据，取实例值或占位符
    _v = _get(values, "Desired confidence (in %)")
    if _v in (None, ''):
        parts.append("期望置信度（%） = 99")
    else:
        parts.append("期望置信度（%） = " + _one(_v))
    # Maximum number of random samplings：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of random samplings")
    if _v in (None, ''):
        parts.append("最大随机采样数 = 1000")
    else:
        parts.append("最大随机采样数 = " + _one(_v))
    # Stop sampling earlier when a specified percentage of point pairs are determined to be inlier：开关量，if/else 分支
    _v = _get(values, "Stop sampling earlier when a specified percentage of point pairs are determined to be inlier")
    if _v is None:
        parts.append("停止采样 = 关")
    elif _on(_v):
        parts.append("停止采样 = 开")
    else:
        parts.append("停止采样 = 关")
    # Perform additional iterative refinement of the transformation matrix：开关量，if/else 分支
    _v = _get(values, "Perform additional iterative refinement of the transformation matrix")
    if _v is None:
        parts.append("执行额外的迭代细化 = 关")
    elif _on(_v):
        parts.append("执行额外的迭代细化 = 开")
    else:
        parts.append("执行额外的迭代细化 = 关")
    # Output Boolean signal indicating which point pairs are inliers：开关量，if/else 分支
    _v = _get(values, "Output Boolean signal indicating which point pairs are inliers")
    if _v is None:
        parts.append("输出布尔信号 = 关")
    elif _on(_v):
        parts.append("输出布尔信号 = 开")
    else:
        parts.append("输出布尔信号 = 关")
    # When Pts1 and Pts2 are built-in integers, set transformation matrix date type to：选择量，按文档取值分支
    _v = _get(values, "When Pts1 and Pts2 are built-in integers, set transformation matrix date type to")
    if _v is None:
        parts.append("设置变换矩阵数据类型 = Single")
    elif _same(_v, "Single"):
        parts.append("设置变换矩阵数据类型 = Single")
    elif _same(_v, "Double"):
        parts.append("设置变换矩阵数据类型 = Double")
    else:
        parts.append("设置变换矩阵数据类型 = " + _one(_v))
    # Allow variable-sized signal input：开关量，if/else 分支
    _v = _get(values, "Allow variable-sized signal input")
    if _v is None:
        parts.append("允许可变大小信号输入 = 开")
    elif _on(_v):
        parts.append("允许可变大小信号输入 = 开")
    else:
        parts.append("允许可变大小信号输入 = 关")

