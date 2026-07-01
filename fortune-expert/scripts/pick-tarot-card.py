#!/usr/bin/env python3
"""Tarot card random picker — 78-card deck draw.

Usage:
  python3 pick-tarot-card.py                   # pick 1 card (default)
  python3 pick-tarot-card.py --count 3          # pick N cards
  python3 pick-tarot-card.py --count 1 --json   # JSON output

Alias (from skill root):
  uv run scripts/pick-tarot-card.py --count 3

Text output:
  [1] 愚者 The Fool — 正位
  [2] 星星 The Star — 逆位
  [3] 世界 The World — 正位

JSON output:
  [{"card_number":1,"card_cn":"星星","card_en":"The Star","position":"正位"}]
"""

import argparse
import json
import random
import sys

# ── 22 Major Arcana ──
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

# ── 56 Minor Arcana ──
MINOR = [
    # Wands (火·行动)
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
    # Cups (水·情感)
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
    # Swords (风·思维)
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
    # Pentacles (土·物质)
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


def build_deck():
    """Build a 78-card list: [(number/cn, cn, en), ...]"""
    deck = []
    for num, cn, en in MAJOR:
        deck.append((num, cn, en))
    for cn, en in MINOR:
        deck.append(("", cn, en))
    return deck


DECK = build_deck()


def pick_cards(count=1):
    """Randomly pick `count` cards without replacement (shuffle-style).
    
    Draws unique cards from a shuffled 78-card deck.
    For the same session use --count to draw multiple without repetition.
    """
    # For multi-card draws, draw without replacement (shuffle + slice)
    indices = list(range(len(DECK)))
    random.shuffle(indices)
    results = []
    for i in indices[:count]:
        num, cn, en = DECK[i]
        position = random.choice(["正位", "逆位"])
        results.append((num, cn, en, position))
    return results


def main():
    parser = argparse.ArgumentParser(description="Pick random tarot cards from a 78-card deck.")
    parser.add_argument("-c", "--count", type=int, default=1, help="Number of cards to draw (default: 1)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    if args.count < 1 or args.count > 78:
        print("Error: count must be between 1 and 78", file=sys.stderr)
        sys.exit(1)

    cards = pick_cards(args.count)

    if args.json:
        output = []
        for idx, (num, cn, en, pos) in enumerate(cards, 1):
            card = {"card_number": idx, "card_cn": cn, "card_en": en, "position": pos}
            if num:
                card["arcana_number"] = num
            output.append(card)
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        for idx, (num, cn, en, pos) in enumerate(cards, 1):
            label = f"{num} " if num else ""
            print(f"[{idx}] {label}{cn} {en} — {pos}")


if __name__ == "__main__":
    main()
