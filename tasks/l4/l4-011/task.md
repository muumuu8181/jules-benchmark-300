# l4-011

**難易度**: 上級 (L4)

**言語**: python

**対象ファイル**: `auth.py`

## タスク

auth.py の JWT検証は `decode` のみでシグネチャを検証していない（auth bypass脆弱性）。`verify=True` で正しく検証し、有効期限チェックも追加せよ。
