p = "/foss/designs/threeport/run_batch.py"
s = open(p).read()
old = '''        for line in (r.stdout + r.stderr).splitlines():
            if "GEN3" in line or "ERROR" in line:
                log(line)
'''
new = '''        bad = False
        for line in (r.stdout + r.stderr).splitlines():
            if "GEN3" in line or "ERROR" in line:
                log(line)
            if "MISMATCH" in line:
                bad = True
        if bad:
            log("SKIPPED " + name + " - layout size mismatch")
            continue
'''
assert old in s, "pattern not found - file differs"
open(p, "w").write(s.replace(old, new))
print("patched")
