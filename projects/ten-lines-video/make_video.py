#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# الفيديو ده كله اتعمل بعشرة سطور بايثون، نفس السكربت اللي اتعمل بيه فيديو «عشرة سطور بايثون» على تك سكوب.
# المطلوب: Pillow (pip install pillow) + ffmpeg مثبت على الجهاز، وملف خط Cairo.ttf جنب السكربت (اختياري).
#
# التشغيل: python3 make_video.py
# الناتج: out.mp4 في نفس المجلد: 1080×1920، 6 ثواني، 30 فريم في الثانية، خلفية كحلي وشبكة باهتة وتلات دواير سماوي بتلف.

import subprocess, math                                              # سطر ١: مكتبات بايثون الأساسية (تشغيل ffmpeg والحساب)
from PIL import Image, ImageDraw, ImageFont                          # سطر ٢: مكتبة Pillow اللي بنرسم بيها كل فريم

W, H, N = 1080, 1920, 180                                            # سطر ٣: العرض والطول وعدد الفريمات (180 فريم = 6 ثواني × 30 فريم)
try: F = ImageFont.truetype("Cairo.ttf", 120)                        # سطر ٤: خط كايرو بحجم 120 (حط الملف جنب السكربت)
except OSError: F = ImageFont.load_default(size=120)                 # سطر ٤ بديل: لو الخط مش موجود بنستخدم خط بايثون الافتراضي

# سطر ٥: بنفتح ffmpeg كعملية شغالة، بيستقبل صور خام (rgb24) من الأنبوبة ويكتب فيديو H.264 اسمه out.mp4
p = subprocess.Popen("ffmpeg -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -pix_fmt yuv420p out.mp4".split(), stdin=subprocess.PIPE)

for i in range(N):                                                   # سطر ٦: لوب على كل فريم من الـ180
    # سطر ٧: صورة جديدة بخلفية كحلي، أداة رسم عليها، وخطوط شبكة باهتة كل 120 بكسل
    im = Image.new("RGB", (W, H), (6, 16, 36)); d = ImageDraw.Draw(im); [d.line([(x, 0), (x, H)], fill=(13, 38, 64)) for x in range(0, W, 120)]
    # سطر ٨: تلات دواير حوالين نفس المركز، نصف القطر بيتنفس بالسين، وكل دايرة بتلف بسرعة مختلفة
    for k in range(3): r = 150+110*math.sin(i/40+k*2); a = i*5+k*120; d.arc([W/2-r,840-r,W/2+r,840+r], a, a+250, fill=(34,211,238), width=14)
    # سطر ٩: نقطة صغيرة في النص، اسم القناة تحت، وبعدها بنبعت الفريم لـffmpeg كبايتات خام
    d.ellipse([W/2-9, 831, W/2+9, 849], fill=(34,211,238)); d.text((W/2, 1520), "TechScope", font=F, fill="white", anchor="mm"); p.stdin.write(im.tobytes())

p.stdin.close(); p.wait()                                            # سطر ١٠: بنقفل الأنبوبة ونستنى ffmpeg يخلص ويكتب الفيديو
print("تم: out.mp4 جاهز في نفس المجلد")
