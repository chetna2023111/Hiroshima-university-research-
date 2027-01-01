import os, subprocess, shutil, time
N = 2
S = 4
WLIST = os.environ.get("WLIST", "4 5 6").split()
DLIST = os.environ.get("DLIST", "60 65 70 75 79").split()
RES = "/foss/designs/threeport/results"
os.makedirs(RES, exist_ok=True)
os.chdir("/foss/designs/threeport/ind500p")
env = dict(os.environ, KLAYOUT_PATH="/foss/pdks/ihp-sg13g2/libs.tech/klayout:" + os.path.expanduser("~/.klayout"))
def log(msg):
    line = "%s %s" % (time.strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    with open("batch_summary.txt", "a") as f:
        f.write(line + "\n")
template = open("openEMS_pcell.py").read().split("\n")
for w in WLIST:
    for d in DLIST:
        name = "OctaPCell_w%s_s%d_d%s" % (w, S, d)
        target = "%s/%s.s3p" % (RES, name)
        if os.path.exists(target):
            log("skip " + name)
            continue
        log("start " + name)
        if os.path.exists(name + ".gds"):
            os.remove(name + ".gds")
        e = dict(env, W=w, S=str(S), D=d, N=str(N), OUT=name + ".gds")
        r = subprocess.run(["klayout", "-zz", "-nc", "-r", "/foss/designs/threeport/gen_layout.py"], env=e, capture_output=True, text=True)
        bad = False
        for line in (r.stdout + r.stderr).splitlines():
            if "GEN3" in line or "ERROR" in line:
                log(line)
            if "MISMATCH" in line:
                bad = True
        if bad:
            log("SKIPPED " + name + " - layout size mismatch")
            continue
        if not os.path.exists(name + ".gds"):
            log("no gds for " + name)
            continue
        lines = list(template)
        lines[24] = 'gds_filename = "%s.gds"' % name
        script = "openEMS_%s.py" % name
        with open(script, "w") as f:
            f.write("\n".join(lines))
        with open("run_%s.log" % name, "w") as f:
            subprocess.run(["python3", script], stdout=f, stderr=subprocess.STDOUT)
        out = "output/openEMS_%s_data/openEMS_%s.s3p" % (name, name)
        if os.path.exists(out):
            shutil.copy(out, target)
            log("done " + name)
        else:
            log("FAILED " + name + " - see run_" + name + ".log")
