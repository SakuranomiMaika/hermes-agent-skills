#!/usr/bin/env python3
"""
Audit script: cross-check data consistency within fortune-expert skill.

Usage:
  python3 scripts/audit-consistency.py

Checks:
  1. Tarot deck: script MAJOR + MINOR == 78 total cards
  2. Script card names vs tarot-cards.md card names (set diff)
  3. Duplicate minor card names in script
"""

# --- Copy cards from pick-tarot-card.py ---
MAJOR = [
    ("0", "愚者", "The Fool"),
    ("I", "魔术师", "The Magician"),
    ("II", "女祭司", "The High Priestess"),
    ("III", "女皇", "The Empress"),
    ("IV", "皇帝", "The Emperor"),
    ("V", "教皇", "The Hierophant"),
    ("VI", "恋人", "The Lovers"),
    ("VII", "战车", "The Chariot"),
    ("VIII", "力量", "Strength"),
    ("IX", "隐者", "The Hermit"),
    ("X", "命运之轮", "Wheel of Fortune"),
    ("XI", "正义", "Justice"),
    ("XII", "倒吊人", "The Hanged Man"),
    ("XIII", "死神", "Death"),
    ("XIV", "节制", "Temperance"),
    ("XV", "恶魔", "The Devil"),
    ("XVI", "塔", "The Tower"),
    ("XVII", "星星", "The Star"),
    ("XVIII", "月亮", "The Moon"),
    ("XIX", "太阳", "The Sun"),
    ("XX", "审判", "Judgement"),
    ("XXI", "世界", "The World"),
]

MINOR_SCRIPT = [
    ("权杖王牌", "Ace of Wands"),
    ("权杖2", "Two of Wands"),
    ("权杖3", "Three of Wands"),
    ("权杖4", "Four of Wands"),
    ("权杖5", "Five of Wands"),
    ("权杖6", "Six of Wands"),
    ("权杖7", "Seven of Wands"),
    ("权杖8", "Eight of Wands"),
    ("权杖9", "Nine of Wands"),
    ("权杖10", "Ten of Wands"),
    ("权杖侍从", "Page of Wands"),
    ("权杖骑士", "Knight of Wands"),
    ("权杖王后", "Queen of Wands"),
    ("权杖国王", "King of Wands"),
    ("圣杯王牌", "Ace of Cups"),
    ("圣杯2", "Two of Cups"),
    ("圣杯3", "Three of Cups"),
    ("圣杯4", "Four of Cups"),
    ("圣杯5", "Five of Cups"),
    ("圣杯6", "Six of Cups"),
    ("圣杯7", "Seven of Cups"),
    ("圣杯8", "Eight of Cups"),
    ("圣杯9", "Nine of Cups"),
    ("圣杯10", "Ten of Cups"),
    ("圣杯侍从", "Page of Cups"),
    ("圣杯骑士", "Knight of Cups"),
    ("圣杯王后", "Queen of Cups"),
    ("圣杯国王", "King of Cups"),
    ("宝剑王牌", "Ace of Swords"),
    ("宝剑2", "Two of Swords"),
    ("宝剑3", "Three of Swords"),
    ("宝剑4", "Four of Swords"),
    ("宝剑5", "Five of Swords"),
    ("宝剑6", "Six of Swords"),
    ("宝剑7", "Seven of Swords"),
    ("宝剑8", "Eight of Swords"),
    ("宝剑9", "Nine of Swords"),
    ("宝剑10", "Ten of Swords"),
    ("宝剑侍从", "Page of Swords"),
    ("宝剑骑士", "Knight of Swords"),
    ("宝剑王后", "Queen of Swords"),
    ("宝剑国王", "King of Swords"),
    ("星币王牌", "Ace of Pentacles"),
    ("星币2", "Two of Pentacles"),
    ("星币3", "Three of Pentacles"),
    ("星币4", "Four of Pentacles"),
    ("星币5", "Five of Pentacles"),
    ("星币6", "Six of Pentacles"),
    ("星币7", "Seven of Pentacles"),
    ("星币8", "Eight of Pentacles"),
    ("星币9", "Nine of Pentacles"),
    ("星币10", "Ten of Pentacles"),
    ("星币侍从", "Page of Pentacles"),
    ("星币骑士", "Knight of Pentacles"),
    ("星币王后", "Queen of Pentacles"),
    ("星币国王", "King of Pentacles"),
]

# --- Copy Minor card names from tarot-cards.md ---
MINOR_DOC = [
    # Wands
    "权杖王牌", "权杖2", "权杖3", "权杖4", "权杖5", "权杖6", "权杖7",
    "权杖8", "权杖9", "权杖10", "权杖侍从", "权杖骑士", "权杖王后", "权杖国王",
    # Cups
    "圣杯王牌", "圣杯2", "圣杯3", "圣杯4", "圣杯5", "圣杯6", "圣杯7",
    "圣杯8", "圣杯9", "圣杯10", "圣杯侍从", "圣杯骑士", "圣杯王后", "圣杯国王",
    # Swords
    "宝剑王牌", "宝剑2", "宝剑3", "宝剑4", "宝剑5", "宝剑6", "宝剑7",
    "宝剑8", "宝剑9", "宝剑10", "宝剑侍从", "宝剑骑士", "宝剑王后", "宝剑国王",
    # Pentacles
    "星币王牌", "星币2", "星币3", "星币4", "星币5", "星币6", "星币7",
    "星币8", "星币9", "星币10", "星币侍从", "星币骑士", "星币王后", "星币国王",
]


def check():
    errors = []

    # 1. Deck count
    total = len(MAJOR) + len(MINOR_SCRIPT)
    print(f"  MAJOR: {len(MAJOR)}, MINOR: {len(MINOR_SCRIPT)}, Total: {total}")
    if total != 78:
        errors.append(f"Deck has {total} cards, expected 78")

    # 2. Duplicates in script minor
    from collections import Counter
    script_cn = [cn for cn, _ in MINOR_SCRIPT]
    dups = {k: v for k, v in Counter(script_cn).items() if v > 1}
    if dups:
        errors.append(f"Duplicate minor names in script: {dups}")
    else:
        print("  No duplicate minor names in script")

    # 3. Script names vs doc names
    script_set = set(script_cn)
    doc_set = set(MINOR_DOC)
    only_script = script_set - doc_set
    only_doc = doc_set - script_set
    if only_script:
        errors.append(f"In script but NOT in doc: {sorted(only_script)}")
    if only_doc:
        errors.append(f"In doc but NOT in script: {sorted(only_doc)}")
    if not only_script and not only_doc:
        print("  Script names match doc names exactly")

    # Summary
    if errors:
        print(f"\n❌ {len(errors)} ERRORS FOUND:")
        for e in errors:
            print(f"  - {e}")
        return False
    else:
        print("\n✅ All checks passed")
        return True


if __name__ == "__main__":
    import sys
    ok = check()
    sys.exit(0 if ok else 1)
