"""홈페이지 본문 글꼴(고운돋움) 작은 파일 만들기.

index.html · owner.html 에 쓰인 글자만 담아 fonts/gowun-home.woff2 로 저장한다 (전체 글꼴은 수 MB 라 그대로 쓰지 않는다).
두 페이지 문구를 바꾸면 다시 돌린다. 빠진 글자는 시스템 글꼴로 보일 뿐 깨지지는 않는다.

  pip install fonttools brotli
  curl -sSLo /tmp/GowunDodum-Regular.ttf https://github.com/google/fonts/raw/main/ofl/gowundodum/GowunDodum-Regular.ttf
  python3 scripts/subset_home_font.py /tmp/GowunDodum-Regular.ttf

글꼴 라이선스: SIL Open Font License 1.1 (고운돋움, Google Fonts)
"""
import html
import re
import sys
from pathlib import Path

from fontTools import subset

ROOT = Path(__file__).resolve().parent.parent


PAGES = ("index.html", "owner.html")


def page_text() -> str:
    s = "\n".join((ROOT / p).read_text(encoding="utf-8") for p in PAGES if (ROOT / p).exists())
    s = re.sub(r"<script\b.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style\b.*?</style>", " ", s, flags=re.S)
    alts = " ".join(re.findall(r'alt="([^"]*)"', s))
    s = re.sub(r"<[^>]+>", " ", s)
    return html.unescape(s + " " + alts)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("사용법: python3 scripts/subset_home_font.py <GowunDodum-Regular.ttf>")
    text = page_text()
    # 기본 글자(영문·숫자·문장부호)는 늘 넣는다
    keep = set(text) | {chr(c) for c in range(0x20, 0x7F)} | set("‘’“”…·")
    keep = "".join(sorted(ch for ch in keep if not ch.isspace() or ch == " "))
    out = ROOT / "fonts" / "gowun-home.woff2"
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    font = subset.load_font(sys.argv[1], opts)
    sub = subset.Subsetter(opts)
    sub.populate(text=keep)
    sub.subset(font)
    subset.save_font(font, str(out), opts)
    print(f"{out.relative_to(ROOT)}: 글자 {len(keep)}개, {out.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()
