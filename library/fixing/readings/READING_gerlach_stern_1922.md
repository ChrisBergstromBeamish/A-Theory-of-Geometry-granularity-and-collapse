# Reading: Gerlach and Stern 1922, a ray of silver atoms in an inhomogeneous magnet

18 December 2026 (Pacific). Read and written by Claude (a reader for the lead). A reading at the source for the plan of fixing the three objects (`../README.md`). It reports what the paper says. It does not judge the author's theory and does not compare with it.

## 1. The source

Walther Gerlach (Frankfurt a. M.) and Otto Stern (Rostock), "Der experimentelle Nachweis der Richtungsquantelung im Magnetfeld" [SOURCE TERM] ("The experimental proof of directional quantisation in the magnetic field" [SOURCE TERM]), Zeitschrift für Physik 9, 349 to 352 (1922). "Mit sieben Abbildungen. (Eingegangen am 1. März 1922.)" ("With seven figures. Received 1 March 1922."); signed "Frankfurt a. M. und Rostock i. M., im Februar 1922." DOI 10.1007/BF01326983 (from the publisher's page; the scan prints no DOI).

## 2. How read

- **The publisher.** `https://link.springer.com/article/10.1007/BF01326983`, 19 December 2026 03:54:07 and 04:00:42 GMT: first a 303 to Springer's cookie address, then, followed once, a page that says "This is a preview of subscription content, log in via an institution to check access." That is a request for a login; nothing more was tried there. The page is saved (`springer_article_BF01326983_followed.html`, sha256 `fb0facb291715ebc8659531e29309103c33b6b7c8fcfa4237fca48ebc02c2cae`).
- **The copy read.** The Internet Archive's scan of the whole volume, item `zeitschrift-fuer-physik-a-atoms-and-nuclei_1922_9` ("Zeitschrift für Physik 1922: Vol 9", 426 images; collections "uic", "periodicals"; not marked as restricted). A volume printed in 1922 is in the public domain in the United States. Fetched with plain requests, generic client name, 19 December 2026 04:22:06 to 04:22:10 GMT, from `https://archive.org/download/zeitschrift-fuer-physik-a-atoms-and-nuclei_1922_9/<file>`:
  - `ia_zeitschrift-fuer-physik-a-atoms-and-nuclei_1922_9.pdf`, 22,511,788 bytes, sha256 `9f8e91ab8281000ad4826bd365036ff1c4ea2d4809a548b2b09976b0a3021785`;
  - `ia_..._djvu.txt` (the archive's own text layer), 908,025 bytes, sha256 `d2db698b8f1b78504870fd7bd3d5634eba50592a978517e5b8dbf8c28d5471b0`;
  - `ia_..._page_numbers.json`, sha256 `2209dbbb1f33afbcbbc9b813498a9a4cd56583af0629ee471619285efe5ff9c7`: printed pages 349 to 352 are leaves 357 to 360.
- **What was read:** the whole paper, pages 349 to 352, from the text layer of leaves 356 to 361 (`derived_pdftotext_layout_leaves356-361.txt`, made with `pdftotext -layout`, sha256 `d7cca1385ab0c839f7ab69758440460e18966b195b2f8b03ab051c7ae8a3b7b7`), checked line by line against the archive's `djvu.txt` for every number. Both text layers come from the same scan, so they are not independent checks.
- **What was not seen:** the pages as images. This machine cannot turn PDF pages into pictures. Figures 1 to 5 (the photographs of the deposits, Fig. 2 and Fig. 3; the sketches Fig. 4a, 4b, 4c and Fig. 5) were not seen; only the text that refers to them.
- **Two unreadable characters.** Both text layers give the oven opening as "1mm?" and the first aperture's area as "3.10-?mm2"; the exponent is unreadable. Only for these two, the English translation by Martin Bauer (arXiv:2301.11343v1, "The Stern-Gerlach Experiment, Translation of: ...", fetched from `https://arxiv.org/pdf/2301.11343` at 04:22:47 GMT; `arxiv_2301.11343_translation.pdf`, sha256 `ed0de8ab1e2f04a26218fe0fd9bd56bfa4cd637f9b1ceca788877396ac621e02`) was looked at: it prints "1 mm2" and "3·10-3 mm2". That is the translator's reading, not the scan's. The translation was not otherwise read.
- **Quotations.** German is quoted as the scan prints it, with the umlauts that the text layer drops restored ("Linge" as "Länge", "daB" as "daß", "fiir" as "für") and words split at a line end joined. No number is changed. The translation beside each quotation is mine.

## 3. What was done

- **The ray.** "Der Silberatomstrahl kommt aus einem elektrisch geheizten Öfchen aus Schamotte mit einem Stahleinsatz" ("The ray of silver atoms comes from an electrically heated little oven of fireclay with a steel insert"), with a circular opening of "1mm?" (unreadable; see section 2). The first aperture, "annähernd kreisförmig" ("nearly circular"), "2,5 cm" from the oven opening, has "eine Fläche von 3.10-?mm2" ("an area of 3.10-? mm²", exponent unreadable). "3,3 cm hinter dieser Lochblende passiert der Silberstrahl eine zweite spaltförmige Blende von 0,8 mm Länge und 0,03 bis 0,04 mm Breite" ("3.3 cm behind this hole the silver ray passes a second, slit-shaped aperture of 0.8 mm length and 0.03 to 0.04 mm width"). Both apertures of platinum sheet (p. 349).
- **The magnet.** The slit "liegt unmittelbar über der Schneide S" ("lies directly above the knife edge S") and the ray runs "parallel der 3,5 cm langen Schneide" ("parallel to the knife edge, 3.5 cm long"). "Unmittelbar am Ende der Schneide trifft der Silberatomstrahl auf ein Glasplättchen, auf dem er sich niederschlägt." ("Directly at the end of the knife edge the ray of silver atoms meets a small glass plate, on which it deposits.") (p. 349). Apertures, poles and plate sit rigidly in a brass housing "von 1 cm Wandstärke" ("of 1 cm wall thickness") (p. 350).
- **The vacuum.** "ein Vakuum von etwa 10-5 mm Hg" ("a vacuum of about 10-5 mm Hg"; the text layer shows "10-5", the minus sign readable) (p. 350).
- **The exposure.** "Die „Belichtungszeit" wurde auf acht Stunden ohne Unterbrechung ausgedehnt." ("The 'exposure time' was extended to eight hours without interruption.") The silver deposit was still so thin "daß er ... entwickelt werden mußte" ("that it had to be developed") (p. 350).
- **Who did it.** Footnote 3: the final runs "mußten ... von dem anderen (G.) allein ausgeführt werden" ("had to be carried out by the other (G.) alone") (p. 349).

## 4. What an instrument registered

These are the readings: a developed silver deposit on a glass plate, photographed and measured "im Mikroskop mit Okularmikrometer" ("in the microscope with an ocular micrometer").

1. **Without the magnet (Fig. 2).** "Fig. 2 gibt zunächst eine Aufnahme mit 4½stündiger Bestrahlungszeit ohne Magnetfeld" [SOURCE TERM] ("Fig. 2 first gives a photograph with 4½ hours' exposure without magnetic field" [SOURCE TERM]; the text layer prints "41/,stün-", read as 4½); magnification "ziemlich genau 20fach" ("rather exactly 20-fold"). "Die Ausmessung des Originals im Mikroskop mit Okularmikrometer ergab folgende Dimensionen: Länge 1,1 mm, Breite — an der schmalsten Stelle 0,06 mm, an der breitesten Stelle 0,10 mm." ("Measuring the original in the microscope with an ocular micrometer gave these dimensions: length 1.1 mm, width at the narrowest place 0.06 mm, at the widest place 0.10 mm.") "Man sieht, daß der Spalt nicht ganz genau parallel ist." ("One sees that the slit is not quite exactly parallel.") (p. 350)
2. **With the magnet (Fig. 3).** "Fig. 3 gibt eine Aufnahme bei achtstündiger Belichtungszeit mit Magnetfeld in 20facher Vergrößerung (20 Skt. des Skalenbildes = 1 mm). Es ist dies die am besten gelungene Aufnahme." [SOURCE TERM] ("Fig. 3 gives a photograph at eight hours' exposure with magnetic field [SOURCE TERM], 20-fold magnified (20 divisions of the pictured scale = 1 mm). This is the most successful photograph.") "Zwei andere Aufnahmen ergaben in allen wesentlichen Punkten das gleiche Ergebnis, jedoch nicht mit dieser vollkommenen Symmetrie." ("Two other photographs gave the same result in all essential points, but not with this perfect symmetry.") (p. 351)
3. **The two other runs (Fig. 4a, 4b, sketches).** In 4a the ray ran "absichtlich in etwas größerer Entfernung von der Schneide" ("on purpose somewhat further from the knife edge"). In 4b "war auf derselben Platte ein Niederschlag eines Versuches ohne Feld und mit Feld; der Strahl ging sehr nahe an der Schneide vorbei, war aber in Richtung senkrecht zum Feld um etwa 0,3 mm verschoben (Fig. 4c)" [SOURCE TERM] ("the same plate held a deposit of a run without and with the magnet [SOURCE TERM: "Feld"]; the ray passed very near the knife edge, but was shifted by about 0.3 mm in the direction perpendicular to the 'Feld' [SOURCE TERM] (Fig. 4c)"). These runs "stehen ... der in Fig. 3 wiedergegebenen in nichts nach" ("are in no way inferior to the one shown in Fig. 3") as to clarity and "der vollständigen Aufspaltung" ("the complete splitting") (p. 351).
4. **What the deposits show** (p. 351): "Die Aufnahmen zeigen, daß der Silberatomstrahl im inhomogenen Magnetfeld in der Richtung der Inhomogenität in zwei Strahlen aufgespalten wird, deren einer zum Schneidenpol hingezogen, deren anderer vom Schneidenpol abgestoßen wird." [SOURCE TERM] ("The photographs show that the ray of silver atoms in the inhomogeneous magnetic field [SOURCE TERM] is split, in the direction of the inhomogeneity, into two rays, one drawn toward the knife-edge pole, the other repelled from it.") Then, with the sketch Fig. 5:
   - a) "Die Dimensionen des Originals wurden im Mikroskop bestimmt: Länge l 1,1 mm, Breite a 0,11 mm, Breite b 0,20 mm." ("The dimensions of the original were found in the microscope: length l 1.1 mm, width a 0.11 mm, width b 0.20 mm.") The text layer prints "Länge J" and "Breite 6"; the translation reads "Length", "width a", "width b". What a and b measure is shown only in Fig. 5, which was not seen.
   - b) "Die Aufspaltung des Atomstrahles im Magnetfeld erfolgt in zwei diskrete Strahlen. Es sind keine unabgelenkten Atome nachweisbar." [SOURCE TERM] ("The splitting of the atomic ray in the magnetic field [SOURCE TERM] is into two discrete rays. No undeflected atoms are detectable.")
   - c) (p. 352) "Die Anziehung ist etwas stärker als die Abstoßung." ("The attraction is somewhat stronger than the repulsion.") Near the knife edge the attraction becomes very large, "so daß die zur Schneide zeigende scharf zugespitzte Ausbuchtung entsteht" ("so that the sharply pointed bulge toward the knife edge arises").
   - d) "Die Breite der abgelenkten Streifen ist größer als die Breite des unabgelenkten Bildes." ("The width of the deflected strips is greater than the width of the undeflected image.")
   - e) "unabgelenkte Atome [sind] nicht in merkbarer Menge vorhanden" ("undeflected atoms are not present in a noticeable amount"), because a deposit of undeflected atoms, falling on a small area, would be detected far more sensitively than the deflected ones spread over a wider area.
5. **No number for the separation.** The paper prints no distance between the two deposits, and no deflection. The only numbers of the deposits are those of items 1 and 4a.

## 5. What came through a model

- **No magnetic moment and no force equation.** The paper calculates nothing. It defers the value: a full account will appear in the Annalen der Physik "sobald wir auf Grund genauerer Ausmessungen der Inhomogenität des Magnetfeldes eine quantitative Angabe der Größe des Magnetons machen können" [SOURCE TERM] ("as soon as, from more exact measurement of the inhomogeneity of the magnetic field [SOURCE TERM], we can give a quantitative value of the size of the magneton") (p. 352).
- **Explanations used in words only, with no equation:**
  - the broadening (item 4d): "Der abgelenkte Streifen wird infolge der Geschwindigkeitsverteilung der Silberatome verbreitert." ("The deflected strip is broadened by the velocity distribution of the silver atoms.") The distribution is not measured here.
  - the stronger attraction (item 4c): the attracted atoms come nearer the pole "und damit in Zonen größerer Inhomogenität, so daß die Ablenkung während des Vorbeifliegens immer größer wird" ("and so into zones of greater inhomogeneity, so that the deflection grows as they fly past"). The inhomogeneity is not measured here.
  - the undeflected image "ist einfach das auf das Glasplättchen von der Blende B₁ aus projizierte Bild der Spaltblende B₂" ("is simply the image of the slit B₂ projected onto the plate from the aperture B₁"; subscripts as the translation and the context give them).
- **The conclusion, in the paper's words** (p. 352): "Die Stellung der magnetischen Achse senkrecht zur Feldrichtung scheint somit nicht vorhanden zu sein." [SOURCE TERM] ("The position of the magnetic axis perpendicular to the direction of the 'Feld' [SOURCE TERM] thus seems not to occur.") And: "Wir erblicken in diesen Ergebnissen den direkten experimentellen Nachweis der Richtungsquantelung im Magnetfeld." [SOURCE TERM] ("We see in these results the direct experimental proof of directional quantisation in the magnetic field" [SOURCE TERM].) The opening says the same: "wurde die Richtungsquantelung im Magnetfeld als Tatsache erwiesen" [SOURCE TERM] ("directional quantisation in the magnetic field [SOURCE TERM] was proved as a fact") (p. 349). The step from the deposits to "Richtungsquantelung" rests on the earlier paper that proposed the test (footnote 1: "O. Stern, ZS. f. Phys. 7, 249, 1921"), not read here.

## 6. RAW, and THROUGH A MODEL

| Statement | Which |
|---|---|
| Without the magnet, one deposit: length 1,1 mm, width 0,06 mm to 0,10 mm (microscope, ocular micrometer). | RAW |
| With the magnet, the deposit is split, in the direction of the inhomogeneity, into two separate strips, one toward the knife-edge pole and one away from it. | RAW |
| No deposit is detectable at the place of the undeflected ray. | RAW (a null reading; the paper argues it is the more sensitive test, item 4e) |
| Deposit with the magnet: length l 1,1 mm, width a 0,11 mm, width b 0,20 mm. | RAW (what a and b are is in Fig. 5, not seen) |
| The deflection toward the pole is larger than the one away; a sharp bulge toward the knife edge. | RAW |
| The deflected strips are wider than the undeflected image. | RAW |
| Two further runs gave the same in all essential points (sketched only). | RAW, as the authors describe it |
| The widening comes from the velocity distribution; the larger attraction from the larger inhomogeneity near the edge. | The authors' explanations, in words, not tested here |
| The magnetic axis takes no position perpendicular to the 'Feld' [SOURCE TERM]; "Richtungsquantelung" is proved. | THROUGH A MODEL: the authors' reading of the two deposits through the idea of directional quantisation of a magnetic axis (proposed in Stern 1921, not read) |
| A value of the magnetic moment. | NOT IN THE PAPER (deferred) |

## 7. What is separate from what

Fig. 3 is one run. Fig. 4a and 4b are two further runs, given as sketches only; 4b holds a run without and a run with the magnet on one plate. No number is given for 4a or 4b. The paper rests its conclusion on all three together.

## 8. What the paper does not say

- **No value of a spin, of a magnetic moment, of an angular momentum, or of a number of orientations as such.** The words "Spin" and "Drehimpuls" (angular momentum) do not stand in the paper. It says "zwei diskrete Strahlen" ("two discrete rays") and "Richtungsquantelung" ("directional quantisation").
- **No separation of the two deposits as a number,** and no deflection.
- **No measured inhomogeneity of the magnet, no temperature of the oven, no velocity of the atoms.**
- **No state of the silver atoms** beyond "das normale Silberatom" ("the normal silver atom"), quoted from the second communication (p. 349).

**Our inventory beside the paper.** No row of `../OBSERVATIONS_ON_FILE_v0.1.md` names this paper. The nearest is O-024 (Phipps and Taylor, hydrogen), whose premise reads "a magnetic moment in an inhomogeneous magnetic field (space quantisation into 2J+1 beams)" [SOURCE TERM: the census's word]. Beside it:

| The row's premise | This paper |
|---|---|
| "space quantisation into 2J+1 beams" | Two discrete deposits and none at the undeflected place. The paper names no J and no rule that relates the number of deposits to anything; it says only that the magnetic axis takes no perpendicular position. |
| "a magnetic moment" | The paper gives no value; the second communication (cited, not read) had shown "daß das normale Silberatom ein magnetisches Moment hat" ("that the normal silver atom has a magnetic moment"). |

## 9. Not read

The figures as images (Figs. 1 to 5); the two earlier communications it cites (Stern, ZS. f. Phys. 7, 249, 1921; Gerlach and Stern, ebenda 8, 110, 1921); the next paper in the volume, "Das magnetische Moment des Silberatoms" (p. 353 onward; its first page is in the extracted leaves but was not read as a source); the rest of the volume; the arXiv translation beyond the two characters of section 2; the Springer page beyond its access notice.
