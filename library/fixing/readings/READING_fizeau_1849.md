# Reading: Fizeau 1849, the toothed wheel

18 December 2026 (fetches 19 December 2026 UTC). One reader (Claude), one source. Brief: `fixing\BRIEF_source_reading.md`. Inventory row: O-150 (`OBSERVATIONS_ON_FILE_v0.1.md`, section 1H).

## The source

- H. Fizeau, "Sur une expérience relative à la vitesse de propagation de la lumière", Comptes rendus hebdomadaires des séances de l'Académie des sciences, tome 29 (juillet-décembre 1849), pp. 90-92; erratum p. 132. The Académie's own cover sheet: "Note de H. Fizeau. C.R. T.29 (1849) 90-92 et 132". The volume's index prints the title as "Note sur une expérience ...".
- No DOI (1849).

## How read

- **Read in full: pp. 90-92 from the page images**, and the p. 132 erratum from the OCR text only.
- Files (all in `readings\source_fizeau_1849_untrusted\`):
  - `CR1849_p90.pdf`: from `https://www.academie-sciences.fr/pdf/dossiers/Fizeau/Fizeau_pdf/CR1849_p90.pdf`, 2026-12-19T03:56:04Z, HTTP 200, 5 pages, sha256 `95707e6da1267f886ac2f9f2b22268ab55fce1d47a2b786f5108881e6475c5ee`. Its text layer holds the cover sheet only (`derived_pdftotext_layout.txt`). The page scans could not be turned into pictures here, so I did not read this copy's pages.
  - `ia_comptesrendusheb29acad_djvu.txt`: the Internet Archive's OCR text of the whole volume 29 (item `comptesrendusheb29acad`, "1849 (July - Dec.)", contributed by the Natural History Museum Library, London; "Public domain. The BHL considers that this work is no longer under copyright protection."). From `https://archive.org/download/comptesrendusheb29acad/comptesrendusheb29acad_djvu.txt`, 2026-12-19T04:22:07Z, sha256 `8ecbab9a437a4bf43461e30af1417e6cec996835ca30c8e40bb9099963eb81cc`. The note stands at lines 4800-4886, the erratum at lines 8174-8177. The OCR garbles the fractions ("-^oôô", "TôoTô et iowo") and one digit ("3i" for 31). So **every number below was checked on the page images**, not taken from the OCR.
  - Page images of the same item, from `https://archive.org/download/comptesrendusheb29acad/page/n99.jpg`, `n100.jpg`, `n101.jpg` (printed pp. 90, 91, 92), 2026-12-19T04:22:58Z. sha256: n99 `7304e5a55c17ded64b8889f91f9df63a0176558cf1b09e47f91c1614d4334566`, n100 `7b70bfd2c86c2ac764e596f1549363a575862d596c0e62b830c487b2da9b04d5`, n101 `41a71f69d139323b76c494cf194b8cdd7f4afb1c6c632bd733f93f34c8831977`. Each page is legible at every digit.
  - `ia_metadata_comptesrendusheb29acad.json` (sha256 `ad06348f8fe065629d82036696672dc688a22b9f79fc6d2490d1209228d11eaf`) and `ia_page_numbers.json`.

## What was done (the note's own words, with my translation)

- The principle (p. 90): « Lorsqu'un disque tourne dans son plan autour du centre de figure avec une grande rapidité, on peut considérer le temps employé par un point de la circonférence pour parcourir un espace angulaire très-petit, 1/1000 de la circonférence, par exemple. » (When a disk turns very fast in its plane about its centre, one can consider the time a point of the circumference takes to cover a very small angle, 1/1000 of the circumference, for example.)
- p. 91: « pour dix et cent tours par seconde, il est seulement de 1/10000 et 1/100000 de seconde » (for ten and a hundred turns per second it is only 1/10000 and 1/100000 of a second); a disk cut « à la manière des roues dentées, en intervalles égaux alternativement vides et pleins » (like a toothed wheel, into equal intervals alternately open and solid) gives the same small fractions for each interval passing one point.
- p. 91: « Pendant des temps aussi courts la lumière parcourt des espaces assez limités, 31 kilomètres pour la première fraction, 3 kilomètres pour la seconde. » (In such short times light covers rather limited distances, 31 kilometres for the first fraction, 3 kilometres for the second.)
- p. 91: if the ray, after passing, is reflected by a mirror back to the disk at the same point, « la vitesse de propagation de la lumière pourra intervenir de telle sorte, que le rayon *traversera* ou *sera intercepté* suivant la vitesse du disque et la distance à laquelle aura lieu la réflexion. » (the speed of light can come in such that the ray *will pass* or *will be intercepted* according to the speed of the disk and the distance at which the reflection takes place.)
- The optics (p. 91): two telescopes pointed at each other; a mirror at the focus of one; in the other, between focus and eyepiece, « une glace transparente inclinée sur l'axe de 45 degrés » (a transparent plate inclined at 45 degrees to the axis) sends in light from a lamp or the Sun. « avec des lunettes de 6 centimètres d'ouverture, la distance peut être de 8 kilomètres sans que la lumière soit trop affaiblie. On voit alors *un point lumineux* semblable à une étoile, et formé par de la lumière qui est partie de ce point, a traversé un espace de 16 kilomètres, puis est revenue passer exactement par le même point avant de parvenir à l'œil. » (with telescopes of 6 centimetres aperture the distance can be 8 kilometres without the light being too weakened. One then sees *a point of light* like a star, formed by light that left this point, crossed a space of 16 kilometres, and came back through exactly the same point before reaching the eye.) The teeth of the turning disk pass through this point (pp. 91-92).
- The site and wheel (p. 92): « La première lunette était placée dans le belvédère d'une maison située à Suresnes, la seconde sur la hauteur de Montmartre, à une distance approximative de 8633 mètres. » « Le disque portant sept cent vingt dents était monté sur un rouage mû par des poids et construit par M. Froment; un compteur permettait de mesurer la vitesse de rotation. La lumière était empruntée à une lampe disposée de manière à offrir une source de lumière très-vive. » (The first telescope was in the belvedere of a house at Suresnes, the second on the height of Montmartre, at an approximate distance of 8633 metres. The disk carrying seven hundred and twenty teeth was mounted on a gear train driven by "des poids" [hanging masses] and built by M. Froment; "un compteur" [a revolution indicator] allowed the speed of rotation to be measured. The light came from a lamp arranged to give a very bright source.)

## What an instrument registered (RAW)

All from the page images. Every number as printed.

| Reading | As printed (French) | Translation | Place |
|---|---|---|---|
| Rotation at the first extinction | « la première éclipse se produit vers 12,6 tours par seconde » | the first eclipse occurs at about 12.6 turns per second | p. 92, lines 3-4 |
| Later extinctions and returns | « Pour une vitesse double, le point brille de nouveau; pour une vitesse triple, il se produit une deuxième éclipse; pour une vitesse quadruple, le point brille de nouveau, et ainsi de suite. » | at double speed the point shines again; at triple speed a second eclipse; at quadruple speed it shines again, and so on | p. 92, lines 4-6 |
| What the eye saw | « le point lumineux brille avec éclat ou s'éclipse totalement » | the point of light shines brightly or is totally eclipsed | p. 92, lines 1-2 |
| Number of teeth | « sept cent vingt dents » | seven hundred and twenty teeth | p. 92 |
| Distance | « à une distance approximative de 8633 mètres » | at an approximate distance of 8633 metres | p. 92 |
| Number of observations | « vingt-huit observations » | twenty-eight observations | p. 92 |
| Aperture; trial distance | « 6 centimètres d'ouverture »; « 8 kilomètres »; « un espace de 16 kilomètres » | 6 cm aperture; 8 km; a path of 16 km | p. 91 |

The 12,6 is printed with « vers » (about) and the 8633 with « approximative ». No uncertainty is printed for either. The individual twenty-eight readings are not printed.

## What came through a model

| Number | As printed | The model, in the note's words | Place |
|---|---|---|---|
| The speed of light | « La moyenne déduite des vingt-huit observations qui ont pu être faites jusqu'ici donne, pour cette valeur, 70948 lieues de 25 au degré. » (The mean deduced from the twenty-eight observations made so far gives, for this value, 70948 leagues of 25 to the degree.) | The principle of p. 91 quoted above: the ray « *traversera* ou *sera intercepté* suivant la vitesse du disque et la distance ». No equation is printed; the reduction from turns per second, number of teeth and distance to 70948 is not shown. | p. 92 |
| 31 km and 3 km | « 31 kilomètres pour la première fraction, 3 kilomètres pour la seconde » | an illustration: light's path in 1/10000 s and 1/100000 s, at a speed the note does not state | p. 91 |
| Agreement | « une valeur de la vitesse de la lumière peu différente de celle qui est admise par les astronomes » (a value little different from the one accepted by astronomers) | the astronomers' value is not printed | p. 92 |

Two things about 70948 as printed: no unit of time follows it (the words « par seconde » are not printed after it), and the length of the « lieue de 25 au degré » in metres is not given in the note.

## The numbers the map asks about

The map (COL-006 block and "Sources to read", `FIXING_MAP_v0.1.md` l.1131, l.1377) does not name Fizeau. The inventory row O-150 asks for "the wheel's speed at extinction and the round-trip path length":
- Wheel's speed at the first extinction: « vers 12,6 tours par seconde », RAW (approximate, as printed).
- Path: « une distance approximative de 8633 mètres » between the telescopes, RAW (one way; no method of measuring it is given). The round trip for this site is not printed as a number; « 16 kilomètres » is printed for the 8 km trial arrangement of p. 91.
- Teeth: 720, RAW (apparatus).
- Speed of light: « 70948 lieues de 25 au degré », THROUGH A MODEL (the toothed-wheel principle, reduction not printed).

## What is independent of what

There is one set of readings (twenty-eight observations with one wheel over one path). The 70948 and the qualitative double, triple and quadruple speeds come from the same apparatus and path, so one cannot test the other independently. The astronomers' value is named and not printed.

## What the note does not say

- The twenty-eight individual readings, their spread, or any uncertainty.
- How the « compteur » read the rotation, or how the 8633 metres were found.
- The equation from 12,6 turns per second, 720 teeth and 8633 metres to 70948.
- The metre value of a « lieue de 25 au degré », and the unit of time of 70948.
- The medium of the path or any correction for it; the note names none.
- The detailed « Mémoire » promised at the end (p. 92: « J'aurai l'honneur de soumettre au jugement de l'Académie un Mémoire détaillé ») is not this note.

## Answers to the questions of the task

1. **What did the instrument register?** The eye saw the point of light go out at « vers 12,6 tours par seconde » of a wheel of « sept cent vingt dents », with the telescopes « à une distance approximative de 8633 mètres » (p. 92). It shone again at double speed, went out again at triple, shone at quadruple. Twenty-eight observations were made; their values are not printed.
2. **What does the note conclude, and by which steps?** « Ces premiers essais fournissent une valeur de la vitesse de la lumière peu différente de celle qui est admise par les astronomes », the mean of twenty-eight observations giving « 70948 lieues de 25 au degré » (p. 92). Measured: the rotation at extinction, the number of teeth, the distance. Taken from a principle stated in words (p. 91): passage or interception « suivant la vitesse du disque et la distance ». The arithmetic is not printed.
3. **RAW and THROUGH A MODEL.** RAW: 12,6 turns per second (approximate), 720 teeth, 8633 m (approximate), 28 observations, the alternation of eclipse and return at multiples of the speed. THROUGH A MODEL: 70948 lieues de 25 au degré, and the illustrative 31 km and 3 km.
4. **What the note does not show that the row says or implies.** Row O-150: "Fizeau 1849, the wheel's speed at extinction and the round-trip path length" | "no number on file" | "NOT STATED". The note gives the extinction speed only as « vers 12,6 tours par seconde », a single approximate figure and not a reading per observation, and the path only as the one-way « distance approximative de 8633 mètres ». It prints no round-trip length for this site. The row's "NOT STATED" for the model can now be filled from the note: the result passes through the toothed-wheel principle of p. 91, with the reduction not printed. "No number on file" no longer holds: the numbers above are on file now.

## Not read

- The p. 132 erratum was read from the OCR text only (lines 8174-8177 of the OCR file), not from its page image. It adds the names of the commission: « MM. Biot, Arago, Pouillet, Regnault. » It carries no measurement.
- The Académie PDF's page scans (no text layer; no way to make pictures of them here). The same pages were read in the Internet Archive images.
- The detailed memoir that Fizeau promises; not looked for.
