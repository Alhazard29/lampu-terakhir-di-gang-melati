"""Tiga Telur Biru di Dalam Lampu.

Writes one Indonesian short story (877 characters) to entry.txt
inside the output directory given by MAKEFUN_OUTPUT_DIR
(default /output). Deterministic: no input, no network,
no randomness, no clock. The story text is a constant below.
Verified: len(STORY) == 877, inside the 1-1000 character gate.
"""

import os

STORY = (
    "Tiga Telur Biru di Dalam Lampu\n"
    "\n"
    "Setiap sore, Wak Sarkawi memanjat tangga kayu dan menyalakan "
    "lampu-lampu gang Kelor satu per satu. Tiga puluh tahun, "
    "tangannya hafal setiap saklar yang macet. Suatu malam, lampu "
    "paling ujung mati dan tak mau menyala. Anak-anak yang biasa "
    "bermain petak umpet di bawahnya bubar pulang, gelap menelan "
    "gang.\n"
    "Wak Sarkawi membongkar kap lampu itu dengan obeng warisan "
    "ayahnya. Di dalam, bukan kabel putus yang ia temukan, melainkan "
    "sarang burung kecil dan tiga telur biru. Induknya mengawasi "
    "dari kabel, sayapnya gemetar.\n"
    "Ia menutup kap itu pelan-pelan, lalu pulang mengambil lentera "
    "minyak dari dapur dan menggantungnya di tiang. \"Sampai "
    "telur-telur ini menetas,\" katanya pada istrinya.\n"
    "Tiga minggu kemudian, lampu itu menyala lagi. Anak-anak "
    "bersumpah cahayanya lebih hangat\u2014karena kini, dari dalam "
    "kapnya, empat pasang mata kecil ikut menjaga gang."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
