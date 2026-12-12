"""Cache the pinned Adobe Source Han fonts for XeLaTeX, with SHA-256 verification."""
import hashlib
from pathlib import Path
from urllib.request import urlopen

FONTS = Path(__file__).resolve().parent / "build" / "fonts"
SANS = "sans/a4f7cf94edfb9d7ffbdfc4841de276358bd7e0f2"
SERIF = "serif/7889f11bf31170b5d092a083b357c8c8130f89e0"
FILES = [
    (SERIF, "SourceHanSerifSC-Regular.otf", "78aa7a328fd974df2d688c8a9fd74a33d8334dfa84ab24d9d11efb2ffc464117"),
    (SANS, "SourceHanSansSC-Regular.otf", "f1d8611151880c6c336aabeac4640ef434fa13cbfbf1ffe82d0a71b2a5637256"),
    (SANS, "SourceHanSansSC-Bold.otf", "df2b90f5bcc6d01dfc964cec5f6d535d6b6aebd26ed7fd79a9c1b3f2112fcb6b"),
]


def prepare():
    FONTS.mkdir(parents=True, exist_ok=True)
    for release, filename, digest in FILES:
        path = FONTS / filename
        if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == digest:
            continue
        url = f"https://raw.githubusercontent.com/adobe-fonts/source-han-{release}/OTF/SimplifiedChinese/{filename}"
        print(f"Downloading {filename} ...")
        with urlopen(url, timeout=120) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch for {filename}")
        path.write_bytes(data)


if __name__ == "__main__":
    prepare()
