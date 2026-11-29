"""按项目保存源码带读进度。仅依赖 Python 3 标准库。"""

import argparse
import hashlib
import json
import sqlite3
import sys
from pathlib import Path


def active(state):
    for feature in state["features"]:
        if not feature["chain"] or feature["read"] < len(feature["chain"]):
            return feature
    return None


def update(state, action, items):
    if action == "outline":
        if state["features"] or not items or len(set(items)) != len(items):
            raise ValueError("首次建档时请提供按学习顺序排列、互不重复的功能名。")
        state["features"] = [{"name": name, "chain": [], "read": 0} for name in items]
        return
    feature = active(state)
    if feature is None:
        raise ValueError("没有待学习的功能。")
    chain, cursor = feature["chain"], feature["read"]
    if action == "route":
        if not items:
            raise ValueError("请提供待讲的文件节点。")
        chain[cursor:] = items
    elif items == chain[cursor:cursor + 1] and len(items) == 1:
        feature["read"] += 1
    else:
        raise ValueError("节点与当前进度不符，请重新查看进度。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="学习项目的根目录")
    parser.add_argument("--revision", type=int, help="上次 show 返回的 revision")
    parser.add_argument("action", choices=["show", "outline", "route", "advance"])
    parser.add_argument("items", nargs="*")
    args = parser.parse_args()
    root = args.project.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("学习项目必须是目录。")
    key = hashlib.sha256(str(root).encode()).hexdigest()
    folder = Path.home() / ".local" / "state" / "skill-hub" / "study"
    database = folder / (key + ".sqlite3")
    state = {"project": str(root), "revision": 0, "features": []}
    if args.action != "show" or database.exists():
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        with sqlite3.connect(database) as db:
            db.execute("BEGIN IMMEDIATE" if args.action != "show" else "BEGIN")
            db.execute("CREATE TABLE IF NOT EXISTS progress (id INTEGER PRIMARY KEY, data TEXT)")
            row = db.execute("SELECT data FROM progress WHERE id = 1").fetchone()
            if row:
                state = json.loads(row[0])
            if args.action != "show":
                if args.revision != state["revision"]:
                    raise ValueError("记录版本已变化或缺少 --revision，请先 show 再核对。")
                update(state, args.action, args.items)
                state["revision"] += 1
                db.execute("INSERT OR REPLACE INTO progress VALUES (1, ?)", (json.dumps(state, ensure_ascii=False),))
    print(json.dumps(state, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, sqlite3.Error) as error:
        sys.exit("学习进度：" + str(error))
