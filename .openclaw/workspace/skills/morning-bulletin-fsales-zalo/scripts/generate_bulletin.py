#!/usr/bin/env python3
import argparse
import datetime as dt
import os
import sys

import mysql.connector

sys.stdout.reconfigure(encoding="utf-8")

TARGET_SALES = [
    "Nguyễn Hải Hà",
    "Lê Văn Việt",
    "Hoàng Thị Thanh Nga",
    "Nguyễn Ngọc Linh",
]


def fmt_money(v: int) -> str:
    return f"{v:,}".replace(",", ".") + "đ"


def fmt_rate(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "0.0%"
    return f"{round(numerator / denominator * 100, 1):.1f}%"


def build_report(rows, now: dt.datetime) -> str:
    stats = {s: {"quotes": 0, "orders": 0, "revenue": 0} for s in TARGET_SALES}

    for r in rows:
        user = (r.get("user") or "").strip()
        if user not in stats:
            continue

        stats[user]["quotes"] += 1
        if r.get("has_order") is not None:
            stats[user]["orders"] += 1

        if (r.get("da_hoan_thanh") or "").strip().upper() == "T":
            stats[user]["revenue"] += int(r.get("tien_hang") or 0)

    start_date = now.date() - dt.timedelta(days=6)

    lines = [
        (
            "📊 BẢN TIN KINH DOANH SÁNG "
            f"(7 ngày gần nhất: từ ngày {start_date.strftime('%d/%m/%Y')} "
            f"đến {now.date().strftime('%d/%m/%Y')})"
        ),
        "",
    ]

    for sale in TARGET_SALES:
        v = stats[sale]
        lines.append(
            f"- {sale}: {v['quotes']} báo giá | {v['orders']} chuyển đơn | "
            f"{fmt_rate(v['orders'], v['quotes'])} | doanh số chốt {fmt_money(v['revenue'])}"
        )

    total_quotes = sum(v["quotes"] for v in stats.values())
    total_orders = sum(v["orders"] for v in stats.values())
    total_revenue = sum(v["revenue"] for v in stats.values())

    lines.extend(
        [
            "",
            "Tổng:",
            f"- Báo giá mới: {total_quotes}",
            f"- Chuyển thành đơn: {total_orders}",
            f"- Tỉ lệ thành công: {fmt_rate(total_orders, total_quotes)}",
            f"- Doanh số đơn đã chốt: {fmt_money(total_revenue)}",
            "",
            f"[BANTIN-LSEP-{now.strftime('%Y%m%d-%H%M')}]",
        ]
    )

    return "\n".join(lines)


def fetch_rows(host: str, port: int, user: str, password: str, database: str, start: dt.date, end_exclusive: dt.date):
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        connection_timeout=10,
        use_pure=True,
    )
    cur = conn.cursor(dictionary=True)
    cur.execute(
        """
        SELECT b.so_bg, b.user,
               d.so_bg AS has_order,
               d.da_hoan_thanh,
               COALESCE(d.tien_hang, 0) AS tien_hang
        FROM ds_bao_gia b
        LEFT JOIN ds_don_hang d ON d.so_bg = b.so_bg
        WHERE STR_TO_DATE(b.ngaythang, '%d/%m/%y') >= %s
          AND STR_TO_DATE(b.ngaythang, '%d/%m/%y') < %s
        """,
        (start.strftime("%Y-%m-%d"), end_exclusive.strftime("%Y-%m-%d")),
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def main():
    parser = argparse.ArgumentParser(description="Generate approved morning business bulletin text from FSales data.")
    parser.add_argument("--out", help="Optional output file path. If omitted, print to stdout.")
    parser.add_argument("--host", default=os.getenv("FSALES_DB_HOST", "db.fs.rsa.vn"))
    parser.add_argument("--port", type=int, default=int(os.getenv("FSALES_DB_PORT", "3118")))
    parser.add_argument("--user", default=os.getenv("FSALES_DB_USER", "firesmart"))
    parser.add_argument("--password", default=os.getenv("FSALES_DB_PASSWORD", "123@123a"))
    parser.add_argument("--database", default=os.getenv("FSALES_DB_NAME", "fs_mrb"))
    args = parser.parse_args()

    now = dt.datetime.now()
    start = now.date() - dt.timedelta(days=6)
    end_exclusive = now.date() + dt.timedelta(days=1)

    rows = fetch_rows(args.host, args.port, args.user, args.password, args.database, start, end_exclusive)
    report = build_report(rows, now)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
            f.write("\n")
    else:
        print(report)


if __name__ == "__main__":
    main()
