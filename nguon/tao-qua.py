"""Điền chữ vào noi-dung.md rồi chạy:  python3 tao-qua.py  -> tạo lại ../index.html"""
import base64, html, io, json, pathlib, re, sys
from PIL import Image, ImageOps
d = pathlib.Path(__file__).resolve().parent

# ---- đọc noi-dung.md ----
md = re.sub(r"<!--.*?-->", "", (d / "noi-dung.md").read_text("utf-8-sig"), flags=re.S)
muc, chau, cur = {}, [], None
for dong in md.splitlines():
    if m := re.match(r"##\s+(.*)", dong):
        ten = m[1].strip()
        if q := re.match(r"quả châu\s*\d*\s*:?\s*(.*)", ten, re.I):
            cur = []; chau.append((q[1], cur))
        else:
            cur = muc.setdefault(ten.lower(), [])
    elif re.match(r"#\s", dong): cur = None
    elif cur is not None: cur.append(dong.rstrip())
def lay(ten, bat_buoc=True):
    v = "\n".join(muc.get(ten.lower(), [])).strip()
    if not v and bat_buoc: sys.exit(f'Thiếu nội dung ở mục "## {ten}" trong noi-dung.md')
    return v
nhan = [[t or "Gửi em", "\n".join(x).strip()] for t, x in chau]
nhan = [x for x in nhan if x[1]]          # quả châu để trống thì bỏ qua
if not nhan: sys.exit("Cần ít nhất một quả châu có nội dung")
if len(nhan) > 6: sys.exit("Cây chỉ treo được tối đa 6 quả châu")
nd = dict(TEN=lay("Tên cô ấy"), LOI_CHAO=lay("Lời chào ở hộp quà"), LOI_NHAN=nhan,
    THU_TIEU_DE=lay("Mở đầu thư"), THU=lay("Nội dung thư"), KY_TEN=lay("Ký tên"),
    CAU_DAN=[lay(x, False) for x in ("Cảnh ngân hà", "Cảnh hiện tên", "Cảnh hiện ảnh", "Cảnh cây thông",
        "Cảnh trái tim", "Cảnh ảnh cuối", "Dòng nhỏ dưới câu chốt")],
    LOI_YEU=lay("Câu chốt bằng ngàn vì sao"))

# ---- ảnh ----
KHUNG = {"IMG_1287.JPG": (.345, .330, .966, .767), "IMG_1740.JPG": (.151, .127, 1, .923)}   # trái, trên, phải, dưới
def mo(ten):
    anh = d.parent / "anh" / ten
    if not anh.exists(): sys.exit(f"Không thấy ảnh: {anh}")
    return ImageOps.exif_transpose(Image.open(anh)).convert("RGB")
def cat(ten):   # khung 4:5 cho cảnh ghép ảnh
    im = mo(ten); k = KHUNG.get(ten)
    if k: im = im.crop([round(v * s) for v, s in zip(k, im.size * 2)])
    return ImageOps.fit(im, (1000, 1250), Image.LANCZOS, centering=(.5, .4))
anh1 = lay("Ảnh"); anh2 = lay("Ảnh cuối", False) or anh1; anh3 = lay("Ảnh trong thiệp", False) or anh1
def uri(i, w=1000):
    i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS)
    sach = Image.new("RGB", i.size); sach.paste(i)   # bỏ EXIF (vị trí, thiết bị)
    b = io.BytesIO(); sach.save(b, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

h = (d / "mau.html").read_text("utf-8")
for k, v in {"__TIEU_DE__": html.escape(nd["LOI_CHAO"]), "__NOI_DUNG__": json.dumps(nd, ensure_ascii=False).replace("<", "\\u003c"),
             "__CROP__": uri(cat(anh1)), "__CROP2__": uri(cat(anh2)), "__FONTS__": (d / "phong-chu.css").read_text("utf-8"), "__FULL__": uri(mo(anh3), 1300)}.items():
    h = h.replace(k, v)
(d.parent / "index.html").write_text(h, "utf-8")
print(f"Xong: {d.parent/'index.html'} ({len(nhan)} quả châu)")
