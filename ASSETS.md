# Images to make in GPT

Save each one at the path shown, inside this repo. All PNG.
Ask for a **transparent background** on every icon and on the dividers.

Shared style line — paste it at the end of every prompt so everything matches:

> 16-bit pixel art, crisp hard pixel edges, no anti-aliasing, no blur, limited palette of deep navy, night purple, sakura pink, warm lantern orange and teal, cozy lo-fi mood.

| File | Size | Prompt |
|---|---|---|
| `assets/banner.png` | 1600×400 (wide 4:1) | A wide night scene: on the left a cozy wooden study cabin with glowing windows, bookshelves and a laptop on a desk, framed by pink cherry blossom trees and hanging lanterns; a stone lantern by a calm lake in the middle; a waterfall and mossy cliffs on the right; a crescent moon and stars in a dark blue sky. Leave the upper right area of the sky empty for text. Then add the text "Hi, I'm Barry Hua" in large cream pixel font, and under it "— Backend Engineering · AI Agents —" in smaller lavender pixel font. |
| `assets/icons/terminal.png` | 64×64 | A pixel icon of a terminal prompt symbol ">_" in purple and white. |
| `assets/icons/cube.png` | 64×64 | A pixel icon of an isometric box / package in light grey. |
| `assets/icons/calendar.png` | 64×64 | A pixel icon of a small calendar page in light grey. |
| `assets/icons/cap.png` | 64×64 | A pixel icon of a graduation cap in white. |
| `assets/icons/books.png` | 64×64 | A pixel icon of a small stack of books in white. |
| `assets/icons/map.png` | 64×64 | A pixel icon of an open folded paper map with a red pin. |
| `assets/icons/fire.png` | 64×64 | A pixel icon of a bright orange and red flame. |
| `assets/icons/wifi.png` | 64×64 | A pixel icon of a green wifi signal symbol. |
| `assets/icons/leaf.png` | 64×64 | A pixel icon of a single green leaf. |
| `assets/divider-cat.png` | 1600×48 (very wide strip) | A thin horizontal lavender line across the whole width, with a small sleeping grey-and-white pixel cat curled up on the line near the right end, tiny "z z" above it, and a few pink cherry petals scattered on the line. Transparent background. |
| `assets/divider.png` | 1600×8 | A thin horizontal lavender line across the whole width. Transparent background. (You can also just crop the line out of the cat divider.) |

## Tips

- GPT often returns a bigger image than you asked for. That's fine for the banner. For icons, any square size works — they are shown at 16–40 px.
- If GPT smooths the pixels, add "nearest-neighbor, no smoothing" to the prompt.
- If the text in the banner comes out misspelled, ask for the banner **without** text and tell Claude — the title can be added on top in code instead.
- After you add or replace any of the 4 project icons (`map`, `fire`, `wifi`, `leaf`), run `python3 scripts/build_cards.py` so they get put into the cards.
