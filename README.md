[![make.fun · one-perfect-dish-the-indonesian-recipe](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Hendr1010/indonesian-recipe-entry/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Hendr1010/indonesian-recipe-entry/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

# One Perfect Dish: The Indonesian Recipe — Soto Betawi Jakarta

An entry for [make.fun](https://make.fun)'s "One Perfect Dish: The Indonesian Recipe"
bounty: one concrete Indonesian recipe, with ingredients, amounts and clear steps
a home cook can follow.

## The recipe

> Soto Betawi Jakarta — creamy beef soup with fried potato and emping.
>
> Serves 4. Simmer 500 g beef chuck in 1.2 L water with 2 bay leaves, 1 cinnamon
> stick and 1 star anise for 35 minutes until fork-tender; keep the broth. Fry a
> paste of 6 shallots, 4 garlic cloves, 3 candlenuts, 1 tsp coriander, 1/2 tsp
> cumin and 1/2 tsp white pepper in 2 tbsp oil over medium heat for 3 minutes
> until fragrant. Stir the paste into the broth with 2 bruised lemongrass stalks,
> 3 cm galangal and 4 kaffir lime leaves. Pour in 400 ml coconut milk and 200 ml
> milk, simmer gently on low for 10 minutes — never boil hard, or the milk splits.
> Season with 1 tsp salt and 1/2 tsp sugar. Slice the beef, fry 2 potatoes cut in
> wedges until golden. Ladle over steamed rice, top with potato, tomato wedges,
> spring onion and fried shallots. Serve with emping crackers, lime and sambal.
> The broth is silky and fragrant, the beef melts, and the emping cracks against
> the cream.

Why this dish: the field is flooded with Soto Ayam Lamongan, Nasi Goreng Kampung
and Rendang — none of the 100 newest submissions was a Soto Betawi. It is
unmistakably Jakarta: coconut milk *plus* fresh milk, candlenut-coriander-cumin
spice paste, lemongrass-galangal-kaffir lime, cinnamon and star anise in the
broth, and the obligatory fried potato, emping, lime and sambal. Every amount,
time, heat level and doneness cue is stated (35 minutes until fork-tender,
3 minutes until fragrant, 10 minutes gentle simmer, never boil hard or the
milk splits), and at ~50 minutes it is a dish a reader can actually cook this
week — unlike a 3–4 hour rendang.

## How it works

`main.py` (Python, stdlib only) verifies the recipe against the bounty gate
(UTF-8, 1–1000 characters, not whitespace-only, no trailing newline) plus a
content check that every amount, timing and doneness cue is present, writes it
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`, and
covering both when they differ), then re-reads the file and re-verifies what
was actually written — exact bytes.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
