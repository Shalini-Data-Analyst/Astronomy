# Astronomy Django Mini Project

Monochrome, animated astronomy exploration site built using Django.

## Design update (modernized)
Same black / white / silver theme and the same content, with a refreshed look:
- Floating glass navigation pill, glass cards with mouse-follow spotlight and glowing borders, tilt on hover
- Metallic shimmer on headings and the brand, glowing buttons with a gleam sweep, animated scroll-progress bar
- Animated canvas starfield (twinkling, parallax, shooting stars) with drifting nebula glow
- 3D-shaded CSS planets, moons, stars, galaxies, nebulae, comets and asteroids that rotate, glow and float
- Hero with spinning Earth, orbiting Moon and satellites, mouse-parallax tilt, planet-name ticker and animated counter
- Staggered scroll reveals; fully responsive; respects `prefers-reduced-motion`

Only `static/core/style.css`, `static/core/main.js` and the HTML templates changed. Models, views, URLs and data are untouched.

## Windows setup
1. Extract the ZIP and open the `Astronomy` folder in VS Code.
2. In terminal, run:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Run database migrations:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Populate the catalog:
   ```
   python manage.py seed_astronomy
   ```
5. Create admin user:
   ```
   python manage.py createsuperuser
   ```
6. Start server:
   ```
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/

## Routes
- Homepage: `/`
- Catalog: `/catalog/`
- Signup: `/accounts/signup/`
- Login: `/accounts/login/`
- Profile: `/profile/`
- Admin: `/admin/`

## Notes
- Sample catalog contains around 40 illustrative astronomy records. Scientific values are approximations and should be verified for academic use.
- Planet art is generated with CSS in this starter bundle; the pages are structured to support actual media URLs. This bundle intentionally avoids embedding huge video files.
- Profile image validation restricts images to JPG/PNG/WEBP and 2 MB in the form; install Pillow for image processing.
- Sign out is POST-based for Django's modern LogoutView.
