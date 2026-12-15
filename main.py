import os

ENTRY = (
    "Paste FACE+STYLE verbatim; vary {slots} only.\n"
    "FACE Mara32: oval face,soft-square jaw; almond hazel eyes 1-width apart; straight "
    "dark low brows,L+2mm; narrow straight nose,upturned "
    "tip; full lower/thin upper lip,scar L mouth; olive skin,pores,moles R-cheek/jaw/neck; "
    "hairline center-part,black wavy jaw-bob.\n"
)
ENTRY += (
    "STYLE+LIGHT: photoreal editorial,85mm,grain texture,no filter; palette teal/ochre/"
"cream only; key softbox L45deg 5600K,teal rim R; low contrast,warm highlights.\n"
    "TEMPLATE:[FACE]+[STYLE],{POSE=3/4,chin level},{WARDROBE=cream knit},"
    "{CAMERA=eye-level close-up},{SCENE=studio} --neg new person,plastic skin,extra "
    "fingers,text\n"
)
ENTRY += (
    "SCENES:1 Studio defaults. 2 Rain cafe:seated+cup,ochre coat,"
    "over-shoulder,rainy window;key L. 3 Night market:walking to cam,teal jacket,"
    "full-body 35mm,stalls;keep 5600K+rim,no neon.\n"
    "CHECK any FAIL=reroll: almond eyes/spacing/scar/moles? 5 unfused fingers? same "
    "person vs ref? key L/rim R? palette only teal/ochre/cream? grain+pores,no waxy "
    "noise? Reuse: swap FACE only.\n"
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
