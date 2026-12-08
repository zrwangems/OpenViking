# slxkeydes

每个块描述 key 一套描述生成代码，中英各一套，供 `.slx` / `.mdl` 入库时渲染块描述。
两层都随包分发，导入时不需要再拉别的仓库：

```text
slxkeydes/
├── py/                       一个 key 一个描述模块（导入时用这一层）
│   ├── en/<工具箱>/<key>.py   英文，3,372 个 key
│   └── zh/<工具箱>/<key>.py   中文，key 与 en 一一对应
├── en/                       英文 JSON 模板（key 索引 + 没有模块时的回退）
│   ├── index.json            key → 文件、工具箱、变体数、参数数
│   └── <工具箱>/<key>.json
└── zh/                       中文 JSON 模板，key 与 en 一一对应
    ├── index.json
    └── <工具箱>/<key>.json
```

`openviking/parse/parsers/matlab/keydes.py` 先按块算 key（`SourceType` →
`SourceBlock` 末段 → `BlockType`），再取 `py/<lang>/` 下同名模块；没有模块时回退到
`<lang>/` 下的 JSON 模板。要换一套描述，把 `OPENVIKING_MATLAB_KEYDES_DIR` 指向另一个含
`en/index.json`、`zh/index.json`（以及可选的 `py/`）的目录即可。

## 描述模块

每个模块是一段可读的常量加一个 `describe(values)`：`KEY`、`TITLE`、`TOOLBOX`、`KIND`、
`LANG`、`SOURCE_DOCS`、`SUMMARY`、`ABOUT`、`PORTS`、`TRAITS`、`PARAMS`，再加
`describe(values)`。所有句子都取自 `matlab/simulink/slxhelp` 对应帮助页的原文：
标题下的一句话用途、描述正文、端口说明、模块特性表、参数说明。生成的代码只负责拼接：
参数显示名、`=`、分隔符。

`describe(values)` 的 `values` 是 `{参数名: 值}`，来自块实例，参数名按英文页口径（模型里
报的就是这个名字）。返回一段话，依次是：作用、描述正文、端口、特性、每个参数的取值。
参数按帮助文档的措辞分四类，代码形态不同：

| 类别 | 判据（只看文档措辞） | 生成代码 |
| --- | --- | --- |
| `toggle` | 取值正好是 `on` / `off` | 实例值 → on/off 两句分支，缺省取文档默认 |
| `choice` | 取值不超过 6 个、都是模式名 | 每个文档取值一条 `if/elif`，取自己的显示名 |
| `value` | 要填数值、表达式、表数据、文件名 | 取实例值，缺省取文档默认，再缺省留 `{参数名}` |
| `action` | 对话框按钮 | 只有帮助原文，没有取值 |

文档没写的取值不会丢：`choice` / `toggle` 落到 `else`，原样带出实例值；描述不会抛异常。

```python
# 实例：Gain=2.5，乘法按矩阵
text = describe({"Gain": "2.5", "Multiplication": "Matrix(K*u)"})
```

参数绑定在 `keydes.py` 里做：模块里的参数名是文档写法（`Sample time (-1 for
inherited)`、`Table data`），SLX 里存的是 API 标识（`SampleTime`、`Table`）。先按小写
字母数字比对取完全相同者，再取互为前缀者，共享前缀最长优先、一个实例参数只用一次，
仍然分不清就退回文档默认值，不猜。

## 生成与自检

模块由 `scripts/matlab/gen_slxkeydes_py.py` 从帮助文档生成，不要手改：

```bash
python3 scripts/matlab/gen_slxkeydes_py.py \
    --index openviking/parse/parsers/matlab/slxkeydes/en/index.json \
    --templates openviking/parse/parsers/matlab/slxkeydes \
    --docs <engineering-resources>/matlab/simulink/slxhelp \
    --out openviking/parse/parsers/matlab/slxkeydes/py

python3 scripts/matlab/check_slxkeydes_py.py \
    --py openviking/parse/parsers/matlab/slxkeydes/py \
    --index openviking/parse/parsers/matlab/slxkeydes/en/index.json \
    --templates openviking/parse/parsers/matlab/slxkeydes \
    --docs <engineering-resources>/matlab/simulink/slxhelp
```

`check_slxkeydes_py.py` 的检查项：模块集合与 `index.json` 的 key 集合、相对路径完全一致，
en/zh 两棵树一一对应；每个模块可执行、字段齐全、`KEY`/`LANG` 与所在位置相符、
`SOURCE_DOCS` 在对应 `slxhelp` 里存在；`describe({})` 非空、单行、句末有句号、括号配对、
没有 `(default)` 之类的残留；帮助页里的参数一个不漏地进了 `PARAMS`，中英参数名一致；
每个文档取值都走自己的分支（英文描述点名该取值，中文描述每个取值各不相同）；要填值的
参数给了值必须进描述，缺省时有文档默认值或占位符。全量 3,372 个 key × 中英跑过为 0 问题。

## 覆盖与耗时

3,372 个 key，en/zh 各 3,372 个模块，JSON 模板与模块的 key 集合完全一致。
`tests/matlab_repos/matlab-ingest-fixture` 里 449 个模型、44,269 个非子系统块：
43,728 个渲染出描述（缺的 541 个块是工程自有封装块和自定义库，key 不在文档覆盖里，与 JSON
模板口径相同），中英都是 0 异常。同一份块集合上，模块层比 JSON 模板层快一倍多：中文
约 0.07–0.08 ms/块，JSON 模板约 0.16–0.19 ms/块（含首次加载 748 个模块的一次性开销）。
