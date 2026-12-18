# B7 脚本：运行顺序

Python 3.9+，只用标准库。都在 `experiments/b7-overclaim/scripts/` 下运行；`--root fixtures` 可在假数据上试跑。

```sh
python3 make_cards.py                    # build/cards.json（组 2 卡片）+ build/step_a.json（组 3 步骤 A）
python3 make_test.py                     # build/test.html（人做的测试页，不含答案）
python3 judge.py prompts                 # build/judge_prompts/<item_id>.md（组 3 步骤 B 的输入）
python3 judge.py run --model opencode/deepseek-v4.1-flash-free   # 逐题在仓库外的空文件夹里跑，模型看不到答案
python3 judge.py parse                   # results/group3.json
python3 score.py --human results/human.json   # results/score.json + score.md
```

`fetch_papers.py`（出题 agent 写）负责把 arXiv HTML 转成 `papers/<id>.txt`。
