# Карусель «Top-5 free places in Almaty» (зима)

Формат повторяет пост-образец: 6 слайдов 1080×1350, на каждом сетка 2×2 из фото.

- Обложка: заголовок Poppins SemiBold 104px, цвет `#FEF7E4`, слева. Слово `ALMATY` набрано Poppins Bold 196px, цвет `#FFDE59`.
- Слайды 2–6: название места по центру, Poppins SemiBold 86px, цвет `#FEF7E4`, мягкая тёмная тень.
- В `spec.json` у каждого слайда 4 фото: `{"file": "/abs/path.jpg", "pos": "center"}`. Ни одно фото не должно повторяться.

Рендер:

    node render.js spec.json out/

Шрифт Poppins распространяется по лицензии SIL Open Font License (см. `fonts/OFL-LICENSE`).
