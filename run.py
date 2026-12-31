"""Run a test plan: python3 run.py blood

Normal: inside a limited Docker container.
On a throwaway cloud machine without Docker: python3 run.py blood --here
Never use --here on a computer you care about: it installs early software straight onto the machine."""
import contextlib, json, os, platform, subprocess, sys, tempfile
from pathlib import Path

name, here = sys.argv[1], "--here" in sys.argv
folder = Path(__file__).resolve().parent / name
plan = json.loads((folder / "lab.json").read_text())
box = f"language-test-{name}"


def step(cmd, limit, work):
    print(f"\n$ {cmd}", flush=True)
    args = ["timeout", str(limit), "bash", "-c", cmd]
    r = subprocess.run(args if here else ["docker", "exec", box, *args], cwd=work if here else None, capture_output=True, text=True, errors="replace")
    print(r.stdout[-4000:] if r.returncode == 0 else r.stdout[-4000:] + r.stderr[-4000:])
    return {"run": cmd, "exit": r.returncode, "output": r.stdout, "stderr": r.stderr}


with contextlib.nullcontext("/work") if here else tempfile.TemporaryDirectory() as work:
    Path(work).mkdir(exist_ok=True)
    Path(work).chmod(0o777)
    for file, text in plan["files"].items():
        (Path(work) / file).write_text(text)
    if not here:
        caps = [x for c in ("CHOWN", "DAC_OVERRIDE", "FOWNER", "SETUID", "SETGID") for x in ("--cap-add", c)]
        subprocess.run(["docker", "run", "-d", "--rm", "--name", box, "--cap-drop", "ALL", *caps, "--security-opt", "no-new-privileges",
                        "--memory", "6g", "--pids-limit", "1024", "-v", f"{work}:/work", "-w", "/work", plan["image"], "sleep", "infinity"], check=True)
    try:
        report = {"question": plan["question"], "image": plan["image"], "machine": f"{platform.platform()}, {os.cpu_count()} CPU threads, " + ("no container" if here else "Docker container"), "setup": [], "steps": []}
        for cmd in plan["setup"]:
            report["setup"].append(step(cmd, 600, work))
            if report["setup"][-1]["exit"]:
                break
        else:
            report["steps"] = [{"id": s["id"], **step(s["run"], s.get("timeout", 120), work)} for s in plan["steps"]]
    finally:
        if not here:
            subprocess.run(["docker", "exec", box, "chmod", "-R", "a+rwX", "/work"], capture_output=True)
            subprocess.run(["docker", "rm", "-f", box], capture_output=True)
    (folder / "results.json").write_text(json.dumps(report, indent=1) + "\n")
ok = report["steps"] and all(s["exit"] == 0 for s in report["setup"] + report["steps"])
sys.exit(0 if ok else 1)
