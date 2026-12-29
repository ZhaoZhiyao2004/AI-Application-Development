# AI 应用开发知识点速查

[返回仓库首页](README.md) · 更新于 2026-12-29 · Day 01–13 · Python 3.10 及以上

## 最近学到

**Day 13 · HTTP 与 API**　[如何查询一份笔记的更新记录](#请求与响应) · [为什么只查一条也会返回列表](#读懂接口返回值)

**常用速查**　[易错点](#易错点速查) · [文件和目录](#路径与目录) · [排序](#筛选与排序) · [Git](#开发环境与版本管理)

## 目录

| 学习记录 | 想复习的内容 |
| --- | --- |
| Day 01 | [字符串索引、切片和训练日志](#字符串与切片) |
| Day 02 | [清理文件名、分支、循环和有序查重](#条件与循环) |
| Day 03 | [函数、返回值、嵌套调用和元组解包](#函数与返回值) |
| Day 04 | [容器怎么选](#四种常用容器) · [字典计数、集合差集和并集](#计数与配对) |
| Day 05 | [文本读写及 JSON 的四个方法](#文件与报告) |
| Day 06 | [把小函数连成影像配对工具](#从清单到摘要) |
| Day 07 | [异常处理、类型检查和空值](#异常与类型检查) |
| Day 08 | [用 pathlib 扫描真实目录](#路径与目录) |
| Day 09 | [推导式、enumerate、zip、lambda、sorted](#筛选与排序) · [批量检查示例](#批量检查数据集) |
| Day 10 | [类型注解、默认参数和关键字参数](#读懂函数定义) · [模拟文档检索](#文档检索与阈值) |
| Day 11 | [类、初始化和 self](#类与对象) · [dataclass 和 asdict](#数据类与序列化) |
| Day 12 | [谁给 `__name__` 赋值](#程序入口) · [import、包和项目结构](#模块与包) · [venv、pip 和 requirements.txt](#虚拟环境与依赖) |
| Day 13 | [HTTP、API、GET 请求和查询参数](#请求与响应) · [响应对象、状态码和嵌套数据](#读懂接口返回值) |
| 项目答疑 | [水体分割、微调与评价指标](#水体分割指标) · [解释器、Git 和 GitHub](#开发环境与版本管理) |

从 Day 13 起，按问题整理概念、使用场景和易错点，示例用模拟数据说明输入和结果。早期笔记中的多文件示例按组阅读。

## 易错点速查

| 遇到的现象 | 原因和改法 |
| --- | --- |
| `image_052.tif` 取出了 `05` | 切片不含右端，取下标 6、7、8 要写 `s[6:9]`。 |
| 去掉后缀时少了一位编号 | `s[-4:]` 取末尾四个字符，`s[:-4]` 保留前面的部分。先确认后缀。 |
| 大写的 `.TIF` 被漏掉 | 先 `name = raw.strip().lower()`，再判断 `name.endswith(".tif")`。 |
| 循环只处理了第一个文件 | `return` 会结束整个函数。要收集全部结果，就在循环结束后返回列表。 |
| `list` 没有 `.get()` | 报告用 `report.get("missing_masks", [])`。得到列表后用下标或循环。 |
| 不同文件都记到同一个键上 | `counts.get("name", 0)` 总查固定的键。变量要写 `counts.get(name, 0)`。 |
| 两个列表不能相减 | 比较名称用 `set(a) - set(b)`。比较重复次数要另外计数。 |
| `{a, b}` 在 a、b 为列表时报错 | 这是集合，列表不能当集合元素。要保存两组列表，用 `{"images": a, "masks": b}`。 |
| 只有一条缺失记录却得到 4 | `len("road")` 数的是字符，`len(["road"])` 才是记录数。先检查字段类型。 |
| `if p.exists() = False` 报错 | `=` 赋值，`==` 比较。判断路径不存在可写 `if not p.exists():`。 |
| `if hit.is_relevant:` 总能进入 | 这里取到方法本身。写 `if hit.is_relevant():` 才会执行判断。 |
| 导入函数时，另一个文件的测试代码也跑了 | 首次导入会执行模块顶层代码。把测试调用放进 [程序入口判断](#程序入口)。 |
| 装过包却仍然提示找不到 | 用 `print(sys.executable)` 查看当前解释器，再用同一个解释器运行 [pip](#虚拟环境与依赖)。 |
| 已经把每页条数设为 1，仍然不能直接按字段名取值 | 分页只改变条数。先确认列表非空，再从第一条记录取字段。详见[接口返回值](#读懂接口返回值)。 |
| 返回 200 就认定一定找到了记录 | 200 表示请求成功。查询没有匹配项时，结果也可能是空列表。 |

## 字符串与切片

下标从 0 开始，负数从末尾往前数。`s[start:stop]` 包含起点，不包含终点，省略一端就取到对应边界。

```python
s = "image_052.tif"
print(s[7], s[-1])           # 5 f
print(s[:5], s[6:9])         # image 052
print(s[-4:], s[:-4])        # .tif image_052
```

编号保留为字符串，`"052"` 的前导零就不会丢。前缀长度不固定时，用 [Path](#路径与目录) 取文件名更稳妥。

**格式化训练日志**　f-string 会先计算花括号内的表达式，再按格式显示。

```python
epoch, total, loss = 8, 100, 0.123456
print(f"{epoch / total:.2%}")         # 8.00%
print(f"{loss:.4f}")                  # 0.1235
print(f"unet_epoch_{epoch:03d}.pth")  # unet_epoch_008.pth
```

`.2%` 把比例显示为百分数并保留两位小数，`.4f` 显示四位小数，`03d` 把整数补到至少三位。最后一行只生成文件名，保存模型还需要另外的操作。

## 条件与循环

`for` 逐项遍历，`if / elif / else` 在同一轮最多执行一个分支。多个独立的 `if` 会逐个判断。`continue` 跳过这一轮，`in` 和 `not in` 检查是否存在。

```python
files = [" Water_001.TIF ", "road.tif.aux.xml", " ROAD.TiF ", "preview.png"]
names = []
for raw in files:
    name = raw.strip().lower()
    if not name.endswith(".tif"):
        continue
    names.append(name[:-4])
print(names)  # ['water_001', 'road']
```

循环变量用 `raw` 或 `filename`，避免用 `str` 覆盖内置的字符串类型。`strip()` 去掉首尾空白，`lower()` 转小写，都会返回新字符串。`".tif" in name` 会把辅助文件也算进来。`append()` 直接向列表追加一项，返回 `None`，写成 `names = names.append(...)` 会丢掉原来的列表引用。

**同一个名称只报告一次**　合并两批列表，用集合记录见过的名称，用列表保留第二次出现的先后顺序。

```python
batch1, batch2 = ["A", "B"], ["B", "A", "B"]
seen, duplicates = set(), []
for name in batch1 + batch2:
    if name not in seen:
        seen.add(name)
    elif name not in duplicates:
        duplicates.append(name)
print(duplicates)  # ['B', 'A']
```

第一次遇到 A 时，`if` 把它加入 `seen`。这里的 `elif` 保证这一轮不会马上又把 A 当成重复项。

## 函数与返回值

`def` 定义函数，括号内是参数。`print` 显示结果，`return` 把结果交给调用者并立即结束函数。执行到结尾没有遇到 `return` 时，函数返回 `None`。

```python
def clean_filename(filename):
    return filename.strip().lower()

def is_tif(filename):
    return clean_filename(filename).endswith(".tif")

def get_image_names(files):
    names = []
    for file in files:
        if is_tif(file):
            names.append(clean_filename(file)[:-4])
    return names

print(get_image_names([" Lake.TIF ", "a.png", "Road.tif"]))  # ['lake', 'road']
print(get_image_names([]))                                  # []
```

`is_tif` 里的后缀判断结果本身就是 `True` 或 `False`，可以直接返回。`names` 是局部变量，每次调用都会重新创建。`return` 和 `for` 对齐，空输入也能正常返回 `[]`。

**一行里调用另一个函数**　读 `return take_titles(titles, limit)` 时，可在脑中拆成 `result = take_titles(titles, limit)` 和 `return result`。先运行内部函数，再把它的结果返回。完整例子见[文档检索](#文档检索与阈值)。

**交换参数，查两个方向**　`return a, b` 把两个结果打包成元组。调用时按位置接收，叫作解包。

```python
def only_in(left, right):
    return [name for name in left if name not in right]

def check_dataset(images, masks):
    return only_in(images, masks), only_in(masks, images)

missing_masks, missing_images = check_dataset(["water", "road"], ["water", "veg"])
print(missing_masks)   # ['road']，有影像，缺掩膜
print(missing_images)  # ['veg']，有掩膜，缺影像
```

这里两侧数量都是 2，按名称只能配上 water。`[表达式 for 变量 in 数据 if 条件]` 是列表推导式，展开写法见[筛选与排序](#筛选与排序)。

[回到目录](#目录)

## 四种常用容器

| 类型 | 示例 | 适合的操作 |
| --- | --- | --- |
| 列表 `list` | `["水体", "水体", "道路"]` | 有顺序、可重复。用 `a[0]`、`a[:2]`、`a.append(x)`。 |
| 元组 `tuple` | `("水体", 0.95)` | 一条记录的多个位置。用 `title, score = row` 解包，不能对位置重新赋值。 |
| 字典 `dict` | `{"水体": 2, "道路": 1}` | 按键访问。用 `d[k]`、`d.get(k, 0)`、`d.items()`。 |
| 集合 `set` | `{"水体", "道路"}` | 去重、查成员、求差集。用 `s.add(x)`，没有位置下标。 |

空字典写 `{}`，空集合写 `set()`，单元素元组写 `("水体",)`。`len` 数的是当前这层容器的元素个数。字典上的 `in` 和 `for` 默认看键。`b = a` 让两个变量指向同一个对象。列表或字典用 `b = a.copy()` 可复制外层，嵌套内容仍可能共享。

```python
report = {"missing_masks": ["road", "dam"]}
names = report.get("missing_masks", [])
print(len(report), len(names))          # 1 2
print(names[0])                         # road
print(report.get("missing_images", [])) # []
print(report)                           # 字典没有新增键
```

`d[k]` 在键不存在时抛出 `KeyError`。`d.get(k, 默认值)` 只在键缺失时使用默认值，若键存在且值为 `None`，取到的仍是 `None`。列表可能为空时，先判断 `if names:` 再取 `names[0]`。

**`None`、空列表和空字符串**　`if not x` 对 `None`、`[]`、`""` 和 `0` 都成立。只想跳过 `None` 时用 `if x is not None:`，这样还能保留空列表和数字 0。

## 计数与配对

**计数并找出重复项**　`get(name, 0)` 让第一次遇到的名称从 0 开始。`items()` 给出一对一对的键和值。

```python
counts = {}
for name in ["water", "road", "water"]:
    counts[name] = counts.get(name, 0) + 1
duplicates = {k: v for k, v in counts.items() if v >= 2}
print(counts)      # {'water': 2, 'road': 1}
print(duplicates)  # {'water': 2}
```

**更新或删除计数**　传入字典、名称、增减量。函数就地修改字典并返回它，减到零就删除已有的键。

```python
def update_count(counts, name, change):
    num = counts.get(name, 0) + change
    if num > 0:
        counts[name] = num
    elif name in counts:
        del counts[name]
    return counts

counts = {"water": 2}
print(update_count(counts, "water", -2))  # {}
print(update_count(counts, "road", -1))   # {}，不存在的键无需删除
```

**缺失和次数不一致分开查**　差集找出仅在一侧出现的名称，并集把双方的键收齐。集合会去重，所以还要保留计数字典。

```python
images = {"water": 2, "road": 1}
masks = {"water": 1, "veg": 1}
a, b = set(images), set(masks)
print(a - b, b - a)  # {'road'} {'veg'}
print(a & b)         # {'water'}，双方都有
diff = {}
for name in sorted(a | b):
    x, y = images.get(name, 0), masks.get(name, 0)
    if x != y:
        diff[name] = (x, y)
print(diff)  # {'road': (1, 0), 'veg': (0, 1), 'water': (2, 1)}
```

在 water 这个例子里，两个集合都有同名项，只有比较次数才能发现多出一张影像。结果中的元组顺序始终是 `(影像数, 掩膜数)`。

## 文件与报告

**文本清单**　`with` 管理打开的文件，离开代码块时自动关闭。`"r"` 读取，`"w"` 创建或清空重写，`"a"` 在末尾追加。写多行时把 `open` 放在循环外，`write` 不会自动换行。

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "images.txt"
    with open(path, "w", encoding="utf-8") as f:
        for name in [" water.tif ", "", "road.tif"]:
            f.write(name + "\n")

    with open(path, "r", encoding="utf-8") as f:
        names = [line.strip() for line in f if line.strip()]
    print(names)  # ['water.tif', 'road.tif']
```

临时目录在最外层 `with` 结束后自动清理。读取时先去首尾空白再判断，否则只有换行符的一行也会被当成内容。

**JSON 四个方法**　带 `s` 的两个方法处理字符串。

| 用途 | 传入 | 得到 |
| --- | --- | --- |
| `json.load(f)` | 已打开的文件 | Python 数据 |
| `json.dump(data, f)` | Python 数据、可写文件 | 写入文件，返回 `None` |
| `json.loads(text)` | JSON 字符串 | Python 数据 |
| `json.dumps(data)` | Python 数据 | JSON 字符串 |

```python
import json

report = {"missing_masks": sorted({"道路", "湖泊"}), "missing_images": []}
text = json.dumps(report, ensure_ascii=False, indent=2)
data = json.loads(text)
print(data["missing_masks"])  # ['湖泊', '道路']
print(data == report)         # True
```

`ensure_ascii=False` 让中文直接显示，`indent=2` 表示每层缩进两个空格。默认 JSON 编码器不能直接保存集合，`sorted(集合)` 可以同时完成排序和转列表。元组写成 JSON 数组后，读回得到列表。

## 从清单到摘要

一份报告会经历三种不同的内容。先拿到文件路径，再把文件读成字典，最后根据字典中的列表生成摘要。把路径传给需要字典的函数，会在调用 `.get()` 时出错。

| 课上函数 | 输入 | 输出或作用 |
| --- | --- | --- |
| `read_names(path)` | 文本清单路径 | 文件名列表，仍带扩展名 |
| `get_image_names(files)` | 原始文件名列表 | 去除空白、转小写并去除 `.tif` 后的名称列表 |
| `check_dataset(images, masks)` | 两份清单 | 两个缺失列表，先缺掩膜，后缺影像 |
| `save_report(path, a, b)` | 输出路径和两个列表 | 写入 JSON，返回 `None` |
| `summarize_report(path)` | 已生成的报告路径 | 缺失条数摘要字符串 |

```python
def summarize(report):
    a = len(report.get("missing_masks", []))
    b = len(report.get("missing_images", []))
    if a == 0 and b == 0:
        return "未发现缺失"
    return f"缺少掩膜 {a} 条，缺少影像 {b} 条"

print(summarize({"missing_masks": ["road"], "missing_images": ["veg"]}))
# 缺少掩膜 1 条，缺少影像 1 条
print(summarize({}))  # 未发现缺失
```

这里的 `summarize` 只处理已读出的字典。`and` 要求两个条件都成立，`or` 只要一个成立，`not` 取反。这个简化版按约定将缺失字段当空列表，下一节处理字段格式错误。

## 异常与类型检查

`try` 放可能失败的操作，`except` 按异常类型处理，`else` 只在 `try` 成功后运行。`isinstance(x, list)` 检查实际类型，`raise` 主动报告违反约定的数据。

```python
import json

def describe(text: str) -> str:
    try:
        data = json.loads(text)
        if not isinstance(data, dict):
            raise TypeError("报告应为字典")
        names = data.get("missing_masks", [])
        if not isinstance(names, list):
            raise TypeError("missing_masks 应为列表")
    except json.JSONDecodeError:
        return "JSON 格式错误"
    except TypeError as e:
        return str(e)
    else:
        return f"缺少掩膜 {len(names)} 条"

print(describe('{"missing_masks": ["road"]}'))  # 缺少掩膜 1 条
print(describe('{"missing_masks": "road"}'))    # missing_masks 应为列表
print(describe('{}'))                          # 缺少掩膜 0 条
print(describe(''))                            # JSON 格式错误
```

| 现象 | 判断方式 |
| --- | --- |
| 清单存在但没有内容 | 逐行读取可以得到 `[]`，这次读取成功。 |
| 文件不存在 | 打开时可能触发 `FileNotFoundError`，记录读取失败。 |
| 文件存在但无权读取 | `PermissionError`，与文件不存在分开处理。 |
| JSON 文件为空或缺少右括号 | `json.JSONDecodeError`，无法解析出报告。 |
| 内容能解析但字段类型错误 | 用 `isinstance` 检查，再按约定抛出 `TypeError`。 |

不要用空列表代替所有失败结果。缺少整个掩膜目录时，连检查都没完成，不能把它统计为“全部配对”。

[回到目录](#目录)

## 路径与目录

`Path` 可以拆路径，也能访问磁盘。`p = Path("images/Road.v2.TIF")` 只构造路径，文件可以暂时不存在。

| 用法 | 结果或用途 |
| --- | --- |
| `p.name` | `Road.v2.TIF`，带扩展名的文件名 |
| `p.stem` | `Road.v2`，只去掉最后一个后缀 |
| `p.suffix.lower()` | `.tif`，后缀包含点号 |
| `p.parent` | 父目录路径 `images` |
| `Path("dataset") / "images"` | 拼接路径，结果仍是 Path 对象 |
| `p.exists()`、`p.is_file()`、`p.is_dir()` | 是否存在、是否为文件、是否为文件夹，均返回布尔值 |
| `folder.iterdir()` | 遍历当前层，包含文件和子目录，顺序不保证 |
| `folder.mkdir(parents=True, exist_ok=True)` | 按需创建父目录，允许目标文件夹已存在 |

```python
from pathlib import Path

def get_tif_name(path: str) -> str | None:
    p = Path(path)
    if p.suffix.lower() == ".tif":
        return p.stem.lower()
    return None

print(get_tif_name("images/Road.v2.TIF"))        # road.v2
print(get_tif_name("images/road.tif.aux.xml"))   # None
```

`road.tif.aux.xml` 的最后一个后缀是 `.xml`，`stem` 是 `road.tif.aux`。扫描目录时先用 `item.is_file()`，否则名为 `backup.tif` 的文件夹也可能被当成影像。相对路径从程序运行时的工作目录开始解析，`Path.cwd()` 可查看该目录。

## 筛选与排序

**列表推导式**　先读 `for` 确认每轮拿到什么，再读 `if` 判断保留谁，最后看最左边放入新列表的值。以下两种写法等价。

```python
files = ["Road.TIF", "preview.png", "Lake.tif"]
names = []
for s in files:
    if s.lower().endswith(".tif"):
        names.append(s[:-4].lower())

short = [s[:-4].lower() for s in files if s.lower().endswith(".tif")]
print(names == short, short)  # True ['road', 'lake']
```

**按位置配对**　`zip` 逐个产出元组，`list(...)` 可以把结果一次看全。字典推导式为每一对数据生成一个键值对。

```python
titles = ["水体标注", "训练日志", "切片规范"]
scores = [0.91, 0.54, 0.86]
pairs = list(zip(titles, scores))
by_title = {title: score for title, score in pairs}
print(pairs[0])              # ('水体标注', 0.91)
print(by_title["切片规范"])  # 0.86
print(list(zip(["A", "B"], [1])))  # [('A', 1)]
```

默认会在较短的一侧结束。用标题做字典键时，同名标题的后一个分数会覆盖前一个。扫描两个独立目录时，文件顺序可能不同，要按名称配对。

**排序与编号**　`enumerate(..., start=1)` 同时给出编号和元素。`sorted` 返回新列表，`key` 接收一个函数，它为每项提取比较值。`reverse=True` 表示降序。

```python
rows = []
for i, (name, total) in enumerate([("A", 1), ("B", 0), ("C", 1), ("D", 3)], start=1):
    if total == 0:
        continue
    rows.append({"id": i, "name": name, "total": total})

ranked = sorted(rows, key=lambda r: r["total"], reverse=True)
for rank, row in enumerate(ranked, start=1):
    print(row["name"], row["id"], rank)
# D 4 1
# A 1 2
# C 3 3
```

`sorted(["water", "a", "road"], key=len)` 按长度得到 `["a", "road", "water"]`。写 `key=len` 是把函数交给排序过程，让它对每一项求值。

D 在输入中第 4 个，排序后第 1 名。A、C 同分时保留原顺序，这叫稳定排序。`lambda r: r["total"]` 可以换成一个接收 r 并返回 `r["total"]` 的普通函数。新列表里的字典仍是原来的对象，给 `row["rank"]` 赋值时，原列表中的同一条记录也会多出这个字段。

## 批量检查数据集

每组目录下有 `images` 和 `masks`。先收集当前层的 TIF 名称，再计算两个方向的差集，按缺项总数降序排列，最后写入 JSON。只检查名称对应关系，重复次数要用[计数字典](#计数与配对)另查。影像尺寸和空间位置也需要单独验证。

| 输入顺序 | 影像名称 | 掩膜名称 | 去向 |
| --- | --- | --- | --- |
| 1 · A | water、road | water | 缺掩膜 road，排第 2 |
| 2 · B | tree | tree | 正常，跳过 |
| 3 · C | road | 目录不存在 | 记入 `failed` |
| 4 · D | zoo、dam | veg | 缺掩膜 2 个，缺影像 1 个，排第 1 |

<details>
<summary><strong>展开完整示例</strong>　自动创建四组临时目录，生成报告并读回验证</summary>

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory

def tif_names(folder):
    return {p.stem.lower() for p in folder.iterdir()
            if p.is_file() and p.suffix.lower() == ".tif"}

def audit_datasets(roots, output_path):
    issues, failed = [], []
    for i, root in enumerate(roots, start=1):
        root = Path(root)
        try:
            images = tif_names(root / "images")
            masks = tif_names(root / "masks")
        except (FileNotFoundError, NotADirectoryError):
            failed.append(root.name)
            continue
        a, b = sorted(images - masks), sorted(masks - images)
        total = len(a) + len(b)
        if total == 0:
            continue
        issues.append({"id": i, "name": root.name, "total": total,
                       "missing_masks": a, "missing_images": b})

    ranked = sorted(issues, key=lambda r: r["total"], reverse=True)
    report = {"issues": ranked, "failed": failed}
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    return report

batches = [
    ("A", ["Water.TIF", "road.tif", "road.tif.ovr"], ["water.tif"]),
    ("B", ["tree.tif"], ["tree.tif"]),
    ("C", ["road.tif"], None),
    ("D", ["zoo.tif", "dam.tif"], ["veg.tif"]),
]
with TemporaryDirectory() as tmp:
    roots = []
    for name, images, masks in batches:
        root = Path(tmp) / name
        roots.append(root)
        for kind, files in [("images", images), ("masks", masks)]:
            if files is None:
                continue
            folder = root / kind
            folder.mkdir(parents=True)
            for file in files:
                (folder / file).touch()

    path = Path(tmp) / "report.json"
    report = audit_datasets(roots, path)
    for row in report["issues"]:
        print(row["id"], row["name"], row["total"])
    print(report["failed"])
    with open(path, encoding="utf-8") as f:
        print(json.load(f) == report)
```

```text
4 D 3
1 A 1
['C']
True
```

`touch()` 创建空文件，足够验证文件名逻辑。`None` 表示不建目录，`[]` 表示建一个空目录。最后的 `True` 表明写入后读出的内容与返回的字典相同。

</details>

[回到目录](#目录)

## 读懂函数定义

读函数时先看参数，再看箭头右边的返回类型，最后看函数体怎样处理空值和边界。

```python
def take_titles(titles: list[str], limit: int = 2) -> list[str]:
    if limit <= 0:
        return []
    return titles[:limit]

def first_title(titles: list[str]) -> str | None:
    if not titles:
        return None
    return titles[0]

names = ["水体", "道路", "建筑"]
print(take_titles(names))           # ['水体', '道路']，默认取两项
print(take_titles(names, 1))        # ['水体']，按位置传参
print(take_titles(names, limit=1))  # ['水体']，按参数名传参
print(first_title(names))           # 水体
print(take_titles([]), first_title([]))  # [] None
```

`limit: int = 2` 表示期望整数，省略时取 2。`-> list[str]` 表示返回字符串列表，即使只取一个也保留列表。`str | None` 表示返回一个字符串或没有结果。`if not titles` 可以提前处理空列表，避免访问空列表的第 0 项。

| 注解 | 把类型从外向内读 | 示例 |
| --- | --- | --- |
| `str`、`int`、`float`、`bool` | 字符串、整数、浮点数、布尔值 | `"052"`、`52`、`0.95`、`True` |
| `list[tuple[str, float]]` | 列表里每项都是标题和分数组成的元组 | `[("水体", 0.95)]` |
| `dict[str, list[str]]` | 字符串键对应字符串列表 | `{"missing_masks": ["road"]}` |
| `tuple[set[str], set[str]]` | 一个元组包含两个字符串集合 | `({"road"}, {"veg"})` |
| `list[dict[str, int]]` | 每个元素是字符串到整数的字典 | `[{"total": 3}]` |
| `-> None` | 调用后没有需要接收的结果 | 保存文件的函数 |

**类型注解不会自动转换数据。** 即使写了 `def add(a: int, b: int) -> int`，当函数体只有 `return a + b` 时，传入 `"2"` 和 `"3"` 仍会得到字符串 `"23"`。需要在运行时检查就用 `isinstance` 等方法。

## 文档检索与阈值

这里用预设分数模拟 RAG 检索后的处理。`min_score` 决定哪些文档合格，`limit` 决定最多返回几篇。先保留整条记录来筛选和排序，最后只取需要的字段。

```python
def take_titles(titles: list[str], limit: int = 2) -> list[str]:
    if limit <= 0:
        return []
    return titles[:limit]

def top_titles(
    rows: list[tuple[str, float]],
    min_score: float = 0.80,
    limit: int = 2,
) -> list[str]:
    kept = [row for row in rows if row[1] >= min_score]
    ranked = sorted(kept, key=lambda row: row[1], reverse=True)
    titles = [row[0] for row in ranked]
    return take_titles(titles, limit)

rows = [("Python基础教程", 0.32), ("U-Net模型训练方法", 0.95),
        ("遥感影像标注规范", 0.68), ("U-Net参数调整指南", 0.89)]
print(top_titles(rows))                  # ['U-Net模型训练方法', 'U-Net参数调整指南']
print(top_titles(rows, min_score=0.90))  # ['U-Net模型训练方法']
print(top_titles(rows, min_score=0.99))  # []
```

按默认值，达标分数是 0.95 和 0.89。如果一开始就写 `rows[:2]`，输入末尾那篇 0.89 分的资料就被提前丢掉了。上面的返回值只包含标题。想在界面显示来源，可以继续保留完整对象。

## 类与对象

`class` 定义类，描述一类对象保存什么数据、能做什么。每次调用 `SearchHit(...)` 都会创建一个实例。`__init__` 负责初始化，`self` 指向这次操作的对象。

```python
class SearchHit:
    def __init__(self, title: str, score: float, source: str) -> None:
        self.title = title
        self.score = score
        self.source = source

    def is_relevant(self, min_score: float = 0.80) -> bool:
        return self.score >= min_score

a = SearchHit("U-Net模型训练方法", 0.95, "训练笔记.md")
b = SearchHit("遥感影像标注规范", 0.68, "标注手册.pdf")
c = SearchHit("U-Net参数调整指南", 0.89, "调参记录.md")
print(a.title, b.score)                  # U-Net模型训练方法 0.68
print(a.is_relevant(), b.is_relevant())  # True False
print(b.is_relevant(0.60), b.score)      # True 0.68

hits: list[SearchHit] = [b, c, a]
kept = [h for h in hits if h.is_relevant()]
ranked = sorted(kept, key=lambda h: h.score, reverse=True)
if ranked:
    print(ranked[0].source)              # 训练笔记.md
```

- **初始化**　`self.title = title` 右边接收参数，左边把它保存在当前对象上。`__init__` 返回 `None`，调用 `SearchHit(...)` 得到新对象。
- **属性和方法**　`b.score` 读属性，`b.is_relevant()` 执行方法。和 `p.name`、`p.is_file()` 是同样的用法。
- **自动传入 self**　这里 `b.is_relevant(0.60)` 等价于 `SearchHit.is_relevant(b, 0.60)`。改变的是本次比较的最低分，b 的分数仍为 0.68。
- **对象列表**　`ranked[0]` 是得分最高的对象，继续用 `.source` 读它的来源。若直接提取成字符串，就访问不到这个字段了。

## 数据类与序列化

`@dataclass` 让 Python 按声明的字段生成初始化方法。适合以保存数据为主、同时需要少量方法的类。把对象变成便于保存和传递的文本，这个过程叫序列化。

```python
import json
from dataclasses import asdict, dataclass

@dataclass
class SearchHit:
    title: str
    score: float
    source: str

    def is_relevant(self, min_score: float = 0.80) -> bool:
        return self.score >= min_score

hit = SearchHit("水体标注", 0.91, "规范.pdf")
record = asdict(hit)
text = json.dumps(record, ensure_ascii=False)
print(hit.title)                  # 水体标注，对象属性
print(record["title"])            # 水体标注，字典取值
print(json.loads(text)["title"])  # 水体标注，字符串先解析
```

`asdict(hit)` 得到包含三个字段的字典。`json.loads(text)` 也得到字典，里面没有 `is_relevant()` 这个方法。数据类默认不会检查类型或分数范围。

[回到目录](#目录)

## 程序入口

**谁给 `__name__` 赋值？** Python 解释器在执行模块代码前就设置好了这个变量。每个模块都有自己的 `__name__`。先看两个放在同一目录下的文件。

**a.py**

```python
print("a.py 中的名字", __name__)

def main():
    print("运行 a 的演示")

if __name__ == "__main__":
    main()
```

**b.py**

```python
import a
print("b.py 中的名字", __name__)
```

| 在终端执行 | 第一行输出 | 第二行输出 |
| --- | --- | --- |
| `python a.py` | `a.py 中的名字 __main__` | `运行 a 的演示` |
| `python b.py` | `a.py 中的名字 a` | `b.py 中的名字 __main__` |

运行 `b.py` 时，Python 先处理 `import a`。在 `a.py` 里，判断相当于 `"a" == "__main__"`，所以会打印第一行、定义函数，跳过调用，然后回到 `b.py`。如果在 `b.py` 末尾加上 `a.main()`，仍然可以主动调用它。

记住三个名字的分工。**`__name__` 是变量，`"__main__"` 是字符串，`main()` 是函数调用。** 两个特殊名称的左右各有两个下划线。把函数改名为 `run`，再把调用改成 `run()`，效果完全一样。

## 模块与包

一个 Python 文件可以作为模块。导入时省略 `.py`。同一个平方根函数有三种常见用法。

| 怎样导入 | 怎样调用 | 结果 |
| --- | --- | --- |
| `import math` | `math.sqrt(16)` | `4.0` |
| `from math import sqrt` | `sqrt(16)` | `4.0` |
| `import math as m` | `m.sqrt(16)` | `4.0` |

**把检索程序拆成三个文件**　先把下列文件放在同一目录。阅读时从 `main.py` 看输入和输出，再到 `search.py` 看筛选逻辑，到 `models.py` 查每条记录有哪些字段。

**models.py**　用数据类保存标题和分数。

```python
from dataclasses import dataclass

@dataclass
class SearchResult:
    title: str
    score: float
```

**search.py**　接收对象列表，按最低分筛选，再降序排列，最多返回 `limit` 个标题。

```python
from models import SearchResult

def take_titles(titles: list[str], limit: int) -> list[str]:
    if limit <= 0:
        return []
    return titles[:limit]

def top_titles(rows: list[SearchResult], min_score: float = 0.80,
               limit: int = 2) -> list[str]:
    kept = [row for row in rows if row.score >= min_score]
    ranked = sorted(kept, key=lambda row: row.score, reverse=True)
    titles = [row.title for row in ranked]
    return take_titles(titles, limit)
```

**main.py**　运行 `python main.py`。示例中有三项达标，默认只返回前两项。

```python
from models import SearchResult
from search import top_titles

def main():
    rows = [SearchResult("Python基础", 0.82), SearchResult("Git基础", 0.65),
            SearchResult("RAG知识库", 0.96), SearchResult("FastAPI开发", 0.91)]
    print(top_titles(rows))  # ['RAG知识库', 'FastAPI开发']

if __name__ == "__main__":
    main()
```

**为什么入口文件不用导入 `take_titles`？** `top_titles` 定义在 `search.py`，调用时能在该模块中找到 `take_titles`。最后一行先调用它，拿到截取后的标题列表，再把列表返回给 `main()`。

**文件多了怎么分包？** 在项目根目录建一个 `retrieval` 文件夹，里面放空的 `__init__.py`、`models.py` 和 `search.py`。`__init__.py` 标记常规包，也可以放初始化代码。`main.py` 留在根目录，调整以下导入后仍从根目录执行 `python main.py`。

| 修改位置 | 导入写法 |
| --- | --- |
| `main.py` | `from retrieval.models import SearchResult` 和 `from retrieval.search import top_titles`，各写一行 |
| `retrieval/search.py` | `from .models import SearchResult`，前面的点表示当前包 |

## 虚拟环境与依赖

`math`、`dataclasses` 随 Python 提供，`models`、`search` 来自自己的项目。上面的示例不需要安装第三方库。如果接下来要用 `requests` 发送 HTTP 请求，可以为项目单独创建虚拟环境。

在 Windows PowerShell 的项目目录里，下面两行创建环境并用环境里的解释器安装依赖。这样即使没有激活环境，也能明确装到哪里。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install requests
```

`-m` 让指定的 Python 运行模块。也可以用 `.\.venv\Scripts\Activate.ps1` 激活环境，此后当前终端可简写为 `python -m pip`，用 `deactivate` 退出。以下命令假设已经激活。

| 命令 | 作用 |
| --- | --- |
| `python -m pip list` | 查看当前环境的包和版本 |
| `python -m pip show requests` | 查看安装位置、版本和依赖 |
| `python -m pip freeze > requirements.txt` | 导出环境中的包版本，包含间接依赖，覆盖同名文件 |
| `python -m pip install -r requirements.txt` | 按依赖清单批量安装 |
| `python -m pip uninstall requests` | 卸载指定的包 |

清单中写 `requests` 允许安装满足条件的版本，写 `requests==2.32.3` 则指定示例版本。通常将依赖清单提交到 Git，把 `.venv/` 加入 `.gitignore`。如果 PyCharm 运行时仍提示缺包，先[核对解释器路径](#开发环境与版本管理)。

[回到目录](#目录)

## 请求与响应

**同一个仓库，为什么有时返回字典，有时返回列表？** 查询仓库信息时，问题是“这个仓库叫什么名字”，结果是一份仓库详情。查询提交记录时，问题是“哪些提交改过这份笔记”，结果是一组记录。即使只要最近一条，外层仍然是列表。

**API** 约定一个程序可以向另一个程序请求什么、要传哪些信息、能得到怎样的结果。**HTTP** 规定客户端如何发送请求、服务器如何返回响应。HTTPS 为传输提供加密保护。

| 想做的事 | 常用请求方法 |
| --- | --- |
| 读取仓库信息、查询提交记录 | GET |
| 提交一段内容供服务器处理 | POST |
| 整体替换资源、只修改部分字段 | PUT、PATCH |
| 删除资源 | DELETE |

**用 requests 查询数据**　调用 requests 库的 get 方法，把接口地址交给它。收到服务器回复后，返回的是 Response 响应对象。要提取标题或提交说明，还需要检查状态并解析正文。

| 参数 | 用途 | 查询笔记更新时的含义 |
| --- | --- | --- |
| url | 指定接口地址 | 选择仓库的提交记录接口 |
| params | 用字典提供查询条件 | path 指定文件，sha 指定分支，per_page 指定每页条数 |
| timeout | 限制连接和等待读取数据的时间 | 设为 10 秒时，整个请求仍可能耗时超过 10 秒 |

查询条件会附在网址后面。问号标记查询部分的开始，多个参数之间用符号 & 分隔。参数名由具体接口规定。

## 读懂接口返回值

**先检查请求，再看数据。** 状态码描述请求的处理结果，正文保存返回的内容。

| 要确认的事情 | 查看哪个成员 | 得到什么 |
| --- | --- | --- |
| 实际访问了哪个地址 | url | 最终请求地址，包含查询参数 |
| 服务器如何处理请求 | status_code | 整数状态码 |
| 有没有 HTTP 错误 | raise_for_status 方法 | 遇到 4xx 或 5xx 抛出异常，正常返回 None |
| 响应带了哪些说明 | headers | 可以按名称查询的响应头 |
| 想直接阅读正文 | text | 字符串 |
| 想按字节读取正文 | content | 字节串 |
| 想按字段提取数据 | json 方法 | 将 JSON 正文解析为 Python 数据，常见结果是字典或列表 |

**常见状态码**　200 表示成功，201 表示创建成功。400 常见于请求有误，401 表示缺少有效认证，403 表示服务器拒绝请求，404 表示找不到资源，429 表示请求过于频繁。500、502、503 分别对应服务器内部错误、网关收到无效响应和服务暂不可用。

**模拟查询**　假设一份学习笔记有三条修改记录，最近一条的提交说明是“补充检索阈值”。查询主分支上这份笔记的提交记录，每页只取一条。

| 读到哪一层 | 数据类型 | 这一层能回答什么 |
| --- | --- | --- |
| 第一页的查询结果 | 列表 | 本页有几条记录？这里有一条 |
| 第一条记录 | 字典 | 这次提交有哪些字段？ |
| 记录中的 commit 字段 | 字典 | 提交详情里记录了什么？ |
| 详情中的 message 字段 | 字符串 | 提交说明是“补充检索阈值” |

若查询结果为空列表，说明本次查询没有匹配记录，不能继续取第一条。请求成功只能说明服务器正常处理了查询，不能保证一定有记录。

[回到目录](#目录)

## 水体分割指标

**从分类到分割**　手写数字分类给整张图一个类别。U-Net 语义分割为每个像素预测类别。影像是输入，掩膜保存真实标签。二值水体分割中，模型输出的水体概率达到判水阈值时，将这个像素判为水体。

以水体为正类。TP 是正确识别的水体像素，FP 是误判成水体的背景，FN 是漏掉的水体。下面用同一组模拟计数 `TP = 60`、`FP = 20`、`FN = 40` 比较四个指标。

| 指标 | 计算方式 | 直观含义 | 示例 |
| --- | --- | --- | --- |
| 精确率 Precision | TP / (TP + FP) | 判为水体的像素里，有多少真的属于水体 | 75.00% |
| 召回率 Recall | TP / (TP + FN) | 真实水体像素里，有多少被找出来 | 60.00% |
| 水体 IoU | TP / (TP + FP + FN) | 预测与真实水体的交集占并集的比例 | 50.00% |
| Dice | 2TP / (2TP + FP + FN) | 预测与真实区域的重叠程度 | 66.67% |

**训练与推理的区别**

- 一轮训练会分批读取数据。每批先做前向计算和损失计算，清空旧梯度后反向传播，再用优化器更新参数。评估时用 `model.eval()` 切换模式，用 `torch.no_grad()` 关闭梯度记录。
- 微调时加载已有权重，用本地标注数据继续训练。优化器根据梯度更新参与训练的参数。是否冻结某些层要看训练代码。
- 提高含水切片的采样频率，可以让模型更频繁地看到水体。加权交叉熵调整不同类别的损失权重，Focal Loss 降低容易样本的影响，前景 Dice 损失关注水体区域的重叠程度。
- 调判水阈值只改变从分数到类别的判定。对固定预测提高阈值，判为水体的像素不会增加，召回率不会上升，精确率未必提高。
- 用验证集比较阈值，固定选择后在留出测试集评估。全图汇总的 IoU 与只对含水切片求平均的 Dice 采用不同统计口径，不能直接互推。

## 开发环境与版本管理

**运行 Python**　PyCharm 需要为项目选好解释器。Windows 虚拟环境常用 `.venv\Scripts\python.exe`。终端和编辑器结果不一致时，先比较实际使用的解释器和工作目录。

```python
import sys
from pathlib import Path

print(sys.executable)  # 当前 Python 解释器
print(Path.cwd())      # 相对路径从这里开始解析
```

**Git 与 GitHub**　工作区是正在编辑的文件，暂存区是准备提交的内容，本地提交是可以回看的版本。推送成功后，远端分支才会更新。分支可以把实验性的修改与主线分开。

| 命令 | 用途 |
| --- | --- |
| `git status` | 查看当前分支、未跟踪文件、已暂存和未暂存的修改 |
| `git diff -- REVIEW.md` | 检查已跟踪文档尚未暂存的变化 |
| `git add REVIEW.md` | 仅暂存这份笔记 |
| `git diff --cached` | 确认整个暂存区，留意是否含其他文件 |
| `git commit -m "更新复习笔记"` | 把暂存区的内容保存为本地提交 |
| `git push origin main` | 将本地 main 分支的提交推到远端 main |

本地提交成功、远端推送失败时，先看 `git status` 和 `git log -1`，确认已有提交。网络恢复后重试推送即可。公开仓库里只放可公开的示例，密钥和原始数据留在本地。

[回到目录](#目录) · [仓库首页](README.md)
