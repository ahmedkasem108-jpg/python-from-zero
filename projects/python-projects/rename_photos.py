import os

# شغّل السكريبت على نسخة الصور الموجودة في backup_photos جنب الملف.
folder = os.path.join(os.path.dirname(__file__), "backup_photos")
trip = "".join(c if c.isalnum() or c in "-_" else "-" for c in input("اسم الرحلة: ").strip()) or "رحلة"
extensions = (".jpg", ".jpeg", ".png", ".webp", ".heic")
if not os.path.isdir(folder): raise SystemExit("اعمل فولدر backup_photos وحط فيه نسخة من الصور.")
photos = [name for name in sorted(os.listdir(folder)) if name.lower().endswith(extensions)]
for number, name in enumerate(photos, start=1):
    old = os.path.join(folder, name); new = os.path.join(folder, f"{trip}-{number}{os.path.splitext(name)[1]}")
    if old != new and not os.path.exists(new): os.rename(old, new); print(f"{name} -> {os.path.basename(new)}")
