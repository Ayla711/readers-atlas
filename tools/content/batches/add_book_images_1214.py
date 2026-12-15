"""12-14: one picture on the book page of a comic. The owner found that words alone say little about a drawn work
(her example: Peanuts should show Snoopy) and asked for a picture on a comic's book page, as places have photos.
The drawings themselves are in copyright and Wikipedia holds them only as fair use, so a picture here is one of:
a page or panel that is in the public domain; a free-licence photograph of a statue, mural or museum display of the
characters; never a fair-use file. Photographs of people (the author) are not used without the owner's approval.
Each entry of book_images_1214.json names the book, the Commons file page, author, licence, what the picture shows
(caption and alt text in both languages) and whether it was cropped. The picture is resized to 800 px with sips (macOS; a smaller one keeps its size)
into images/books/<book id>.jpg, written into the book record as `image` (same shape as a place photo, with a caption),
and credited in docs/photo-credits.md. A book that already has an image is skipped.
12-15: a second file, book_images_1215.json, holds the pictures for comics added that day (comics5_1215.json).
12-15: a second round for the 42 comics left without a picture; most have no acceptable one (statues and murals
in Japan, the US, Italy and Argentina are not covered by freedom of panorama), and three of them are in book_images_1215.json too.
Usage: python3 -I add_book_images_1214.py <app_dir> <dir with the prepared pictures, named <book id>.jpg> [json file name]"""
import json, os, re, subprocess, sys

APP, IMG = sys.argv[1], sys.argv[2]
SRC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[3] if len(sys.argv) > 3 else "book_images_1214.json"), encoding="utf-8"))
ALLOWED = re.compile(r"^(CC BY(-SA)? [0-9.]+( [a-z]{2})?|CC0|Public domain)$")
PD = "https://creativecommons.org/publicdomain/mark/1.0/"

def size(path):
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"pixelWidth: (\d+)", out).group(1)), int(re.search(r"pixelHeight: (\d+)", out).group(1))

os.makedirs(f"{APP}/images/books", exist_ok=True)
credits, done = [], 0
for cc in sorted({x["country"] for x in SRC["images"]}):
    path = f"{APP}/data/{cc}/books.js"
    text = open(path, encoding="utf-8").read()
    for x in [x for x in SRC["images"] if x["country"] == cc]:
        m = re.search(r'^(\s*\{ id: "' + re.escape(x["book"]) + r'",.*?form: "Comics".*?)( \},?)$', text, re.M)
        assert m, x["book"]
        if ", image: {" in m.group(1):
            continue
        assert ALLOWED.match(x["license"]), (x["book"], x["license"])
        src, rel = f"{IMG}/{x['book']}.jpg", f"images/books/{x['book']}.jpg"
        w0, _ = size(src)
        assert w0 >= 330, (x["book"], w0)  # a small scan of an old page is kept at its own size, never enlarged
        subprocess.run(["sips", "--resampleWidth", str(min(800, w0)), "-s", "format", "jpeg", "-s", "formatOptions", "82", src, "--out", f"{APP}/{rel}"],
                       capture_output=True, check=True)
        w, h = size(f"{APP}/{rel}")
        assert h <= w * 1.4, (x["book"], w, h)  # a page of a comic may be upright, but not a tall strip of wall
        lic_url = x.get("license_url") or (PD if x["license"] == "Public domain" else "")
        assert lic_url, x["book"]
        image = {"file": rel, "width": w, "height": h, "author": x["author"], "license": x["license"], "license_url": lic_url, "source": x["source"],
                 "alt_en": x["alt_en"], "alt_zh": x["alt_zh"], "caption_en": x["caption_en"], "caption_zh": x["caption_zh"]}
        if x.get("cropped"):
            image["cropped"] = True
        text = text[:m.end(1)] + ", image: " + json.dumps(image, ensure_ascii=False) + text[m.end(1):]
        credits.append(f"| {x['title']} (book page: {x['what']}) | {x['author']}{' (cropped)' if x.get('cropped') else ''} | [{x['license']}]({lic_url}) | [Commons]({x['source']}) |\n")
        done += 1
    open(path, "w", encoding="utf-8").write(text)
with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.writelines(credits)
print(done, "book pictures added,", len(SRC["images"]) - done, "already there")
