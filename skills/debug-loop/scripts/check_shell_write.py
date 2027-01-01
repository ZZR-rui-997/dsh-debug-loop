#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_shell_write.py (C4 检查器)：防 bash 双引号内反引号/$( ) 吞字与写后丢段自检。

模式 1（执行前预检）：
  python -B check_shell_write.py --command-file <命令.txt>   （或 --stdin）
模式 2（写入后核验）：
  python -B check_shell_write.py --written <目标文件> [--must-contain <子串> ...] [--min-bytes 1]

退出码：0=通过；1=检出未受单引号保护的反引号/$( 或写后关键内容缺失；2=输入文件/参数读取错误（未验证不当通过）。
"""
import argparse, os, sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")


def scan_command(cmd):
    in_single = False
    in_double = False
    escaped = False
    line = 1
    findings = []
    i = 0
    bt = chr(96)
    while i < len(cmd):
        ch = cmd[i]
        if ch == "\n":
            line += 1
            escaped = False
            i += 1
            continue
        if escaped:
            escaped = False
            i += 1
            continue
        if ch == "\\" and not in_single:
            escaped = True
            i += 1
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
            i += 1
            continue
        if ch == '"' and not in_single:
            in_double = not in_double
            i += 1
            continue
        if not in_single:
            if ch == bt:
                findings.append("第 %d 行附近：未受单引号保护的反引号会被 bash 执行命令替换（双引号内也会执行！）" % line)
            if ch == "$" and i + 1 < len(cmd) and cmd[i + 1] == "(":
                findings.append("第 %d 行附近：未受单引号保护的 $( 会被 bash 做命令替换" % line)
        i += 1
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--command-file")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--written")
    ap.add_argument("--must-contain", action="append", default=[])
    ap.add_argument("--min-bytes", type=int, default=1)
    a = ap.parse_args()

    if a.command_file or a.stdin:
        try:
            cmd = sys.stdin.read() if a.stdin else open(a.command_file, encoding="utf-8-sig").read()
        except Exception as e:
            print("[check_shell_write] ERROR reading command text: %s" % e); return 2
        finds = scan_command(cmd)
        if finds:
            print("[check_shell_write] UNSAFE (%d):" % len(finds))
            for f in finds[:10]:
                print("  - " + f)
            print("  正向写法：改用单引号 heredoc（<<'EOF'）或写临时 .py/.ps1 脚本文件再执行，不要把含反引号的代码塞进 bash 双引号。")
            return 1
        print("[check_shell_write] COMMAND PRECHECK PASS"); return 0

    if a.written:
        if not os.path.isfile(a.written):
            print("[check_shell_write] ERROR written file not found: %s" % a.written); return 2
        try:
            txt = open(a.written, encoding="utf-8-sig").read()
            nbytes = os.path.getsize(a.written)
        except Exception as e:
            print("[check_shell_write] ERROR reading written file: %s" % e); return 2
        if nbytes < a.min_bytes:
            print("[check_shell_write] FAIL written file bytes=%d < min_bytes=%d" % (nbytes, a.min_bytes)); return 1
        missing = [s for s in a.must_contain if s not in txt]
        if missing:
            print("[check_shell_write] FAIL missing expected substrings: %s" % missing); return 1
        print("[check_shell_write] WRITTEN VERIFY PASS (%s, %d B)" % (a.written, nbytes)); return 0

    print("[check_shell_write] ERROR 请指定预检模式 (--command-file/--stdin) 或写后核验 (--written)"); return 2


if __name__ == "__main__":
    sys.exit(main())
