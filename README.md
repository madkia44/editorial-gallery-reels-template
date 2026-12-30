# Editorial Gallery Reels Template (9:16 Vertical Video Engine)

یک **ریپوزیتوری تمپلیتِ کامل و آمادهٔ اجرا** برای تولید ریلزهای عمودی سینمایی (`1080×1920`، `30fps`) با سبک **گالری موزه‌ای / ادیتوریال** بر پایهٔ [HyperFrames](https://hyperframes.studio) و GSAP — قابل استفاده برای هر موضوع (سینما، بیوگرافی، موسیقی، تاریخ، مستند کوتاه، معرفی برند و...).

A reusable, battle-tested **9:16 vertical editorial museum-gallery Reels template** powered by HTML/CSS/GSAP + HyperFrames, complete with brand-embossed plaster wall generation, real media/poster fetchers, subtitle-free framed video clipping, automated QA auditing, and one-command 1080×1920 rendering.

---

## ویژگی‌های کلیدی (Features)

- **زبان بصری یکپارچه و موزه‌ای:** دیوار گچی پیوسته با پارالاکس (`0.84x`)، ستون‌های چوبی جداکننده (`1.14x`)، قاب‌های چوب گردویی با قاب داخلی برنجی و پاسپارتوی کرم، پلاک‌های یکپارچهٔ فارسی/انگلیسی و ترنزیشن‌های فیزیکی بدون فلاش یا دیزالوهای شبح‌مانند.
- **هویت رنگی برند داخل فضا (Subtle Brand Integration):** اسکریپت [`scripts/make_brand_wall.py`](scripts/make_brand_wall.py) رنگ برند شما را به‌شکل ملایم (کم‌اشباع) روی دیوار گچی می‌نشاند و لوگوی برند را به‌شکل برجسته‌کاری/گودرفتگی بسیار ظریف (Debossed/Embossed) در بافت دیوار ادغام می‌کند.
- **پشتیبانی از ۴ نوع مدیای ترکیبی داخل یک زبان بصری واحد:**
  1. سوژه‌های دوربری‌شده (Cutout PNG) با عمق لایه‌ای
  2. پوسترهای رسمی فیلم/آلبوم/کتاب (`scripts/fetch_imdb_media.py`)
  3. عکس‌های واقعی و معتبر شخصیت‌ها با گرید رنگی گرم موزه‌ای (`scripts/grade_archival_photo.py`)
  4. کلیپ‌های ویدئویی زنده (مستند، کنسرت، سکانس فیلم) داخل قاب‌های چوبی (`scripts/prep_frame_video.py`)
- **چیدمان اصلاح‌شده و امن برای اینستاگرام ریلز (Instagram Reels Safe-Zone):** تمام قاب‌ها بالاتر از پنل پایینی دیوار و خارج از محدودهٔ کپشن/آیکون‌های ریلز چیده شده‌اند؛ دیپتیک‌های دوتایی بدون هم‌پوشانی روی نوشته‌ها و تیترها بدون کادر مستطیلیِ بریده‌شدهٔ سایه طراحی شده‌اند.
- **کنترل کیفیت خودکار پیش از رندر:** اسکریپت [`scripts/qa_audit.py`](scripts/qa_audit.py) توازن تگ‌های HTML، طول ویدئوها، حاشیهٔ لایه‌های دوربری و فونت‌ها را بررسی می‌کند.

---

## ساختار پروژه (Repository Structure)

```text
editorial-gallery-reels-template/
├── README.md                    # معرفی و راهنمای شروع سریع
├── WORKFLOW.md                  # راهنمای گام‌به‌گام تولید هر اپیزود از صفر تا خروجی نهایی
├── PROMPT_TEMPLATE.md           # پرامپت آماده برای ساخت اپیزود جدید با AI Agent (Antigravity / Codex)
├── project.config.example.json  # نمونهٔ فایل تنظیمات یک اپیزود (برند، رنگ، پرده‌ها و زمان‌بندی)
├── assets/
│   ├── brand/                   # بافت پایهٔ دیوار گچی + لوگوی شفاف برند شما
│   ├── fonts/                   # فونت‌های محلی (مثلاً Kalameh و Gramophone)
│   ├── plates/                  # تصاویر و عکس‌های گریدشده
│   ├── cutouts/                 # سوژه‌های دوربری‌شدهٔ PNG
│   ├── posters/                 # پوسترهای رسمی
│   ├── videos/                  # کلیپ‌های ویدئویی تمیز و کراپ‌شده برای پخش داخل قاب‌ها
│   └── audio/                   # فایل نریشن نهایی (1.0x بدون تغییر سرعت)
├── template/                    # پروژهٔ استارتر HyperFrames آمادهٔ اجرا و توسعه
│   ├── index.html
│   ├── styles/
│   │   └── gallery-system.css   # سیستم طراحی کامل (تایپوگرافی، قاب، دیپتیک، ریل، وایپ)
│   └── compositions/
│       ├── act1_intro.html      # نمونه پردهٔ اول (قاب + سوژهٔ دوربری + پن افقی)
│       ├── act2_gallery.html    # نمونه پردهٔ دوم (دیپتیک + ویدئوی زنده داخل قاب + ریل چندقابی)
│       └── film-grade.html      # گرید رنگی گرم و وینیت سراسری
└── scripts/
    ├── make_brand_wall.py       # رنگ‌آمیزی ملایم دیوار + برجسته‌کاری ظریف لوگوی برند در گچ
    ├── fetch_imdb_media.py      # دریافت پوسترهای رسمی فیلم (tt...) و پرترهٔ واقعی افراد (nm...)
    ├── grade_archival_photo.py  # هماهنگ‌سازی رنگ عکس‌های واقعی با فضای گرم موزه‌ای
    ├── prep_frame_video.py      # برش و کراپ ویدئو (حذف زیرنویس/واترمارک) برای پخش داخل قاب
    ├── qa_audit.py              # بررسی خودکار HTML، مدت کلیپ‌ها و فونت‌ها پیش از رندر
    └── render_reel.ps1          # اسکریپت یک‌خطی Check -> Snapshot -> Render
```

---

## شروع سریع (Quick Start)

### ۱. پیش‌نیازها
- **Node.js 18+** و **HyperFrames CLI**
- **FFmpeg** و **FFprobe** در `PATH`
- **Python 3.10+** با پکیج‌های `pillow` و `numpy`:
  ```bash
  pip install pillow numpy
  ```

### ۲. ساخت پروژهٔ جدید از این تمپلیت
1. روی دکمهٔ **Use this template** در گیت‌هاب کلیک کنید (یا ریپو را کلون کنید).
2. فونت‌های دلخواه فارسی/لاتین را داخل `assets/fonts/` بگذارید (پیشنهاد: **Kalameh** برای تیترها و **Gramophone** برای جزئیات و سال‌ها).
3. فایل نریشن نهایی را داخل `assets/audio/narration.m4a` قرار دهید.
4. با اسکریپت دیوار برند، پس‌زمینهٔ اختصاصی خود را بسازید:
   ```bash
   python scripts/make_brand_wall.py \
     --wall assets/brand/wall_plaster_base.jpg \
     --logo assets/brand/your_logo.png \
     --tint "#6A4B73" \
     --out template/assets/plates/bg_gallery_wall_wide.jpg
   ```
5. برای تولید کامل یک اپیزود جدید با کمک Agent، فایل [`PROMPT_TEMPLATE.md`](PROMPT_TEMPLATE.md) را با سناریو و فایل صوتی خود پر کنید و مراحل [`WORKFLOW.md`](WORKFLOW.md) را پیش ببرید.
6. تست و رندر نهایی:
   ```powershell
   .\scripts\render_reel.ps1 -ProjectDir .\template -OutputFile .\renders\episode_v1.mp4
   ```

---

## مجوز (License)
MIT License — آزاد برای استفاده، شخصی‌سازی و تولید محتواهای تجاری و غیرتجاری.
