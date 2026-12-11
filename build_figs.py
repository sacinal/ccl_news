#!/usr/bin/env python3
"""为 swipe.html 找论文配图：只收开放获取（CC 许可证）论文的第 1 张图，写入 figs.json。

支持：Frontiers、PLOS、Springer Nature 系（Humanities and Social Sciences Communications、
Scientific Reports、BMC 等）。图片不下载，只记录出版方图片地址，网页里按原样显示并注明许可证。
figs.json 结构：{"doi": {"img": 地址, "lic": "cc-by", "fig": "Figure 1"} 或 null（查过但没有）}
"""
import json, re, sys, time, datetime, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (ccl_news figure finder; mailto:sacinal@users.noreply.github.com)"}
PREFIXES = ("10.3389/", "10.1371/", "10.1057/s41599", "10.1038/", "10.1186/")
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 180
MAX_NEW = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.geturl(), r.headers.get("Content-Type", ""), r.read()


def licenses(dois):
    out = {}
    for i in range(0, len(dois), 40):
        chunk = dois[i:i + 40]
        q = "|".join("https://doi.org/" + d for d in chunk)
        url = "https://api.openalex.org/works?per-page=50&select=doi,best_oa_location,primary_location&filter=doi:" + urllib.parse.quote(q, safe=":/|")
        try:
            _, _, b = get(url)
            for w in json.loads(b)["results"]:
                d = w["doi"].replace("https://doi.org/", "").lower()
                loc = w.get("best_oa_location") or w.get("primary_location") or {}
                out[d] = loc.get("license")
        except Exception as e:
            print("openalex fail", e, file=sys.stderr)
        time.sleep(0.5)
    return out


def find_fig(doi):
    d = doi.lower()
    if d.startswith("10.1371/"):
        j = {"pone": "plosone", "pbio": "plosbiology", "pcbi": "ploscompbiol", "pmed": "plosmedicine", "pgen": "plosgenetics",
             "pntd": "plosntds", "ppat": "plospathogens", "pclm": "climate", "pdig": "digitalhealth", "pgph": "globalpublichealth",
             "pmen": "mentalhealth"}.get(d.split("journal.")[-1].split(".")[0])
        if not j:
            return None
        u = f"https://journals.plos.org/{j}/article/figure/image?size=medium&id={doi}.g001"
        try:
            final, ct, _ = get(u)
            return u if ct.startswith("image") else None
        except Exception:
            return None
    final, ct, b = get("https://doi.org/" + doi)
    h = b.decode("utf-8", "ignore")
    if d.startswith("10.3389/"):
        m = re.search(r'(https://www\.frontiersin\.org/files/Articles/\d+/xml-images/[^"\s]+?-g001\.(?:webp|jpg|png))', h)
        return "https://www.frontiersin.org/api/ipx/w=680&f=webp&v=4/" + m.group(1) if m else None
    # Springer Nature：文章编号如 s41599-026-08619-5 -> 41599_2026_8619_Fig1_HTML
    m = re.search(r"s(\d{5})-0?(\d{2,3})-0*(\d+)-", d + "-")
    if m:
        jn, yr, num = m.group(1), "20" + m.group(2)[-2:], m.group(3)
        pat = rf'https://media\.springernature\.com/[^"\s]*?/MediaObjects/{jn}_{yr}_{num}_Fig1_HTML\.(?:png|jpg)'
        f = re.search(pat, h)
        if f:
            return re.sub(r"springernature\.com/[^/]+/", "springernature.com/lw685/", f.group(0), count=1)
    return None


def main():
    data = json.load(open("data.json", encoding="utf-8"))
    try:
        figs = json.load(open("figs.json", encoding="utf-8"))
    except Exception:
        figs = {}
    cut = (datetime.date.today() - datetime.timedelta(days=DAYS)).isoformat()
    todo = []
    for it in data["items"]:
        doi = it["url"].replace("https://doi.org/", "").lower()
        if it["date"] >= cut and doi.startswith(PREFIXES) and doi not in figs:
            todo.append(doi)
    todo = todo[:MAX_NEW]
    print("to check:", len(todo))
    lic = licenses(todo)
    for doi in todo:
        l = lic.get(doi)
        if not l or not str(l).startswith(("cc-by", "cc0", "public-domain")):
            figs[doi] = None
            continue
        try:
            img = find_fig(doi)
        except Exception as e:
            print("fail", doi, e, file=sys.stderr)
            if "403" in str(e):
                figs[doi] = None  # 出版方拒绝自动访问，不再重试
            continue  # 其他网络失败不记，下次再试
        figs[doi] = {"img": img, "lic": l, "fig": "Figure 1"} if img else None
        print(doi, "->", bool(img))
        time.sleep(0.8)
    keep = {it["url"].replace("https://doi.org/", "").lower() for it in data["items"]}
    figs = {k: v for k, v in figs.items() if k in keep}
    json.dump(figs, open("figs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print("with figure:", sum(1 for v in figs.values() if v))


if __name__ == "__main__":
    main()
