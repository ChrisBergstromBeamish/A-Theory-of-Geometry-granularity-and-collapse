# Not obtained: two of the four speed-of-light sources

18 December 2026 (fetches 19 December 2026 UTC). One reader (Claude). Every request was a plain public fetch with a generic client name ("Mozilla/5.0 (compatible; generic-reader/1.0)"). I stopped at the first challenge for each source, as the brief requires. Of the four sources, Fizeau 1849 and Evenson 1972 were obtained and read in full (`READING_fizeau_1849.md`, `READING_evenson_1972.md`). These two were not.

## Bertozzi 1964 (inventory O-151)

- The source: W. Bertozzi, "Speed and Kinetic Energy of Relativistic Electrons", American Journal of Physics 32, 551 (1964), DOI 10.1119/1.1970770.
- The address tried: `https://doi.org/10.1119/1.1970770`, 2026-12-19T04:26:00Z.
- The answer: HTTP 302 to `https://pubs.aip.org/ajp/article/32/7/551/1047113/Speed-and-Kinetic-Energy-of-Relativistic-Electrons`, which answered **HTTP 403 Forbidden, "Cf-Mitigated: challenge"**, server cloudflare, page title "Just a moment...". I stopped there.
- Kept: `source_bertozzi_1964_untrusted\REFUSED_pubs_aip_org_http403_cf_challenge.html` (sha256 `9105cd1eab4e931b9982b110ab1ca276d9cfa06099299ce8d31c81d1017f84b9`), its headers `doi_10.1119_1.1970770.headers.txt` (sha256 `dd3504771949b7b6fa423377da418e680a2020591edaacceb972f9deb42633cb`), and the fetch time.
- Before that, a search (2026-12-19, about 03:55 UTC) for an open copy found none from the publisher or an open archive. It listed metadata pages (scilit.com), a forum thread, teaching pages and Jefferson Lab's page on the film "The Ultimate Speed". None of these was opened.

## Alväger, Farley, Kjellman and Wallin 1964 (inventory O-153)

- The source: T. Alväger, F. J. M. Farley, J. Kjellman and I. Wallin, "Test of the second postulate of special relativity in the GeV region", Physics Letters 12, 260-262 (1964), DOI 10.1016/0031-9163(64)91095-9 (as the search listed it; not checked at the publisher).
- The address tried: `https://cds.cern.ch/record/932501/export/xm` (CERN's document server; record 932501 was named by a search as this paper's record), 2026-12-19T04:26:02Z.
- The answer: HTTP 200, but the body was a **bot challenge**, title "Making sure you're not a bot!", with an "anubis" verification cookie and a proof-of-work "challenge" ("algorithm":"fast","difficulty":4). I stopped there and did not try the publisher or the other CDS record.
- Kept: `source_alvager_1964_untrusted\REFUSED_cds_cern_ch_record_932501_anubis_challenge.html` (sha256 `499c1e50194bd81879c20c5812da4b3e2b38ec46c7e6e1873d5e077d30b5a0d2`), its headers `cds_record_932501_xm.headers.txt` (sha256 `c60d1b72fc342ed59d7bdd0c4c8250b2d3cf3468ab0fdcbd9af4f9f90c7244a5`), and the fetch time.
- Not used: the search also listed a scanned copy on a university teaching page (`docente.unife.it/guido.zavattini/allegati/alvaeger-pl1964.pdf`). Nothing shows the publisher's leave for it, so I did not open it. A separate CDS record, 939679, is the authors' 1964 "Proposal for a test of the second postulate ..."; I did not try it, because of the challenge above.

## What stays open in the inventory

- O-151 and O-153 stay FROM MEMORY. Neither paper was read, so neither row's label ("THROUGH A MODEL: through H = γE₀"; "RAW: Direct timing.") can be checked against its source.
- The task's question 4 cannot be answered for these two.
