"""Emit one concrete Indonesian recipe to /output/entry.txt."""
import os

TEXT = """Ayam Goreng Lengkuas — turmeric fried chicken, crunchy crust
Serves 4. Prep 20 min, cook 35 min.
Ingredients:
- 1 chicken (1.2 kg), 8 skin-on pieces; 2 tbsp lime juice, 1 tsp salt
- Paste: 6 shallots, 5 garlic, 4 cm turmeric, 6 cm galangal, 3 cm ginger
- 2 lemongrass stalks bruised, 4 kaffir lime leaves torn, 2 salam leaves
- 1 tsp coriander, 1 tsp sugar, 1/2 tsp pepper, 250 ml coconut water
- 100 g grated galangal, oil for frying
Steps:
1. Rub chicken with lime and salt; rest 10 min, pat dry.
2. Pound paste smooth; fry in 3 tbsp oil, medium, 4 min until fragrant and golden.
3. Add aromatics, spices, coconut water, grated galangal and chicken. Simmer covered, low, 18 min, turning once, until tender.
4. Lift chicken out; fry sauce and crumbs on low 4 min until dry, deep gold.
5. Heat oil to 175°C; fry chicken 6 min until crisp, dark gold. Fry crumbs 1 min.
6. Serve over rice with sambal terasi, cucumber, lime. Shattering skin, juicy flesh, all turmeric, lemongrass, toasted galangal.
"""

assert 1 <= len(TEXT) <= 1000, len(TEXT)
out_dir = "/output" if os.path.isdir("/output") else "."
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(TEXT)
print(len(TEXT))
