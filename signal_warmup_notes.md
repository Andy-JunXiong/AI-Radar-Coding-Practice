# AI Radar Coding Warmup

目标：把手感从一个小函数恢复到一个完整 `main()` 流程。

练习文件：

- `practice/signal_warmup.py`

推荐节奏：

1. 先实现 `clean_text`
2. 再实现 `coerce_score`
3. 接着实现 `build_title`
4. 然后把一个 raw dict 转成 `Signal`
5. 加去重逻辑
6. 加筛选逻辑
7. 加排序逻辑
8. 组装 `daily_radar`
9. 最后写 `run_pipeline`

运行方式：

```bash
python practice/signal_warmup.py
```

每次只补一个 TODO。运行失败时，看报错里的 `TODO N`，那就是下一步要练的函数。

对应真实项目里的概念：

- `clean_text` -> `signal_collectors/merge_signals.py`
- `normalize_signal` -> collector output normalization
- `dedupe_signals` -> signal identity / duplicate removal
- `filter_high_value` -> scoring threshold
- `rank_signals` -> radar output ordering
- `run_pipeline` -> mini version of `app/main_summary_v2.py`

小提示：

- 先写最直接的代码，不要急着抽象。
- 每个函数都只做一件事。
- 如果卡住，先在函数里 `print()` 输入和输出，比盯着代码有效。
