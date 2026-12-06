# make_figs.py (BUILD-quark-attributes, 6 December 2026): writes parts\fig_lattice.html (Picture 4) and parts\fig_spin.html (Picture 5): generated SVG
import os
ART = r"TR\docs\quark-attributes"
cx, cy, s = 300, 200, 50
out = []
out.append('<figure class="fig" id="fig4">')
out.append('<svg viewBox="0 0 860 400" role="img" aria-labelledby="fig4t fig4d">')
out.append('<title id="fig4t">Picture 4. The lattice of net numbers of shares, with the wholes marked</title>')
out.append('<desc id="fig4d">Points (u, d) for net numbers of shares of the two light types. The points with u + d divisible by three are drawn larger and in the accent colour: there the charge and the baryon number are whole. The proton, the neutron and the two charged pions are marked on them.</desc>')
out.append('<g>')
for k in range(-3, 4):
    x = cx + k * s
    y = cy - k * s
    out.append('<path class="sv-grid" d="M%d %dV%d"/>' % (x, cy - 3 * s - 10, cy + 3 * s + 10))
    out.append('<path class="sv-grid" d="M%d %dH%d"/>' % (cx - 3 * s - 10, y, cx + 3 * s + 10))
out.append('<path class="sv-axis" d="M%d %dH%d"/>' % (cx - 3 * s - 20, cy, cx + 3 * s + 30))
out.append('<path class="sv-axis" d="M%d %dV%d"/>' % (cx, cy + 3 * s + 20, cy - 3 * s - 30))
out.append('<text class="sv-txt sv-b" x="%d" y="%d">u</text>' % (cx + 3 * s + 36, cy + 5))
out.append('<text class="sv-txt sv-b" x="%d" y="%d">d</text>' % (cx - 4, cy - 3 * s - 36))
for k in (-3, -2, -1, 1, 2, 3):
    out.append('<text class="sv-txt sv-mut" x="%d" y="%d">%s</text>' % (cx + k * s - 6, cy + 18, ("−%d" % -k) if k < 0 else k))
    out.append('<text class="sv-txt sv-mut" x="%d" y="%d">%s</text>' % (cx - 24, cy - k * s + 5, ("−%d" % -k) if k < 0 else k))
for u in range(-3, 4):
    for d in range(-3, 4):
        x, y = cx + u * s, cy - d * s
        if (u + d) % 3 == 0:
            out.append('<circle class="sv-pt3" cx="%d" cy="%d" r="7"/>' % (x, y))
        else:
            out.append('<circle class="sv-pt" cx="%d" cy="%d" r="4"/>' % (x, y))
named = [(2, 1, "p"), (1, 2, "n"), (1, -1, "π⁺"), (-1, 1, "π⁻")]
for u, d, lab in named:
    x, y = cx + u * s, cy - d * s
    out.append('<circle class="sv-named" cx="%d" cy="%d" r="9"/>' % (x, y))
    out.append('<text class="sv-txt sv-b" x="%d" y="%d">%s</text>' % (x + 12, y - 10, lab))
lx = 560
out.append('<circle class="sv-pt3" cx="%d" cy="70" r="7"/><text class="sv-txt" x="%d" y="75">3 divides u + d: Q and B whole</text>' % (lx, lx + 16))
out.append('<circle class="sv-pt" cx="%d" cy="100" r="4"/><text class="sv-txt" x="%d" y="105">otherwise: neither whole</text>' % (lx, lx + 16))
out.append('<circle class="sv-named" cx="%d" cy="130" r="9"/><text class="sv-txt" x="%d" y="135">the Color page\'s rows (CC-E05)</text>' % (lx, lx + 16))
out.append('<text class="sv-txt sv-mut" x="%d" y="175">3Q = 2u − d,  3B = u + d</text>' % lx)
out.append('<text class="sv-txt sv-mut" x="%d" y="197">(OPL-0107, UNTRACED; SIGNED-B, IMPORT)</text>' % lx)
out.append('<text class="sv-txt sv-mut" x="%d" y="230">u, d: net numbers of shares,</text>' % lx)
out.append('<text class="sv-txt sv-mut" x="%d" y="250">a reversed share enters with a minus sign</text>' % lx)
out.append('</g></svg>')
out.append('<figcaption><b>Picture 4.</b> The net numbers of shares (u, d) of the two light types. Where 3 divides u + d (large points) the charge Q = (2u − d)/3 and the baryon number B = (u + d)/3 are both whole; elsewhere neither is ({{L:net_count_integrality}}). The proton (2, 1), the neutron (1, 2) and the charged pions (1, −1), (−1, 1) are the Color page\'s table (§13, CC-E05). The window shown is a drawing; the statement holds for every signed integer u, d. The picture adds no claim.</figcaption>')
out.append('</figure>')
with open(os.path.join(ART, "parts", "fig_lattice.html"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(out) + "\n")

# Picture 5: the two images of whole J
o = []
o.append('<figure class="fig" id="fig5">')
o.append('<svg viewBox="0 0 860 260" role="img" aria-labelledby="fig5t fig5d">')
o.append('<title id="fig5t">Picture 5. The spins a whole of shares can have, under the two readings of a part</title>')
o.append('<desc id="fig5d">Rows of points along the axis of twice the whole spin. Under SHARES every non-negative integer value of twice the spin is reached, for any positive number of shares. Under TAG-SUM with parts of degree one, the sum carries degree one only; census rows with an observed whole spin outside that image are marked.</desc>')
o.append('<g>')
x0, dx = 250, 70
for row, (y, lab1, lab2) in enumerate([(70, "SHARES", "any n ≥ 1 shares of one whole"), (170, "TAG-SUM", "parts of degree one, summed")]):
    o.append('<text class="sv-txt sv-b" x="20" y="%d">%s</text>' % (y - 4, lab1))
    o.append('<text class="sv-txt sv-mut" x="20" y="%d">%s</text>' % (y + 16, lab2))
    o.append('<path class="sv-axis" d="M%d %dH%d"/>' % (x0 - 20, y, x0 + 8 * dx + 10))
    for t in range(0, 9):
        x = x0 + t * dx
        filled = (row == 0) or (t == 1)
        o.append('<circle class="%s" cx="%d" cy="%d" r="%d"/>' % ("sv-pt3" if filled else "sv-pt", x, y, 8 if filled else 4))
        o.append('<text class="sv-txt sv-mut" x="%d" y="%d">%d</text>' % (x - 4, y + 26, t))
o.append('<text class="sv-txt" x="%d" y="122">2j, twice the whole spin; the image goes on without end</text>' % x0)
o.append('<text class="sv-txt" x="%d" y="225">census, edition 3: rows with an observed whole J outside the</text>' % x0)
o.append('<text class="sv-txt" x="%d" y="245">degree-one image, inside SHARES\'s image (3.6)</text>' % x0)
o.append('</g></svg>')
o.append('<figcaption><b>Picture 5.</b> The image of the whole spin j. Under SHARES (UNTRACED, on the author\'s hint), a whole of any positive number of shares, each pure in the whole\'s sector, exists exactly at every j ≥ 0 with 2j whole ({{L:shares_image_iff}}). Under TAG-SUM (IMPORT), parts that all carry degree one sum to nothing of any other degree ({{L:tagsum_no_other_degree}}). The numbers of census rows are in 3.6. The picture adds no claim.</figcaption>')
o.append('</figure>')
with open(os.path.join(ART, "parts", "fig_spin.html"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(o) + "\n")
print("ok")
