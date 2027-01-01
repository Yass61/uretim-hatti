"""Yardımcı modele (sunucudaki Gemini) iş gönderir ya da sonucu okur. Kural: konular/YONETIM.md «Yardımcı model».

  python3 yardimci/gonder.py gonder metin.txt      -> gorevler/<gün>_<no>yz.md
  python3 yardimci/gonder.py durum                 -> bekleyen ve biten z işleri
  python3 yardimci/gonder.py oku 2027-01-02_01yz
"""
import datetime, pathlib, re, subprocess, sys, tempfile, zoneinfo
DEPO = pathlib.Path(__file__).resolve().parents[2] / "marketmind"
DAL = "gorev/kuyruk"
Z = re.compile(r"^(gorevler|islendi|sonuclar)/(\d{4}-\d\d-\d\d_\d+yz)\.md$")

def git(*a, cwd=DEPO):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout

def liste():
    git("fetch", "-q", "origin", DAL)
    d = {"gorevler": set(), "islendi": set(), "sonuclar": set()}
    for s in git("ls-tree", "-r", "--name-only", f"origin/{DAL}").splitlines():
        if m := Z.match(s): d[m[1]].add(m[2])
    return d

def main():
    d = liste(); bekleyen = sorted(d["gorevler"] - d["sonuclar"])
    if sys.argv[1] == "durum":
        print("bekleyen:", bekleyen, "\nbiten:", sorted(d["sonuclar"]))
    elif sys.argv[1] == "oku":
        print(git("show", f"origin/{DAL}:sonuclar/{sys.argv[2]}.md"))
    elif sys.argv[1] == "gonder":
        metin = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").strip()
        if len(bekleyen) >= 2: sys.exit(f"DUR: iki iş zaten bekliyor {bekleyen}")
        if len(metin) > 49000: sys.exit(f"DUR: metin uzun ({len(metin)})")
        if re.search(r"AIza[\w-]{20}|sk-[\w-]{20}|gh[pos]_\w{20}|BEGIN .*KEY", metin): sys.exit("DUR: metinde anahtar var")
        gun = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Istanbul")).date().isoformat()
        hepsi = set().union(*d.values())
        no = 1 + max([int(a.split("_")[1][:-2]) for a in hepsi if a.startswith(gun)] or [0])
        ad = f"{gun}_{no:02d}yz"
        with tempfile.TemporaryDirectory() as t:
            git("worktree", "add", "-q", "--detach", t + "/k", f"origin/{DAL}")
            k = pathlib.Path(t) / "k"
            try:
                p = k / "gorevler" / f"{ad}.md"; p.parent.mkdir(exist_ok=True)
                p.write_text(f"gemini: evet\nteslim: {gun}\n\n{metin}\n", encoding="utf-8")
                git("add", str(p), cwd=k)
                git("-c", "user.name=Yass61", "-c", "user.email=Yass61@users.noreply.github.com",
                    "commit", "-q", "-m", f"Görev {ad}: Zâviye, yardımcı model", cwd=k)
                for i in range(3):
                    try: git("push", "-q", "origin", f"HEAD:{DAL}", cwd=k); break
                    except subprocess.CalledProcessError as e:
                        if i == 2: sys.exit("DUR: gönderilemedi " + e.stderr)
                        git("fetch", "-q", "origin", DAL, cwd=k); git("rebase", "-q", f"origin/{DAL}", cwd=k)
            finally: git("worktree", "remove", "--force", str(k))
        print("gönderildi:", ad)
main()
