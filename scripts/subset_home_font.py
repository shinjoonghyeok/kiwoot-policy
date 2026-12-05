"""홈페이지 본문 글꼴(고운돋움) 파일 만들기 — 한 번 만들면 된다.

자주 쓰는 한글 2,350자(KS X 1001 완성형) + 영문·숫자·문장부호를 모두 담아 fonts/gowun-dodum-kr.woff2 로 저장한다(약 146KB).
페이지 문구를 바꿔도 다시 만들 필요가 없다. (2026-12-05: 예전엔 페이지에 쓰인 글자만 담아 문구를 바꿀 때마다 같은 이름으로
다시 만들었는데, 브라우저에 남은 옛 파일에 없는 글자가 시스템 글꼴로 보여 "부분부분 폰트가 이상"했다.)
2,350자 밖의 드문 글자는 시스템 글꼴로 보일 뿐 깨지지는 않는다. 파일을 바꿀 일이 생기면 이름을 바꾸고 CSS·preload 를 함께 고친다.

  pip install fonttools brotli
  curl -sSLo /tmp/GowunDodum-Regular.ttf https://github.com/google/fonts/raw/main/ofl/gowundodum/GowunDodum-Regular.ttf
  python3 scripts/subset_home_font.py /tmp/GowunDodum-Regular.ttf

글꼴 라이선스: SIL Open Font License 1.1 (고운돋움, Google Fonts)
"""
import sys
from pathlib import Path

from fontTools import subset

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "fonts" / "gowun-dodum-kr.woff2"
EXTRA = "‘’“”…·•–—×→←↑↓○●□■※℃％～"


def hangul_2350() -> str:
    out = []
    for hi in range(0xB0, 0xC9):
        for lo in range(0xA1, 0xFF):
            try:
                out.append(bytes([hi, lo]).decode("euc-kr"))
            except UnicodeDecodeError:
                pass
    return "".join(out)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("사용법: python3 scripts/subset_home_font.py <GowunDodum-Regular.ttf>")
    keep = hangul_2350() + "".join(chr(c) for c in range(0x20, 0x7F)) + EXTRA
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    font = subset.load_font(sys.argv[1], opts)
    sub = subset.Subsetter(opts)
    sub.populate(text=keep)
    sub.subset(font)
    subset.save_font(font, str(OUT), opts)
    print(f"{OUT.relative_to(ROOT)}: 글자 {len(keep)}개, {OUT.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()
