# Cedarwharf Construction

One-page Reflex demo for a Seattle general contractor, set in a purple, black, and white editorial layout. The business name, phone, email, projects, and reviews are placeholders. The quote form stays on the page: submitting it shows a confirmation and does not email or store anything.

## Local setup

Python 3.12 or newer (3.14 works). No Docker.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
reflex run
```

Open http://localhost:3000.

## GitHub Pages

Pushing `main` runs `.github/workflows/pages.yml`, which exports a static site with `REFLEX_FRONTEND_PATH=/Plato12` and deploys it to https://gooberin95.github.io/Plato12/.

The workflow's configure step turns GitHub Pages on and selects **GitHub Actions** as the source when Pages is still off. If Pages is already set to deploy from a branch, switch the source to GitHub Actions under Settings → Pages before that deploy can publish.

To preview the static build locally:

```bash
REFLEX_FRONTEND_PATH=/Plato12 reflex export --env prod --frontend-only --no-zip
python3 -m http.server --directory .web/build/client 8080
```

Open http://localhost:8080/Plato12/. That build has no Python backend. The menu, gallery, and quote confirmation run in the browser. `reflex run` still uses the backend on `/`.

## Edit the words

Name, phone, email, services, projects, reviews, and the Previous Work photo list live in `cedarwharf/copy.py`.

The job-site photo is `assets/background.webp`. It sits on a `position: fixed` layer (not `background-attachment: fixed`) so it stays still while the page scrolls, including on iOS Safari. A purple-black overlay tints it to the palette.

## Previous Work photos

The gallery images are free-license stock (commercial use, attribution not required) used as stand-ins. Replace the files in `assets/gallery/` and the captions in `GALLERY` inside `cedarwharf/copy.py`.

- Kitchen remodel: https://www.pexels.com/photo/1080721/ (Pexels License)
- Bath remodel: https://unsplash.com/photos/1584622650111-993a426fbf0a (Unsplash License)
- Framing: https://www.pexels.com/photo/534220/ (Pexels License)
- Interior remodel: https://www.pexels.com/photo/3990359/ (Pexels License)
- Whole-home remodel: https://www.pexels.com/photo/1571460/ (Pexels License)
- New construction: https://www.pexels.com/photo/106399/ (Pexels License)
- Exterior: https://unsplash.com/photos/1600047509358-9dc75507daeb (Unsplash License)
- Commercial interior: https://unsplash.com/photos/1497366216548-37526070297c (Unsplash License)
- Addition: https://unsplash.com/photos/1600585153490-76fb20a32601 (Unsplash License)
