# jules-benchmark-300

Julesへの投入用ベンチマークタスク集。中級/上級/超上級 各100件、計300件。

## 構成

```
tasks/
  l3/  中級 (l3-001 〜 l3-100)
  l4/  上級 (l4-001 〜 l4-100)
  l5/  超上級 (l5-001 〜 l5-100)
```

各タスクディレクトリに:
- コードファイル（バグあり/未実装）
- `task.md`（Julesへの指示）

## Jules投入コマンド

```bash
cat jules_tasks.jsonl | jq -r '.jules_prompt' | while read -r line; do
  jules new "$line"
done
```
