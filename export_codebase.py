#!/usr/bin/env python3
"""
export_codebase.py - Export toàn bộ codebase ra 1 file Markdown để đưa cho AI chat.

Nội dung file output:
  1. Tổng quan (thống kê ngôn ngữ, số file, số dòng, ước lượng token)
  2. Sơ đồ cây dự án
  3. Mục lục (file -> vị trí / anchor)
  4. Nội dung từng file (kèm đường dẫn, ngôn ngữ, số dòng)

Cách dùng:
  python export_codebase.py                       # export thư mục chứa script
  python export_codebase.py -r path/to/repo       # chọn thư mục gốc
  python export_codebase.py -o out.md             # chọn file output
  python export_codebase.py --exclude "tests/*" "*.lock"
  python export_codebase.py --include-ext .py .js # chỉ lấy các đuôi này
  python export_codebase.py --max-size 200        # bỏ file > 200 KB
  python export_codebase.py --no-gitignore        # không đọc .gitignore
"""
import argparse
import fnmatch
import os
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

DEFAULT_OUTPUT = "codebase_export.md"

IGNORE_DIRS = {
    ".git", ".svn", ".hg", "node_modules", "__pycache__", ".venv", "venv", "env",
    ".idea", ".vscode", "dist", "build", "target", "out", ".next", ".nuxt",
    ".mypy_cache", ".pytest_cache", ".tox", ".gradle", "bin", "obj", ".cache",
    "coverage", ".dart_tool", "vendor", ".terraform", ".ipynb_checkpoints",
    "site-packages", ".eggs",
}
IGNORE_FILE_PATTERNS = [
    "*.pyc", "*.pyo", "*.class", "*.o", "*.so", "*.dll", "*.exe", "*.dylib",
    "*.png", "*.jpg", "*.jpeg", "*.gif", "*.bmp", "*.ico", "*.svg", "*.webp",
    "*.mp3", "*.mp4", "*.avi", "*.mov", "*.wav", "*.zip", "*.tar", "*.gz",
    "*.rar", "*.7z", "*.pdf", "*.doc", "*.docx", "*.xls", "*.xlsx", "*.ppt",
    "*.pptx", "*.woff", "*.woff2", "*.ttf", "*.eot", "*.otf", "*.db",
    "*.sqlite", "*.sqlite3", "*.pyd", "*.jar", "*.war", "*.bin", "*.pem",
    "*.key", "*.pcap", "*.pcapng", "*.min.js", "*.min.css", "*.map",
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock",
    ".DS_Store", "Thumbs.db", ".env", ".env.*",
]

LANG_MAP = {
    ".py": "python", ".js": "javascript", ".jsx": "jsx", ".ts": "typescript",
    ".tsx": "tsx", ".java": "java", ".c": "c", ".h": "c", ".cpp": "cpp",
    ".hpp": "cpp", ".cc": "cpp", ".cs": "csharp", ".go": "go", ".rs": "rust",
    ".rb": "ruby", ".php": "php", ".swift": "swift", ".kt": "kotlin",
    ".sh": "bash", ".bat": "batch", ".ps1": "powershell", ".sql": "sql",
    ".html": "html", ".css": "css", ".scss": "scss", ".json": "json",
    ".yaml": "yaml", ".yml": "yaml", ".toml": "toml", ".xml": "xml",
    ".md": "markdown", ".txt": "text", ".ini": "ini", ".cfg": "ini",
    ".ipynb": "json", ".vue": "vue", ".lua": "lua", ".r": "r", ".asm": "asm",
    ".dockerfile": "dockerfile", ".gradle": "groovy", ".tf": "hcl",
}
SPECIAL_NAMES = {"Dockerfile": "dockerfile", "Makefile": "makefile",
                 "CMakeLists.txt": "cmake", ".gitignore": "gitignore"}


def lang_of(p: Path) -> str:
    if p.name in SPECIAL_NAMES:
        return SPECIAL_NAMES[p.name]
    return LANG_MAP.get(p.suffix.lower(), "")


def load_gitignore(root: Path):
    f = root / ".gitignore"
    pats = []
    if f.is_file():
        for line in f.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if line and not line.startswith(("#", "!")):
                pats.append(line)
    return pats


def match_any(rel: str, name: str, pats, is_dir=False):
    for pat in pats:
        p = pat.rstrip("/")
        if pat.endswith("/") and not is_dir:
            # thư mục: khớp nếu là thành phần của đường dẫn
            if any(fnmatch.fnmatch(part, p.lstrip("/")) for part in rel.split("/")[:-1]):
                return True
            continue
        p = p.lstrip("/")
        if fnmatch.fnmatch(name, p) or fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(rel, p + "/*"):
            return True
    return False


def is_binary(path: Path) -> bool:
    try:
        with open(path, "rb") as f:
            return b"\0" in f.read(4096)
    except OSError:
        return True


def read_text(path: Path):
    for enc in ("utf-8", "utf-8-sig", "utf-16", "cp1258", "latin-1"):
        try:
            return path.read_text(encoding=enc)
        except (UnicodeError, OSError):
            continue
    return None


def collect(root: Path, args, out_path: Path):
    gi = [] if args.no_gitignore else load_gitignore(root)
    extra = list(args.exclude or [])
    files, skipped = [], []
    tree_entries = {}  # dir rel -> (dirs, files) cho vẽ cây

    def walk(d: Path):
        try:
            entries = sorted(d.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        except OSError:
            return
        for e in entries:
            rel = e.relative_to(root).as_posix()
            if e.is_symlink():
                continue
            if e.is_dir():
                if e.name in IGNORE_DIRS or match_any(rel, e.name, gi + extra, True):
                    continue
                walk(e)
            else:
                if e.resolve() == out_path.resolve() or e.resolve() == Path(__file__).resolve():
                    continue
                if any(fnmatch.fnmatch(e.name, p) for p in IGNORE_FILE_PATTERNS) \
                        or match_any(rel, e.name, gi + extra):
                    continue
                if args.include_ext and e.suffix.lower() not in args.include_ext:
                    continue
                size = e.stat().st_size
                if size > args.max_size * 1024:
                    skipped.append((rel, f"quá lớn ({size // 1024} KB)"))
                    continue
                if is_binary(e):
                    skipped.append((rel, "file nhị phân"))
                    continue
                files.append(e)

    walk(root)
    return files, skipped


def build_tree(root: Path, files):
    """Vẽ cây dự án chỉ gồm các file được export."""
    tree = {}
    for f in files:
        node = tree
        parts = f.relative_to(root).parts
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = None
    lines = [root.name + "/"]

    def render(node, prefix):
        items = sorted(node.items(), key=lambda kv: (kv[1] is None, kv[0].lower()))
        for i, (name, child) in enumerate(items):
            last = i == len(items) - 1
            conn = "└── " if last else "├── "
            lines.append(f"{prefix}{conn}{name}{'/' if child is not None else ''}")
            if child is not None:
                render(child, prefix + ("    " if last else "│   "))

    render(tree, "")
    return "\n".join(lines)


def anchor(rel: str) -> str:
    a = rel.lower()
    a = re.sub(r"[^\w\- ]", "", a).replace(" ", "-")
    return a


def fence_for(content: str) -> str:
    longest = max((len(m) for m in re.findall(r"`{3,}", content)), default=2)
    return "`" * max(3, longest + 1)


def main():
    ap = argparse.ArgumentParser(description="Export codebase ra Markdown cho AI chat.")
    ap.add_argument("-r", "--root", default=str(Path(__file__).resolve().parent))
    ap.add_argument("-o", "--output", default=None)
    ap.add_argument("--exclude", nargs="*", help="pattern glob loại trừ")
    ap.add_argument("--include-ext", nargs="*", type=lambda s: s if s.startswith(".") else "." + s.lower())
    ap.add_argument("--max-size", type=int, default=300, help="KB tối đa mỗi file (mặc định 300)")
    ap.add_argument("--no-gitignore", action="store_true")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    out_path = Path(args.output).resolve() if args.output else root / DEFAULT_OUTPUT
    if not root.is_dir():
        sys.exit(f"Không tìm thấy thư mục: {root}")

    files, skipped = collect(root, args, out_path)
    files.sort(key=lambda p: p.relative_to(root).as_posix().lower())

    data = []
    lang_stat = Counter()
    total_lines = total_chars = 0
    for f in files:
        txt = read_text(f)
        if txt is None:
            skipped.append((f.relative_to(root).as_posix(), "không đọc được"))
            continue
        rel = f.relative_to(root).as_posix()
        n = txt.count("\n") + (1 if txt and not txt.endswith("\n") else 0)
        data.append((rel, f, txt, n))
        lang_stat[lang_of(f) or "other"] += 1
        total_lines += n
        total_chars += len(txt)

    md = []
    md.append(f"# Codebase Export: {root.name}\n")
    md.append("> File này được tạo tự động bởi `export_codebase.py` để cung cấp ngữ cảnh cho AI chat.\n")
    md.append("## 1. Tổng quan\n")
    md.append(f"- **Thư mục gốc:** `{root}`")
    md.append(f"- **Thời điểm export:** {datetime.now():%Y-%m-%d %H:%M:%S}")
    md.append(f"- **Số file:** {len(data)}")
    md.append(f"- **Tổng số dòng:** {total_lines:,}")
    md.append(f"- **Ước lượng token:** ~{total_chars // 4:,}")
    md.append("\n**Thống kê theo ngôn ngữ:**\n")
    md.append("| Ngôn ngữ | Số file |\n|---|---|")
    for l, c in lang_stat.most_common():
        md.append(f"| {l} | {c} |")

    md.append("\n## 2. Sơ đồ cây dự án\n")
    md.append("```text\n" + build_tree(root, [d[1] for d in data]) + "\n```\n")

    md.append("## 3. Mục lục & vị trí mã nguồn\n")
    md.append("| # | File (đường dẫn tương đối) | Ngôn ngữ | Dòng |\n|---|---|---|---|")
    for i, (rel, f, txt, n) in enumerate(data, 1):
        md.append(f"| {i} | [`{rel}`](#{anchor(rel)}) | {lang_of(f) or '-'} | {n} |")

    if skipped:
        md.append("\n**File bị bỏ qua (không có nội dung bên dưới):**\n")
        for rel, why in skipped:
            md.append(f"- `{rel}` — {why}")

    md.append("\n## 4. Nội dung chi tiết\n")
    for i, (rel, f, txt, n) in enumerate(data, 1):
        fence = fence_for(txt)
        md.append(f"### {rel}\n")
        md.append(f"- **Vị trí:** `{rel}`  |  **Ngôn ngữ:** {lang_of(f) or 'unknown'}  |  **Dòng:** {n}  |  **File {i}/{len(data)}**\n")
        md.append(f"{fence}{lang_of(f)}\n{txt.rstrip(chr(10))}\n{fence}\n")
    md.append("---\n*Hết export.*\n")

    out_path.write_text("\n".join(md), encoding="utf-8")
    print(f"Đã export {len(data)} file ({total_lines:,} dòng, ~{total_chars // 4:,} token) -> {out_path}")


if __name__ == "__main__":
    main()
