import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "Chapters"

EXT_WORDS = [
    "一举", "硬生生", "白白", "吃光", "铁则", "铁律", "暴增", "暴涨", "暴跌",
    "撕裂", "摔落", "可怜", "稳稳", "干脆", "死死", "牢牢", "猛地", "疯狂",
    "塞满", "塞进", "挤占", "熬过", "踢出", "肥硕", "挑明", "暗战", "打架",
    "抢劫", "抢食", "惨烈", "凄惨", "痛快", "顺滑", "丝滑", "妥妥", "稳妥",
    "狠狠", "活生生", "赤裸裸", "血淋淋", "白花花", "硬碰硬", "扯", "甩", "拽",
    "逼着", "逼退", "倒逼", "掐", "卡死", "饿死", "撑爆", "撑破"
]

def check_chapter(prefix):
    files = sorted(ROOT.glob(f"第 {int(prefix)} 章*.md"))
    for f in files:
        text = f.read_text(encoding="utf-8")
        lines = text.splitlines()
        print(f"=== {f.name} ===")
        bolds = list(re.finditer(r"\*\*([^\*\n]+)\*\*", text))
        print(f"Total bolds: {len(bolds)}")
        for idx, m in enumerate(bolds, 1):
            ln = text[:m.start()].count("\n") + 1
            print(f"  B{idx:02d} L{ln}: {m.group(0)}")
        print("--- Extended colloquialism scan ---")
        hits = 0
        for i, line in enumerate(lines, 1):
            for w in EXT_WORDS:
                if w in line:
                    hits += 1
                    print(f"  L{i} [{w}]: {line.strip()[:120]}")
        print(f"Total extended hits: {hits}")
        # Check paragraph lengths (> 450 han)
        in_code = False
        for i, line in enumerate(lines, 1):
            s = line.strip()
            if s.startswith("```"):
                in_code = not in_code
                continue
            if in_code or s.startswith("#") or s.startswith("|") or s.startswith(">") or s.startswith("$$"):
                continue
            han = len(re.findall(r"[\u4e00-\u9fff]", line))
            if han > 380:
                print(f"  LONG_PARA L{i} ({han} han): {s[:90]}...")

if __name__ == "__main__":
    for p in sys.argv[1:]:
        check_chapter(p)
