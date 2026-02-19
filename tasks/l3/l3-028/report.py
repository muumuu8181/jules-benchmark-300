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
            return "\n".join(output)
        else:
            raise ValueError(f"Unknown format: {output_format}")
