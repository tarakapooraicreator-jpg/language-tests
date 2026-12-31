"""Race bgrep (Blood) against rg (ripgrep): python3 bench.py small|big|folder"""
import hashlib, os, random, statistics, subprocess, sys, time

PATTERN, RUNS = "ERROR|WARN", 30
MB = {"small": 50, "big": 500, "folder": 100}

def make(name):
    """Made-up server log, the same bytes every time. Folder = 2,000 files."""
    rnd = random.Random(7)
    lines = []
    for i in range(20000):
        lvl = rnd.choices(["INFO", "DEBUG", "WARN", "ERROR"], [80, 15, 4, 1])[0]
        lines.append(f"2026-12-31T10:{i // 60 % 60:02}:{i % 60:02} {lvl} user={rnd.randrange(10**6)} path=/api/v{rnd.randrange(9)}/orders took={rnd.randrange(900)}ms\n")
    block = "".join(lines).encode()
    size = MB[name] * 1_000_000
    if name != "folder":
        with open(name + ".log", "wb") as f:
            while f.tell() < size:
                f.write(block)
        return name + ".log"
    os.makedirs("folder", exist_ok=True)
    each = size // 2000
    for n in range(2000):
        a = block.index(b"\n", n * 400) + 1
        with open(f"folder/{n:04}.log", "wb") as f:
            f.write(block[a:a + each])
    return "folder"

def once(tool, extra, path):
    # captured through a pipe: some tools stop early when output goes to /dev/null
    t = time.perf_counter()
    r = subprocess.run([tool, "-c", *extra, PATTERN, path], stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    ms = (time.perf_counter() - t) * 1000
    if r.returncode:
        sys.exit(f"{tool} failed ({r.returncode}): {r.stderr.decode()[:300]}")
    return ms, r.stdout

def lines_sha(tool, path):
    r = subprocess.run([tool, "-n", "--no-heading", PATTERN, path], stdout=subprocess.PIPE, check=True)
    return hashlib.sha256(b"\n".join(sorted(r.stdout.split(b"\n")))).hexdigest()

name = sys.argv[1]
path = make(name)
what = "2,000 files, 100 MB" if name == "folder" else f"one {MB[name]} MB log"
print(f"Search {what} for {PATTERN}, {RUNS} runs each, {len(os.sched_getaffinity(0))} CPU cores")
same = lines_sha("bgrep", path) == lines_sha("rg", path)
print("Same lines found:", "yes" if same else "NO")
for label, extra in (("one thread", ["-j", "1"]), ("normal settings", [])):
    got = {"bgrep": [], "rg": []}
    for i in range(RUNS + 3):
        for tool in (("bgrep", "rg") if i % 2 else ("rg", "bgrep")):
            ms, _ = once(tool, extra, path)
            if i >= 3:  # the first 3 rounds only warm up
                got[tool].append(ms)
    print(f"{label}:")
    for tool, v in got.items():
        q = statistics.quantiles(v, n=4)
        print(f"  {tool:5} middle {statistics.median(v):7.1f} ms   (most runs {q[0]:.1f} to {q[2]:.1f})")
    b, r = statistics.median(got["bgrep"]), statistics.median(got["rg"])
    x = max(b, r) / min(b, r)
    print("  -> about the same (under 10% apart)" if x < 1.1 else f"  -> {'bgrep' if b < r else 'rg'} {x:.2f}x faster")
