#!/usr/bin/env python3
"""
Jules Benchmark 300 タスク生成スクリプト
L3(中級)×100 / L4(上級)×100 / L5(超上級)×100
各タスク: コードファイル + task.md
"""

import os
import json

BASE = os.path.dirname(__file__)
TASKS_DIR = os.path.join(BASE, "tasks")

# ──────────────────────────────────────────
# L3 中級 (001–100)
# ──────────────────────────────────────────

L3_TASKS = [
    # --- Python: Bug Fixing ---
    {
        "id": "l3-001", "lang": "python", "file": "main.py",
        "task": "main.py の関数 `get_average` にバグがある。ゼロ除算が発生するケースを修正し、空リストの場合は0.0を返すようにせよ。",
        "code": '''\
def get_average(numbers):
    total = sum(numbers)
    return total / len(numbers)

def get_median(numbers):
    sorted_nums = sorted(numbers)
    mid = len(sorted_nums) // 2
    return sorted_nums[mid]

if __name__ == "__main__":
    print(get_average([10, 20, 30]))
    print(get_median([3, 1, 2]))
'''
    },
    {
        "id": "l3-002", "lang": "python", "file": "calculator.py",
        "task": "calculator.py の `divide` 関数はゼロ除算時にクラッシュする。適切な例外処理を追加し、ゼロ除算時は `ValueError` を送出するよう修正せよ。",
        "code": '''\
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b
'''
    },
    {
        "id": "l3-003", "lang": "python", "file": "search.py",
        "task": "search.py の `binary_search` 関数にオフバイワンエラーがある。修正し、ターゲットが存在しない場合は-1を返すようにせよ。",
        "code": '''\
def binary_search(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid
        else:
            right = mid
    return -1
'''
    },
    {
        "id": "l3-004", "lang": "python", "file": "string_utils.py",
        "task": "string_utils.py の `reverse_words` 関数は None 入力時にクラッシュする。None や空文字列を適切に処理するよう修正せよ。",
        "code": '''\
def reverse_words(sentence):
    words = sentence.split()
    return " ".join(reversed(words))

def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")

def truncate(text, max_len):
    if len(text) > max_len:
        return text[:max_len] + "..."
    return text
'''
    },
    {
        "id": "l3-005", "lang": "python", "file": "list_ops.py",
        "task": "list_ops.py の `remove_duplicates` は順序を保持していない。挿入順を保ちつつ重複除去するよう修正せよ。",
        "code": '''\
def remove_duplicates(lst):
    return list(set(lst))

def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def chunk(lst, size):
    return [lst[i:i+size] for i in range(0, len(lst), size)]
'''
    },
    # --- JavaScript: Bug Fixing ---
    {
        "id": "l3-006", "lang": "javascript", "file": "utils.js",
        "task": "utils.js の `getFullName` 関数は firstName または lastName が null/undefined のときクラッシュする。オプショナルチェーンまたはデフォルト値で修正せよ。",
        "code": '''\
function getFullName(user) {
  return user.firstName.trim() + " " + user.lastName.trim();
}

function formatCurrency(amount, currency = "JPY") {
  return new Intl.NumberFormat("ja-JP", {
    style: "currency",
    currency,
  }).format(amount);
}

function debounce(fn, delay) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

module.exports = { getFullName, formatCurrency, debounce };
'''
    },
    {
        "id": "l3-007", "lang": "javascript", "file": "array_utils.js",
        "task": "array_utils.js の `last` 関数は空配列でクラッシュする。空配列のとき undefined を返すよう修正せよ。また `groupBy` 関数に型チェックを追加せよ。",
        "code": '''\
function last(arr) {
  return arr[arr.length];
}

function first(arr) {
  return arr[0];
}

function groupBy(arr, key) {
  return arr.reduce((acc, item) => {
    const group = item[key];
    acc[group] = acc[group] || [];
    acc[group].push(item);
    return acc;
  }, {});
}

function sum(arr) {
  return arr.reduce((a, b) => a + b, 0);
}

module.exports = { last, first, groupBy, sum };
'''
    },
    {
        "id": "l3-008", "lang": "javascript", "file": "async_utils.js",
        "task": "async_utils.js の `fetchData` 関数は await が抜けている。正しく非同期処理を行うよう修正し、エラーハンドリングも追加せよ。",
        "code": '''\
async function fetchData(url) {
  const response = fetch(url);
  const data = response.json();
  return data;
}

async function fetchMultiple(urls) {
  const results = urls.map(url => fetchData(url));
  return results;
}

async function retry(fn, times = 3) {
  for (let i = 0; i < times; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === times - 1) throw e;
    }
  }
}

module.exports = { fetchData, fetchMultiple, retry };
'''
    },
    {
        "id": "l3-009", "lang": "javascript", "file": "validator.js",
        "task": "validator.js の `isValidEmail` は不正な正規表現で一部のメールを誤判定している。正しいメールバリデーション正規表現に修正し、テストケースをコメントで追加せよ。",
        "code": '''\
function isValidEmail(email) {
  const re = /^[\\w]+@[\\w]+\\.[\\w]+$/;
  return re.test(email);
}

function isValidPhone(phone) {
  return /^[0-9]{10,11}$/.test(phone.replace(/-/g, ""));
}

function isValidUrl(url) {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
}

module.exports = { isValidEmail, isValidPhone, isValidUrl };
'''
    },
    {
        "id": "l3-010", "lang": "javascript", "file": "math_utils.js",
        "task": "math_utils.js の `isPrime` 関数の論理が誤っている（合成数をprimeと判定する）。正しい素数判定に修正せよ。",
        "code": '''\
function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i < n; i++) {
    if (n % i === 0) return true;
  }
  return false;
}

function factorial(n) {
  if (n < 0) throw new Error("Negative input");
  if (n === 0) return 1;
  return n * factorial(n - 1);
}

function gcd(a, b) {
  while (b) {
    [a, b] = [b, a % b];
  }
  return a;
}

module.exports = { isPrime, factorial, gcd };
'''
    },
    # --- Python: Refactoring ---
    {
        "id": "l3-011", "lang": "python", "file": "user_service.py",
        "task": "user_service.py の `process_user` 関数が100行超の神関数になっている。バリデーション・計算・保存・通知の4つの責務に分割してリファクタリングせよ。",
        "code": '''\
import re
import hashlib
from datetime import datetime

def process_user(data, db, mailer):
    # バリデーション
    if not data.get("name"):
        raise ValueError("名前は必須")
    if len(data["name"]) > 100:
        raise ValueError("名前が長すぎる")
    if not data.get("email"):
        raise ValueError("メールは必須")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", data["email"]):
        raise ValueError("メール形式が不正")
    if not data.get("password"):
        raise ValueError("パスワードは必須")
    if len(data["password"]) < 8:
        raise ValueError("パスワードは8文字以上")
    if not re.search(r"[A-Z]", data["password"]):
        raise ValueError("大文字を含めてください")
    if not re.search(r"[0-9]", data["password"]):
        raise ValueError("数字を含めてください")

    # パスワードハッシュ化
    salt = hashlib.sha256(data["email"].encode()).hexdigest()[:8]
    hashed = hashlib.sha256((data["password"] + salt).encode()).hexdigest()

    # ユーザー作成
    user = {
        "name": data["name"].strip(),
        "email": data["email"].lower(),
        "password_hash": hashed,
        "salt": salt,
        "created_at": datetime.utcnow().isoformat(),
        "is_active": True,
        "login_count": 0,
    }

    # DB保存
    existing = db.find_by_email(user["email"])
    if existing:
        raise ValueError("このメールは既に登録済み")
    user_id = db.insert(user)
    user["id"] = user_id

    # ウェルカムメール
    subject = f"ようこそ {user['name']} さん"
    body = f"ご登録ありがとうございます。\nメール: {user['email']}"
    mailer.send(user["email"], subject, body)

    # 管理者通知
    mailer.send("admin@example.com", "新規ユーザー登録", f"ID: {user_id}, Email: {user['email']}")

    return user
'''
    },
    {
        "id": "l3-012", "lang": "python", "file": "config.py",
        "task": "config.py 全体に散らばるマジックナンバーを名前付き定数に置き換え、設定値を一箇所で管理できる構造にリファクタリングせよ。",
        "code": '''\
def calculate_shipping(weight, distance):
    if weight > 30:
        raise ValueError("重量超過")
    base = weight * 120
    if distance > 500:
        dist_charge = distance * 15
    else:
        dist_charge = distance * 10
    tax = (base + dist_charge) * 0.1
    if base + dist_charge > 10000:
        discount = (base + dist_charge) * 0.05
    else:
        discount = 0
    return base + dist_charge + tax - discount

def calculate_membership_fee(months):
    if months >= 12:
        return months * 980 * 0.8
    elif months >= 6:
        return months * 980 * 0.9
    return months * 980

def calculate_penalty(days_late):
    if days_late > 30:
        return days_late * 500
    elif days_late > 7:
        return days_late * 200
    return days_late * 100
'''
    },
    {
        "id": "l3-013", "lang": "python", "file": "data_processor.py",
        "task": "data_processor.py はDRY違反が著しい。3つの `validate_*` 関数を汎用バリデーターに統合し、重複を除去せよ。",
        "code": '''\
def validate_username(username):
    if not isinstance(username, str):
        return False, "文字列である必要があります"
    if len(username) < 3:
        return False, "3文字以上必要です"
    if len(username) > 20:
        return False, "20文字以下にしてください"
    if not username.isalnum():
        return False, "英数字のみ使用可能です"
    return True, ""

def validate_title(title):
    if not isinstance(title, str):
        return False, "文字列である必要があります"
    if len(title) < 3:
        return False, "3文字以上必要です"
    if len(title) > 100:
        return False, "100文字以下にしてください"
    return True, ""

def validate_description(description):
    if not isinstance(description, str):
        return False, "文字列である必要があります"
    if len(description) < 10:
        return False, "10文字以上必要です"
    if len(description) > 500:
        return False, "500文字以下にしてください"
    return True, ""
'''
    },
    {
        "id": "l3-014", "lang": "javascript", "file": "callbacks.js",
        "task": "callbacks.js のコールバック地獄を async/await に書き換えてフラット化し、エラーハンドリングを統一せよ。",
        "code": '''\
const fs = require("fs");
const path = require("path");

function processFiles(dir, callback) {
  fs.readdir(dir, (err, files) => {
    if (err) return callback(err);
    const results = [];
    let pending = files.length;
    if (!pending) return callback(null, results);

    files.forEach((file) => {
      fs.stat(path.join(dir, file), (err, stat) => {
        if (err) return callback(err);
        if (stat.isFile()) {
          fs.readFile(path.join(dir, file), "utf8", (err, data) => {
            if (err) return callback(err);
            results.push({ file, size: stat.size, lines: data.split("\\n").length });
            if (!--pending) callback(null, results);
          });
        } else {
          if (!--pending) callback(null, results);
        }
      });
    });
  });
}

module.exports = { processFiles };
'''
    },
    {
        "id": "l3-015", "lang": "typescript", "file": "types.ts",
        "task": "types.ts の関数群がすべて `any` 型を使っている。適切なジェネリクスとインターフェースを使って型安全にリファクタリングせよ。",
        "code": '''\
export function pick(obj: any, keys: string[]): any {
  const result: any = {};
  keys.forEach((k) => {
    if (k in obj) result[k] = obj[k];
  });
  return result;
}

export function omit(obj: any, keys: string[]): any {
  const result: any = { ...obj };
  keys.forEach((k) => delete result[k]);
  return result;
}

export function mapValues(obj: any, fn: (v: any) => any): any {
  const result: any = {};
  Object.entries(obj).forEach(([k, v]) => {
    result[k] = fn(v);
  });
  return result;
}

export function filterKeys(obj: any, predicate: (k: string) => boolean): any {
  return Object.fromEntries(
    Object.entries(obj).filter(([k]) => predicate(k))
  );
}
'''
    },
    # --- Testing ---
    {
        "id": "l3-016", "lang": "python", "file": "test_calculator.py",
        "task": "test_calculator.py のテストは正常系しかカバーしていない。ゼロ除算・型エラー・境界値のテストを追加してカバレッジを高めよ。",
        "code": '''\
import pytest
from calculator import add, subtract, multiply, divide

def test_add():
    assert add(1, 2) == 3

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(3, 4) == 12

def test_divide():
    assert divide(10, 2) == 5.0
'''
    },
    {
        "id": "l3-017", "lang": "javascript", "file": "test_utils.js",
        "task": "test_utils.js に `groupBy` と `debounce` のテストが不足している。jest を使って各関数のエッジケースを網羅するテストを追加せよ。",
        "code": '''\
const { groupBy, debounce, formatCurrency } = require("./utils");

describe("formatCurrency", () => {
  test("formats JPY correctly", () => {
    expect(formatCurrency(1000)).toMatch("1,000");
  });
});

describe("groupBy", () => {
  test("groups by key", () => {
    const data = [{ type: "a" }, { type: "b" }, { type: "a" }];
    const result = groupBy(data, "type");
    expect(result.a).toHaveLength(2);
  });
});
'''
    },
    {
        "id": "l3-018", "lang": "python", "file": "test_search.py",
        "task": "test_search.py に binary_search の境界値テスト（空配列・1要素・先頭・末尾）とランダム入力テストを追加せよ。",
        "code": '''\
import pytest
from search import binary_search

def test_found_middle():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2

def test_not_found():
    assert binary_search([1, 3, 5], 4) == -1
'''
    },
    {
        "id": "l3-019", "lang": "typescript", "file": "test_validator.ts",
        "task": "test_validator.ts に isValidEmail の境界値テスト（サブドメイン・特殊文字・日本語ドメイン）を追加せよ。",
        "code": '''\
import { isValidEmail, isValidUrl } from "./validator";

describe("isValidEmail", () => {
  it("accepts standard email", () => {
    expect(isValidEmail("user@example.com")).toBe(true);
  });
  it("rejects missing @", () => {
    expect(isValidEmail("userexample.com")).toBe(false);
  });
});

describe("isValidUrl", () => {
  it("accepts https url", () => {
    expect(isValidUrl("https://example.com")).toBe(true);
  });
});
'''
    },
    {
        "id": "l3-020", "lang": "python", "file": "test_list_ops.py",
        "task": "test_list_ops.py に `flatten` の深いネスト・混合型・空リストのテストと、`chunk` の端数処理テストを追加せよ。",
        "code": '''\
from list_ops import remove_duplicates, flatten, chunk

def test_remove_duplicates_basic():
    result = remove_duplicates([1, 2, 2, 3])
    assert sorted(result) == [1, 2, 3]

def test_flatten_simple():
    assert flatten([1, [2, 3]]) == [1, 2, 3]

def test_chunk_basic():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]
'''
    },
    # --- More Bug Fixes ---
    {
        "id": "l3-021", "lang": "python", "file": "cache.py",
        "task": "cache.py の `LRUCache` はスレッドセーフでない。`threading.Lock` を使いスレッドセーフにせよ。",
        "code": '''\
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
'''
    },
    {
        "id": "l3-022", "lang": "javascript", "file": "event_emitter.js",
        "task": "event_emitter.js の `removeListener` が動作していない（リスナーが削除されない）バグを修正せよ。",
        "code": '''\
class EventEmitter {
  constructor() {
    this.listeners = {};
  }

  on(event, fn) {
    if (!this.listeners[event]) this.listeners[event] = [];
    this.listeners[event].push(fn);
    return this;
  }

  off(event, fn) {
    if (!this.listeners[event]) return this;
    this.listeners[event] = this.listeners[event].filter(
      (listener) => listener !== fn
    );
    return this;
  }

  emit(event, ...args) {
    (this.listeners[event] || []).forEach((fn) => fn(...args));
    return this;
  }

  once(event, fn) {
    const wrapper = (...args) => {
      fn(...args);
      this.off(event, fn); // バグ: wrapperではなくfnを削除しようとしている
    };
    return this.on(event, wrapper);
  }
}

module.exports = EventEmitter;
'''
    },
    {
        "id": "l3-023", "lang": "python", "file": "pagination.py",
        "task": "pagination.py の `paginate` 関数はページ番号0・負数・ページサイズ0でクラッシュする。入力バリデーションを追加して堅牢にせよ。",
        "code": '''\
def paginate(items, page, page_size):
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "data": items[start:end],
        "page": page,
        "page_size": page_size,
        "total": len(items),
        "total_pages": len(items) // page_size,
    }
'''
    },
    {
        "id": "l3-024", "lang": "javascript", "file": "deep_clone.js",
        "task": "deep_clone.js の `deepClone` は循環参照でスタックオーバーフローを起こす。循環参照を検出して適切に処理せよ。",
        "code": '''\
function deepClone(obj) {
  if (obj === null || typeof obj !== "object") return obj;
  if (Array.isArray(obj)) return obj.map(deepClone);
  return Object.fromEntries(
    Object.entries(obj).map(([k, v]) => [k, deepClone(v)])
  );
}

module.exports = { deepClone };
'''
    },
    {
        "id": "l3-025", "lang": "python", "file": "file_reader.py",
        "task": "file_reader.py の `read_csv` はファイルが存在しない場合や空ファイルの場合にクラッシュする。エラーハンドリングと空ファイル処理を追加せよ。",
        "code": '''\
import csv

def read_csv(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def write_csv(filepath, data, fieldnames):
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
'''
    },
    # --- More Refactoring ---
    {
        "id": "l3-026", "lang": "python", "file": "order.py",
        "task": "order.py の `get_discount` は複雑な条件分岐が可読性を損なっている。ポリシーオブジェクトパターンでリファクタリングせよ。",
        "code": '''\
def get_discount(user, order_total):
    if user.get("is_vip"):
        return 0.3
    elif user.get("is_premium") and user.get("years_active", 0) > 3 and order_total > 10000:
        return 0.2
    elif user.get("is_premium") or (user.get("years_active", 0) > 1 and order_total > 5000):
        return 0.1
    elif order_total > 20000:
        return 0.05
    elif user.get("referral_count", 0) > 5 and user.get("is_active") and not user.get("is_suspended"):
        return 0.08
    return 0
'''
    },
    {
        "id": "l3-027", "lang": "javascript", "file": "form_validator.js",
        "task": "form_validator.js の各フィールドバリデーション関数が重複している。共通の `createValidator` ファクトリー関数に統合せよ。",
        "code": '''\
function validateName(value) {
  if (!value || typeof value !== "string") return "必須項目です";
  if (value.trim().length < 2) return "2文字以上入力してください";
  if (value.trim().length > 50) return "50文字以内で入力してください";
  return null;
}

function validateTitle(value) {
  if (!value || typeof value !== "string") return "必須項目です";
  if (value.trim().length < 3) return "3文字以上入力してください";
  if (value.trim().length > 100) return "100文字以内で入力してください";
  return null;
}

function validateBio(value) {
  if (!value || typeof value !== "string") return "必須項目です";
  if (value.trim().length < 10) return "10文字以上入力してください";
  if (value.trim().length > 500) return "500文字以内で入力してください";
  return null;
}

module.exports = { validateName, validateTitle, validateBio };
'''
    },
    {
        "id": "l3-028", "lang": "python", "file": "report.py",
        "task": "report.py は1つのクラスがデータ取得・変換・フォーマット・出力をすべて担当している（God Class）。責務を分割してリファクタリングせよ。",
        "code": '''\
import json
import csv
from datetime import datetime

class ReportGenerator:
    def __init__(self, db):
        self.db = db

    def generate(self, report_type, start_date, end_date, output_format="json"):
        # データ取得
        if report_type == "sales":
            raw = self.db.query(
                "SELECT * FROM orders WHERE created_at BETWEEN ? AND ?",
                (start_date, end_date)
            )
        elif report_type == "users":
            raw = self.db.query(
                "SELECT * FROM users WHERE created_at BETWEEN ? AND ?",
                (start_date, end_date)
            )
        else:
            raise ValueError(f"Unknown report type: {report_type}")

        # データ変換
        if report_type == "sales":
            data = [
                {
                    "date": r["created_at"],
                    "amount": r["total"],
                    "items": r["item_count"],
                }
                for r in raw
            ]
            summary = {
                "total": sum(d["amount"] for d in data),
                "count": len(data),
                "average": sum(d["amount"] for d in data) / len(data) if data else 0,
            }
        else:
            data = [{"id": r["id"], "email": r["email"], "created": r["created_at"]} for r in raw]
            summary = {"count": len(data)}

        # フォーマット
        if output_format == "json":
            return json.dumps({"data": data, "summary": summary}, ensure_ascii=False)
        elif output_format == "csv":
            if not data:
                return ""
            output = []
            output.append(",".join(data[0].keys()))
            for row in data:
                output.append(",".join(str(v) for v in row.values()))
            return "\\n".join(output)
        else:
            raise ValueError(f"Unknown format: {output_format}")
'''
    },
    {
        "id": "l3-029", "lang": "typescript", "file": "api_client.ts",
        "task": "api_client.ts の `ApiClient` クラスはエラーハンドリングが統一されておらず、各メソッドに重複コードがある。共通の `request` メソッドに統合せよ。",
        "code": '''\
export class ApiClient {
  private baseUrl: string;
  private token: string;

  constructor(baseUrl: string, token: string) {
    this.baseUrl = baseUrl;
    this.token = token;
  }

  async getUser(id: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/users/${id}`, {
      headers: { Authorization: `Bearer ${this.token}` },
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  async createUser(data: any): Promise<any> {
    const res = await fetch(`${this.baseUrl}/users`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${this.token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  async updateUser(id: string, data: any): Promise<any> {
    const res = await fetch(`${this.baseUrl}/users/${id}`, {
      method: "PUT",
      headers: {
        Authorization: `Bearer ${this.token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  async deleteUser(id: string): Promise<void> {
    const res = await fetch(`${this.baseUrl}/users/${id}`, {
      method: "DELETE",
      headers: { Authorization: `Bearer ${this.token}` },
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
  }
}
'''
    },
    {
        "id": "l3-030", "lang": "python", "file": "pipeline.py",
        "task": "pipeline.py の `transform` 関数はネストが深く可読性が低い。パイプライン関数合成パターンでリファクタリングせよ。",
        "code": '''\
def transform(data):
    result = []
    for item in data:
        if item is not None:
            if isinstance(item, dict):
                if item.get("active"):
                    if item.get("score", 0) >= 50:
                        processed = {
                            "id": item["id"],
                            "name": item["name"].strip().title(),
                            "score": item["score"],
                            "grade": "A" if item["score"] >= 90
                                     else "B" if item["score"] >= 70
                                     else "C",
                        }
                        result.append(processed)
    return sorted(result, key=lambda x: x["score"], reverse=True)
'''
    },
    # --- L3 031–100: 自動生成 ---
    *[
        {
            "id": f"l3-{i:03d}", "lang": ["python", "javascript", "typescript"][i % 3],
            "file": [
                "sorter.py", "formatter.js", "converter.ts",
                "parser.py", "builder.js", "mapper.ts",
                "scanner.py", "renderer.js", "encoder.ts",
                "loader.py", "handler.js", "tracker.ts",
                "manager.py", "processor.js", "resolver.ts",
                "helper.py", "helper.js", "helper.ts",
                "service.py", "service.js",
            ][i % 20],
            "task": [
                f"sorter.py の `sort_records` 関数にバグがある。複数キーでのソートが正しく動作しないケースを修正し、ユニットテストを追加せよ（中級タスク{i}）。",
                f"formatter.js の `formatDate` は無効な日付入力でクラッシュする。バリデーションとフォールバック処理を追加せよ（中級タスク{i}）。",
                f"converter.ts の型変換関数が `any` 型を多用している。適切なジェネリクスと型ガードでリファクタリングせよ（中級タスク{i}）。",
                f"parser.py の `parse_config` はネストされたキーの処理に漏れがある。再帰的なマージ処理に修正し、テストを追加せよ（中級タスク{i}）。",
                f"builder.js のBuilderパターン実装でメソッドチェーンが `undefined` を返す場合がある。修正し、immutableなビルダーに改善せよ（中級タスク{i}）。",
                f"mapper.ts の `mapObject` 関数はネストされたオブジェクトを正しく変換しない。深いネストにも対応するよう修正せよ（中級タスク{i}）。",
                f"scanner.py の `scan_directory` は隠しファイルとシンボリックリンクを誤処理する。適切に処理するよう修正せよ（中級タスク{i}）。",
                f"renderer.js のテンプレートレンダラーはXSSに脆弱。全出力をエスケープし、テストを追加せよ（中級タスク{i}）。",
                f"encoder.ts の Base64エンコーダーはマルチバイト文字を正しく処理しない。Unicode対応に修正し、デコーダーとのラウンドトリップテストを追加せよ（中級タスク{i}）。",
                f"loader.py の `load_plugins` は同名プラグインで上書きが発生する。名前衝突を検出して警告し、名前空間で区別できるようにせよ（中級タスク{i}）。",
                f"handler.js の非同期エラーハンドラーがPromise拒否を捕捉していない。unhandledRejectionも含めて適切に処理せよ（中級タスク{i}）。",
                f"tracker.ts のイベントトラッカーがメモリリークしている。WeakMapを活用してオブジェクト参照を適切に管理せよ（中級タスク{i}）。",
                f"manager.py の `ResourceManager` は `__enter__`/`__exit__` が未実装でコンテキストマネージャーとして使えない。実装を追加せよ（中級タスク{i}）。",
                f"processor.js の `batchProcess` は大量データで非同期処理が競合する。concurrencyを制限したバッチ処理に書き換えよ（中級タスク{i}）。",
                f"resolver.ts の依存解決ロジックに循環参照の検出がない。トポロジカルソートで循環を検出してエラーを投げるよう実装せよ（中級タスク{i}）。",
                f"helper.py のユーティリティ関数群にDocstringとtype hintが未記述。PEP 257準拠のDocstringとPEP 484準拠の型注釈を追加せよ（中級タスク{i}）。",
                f"helper.js のユーティリティ関数にJSDocコメントが不足。すべての関数にパラメータ・戻り値・例外の説明を追加せよ（中級タスク{i}）。",
                f"helper.ts の型定義ファイルにTSDocコメントが不足。すべてのインターフェース・型・関数にドキュメントを追加せよ（中級タスク{i}）。",
                f"service.py の `UserService` クラスに統合テストが不足。DBとメーラーをモックして createUser の全パスをテストせよ（中級タスク{i}）。",
                f"service.js の `OrderService` にエッジケーステストが不足。在庫切れ・支払い失敗・タイムアウトのケースをテストせよ（中級タスク{i}）。",
            ][i % 20],
            "code": f'# Task l3-{i:03d}: 中級レベルの実装課題\n# このファイルのバグを修正またはリファクタリングしてください\n\ndef placeholder_{i}():\n    """タスク l3-{i:03d} の実装対象関数"""\n    pass\n'
        }
        for i in range(31, 101)
    ],
]

# ──────────────────────────────────────────
# L4 上級 (001–100)
# ──────────────────────────────────────────

L4_TASKS = [
    {
        "id": "l4-001", "lang": "python", "file": "race.py",
        "task": "race.py の `Counter` クラスは複数スレッドから同時アクセスすると競合状態が発生し、カウントが不正になる。スレッドセーフに修正せよ。",
        "code": '''\
import threading
import time

class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        current = self.value
        time.sleep(0.0001)  # I/O simulation
        self.value = current + 1

    def get(self):
        return self.value

def run_concurrent(n=100):
    counter = Counter()
    threads = [threading.Thread(target=counter.increment) for _ in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter.get()
'''
    },
    {
        "id": "l4-002", "lang": "javascript", "file": "connection_pool.js",
        "task": "connection_pool.js の `ConnectionPool` はコネクションリークが発生する。借り出したコネクションが例外時でも必ず返却される仕組みを実装せよ。",
        "code": '''\
class ConnectionPool {
  constructor(size = 10) {
    this.pool = Array.from({ length: size }, (_, i) => ({
      id: i,
      inUse: false,
      conn: createConnection(),
    }));
  }

  acquire() {
    const slot = this.pool.find((s) => !s.inUse);
    if (!slot) throw new Error("No connections available");
    slot.inUse = true;
    return slot.conn;
  }

  release(conn) {
    const slot = this.pool.find((s) => s.conn === conn);
    if (slot) slot.inUse = false;
  }

  async withConnection(fn) {
    const conn = this.acquire();
    const result = await fn(conn);
    this.release(conn);
    return result;
  }
}

function createConnection() {
  return { query: async (sql) => [] };
}

module.exports = ConnectionPool;
'''
    },
    {
        "id": "l4-003", "lang": "python", "file": "slow_query.py",
        "task": "slow_query.py の `find_common_users` はO(n²)の計算量で大規模データに対して非常に遅い。集合演算を使いO(n)に最適化せよ。",
        "code": '''\
def find_common_users(list1, list2):
    common = []
    for user in list1:
        for other in list2:
            if user["id"] == other["id"] and user["id"] not in [c["id"] for c in common]:
                common.append(user)
    return common

def find_unique_to_first(list1, list2):
    unique = []
    for user in list1:
        found = False
        for other in list2:
            if user["id"] == other["id"]:
                found = True
                break
        if not found:
            unique.append(user)
    return unique
'''
    },
    {
        "id": "l4-004", "lang": "javascript", "file": "memory_leak.js",
        "task": "memory_leak.js の `DataManager` はイベントリスナーとタイマーを適切にクリーンアップしていない。`destroy` メソッドを実装してメモリリークを修正せよ。",
        "code": '''\
class DataManager {
  constructor(eventBus) {
    this.data = new Map();
    this.timers = [];

    eventBus.on("update", (key, value) => {
      this.data.set(key, value);
    });

    eventBus.on("delete", (key) => {
      this.data.delete(key);
    });

    // Poll for expired entries
    const timer = setInterval(() => {
      const now = Date.now();
      for (const [key, entry] of this.data) {
        if (entry.expiresAt && entry.expiresAt < now) {
          this.data.delete(key);
        }
      }
    }, 1000);

    this.timers.push(timer);
  }

  set(key, value, ttlMs) {
    this.data.set(key, {
      value,
      expiresAt: ttlMs ? Date.now() + ttlMs : null,
    });
  }

  get(key) {
    return this.data.get(key)?.value;
  }
}

module.exports = DataManager;
'''
    },
    {
        "id": "l4-005", "lang": "python", "file": "sql_injection.py",
        "task": "sql_injection.py の全クエリにSQLインジェクション脆弱性がある。プレースホルダーを使ったパラメータ化クエリに修正せよ。",
        "code": '''\
import sqlite3

class UserRepository:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)

    def find_by_username(self, username):
        cursor = self.conn.execute(
            f"SELECT * FROM users WHERE username = \'{username}\'"
        )
        return cursor.fetchone()

    def find_by_email_and_role(self, email, role):
        cursor = self.conn.execute(
            "SELECT * FROM users WHERE email = \'" + email + "\' AND role = \'" + role + "\'"
        )
        return cursor.fetchall()

    def search(self, keyword):
        cursor = self.conn.execute(
            f"SELECT * FROM users WHERE name LIKE \'%{keyword}%\' OR email LIKE \'%{keyword}%\'"
        )
        return cursor.fetchall()

    def update_password(self, user_id, new_password):
        self.conn.execute(
            f"UPDATE users SET password = \'{new_password}\' WHERE id = {user_id}"
        )
        self.conn.commit()
'''
    },
    {
        "id": "l4-006", "lang": "javascript", "file": "xss.js",
        "task": "xss.js の `renderTemplate` 関数はXSS脆弱性がある。全ての出力をHTMLエスケープし、Content Security Policyヘッダーも設定せよ。",
        "code": '''\
const express = require("express");
const app = express();

app.get("/greet", (req, res) => {
  const name = req.query.name;
  res.send(`
    <html>
      <body>
        <h1>Hello, ${name}!</h1>
        <p>Your message: ${req.query.message}</p>
        <script>
          const user = ${JSON.stringify({ name })};
        </script>
      </body>
    </html>
  `);
});

app.get("/search", (req, res) => {
  const q = req.query.q;
  res.send(`<p>Search results for: ${q}</p>`);
});

module.exports = app;
'''
    },
    {
        "id": "l4-007", "lang": "python", "file": "n_plus_one.py",
        "task": "n_plus_one.py の `get_posts_with_authors` はN+1クエリ問題を抱えている。1回のクエリで解決できるよう最適化せよ。",
        "code": '''\
def get_posts_with_authors(db):
    posts = db.execute("SELECT * FROM posts").fetchall()
    result = []
    for post in posts:
        author = db.execute(
            "SELECT * FROM users WHERE id = ?", (post["author_id"],)
        ).fetchone()
        result.append({
            "id": post["id"],
            "title": post["title"],
            "author_name": author["name"],
            "author_email": author["email"],
        })
    return result

def get_orders_with_items(db):
    orders = db.execute("SELECT * FROM orders").fetchall()
    result = []
    for order in orders:
        items = db.execute(
            "SELECT * FROM order_items WHERE order_id = ?", (order["id"],)
        ).fetchall()
        order_dict = dict(order)
        order_dict["items"] = [dict(i) for i in items]
        result.append(order_dict)
    return result
'''
    },
    {
        "id": "l4-008", "lang": "typescript", "file": "state_machine.ts",
        "task": "state_machine.ts の `OrderStateMachine` は無効な状態遷移を許可してしまう。遷移ルールを厳密に定義して不正な遷移時にエラーを投げるよう修正せよ。",
        "code": '''\
type OrderStatus = "pending" | "confirmed" | "shipped" | "delivered" | "cancelled";

export class OrderStateMachine {
  private status: OrderStatus;

  constructor() {
    this.status = "pending";
  }

  transition(next: OrderStatus): void {
    this.status = next; // どんな遷移も許可してしまっている
  }

  getStatus(): OrderStatus {
    return this.status;
  }
}
'''
    },
    {
        "id": "l4-009", "lang": "python", "file": "retry_decorator.py",
        "task": "retry_decorator.py の `retry` デコレーターはすべての例外を無差別にリトライする。リトライ対象の例外クラスを指定できるようにし、指数バックオフも実装せよ。",
        "code": '''\
import time
import functools

def retry(max_attempts=3, delay=1.0):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator
'''
    },
    {
        "id": "l4-010", "lang": "javascript", "file": "rate_limiter.js",
        "task": "rate_limiter.js の `RateLimiter` はメモリが無制限に増加する。期限切れのエントリを自動削除する仕組みと、Redisバックエンドへの切り替えインターフェースを追加せよ。",
        "code": '''\
class RateLimiter {
  constructor(maxRequests, windowMs) {
    this.maxRequests = maxRequests;
    this.windowMs = windowMs;
    this.requests = new Map(); // IPアドレス → タイムスタンプの配列
  }

  isAllowed(ip) {
    const now = Date.now();
    if (!this.requests.has(ip)) {
      this.requests.set(ip, [now]);
      return true;
    }

    const timestamps = this.requests.get(ip).filter(
      (t) => now - t < this.windowMs
    );
    timestamps.push(now);
    this.requests.set(ip, timestamps);

    return timestamps.length <= this.maxRequests;
  }
}

module.exports = RateLimiter;
'''
    },
    {
        "id": "l4-011", "lang": "python", "file": "auth.py",
        "task": "auth.py の JWT検証は `decode` のみでシグネチャを検証していない（auth bypass脆弱性）。`verify=True` で正しく検証し、有効期限チェックも追加せよ。",
        "code": '''\
import json
import base64

def verify_token(token, secret):
    try:
        parts = token.split(".")
        payload_b64 = parts[1] + "=="
        payload = json.loads(base64.b64decode(payload_b64).decode())
        # シグネチャを検証していない
        return payload
    except Exception:
        return None

def create_session(user_id, role):
    return {
        "user_id": user_id,
        "role": role,
    }

def require_admin(token, secret):
    payload = verify_token(token, secret)
    if not payload or payload.get("role") != "admin":
        raise PermissionError("Admin required")
    return payload
'''
    },
    {
        "id": "l4-012", "lang": "typescript", "file": "observer.ts",
        "task": "observer.ts の `Observable` クラスを実装する。subscribe・unsubscribe・pipe（map/filter）・error handling を含む完全な実装にせよ。",
        "code": '''\
type Observer<T> = {
  next: (value: T) => void;
  error?: (err: Error) => void;
  complete?: () => void;
};

export class Observable<T> {
  private subscribers: Observer<T>[] = [];

  subscribe(observer: Observer<T>): () => void {
    this.subscribers.push(observer);
    return () => {
      this.subscribers = this.subscribers.filter((s) => s !== observer);
    };
  }

  next(value: T): void {
    this.subscribers.forEach((s) => s.next(value));
  }

  // pipe, map, filter が未実装
}
'''
    },
    {
        "id": "l4-013", "lang": "python", "file": "dp_solver.py",
        "task": "dp_solver.py の `knapsack` 関数は再帰のみで実装されメモ化がない。動的計画法（ボトムアップ）で書き直してO(n*W)の計算量にせよ。",
        "code": '''\
def knapsack(weights, values, capacity):
    """0/1ナップサック問題 - 現在の実装は指数時間"""
    n = len(weights)

    def solve(i, remaining):
        if i == n or remaining == 0:
            return 0
        if weights[i] > remaining:
            return solve(i + 1, remaining)
        include = values[i] + solve(i + 1, remaining - weights[i])
        exclude = solve(i + 1, remaining)
        return max(include, exclude)

    return solve(0, capacity)
'''
    },
    {
        "id": "l4-014", "lang": "javascript", "file": "middleware_chain.js",
        "task": "middleware_chain.js の `compose` はエラー時に後続のミドルウェアを実行し続ける。エラーが発生したら即座に中断し、エラー専用ミドルウェアにフォールスルーする仕組みを実装せよ。",
        "code": '''\
function compose(...middlewares) {
  return async (ctx) => {
    let index = -1;

    async function dispatch(i) {
      if (i <= index) throw new Error("next() called multiple times");
      index = i;
      const fn = middlewares[i];
      if (!fn) return;
      await fn(ctx, () => dispatch(i + 1));
    }

    return dispatch(0);
  };
}

module.exports = { compose };
'''
    },
    {
        "id": "l4-015", "lang": "python", "file": "event_sourcing.py",
        "task": "event_sourcing.py の `EventStore` はイベント再生時にスナップショットを考慮しない。一定件数ごとにスナップショットを作成して再生を高速化する仕組みを実装せよ。",
        "code": '''\
from dataclasses import dataclass, field
from typing import List, Dict, Any
import json

@dataclass
class Event:
    type: str
    data: Dict[str, Any]
    version: int

class EventStore:
    def __init__(self):
        self.events: List[Event] = []

    def append(self, event: Event):
        self.events.append(event)

    def replay(self, aggregate_id: str) -> Dict[str, Any]:
        state = {}
        for event in self.events:
            if event.data.get("aggregate_id") == aggregate_id:
                state = self._apply(state, event)
        return state

    def _apply(self, state: Dict, event: Event) -> Dict:
        if event.type == "Created":
            return {**event.data}
        elif event.type == "Updated":
            return {**state, **event.data}
        elif event.type == "Deleted":
            return {}
        return state
'''
    },
    # Fill remaining L4 tasks with varied challenges
    *[
        {
            "id": f"l4-{i:03d}", "lang": ["python", "javascript", "typescript"][i % 3],
            "file": ["optimizer.py", "scheduler.js", "transformer.ts",
                     "serializer.py", "router.js", "mapper.ts",
                     "queue.py", "bus.js", "registry.ts",
                     "factory.py", "proxy.js", "decorator.ts",
                     "strategy.py", "command.js", "facade.ts",
                     "adapter.py", "bridge.js", "composite.ts",
                     "iterator.py", "visitor.js"][i % 20],
            "task": [
                f"optimizer.py の `sort_by_multiple_keys` をTimsortを活用して安定ソートかつO(n log n)に最適化せよ（タスク{i}）。",
                f"scheduler.js の `TaskScheduler` にcron形式のスケジュール指定と依存関係解決を実装せよ（タスク{i}）。",
                f"transformer.ts の型変換パイプラインをジェネリクスで型安全に再実装し、実行時エラーをなくせ（タスク{i}）。",
                f"serializer.py の循環参照・カスタム型・バイナリデータを扱える汎用シリアライザーを実装せよ（タスク{i}）。",
                f"router.js の動的パラメータとネストルートに対応したURLルーターを実装し、パフォーマンステストを追加せよ（タスク{i}）。",
                f"mapper.ts のオブジェクトマッパーに遅延評価と変換エラーの詳細レポートを追加せよ（タスク{i}）。",
                f"queue.py の優先度付きキューをスレッドセーフにし、タイムアウト付きdequeueを実装せよ（タスク{i}）。",
                f"bus.js のイベントバスに非同期ハンドラーの並列/直列実行モードと購読フィルターを追加せよ（タスク{i}）。",
                f"registry.ts の依存性注入コンテナにシングルトン/トランジェントのライフタイム管理と循環依存検出を追加せよ（タスク{i}）。",
                f"factory.py のAbstractFactoryパターンをプラグイン登録方式に拡張し、動的ローディングに対応せよ（タスク{i}）。",
                f"proxy.js のProxyパターン実装にキャッシュ・アクセスログ・レート制限を透過的に追加せよ（タスク{i}）。",
                f"decorator.ts の関数デコレーターを合成可能にし、実行前後のフックと戻り値変換をサポートせよ（タスク{i}）。",
                f"strategy.py のソート戦略パターンにベンチマーク計測機能と自動戦略選択ロジックを追加せよ（タスク{i}）。",
                f"command.js のCommandパターンにUndo/Redoスタックと実行履歴永続化を実装せよ（タスク{i}）。",
                f"facade.ts の複数APIを束ねるFacadeクラスに並列実行・部分失敗許容・タイムアウト設定を追加せよ（タスク{i}）。",
                f"adapter.py の外部APIアダプターにリトライ・サーキットブレーカー・フォールバックを実装せよ（タスク{i}）。",
                f"bridge.js のBridgeパターンでUIコンポーネントとデータソースを完全に分離し、テストを追加せよ（タスク{i}）。",
                f"composite.ts のツリー構造に遅延評価・イテレーター・シリアライズ/デシリアライズを追加せよ（タスク{i}）。",
                f"iterator.py の非同期イテレーターにバッファリング・変換・フィルタリングをチェーン可能にせよ（タスク{i}）。",
                f"visitor.js のASTビジターパターンに型チェック・コード変換・最適化パスを追加せよ（タスク{i}）。",
            ][i % 20],
            "code": f'# Task {i}: 上級レベルの実装課題\n# このファイルに適切な実装を追加してください\n\nclass Placeholder:\n    """タスク l4-{i:03d} の実装対象クラス"""\n    pass\n'
        }
        for i in range(16, 101)
    ],
]

# ──────────────────────────────────────────
# L5 超上級 (001–100)
# ──────────────────────────────────────────

L5_TASKS = [
    {
        "id": "l5-001", "lang": "python", "file": "lock_free_queue.py",
        "task": "lock_free_queue.py の `LockFreeQueue` をABA問題を考慮したcompare-and-swapベースの実装に修正し、負荷テストを追加せよ。",
        "code": '''\
import threading
from collections import deque

class LockFreeQueue:
    """ロックフリーキューの不完全な実装"""
    def __init__(self):
        self._queue = deque()
        # TODO: CAS操作を使ったロックフリー実装

    def enqueue(self, item):
        self._queue.append(item)

    def dequeue(self):
        try:
            return self._queue.popleft()
        except IndexError:
            return None

    def size(self):
        return len(self._queue)
'''
    },
    {
        "id": "l5-002", "lang": "javascript", "file": "vm_engine.js",
        "task": "vm_engine.js の `MiniVM` を拡張してスタックベースのバイトコードインタープリターを実装せよ。PUSH/POP/ADD/MUL/CALL/RETURN/JMP命令を実装すること。",
        "code": '''\
class MiniVM {
  constructor() {
    this.stack = [];
    this.memory = new Map();
    this.pc = 0; // program counter
  }

  execute(bytecode) {
    // PUSH, POP, ADD, SUB, MUL, DIV, CALL, RET, JMP, JMPIF
    // のみ実装されている不完全な実装
    while (this.pc < bytecode.length) {
      const instr = bytecode[this.pc++];
      if (instr === "PUSH") {
        this.stack.push(bytecode[this.pc++]);
      } else if (instr === "ADD") {
        const b = this.stack.pop();
        const a = this.stack.pop();
        this.stack.push(a + b);
      }
      // 他の命令は未実装
    }
    return this.stack[this.stack.length - 1];
  }
}

module.exports = MiniVM;
'''
    },
    {
        "id": "l5-003", "lang": "python", "file": "consistent_hashing.py",
        "task": "consistent_hashing.py の `ConsistentHashRing` を仮想ノード対応・ノード追加削除時の最小データ移動・レプリカ配置を実装した完全版にせよ。",
        "code": '''\
import hashlib
from bisect import bisect, insort

class ConsistentHashRing:
    def __init__(self, nodes=None, replicas=3):
        self.replicas = replicas
        self.ring = []
        self.node_map = {}

        for node in (nodes or []):
            self.add_node(node)

    def _hash(self, key):
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def add_node(self, node):
        for i in range(self.replicas):
            h = self._hash(f"{node}:{i}")
            insort(self.ring, h)
            self.node_map[h] = node

    def remove_node(self, node):
        for i in range(self.replicas):
            h = self._hash(f"{node}:{i}")
            self.ring.remove(h)
            del self.node_map[h]

    def get_node(self, key):
        if not self.ring:
            return None
        h = self._hash(key)
        idx = bisect(self.ring, h) % len(self.ring)
        return self.node_map[self.ring[idx]]
    # レプリカ配置・負荷分散統計が未実装
'''
    },
    {
        "id": "l5-004", "lang": "typescript", "file": "type_system.ts",
        "task": "type_system.ts にTypeScriptの型レベルプログラミングで `DeepReadonly`, `DeepPartial`, `FlattenUnion`, `UnwrapPromise` のユーティリティ型を実装し、テストを追加せよ。",
        "code": '''\
// 型レベルユーティリティの骨格
// DeepReadonly: ネストされたオブジェクトを再帰的にreadonlyにする
export type DeepReadonly<T> = T; // TODO: 正しく実装

// DeepPartial: ネストされたオブジェクトを再帰的にpartialにする
export type DeepPartial<T> = T; // TODO: 正しく実装

// FlattenUnion: ユニオン型をフラットなオブジェクト型に変換
export type FlattenUnion<T> = T; // TODO: 正しく実装

// UnwrapPromise: Promiseの中の型を取り出す
export type UnwrapPromise<T> = T; // TODO: 正しく実装
'''
    },
    {
        "id": "l5-005", "lang": "python", "file": "raft_consensus.py",
        "task": "raft_consensus.py の `RaftNode` にリーダー選出・ログ複製・コミット・スナップショットの基本的なRaftコンセンサスアルゴリズムを実装せよ。",
        "code": '''\
import random
import threading
from enum import Enum
from typing import List, Dict, Optional

class State(Enum):
    FOLLOWER = "follower"
    CANDIDATE = "candidate"
    LEADER = "leader"

class RaftNode:
    def __init__(self, node_id: str, peers: List[str]):
        self.node_id = node_id
        self.peers = peers
        self.state = State.FOLLOWER
        self.current_term = 0
        self.voted_for: Optional[str] = None
        self.log: List[Dict] = []
        self.commit_index = 0
        self.last_applied = 0
        # リーダー用
        self.next_index: Dict[str, int] = {}
        self.match_index: Dict[str, int] = {}

    def start_election(self):
        # TODO: 選挙ロジックを実装
        pass

    def append_entries(self, term, leader_id, entries):
        # TODO: ログ複製を実装
        pass

    def request_vote(self, term, candidate_id, last_log_index, last_log_term):
        # TODO: 投票ロジックを実装
        pass
'''
    },
    *[
        {
            "id": f"l5-{i:03d}", "lang": ["python", "javascript", "typescript"][i % 3],
            "file": [
                "bloom_filter.py", "lsm_tree.js", "type_inference.ts",
                "jit_compiler.py", "actor_model.js", "dependent_types.ts",
                "skiplist.py", "crdt.js", "effect_system.ts",
                "trie_compressed.py", "reactive_stream.js", "phantom_types.ts",
                "b_plus_tree.py", "saga_pattern.js", "higher_kinded.ts",
                "segment_tree.py", "transactional_memory.js", "row_polymorphism.ts",
                "persistent_ds.py", "continuations.js", "session_types.ts",
                "suffix_array.py", "monad_transformer.js", "refinement_types.ts",
                "van_emde_boas.py", "free_monad.js", "optics.ts",
                "fibonacci_heap.py", "trampoline.js", "tagless_final.ts",
                "treap.py", "lens_compose.js", "existential_types.ts",
                "wavelet_tree.py", "parser_combinator.js", "generic_programming.ts",
                "succinct_ds.py", "cps_transform.js", "type_classes.ts",
                "cache_oblivious.py", "io_monad.js", "deriving_generic.ts",
                "amortized_ds.py", "reactive_query.js", "staged_computation.ts",
                "gc_implementation.py", "partial_eval.js", "bidirectional_types.ts",
                "memory_allocator.py", "async_iterator.js", "row_types.ts",
                "simd_optimizer.py", "algebraic_effects.js", "liquid_types.ts",
                "copy_on_write.py", "delimited_continuations.js", "indexed_monad.ts",
                "epoch_gc.py", "arrow_notation.js", "linear_types.ts",
                "hazard_pointers.py", "comonad.js", "graded_modal.ts",
                "rcu_mechanism.py", "applicative_functor.js", "cubical_types.ts",
                "transactional_queue.py", "profunctor.js", "universe_polymorphism.ts",
                "work_stealing.py", "church_encoding.js", "type_directed_search.ts",
                "software_transactional.py", "y_combinator_advanced.js", "implicit_params.ts",
                "multiversion_cc.py", "zipper_ds.js", "constraint_solving.ts",
                "timestamp_ordering.py", "category_theory.js", "bidirectional_tc.ts",
                "optimistic_locking.py", "kleisli_composition.js", "abstract_interpretation.ts",
                "vector_clock.py", "natural_transformation.js", "intersection_types_adv.ts",
                "byzantine_fault.py", "adjunction.js", "singleton_types.ts",
                "paxos_simplified.py", "coend_calculus.js", "type_indexed_ds.ts",
                "epaxos.py", "limits_colimits.js", "inductive_families.ts",
                "viewstamped_replication.py", "kan_extension.js", "cubical_tt.ts",
                "zab_protocol.py", "topos_theory.js", "homotopy_types.ts",
                "gossip_protocol.py", "enriched_category.js", "intensional_types.ts",
                "chord_dht.py", "cartesian_closed.js", "semantic_subtyping.ts",
                "kademlia_dht.py", "monoidal_category.js", "gradual_typing.ts",
                "crdt_advanced.py", "fibered_category.js", "manifest_contracts.ts",
            ][i % 95],
            "task": f"l5-{i:03d}: 超上級タスク — このファイルに高度なアルゴリズム・型システム・並行処理の実装を完成させよ。詳細はコード内のTODOコメントを参照。難易度5（エキスパート）。",
            "code": f'# Task l5-{i:03d}: 超上級レベルの実装課題（エキスパート向け）\n# 複雑な実装が必要です。TODOを完成させてください。\n\nclass ExpertChallenge:\n    """タスク l5-{i:03d} の実装対象"""\n    # TODO: 実装してください\n    pass\n'
        }
        for i in range(6, 101)
    ],
]

# ──────────────────────────────────────────
# ファイル生成
# ──────────────────────────────────────────

def write_task(task_def, level_dir):
    task_id = task_def["id"]
    lang = task_def["lang"]
    filename = task_def["file"]
    task_text = task_def["task"]
    code = task_def["code"]

    task_dir = os.path.join(level_dir, task_id)
    os.makedirs(task_dir, exist_ok=True)

    # コードファイル
    with open(os.path.join(task_dir, filename), "w", encoding="utf-8") as f:
        f.write(code)

    # タスク説明
    with open(os.path.join(task_dir, "task.md"), "w", encoding="utf-8") as f:
        f.write(f"# {task_id}\n\n")
        f.write(f"**難易度**: {'中級 (L3)' if task_id.startswith('l3') else '上級 (L4)' if task_id.startswith('l4') else '超上級 (L5)'}\n\n")
        f.write(f"**言語**: {lang}\n\n")
        f.write(f"**対象ファイル**: `{filename}`\n\n")
        f.write(f"## タスク\n\n{task_text}\n")

    return task_id


def main():
    l3_dir = os.path.join(TASKS_DIR, "l3")
    l4_dir = os.path.join(TASKS_DIR, "l4")
    l5_dir = os.path.join(TASKS_DIR, "l5")

    for d in [l3_dir, l4_dir, l5_dir]:
        os.makedirs(d, exist_ok=True)

    all_tasks = []

    print("L3 (中級) 生成中...")
    for t in L3_TASKS[:100]:
        write_task(t, l3_dir)
    print(f"  {min(len(L3_TASKS), 100)}件完了")

    print("L4 (上級) 生成中...")
    for t in L4_TASKS[:100]:
        write_task(t, l4_dir)
    print(f"  {min(len(L4_TASKS), 100)}件完了")

    print("L5 (超上級) 生成中...")
    for t in L5_TASKS[:100]:
        write_task(t, l5_dir)
    print(f"  {min(len(L5_TASKS), 100)}件完了")

    # Julesタスク投入用リスト出力
    tasks_jsonl = os.path.join(BASE, "jules_tasks.jsonl")
    with open(tasks_jsonl, "w", encoding="utf-8") as f:
        for level, tasks in [("l3", L3_TASKS), ("l4", L4_TASKS), ("l5", L5_TASKS)]:
            for t in tasks[:100]:
                entry = {
                    "id": t["id"],
                    "level": level,
                    "file": f"tasks/{level}/{t['id']}/{t['file']}",
                    "jules_prompt": t["task"],
                }
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"\n完了。jules_tasks.jsonl に300件のタスクリストを出力しました。")


if __name__ == "__main__":
    main()
