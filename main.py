import os

LINES = [
    "LOCK: paste FACE/STYLE/LIGHT verbatim; [slots] only.",
    "FACE Tova Lind,34: long oval,cheekbones,wide-set brown almond eyes(one "
    "eye apart),straight low brows,narrow bridge,small upturned nose,full lower "
    "lip,mole below left eye,olive porous skin,centre-part chin-length black bob.",
    "STYLE/LIGHT: matte gouache,brush grain,navy/ochre/brick/cream,teal accent; "
    "soft window key left 45°,3200K,teal rim right,deep soft shadows,no flash.",
    "TEMPLATE: FACE+STYLE+LIGHT+[SCENE=rainy tram][POSE=3/4,chin level]"
    "[WARDROBE=ochre trench][CAMERA=50mm waist-up][PROP=map];no text/extra people.",
    "SCENES same Tova+locks: 1 rainy tram,map; 2 night bakery,brick sweater,bread,"
    "close 3/4; 3 dawn rooftop,navy shirt,herbs,wide—all oval face,eye spacing,low "
    "brows,left mole,black bob,warm-left/teal rim.",
    "CHECK fail=regenerate: likeness drift—eyes/brows/nose/lip/mole/hairline/age "
    "exact; light mismatch—brightest left,shadows right,warm/cool split; palette "
    "creep—listed colours+tiny teal,no purple/pink/gloss; matched eyes,5 fingers.",
]
TEXT = "\n".join(LINES)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
