"""DeviantArt API 示例（DeviantArt API in Python）。

  python main.py search "fantasy art" --out art.csv     # 搜作品 / search
  python main.py popular --out popular.csv              # 热门作品 / popular
  python main.py gallery pixelbypixel --out gallery.csv # 画廊 / gallery
  python main.py artist pixelbypixel --out artist.json  # 创作者资料 / profile
"""
import argparse

from everyinfra import fetch, report

CATEGORYS = ["any_category", "designs", "digital_art", "fan_art", "film_animation", "literature", "photography", "traditional_art"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜作品 / search artworks")
    s.add_argument("keyword")
    s.add_argument("--category", choices=CATEGORYS, help="作品类别 / category")
    po = sub.add_parser("popular", help="热门作品 / popular artworks")
    po.add_argument("--category", choices=CATEGORYS, help="作品类别 / category")
    g = sub.add_parser("gallery", help="创作者画廊 / an artist's gallery")
    g.add_argument("username")
    g.add_argument("--category", choices=CATEGORYS, help="作品类别 / category")
    ar = sub.add_parser("artist", help="创作者资料 / an artist's profile")
    ar.add_argument("username")
    for x in (s, po, g, ar):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"category": a.category} if a.category else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "popular":
        params = {**({"category": a.category} if a.category else {})}
        rows, charged = fetch("popular", params)
    elif a.cmd == "gallery":
        params = {"username": a.username, **({"category": a.category} if a.category else {})}
        rows, charged = fetch("gallery", params)
    else:
        rows, charged = fetch("profile", {"username": a.username})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
