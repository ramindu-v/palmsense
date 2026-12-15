# PalmSense

**Palm biometric authentication and AI palm reading, built on one classical computer-vision pipeline.**

PalmSense is a Streamlit application that turns a photo of your palm into two things: an encrypted biometric template you can sign in with, and an explainable palm-line reading. It was built as a group coursework project for *Digital Image Processing* (NIBM KIC, in-class assessments 01 and 02). The biometrics use classical image processing only (OpenCV and scikit-image), with no deep-learning model.

> **Educational prototype.** PalmSense has no liveness detection, so a printed photo of a palm may fool it. It is not a production security system. Palmistry is a cultural and entertainment practice with no scientific validation, and every reading says so.

![Home page](docs/screenshots/home.jpg)

## Features

| Area | What it does |
| --- | --- |
| **Palm authentication** | Enroll with 3 or more photos of one palm, then sign in or verify with a fresh photo. The result is *Authentication Successful*, *Authentication Failed* or *Invalid Image*, shown with the score and threshold. |
| **Image quality control** | Rejects blurry, too-dark, too-bright, too-small or hand-less photos before any matching happens. |
| **Palm-line reading** | Detects the heart, head, life and fate lines on both palms, gives each a confidence level, and writes a report in English, Sinhala or Tamil. |
| **Ask PalmSense** | A follow-up chatbot grounded in the detected features and a curated knowledge base. It refuses health and lifespan questions. |
| **Evaluation dashboard** | Calibrates the threshold and reports FAR, FRR, accuracy, EER, ROC and latency on a calibration/test split. |
| **Privacy by design** | No raw palm images are stored. Templates are Fernet-encrypted, passwords use PBKDF2-SHA256, and the audit log holds no images. |
| **Works offline** | Without a Gemini API key, an offline template engine uses the same knowledge base, so the whole app still runs. |

| Biometric sign-in | Palm-line detection |
| --- | --- |
| ![Biometric sign-in](docs/screenshots/biometric-sign-in.jpg) | ![Palm reading](docs/screenshots/palm-reading.jpg) |

Screenshots use only the synthetic (drawn) hands bundled in this repository.

## Quick start

Requires Python 3.11 or newer (tested on 3.11, 3.12 and 3.13).

```bash
git clone <your-repository-url>
cd palmsense

python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

The app opens at <http://localhost:8501>. No configuration is needed to try it.

### Try it in two minutes

1. Open **Sign In / Sign Up** and choose **Create account**. Enter an ID such as `P01`, an email, a password and the consent tick, then upload `dataset_synthetic/P01/1.jpg`, `2.jpg` and `3.jpg` as the enrollment photos.
2. Sign out, choose **Palm biometrics**, enter `P01`, and upload `dataset_synthetic/P01/4.jpg`. This is a genuine attempt and is accepted.
3. Repeat with `dataset_synthetic/P02/4.jpg`. This is an impostor attempt and is rejected.
4. Upload `demo_images/invalid_blurry.jpg` to see the *Invalid Image* outcome.
5. Open **Palm Reading** and use `demo_images/left_palm.jpg` and `demo_images/right_palm.jpg`.

### Optional configuration

Copy `.env.example` to `.env` and fill in only what you need.

| Variable | Purpose |
| --- | --- |
| `GEMINI_API_KEY` | Enables Google Gemini for reports and chat. Leave empty for offline mode. Only text (detected-feature descriptions and your questions) is sent to Gemini, never your images. |
| `GEMINI_MODEL` | Model name. Default `gemini-flash-latest`. |
| `ADMIN_USERNAME` / `ADMIN_PASSWORD` | Creates an admin account on first start. If `ADMIN_PASSWORD` is empty (the default), there is no admin account. Use a long, unique password of at least 8 characters. |
| `SMTP_*` | Optional email delivery of reports (for example a Gmail app password). |
| `PALMSENSE_TEMPLATE_KEY` | Fernet key for template encryption. If empty, a key is created in `data/template.key`. |

Never commit `.env` or anything in `data/`. Both are already in `.gitignore`.

## How it works

One function, `analyze_palm()`, is shared by enrollment, verification and palm reading.

| # | Step | Technique |
| --- | --- | --- |
| 1 | Acquisition | JPG/PNG upload or webcam, EXIF rotation fix, resize to 800 px |
| 2 | Quality control | Resolution, palm brightness and clipping, Laplacian-variance blur check |
| 3 | Segmentation | YCrCb colour space, Cr channel with Otsu threshold, morphology, largest contour |
| 4 | Landmarks | Convexity defects give the finger valleys, and the thumb valley gives the hand side |
| 5 | Alignment | Image moments and finger-valley levelling |
| 6 | ROI | Distance transform finds the largest inscribed circle, cropped to 256 x 256 (left hands mirrored) |
| 7 | Enhancement | Grayscale, Gaussian blur, CLAHE, normalisation |
| 8 | Feature A | Black-hat morphology gives a palm-line map, sampled on a 32 x 32 grid (1,024 values) |
| 9 | Feature B | Uniform LBP (P=8, R=2) on a 4 x 4 grid (160 values) |
| 10 | Matching | A: cosine similarity. B: 1 minus chi-square distance. Fusion: average of min-max normalised scores |
| 11 | Decision | Accept when the score is at least the threshold, which is calibrated at the EER point |
| 12 | Reading | Skeletonised line map, RANSAC curve fitting per palm zone, confidence labelling, retrieval over 51 knowledge-base entries |

Every intermediate image is shown in the app so the process is explainable.

## Evaluation

Protocol: photos 1 to 3 of each person form the enrollment template, and photos 4 and 5 are genuine tests. Other people's photos are impostor tests. People are split into a calibration group, which chooses the threshold at the EER point, and a separate test group, which reports the final numbers, so there is no leakage.

Run it from the dashboard (**Evaluation (FAR / FRR)**, admin only) or from the command line:

```bash
python tools/evaluate.py dataset_synthetic          # prints the table and writes evaluation_results.json
python tools/evaluate.py dataset_synthetic --save   # also writes the calibrated thresholds to settings.json
```

Results on the bundled synthetic set (12 people, 6 for calibration and 6 for testing, giving 12 genuine and 60 impostor trials):

| Method | Threshold | FAR | FRR | Accuracy |
| --- | --- | --- | --- | --- |
| A. Palm lines | 0.5352 | 0.0% | 0.0% | 100% |
| B. LBP texture | 0.9943 | 0.0% | 0.0% | 100% |
| A+B. Fusion (used for decisions) | 0.5609 | 0.0% | 0.0% | 100% |

Mean latency is roughly 25 to 50 ms per attempt on a laptop CPU.

**These numbers only show that the pipeline works.** The test hands are drawn, not photographed, so perfect scores are expected and say nothing about performance on real people. Real palms will score lower. To measure real performance, collect photos with informed consent, place them in `dataset/P01/1.jpg ... 5.jpg` (one folder per person), and re-run the evaluation. The `dataset/` folder is git-ignored so real biometric photos are not committed by accident.

## Project structure

```
palmsense/
├── app.py                   Streamlit entry point and navigation
├── settings.json            Thresholds and quality limits (calibrated on the synthetic set)
├── schema.sql               Database schema
├── .env.example             Configuration template (copy to .env)
├── palmsense/               The engine
│   ├── hand.py              Acquisition, quality checks, segmentation, alignment, ROI
│   ├── features.py          Enhancement, palm-line map (A), LBP texture (B)
│   ├── pipeline.py          analyze_palm(), used by every page
│   ├── matching.py          Templates, similarity scores, fusion, decision
│   ├── evaluation.py        FAR, FRR, accuracy, EER, ROC, calibration/test split
│   ├── palm_lines.py        Heart, head, life and fate line detection
│   ├── rag.py, llm.py       Retrieval, Gemini reports and chat, offline fallback
│   ├── storage.py           SQLite, Fernet-encrypted templates, audit log
│   ├── config.py, i18n.py   Settings, English/Sinhala/Tamil strings
│   └── ui.py, mailer.py     Shared styling and optional email
├── views/                   One file per page
├── knowledge_base/          51 palmistry entries, summarised in our own words
├── tools/                   Synthetic dataset generator and command-line evaluation
├── tests/                   Smoke tests
├── dataset_synthetic/       12 drawn people x 5 images
├── demo_images/             Drawn demo palms and three invalid examples
└── docs/screenshots/
```

## Tests

```bash
pip install pytest
python -m pytest -q
```

The tests use only the synthetic images, a temporary database and a temporary encryption key, so nothing in `data/` is touched. They check that valid palms pass quality control and invalid images are rejected, that a genuine probe is accepted and an impostor rejected, that templates are encrypted at rest, that password hashing works, that no admin account exists unless one is configured, and that the threshold shown in the UI follows `settings.json`.

## Privacy and security notes

- A consent checkbox is required at sign-up. User IDs are pseudonymous (3 to 20 letters, digits, `_` or `-`).
- Raw palm images are processed in memory and never stored. Only a feature template is saved, encrypted with Fernet.
- Passwords are hashed with PBKDF2-HMAC-SHA256 and a random salt. Secrets are read only from environment variables or `.env`.
- The authentication log records attempt ID, user ID, time, score, outcome and duration, and no images.
- Known limitations: no liveness or anti-spoofing, no login rate limiting, and the sign-in page lists registered non-admin user IDs as a demo convenience. Do not expose this app to the public internet as it stands.
- The interface loads its fonts from Google Fonts. Offline, the browser falls back to system fonts.

## Limitations

- Segmentation relies on skin colour (the Cr channel). Backgrounds close to skin colour, such as wood, can break it.
- Results were measured on synthetic hands only.
- Thumb-side detection can be wrong on some real photos, and an unusual hand pose can be rejected as "not an open hand".
- Palmistry output is entertainment, not advice.

## Credits and acknowledgements

- Built for the NIBM KIC *Digital Image Processing* module (in-class assessments 01 and 02) as a group project.
- Libraries: OpenCV, NumPy, scikit-image, scikit-learn, pandas, Streamlit, Plotly, Pillow, cryptography, python-dotenv and the Google Gemini API (`google-genai`).
- Palmistry knowledge is summarised from traditional sources, including Cheiro (William John Warner), *Cheiro's Language of the Hand* (1897, public domain), and rewritten in the project team's own words.
- AI-assisted coding tools were used during development, as permitted by the module lecturer.
