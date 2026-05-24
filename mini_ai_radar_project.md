# Mini AI Radar Practice Project

这是一份从零练手的小项目说明书。目标不是复刻完整 AI Radar，而是用一个很小的框架，把你重新带回「能写 main、能拆 function、能组织数据流」的 coding 状态。

## 项目目标

做一个命令行版 Mini AI Radar：

输入一组 AI 相关新闻 / 项目信号，程序完成：

1. 读取原始 signals
2. 清洗文本
3. 标准化字段
4. 去重
5. 打分
6. 按分数排序
7. 生成一个 daily radar JSON
8. 在终端打印今日高价值 signals

最终你会得到一个小但完整的数据流水线：

```text
raw signals -> normalize -> dedupe -> score -> rank -> daily radar
```

## 建议新项目结构

可以新建一个文件夹，例如：

```text
mini-ai-radar/
  README.md
  main.py
  data/
    raw_signals.json
    daily_radar.json
  radar/
    __init__.py
    models.py
    loader.py
    cleaner.py
    normalizer.py
    deduper.py
    scorer.py
    exporter.py
```

一开始也可以更简单：

```text
mini-ai-radar/
  main.py
  raw_signals.json
```

等你写顺了，再拆成 `radar/` 里的小模块。

## 第一阶段：只写 main

目标：先让程序能跑起来，不追求架构。

在 `main.py` 里写：

```python
def main():
    raw_signals = [
        {
            "title": "OpenAI releases new agent tooling",
            "summary": "Developers can build more reliable agent workflows.",
            "url": "https://example.com/openai-agent",
            "source": "official",
        }
    ]

    print(raw_signals)


if __name__ == "__main__":
    main()
```

完成标准：

- 可以运行 `python main.py`
- 终端能看到 raw signals

这一阶段只练一件事：重新熟悉程序入口。

## 第二阶段：写第一个 function

目标：从 main 里抽出一个最小函数。

新增：

```python
def clean_text(value):
    if value is None:
        return ""
    return str(value).strip()
```

然后在 `main()` 里试：

```python
print(clean_text("  hello AI Radar  "))
```

完成标准：

- `"  hello AI Radar  "` 变成 `"hello AI Radar"`
- `None` 变成 `""`

练习重点：

- 输入是什么
- 输出是什么
- 函数只做一件事

## 第三阶段：标准化一个 signal

目标：把乱一点的 dict 变成稳定格式。

写：

```python
def normalize_signal(raw):
    title = clean_text(raw.get("title"))
    summary = clean_text(raw.get("summary") or raw.get("content"))
    url = clean_text(raw.get("url") or raw.get("link"))
    source = clean_text(raw.get("source")) or "unknown"

    if not title:
        title = summary[:80] if summary else "Untitled Signal"

    return {
        "title": title,
        "summary": summary,
        "url": url,
        "source": source,
    }
```

完成标准：

- 输入可以字段不完整
- 输出一定有 `title / summary / url / source`

练习重点：

- 字段兜底
- dict 访问
- 不让脏数据打断程序

## 第四阶段：处理一组 signals

目标：从处理一个 dict，变成处理 list。

写：

```python
def normalize_signals(raw_signals):
    normalized = []

    for raw in raw_signals:
        normalized.append(normalize_signal(raw))

    return normalized
```

完成标准：

- 输入 `list[dict]`
- 输出也是 `list[dict]`
- 每一项格式稳定

练习重点：

- for loop
- list append
- 小函数组合

## 第五阶段：去重

目标：同一个 URL 只保留一次。

写：

```python
def build_dedupe_key(signal):
    if signal["url"]:
        return "url::" + signal["url"].lower()
    return "title::" + signal["title"].lower()
```

再写：

```python
def dedupe_signals(signals):
    seen = set()
    deduped = []

    for signal in signals:
        key = build_dedupe_key(signal)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(signal)

    return deduped
```

完成标准：

- 两条相同 URL 的 signal，只保留第一条
- 没 URL 时，用 title 去重

练习重点：

- set
- continue
- identity / key 的概念

## 第六阶段：简单打分

目标：给每条 signal 一个分数。

规则先简单一点：

- official source: +30
- github source: +20
- summary 超过 80 字符: +20
- title 里有 `agent`: +30
- title 里有 `openai`: +20

写：

```python
def score_signal(signal):
    score = 0
    title = signal["title"].lower()
    source = signal["source"].lower()

    if source == "official":
        score += 30
    if source == "github":
        score += 20
    if len(signal["summary"]) > 80:
        score += 20
    if "agent" in title:
        score += 30
    if "openai" in title:
        score += 20

    return score
```

再写：

```python
def attach_scores(signals):
    scored = []

    for signal in signals:
        item = dict(signal)
        item["score"] = score_signal(signal)
        scored.append(item)

    return scored
```

完成标准：

- 每条 signal 都多一个 `score`
- 分数规则你能自己解释清楚

练习重点：

- if 条件
- 业务规则写进代码
- 不直接修改原始 dict

## 第七阶段：排序和筛选

目标：只留下高价值 signals，并按分数排序。

写：

```python
def filter_signals(signals, min_score=40):
    return [signal for signal in signals if signal["score"] >= min_score]
```

写：

```python
def rank_signals(signals):
    return sorted(signals, key=lambda signal: signal["score"], reverse=True)
```

完成标准：

- 低分 signal 被过滤
- 高分 signal 排在前面

练习重点：

- list comprehension
- sorted
- lambda

## 第八阶段：生成 daily radar

目标：把结果组织成最终输出。

写：

```python
from datetime import datetime


def build_daily_radar(signals):
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "signal_count": len(signals),
        "signals": signals,
    }
```

完成标准：

- 输出是一个 dict
- 有日期
- 有 signal_count
- 有 signals 列表

练习重点：

- 输出 shape
- 面向后续保存 / API / UI 的数据结构

## 第九阶段：保存 JSON

目标：把结果写入文件。

写：

```python
import json
from pathlib import Path


def save_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
```

完成标准：

- 运行后生成 `data/daily_radar.json`
- 文件内容可读

练习重点：

- 文件路径
- JSON 序列化
- 创建目录

## 第十阶段：把 main 串起来

最终 `main()` 应该像这样：

```python
def main():
    raw_signals = load_raw_signals("data/raw_signals.json")
    normalized = normalize_signals(raw_signals)
    deduped = dedupe_signals(normalized)
    scored = attach_scores(deduped)
    filtered = filter_signals(scored)
    ranked = rank_signals(filtered)
    daily_radar = build_daily_radar(ranked)

    save_json("data/daily_radar.json", daily_radar)

    print(f"Generated {daily_radar['signal_count']} signals")
    for signal in daily_radar["signals"]:
        print(f"- [{signal['score']}] {signal['title']}")
```

这就是 mini AI Radar 的核心骨架。

## 推荐练习顺序

第一天：

1. `main`
2. `clean_text`
3. `normalize_signal`
4. `normalize_signals`

第二天：

1. `build_dedupe_key`
2. `dedupe_signals`
3. `score_signal`
4. `attach_scores`

第三天：

1. `filter_signals`
2. `rank_signals`
3. `build_daily_radar`
4. `save_json`

第四天：

1. 拆文件到 `radar/`
2. 给每个函数写 1-2 个简单测试
3. 加命令行参数，例如 `python main.py --min-score 50`

## 练习时不要做的事

- 不要一开始就接数据库
- 不要一开始就接 LLM API
- 不要一开始就做前端
- 不要一开始就抽象 class
- 不要纠结架构是否优雅

先把数据流跑通。

## 你真正要练的能力

这个项目表面是在做 AI Radar，实际是在恢复这些基本功：

- 能看懂一个输入 shape
- 能写一个只做一件事的函数
- 能把函数组合成流程
- 能给脏数据做兜底
- 能用小规则表达业务判断
- 能把结果保存成稳定输出
- 能从 `main()` 往下拆，也能从小函数往上组装

## 完成定义

当你能做到下面这些，就算这个 mini 项目完成：

- `python main.py` 可以跑通
- `data/daily_radar.json` 会生成
- 至少 5 条 raw signals 被处理
- 重复 URL 会被去掉
- 每条 signal 都有 score
- 终端会打印排序后的高价值 signals
- 你能口头解释每个函数为什么存在

## 下一步扩展

完成基础版之后，可以选一个方向扩展：

- 加 `topic` 分类
- 加 `source_weight`
- 加最近时间权重
- 加 Markdown 报告导出
- 加简单 FastAPI 接口
- 加一个极简网页展示 daily radar

推荐第一个扩展：加 `topic` 分类。它最贴近真实 AI Radar，也不会一下子把项目复杂度拉太高。
