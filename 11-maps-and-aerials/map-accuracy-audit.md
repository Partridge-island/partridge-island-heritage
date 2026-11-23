# Partridge Island heritage map: accuracy audit (v1 → v2)

> [!NOTE]
> How every point on the heritage map was placed and checked.

Auditor: Grok Bot (executor), 15 Nov 2026 (America/Moncton). Brief: independent, skeptical check of every map entry against its sources, placement, cartography and drownings; fix confirmed errors; never upgrade certainty.

## 1. Summary of results

**Legend entries (114 in v1 → 112 in v2):**

| Outcome | Count |
|---|---|
| OK, no change | 21 |
| Corrected: substantive (wrong fact, date, quote, name, theme, radius, description or position) | 46 |
| Corrected: citation or wording only (plan credit, obsolete "map image not recovered", "c.1941" dates, HR solid/dashed reading) | 38 |
| Downgraded (certainty lowered or zone widened) | 7 |
| Removed (duplicates, merged into another entry) | 2 |
| **Total** | 114 |

**Drownings/wrecks (16 in v1 → 17 in v2):** 5 OK, 10 corrected (W8 also downgraded D→A), 1 removed (S4: not at the island), 2 added (W11 Pilot Boat No. 1, 1957; S7 SS Coban ashore on the SE point, 1927).

**Cartography:** 6 errors fixed (north-arrow label, missing drowning list, overlapping markers, misleading shoreline wording, outdated accuracy statements, lat/long datum). Scale bars, the feet bar, the 100 m grid and the inset scale bars were checked and are correct.

**Most important corrections:**
1. **Old lighthouse (v1 #2):** v1 called the tower demolished in 1960 "the first lighthouse (1791 tower)". TJ 20 Oct 1875 says the first tower burned in 1832 and was rebuilt in 1833. v1 also cited the 1960 "15–20 ft SE" offset as a check, but that offset had been used to place the point (circular).
2. **Gun positions (v1 #43, #44):** v1 said LiDAR shows circular pits at the plan positions of Gun No. 1 and the centre gun. Re-measured: there is no pit at either point (a slight rise and flat ground). Both downgraded C→D. Only the third emplacement (v1 #45) has a real pit.
3. **WWI "horseshoe" emplacements (v1 #71):** the HR legend for #26/#27 was never recovered. The WWI date comes from a separate photo caption, and the earthworks are unverified. Downgraded C→H.
4. **Duplicates:** Bldg 15 and the 1st Class Hospital were plotted twice, 6 m apart (v1 #14 and #21). The disinfecting plant was entered both as unplaced and as HR #1A (v1 #29 and #33). Both pairs merged.
5. **Keepers' cottages (v1 #11):** this zone rested only on unlabelled OSM ruins. It is now recorded but not placed (A→N).
6. **Misquotes fixed:** Celtic Cross ("knoll at the west end above the graves"), smallpox house, brick road ("along the spine"), Latimer wharf, 1847 death and burial figures, and the doctor's house ("c.1872", plus a Parks Canada citation that could not be found).
7. **Over-claims removed:** "fog-alarm works built in a graveyard" (TJ 1997 lists bunkers, magazines, gun and searchlight posts, not the fog alarm); the radio-beacon operator tied to the D/F building; "probably Gun No. 2"; "former doctor's residence"; "WWII guns beside the horseshoes".
8. **Misreadings of the WWII plan:** "D.P.&N.H. Dwg" is the *drawing* column, not "dwelling". Row 19 of the plan legend is blank. The label reads "D.P.H. Dwellings". The plan is undated and is credited only to Gasparac; the "after the DND Fort Record Book, c.1940-41" attribution and date are not printed anywhere.
9. **HR sheet readings:** #13 is dashed (foundation), not solid. #41 is dashed (v1 said #40–42 were all solid buildings).
10. **LiDAR anomalies:** L3, L4, L7 and L8 were described as rings or hollows, but the local-relief model shows raised mounds. Descriptions corrected; markers moved 1–4 m to the mound centres. They could be shrubs or rubble misclassified as ground. Status remains "possible, unverified".

## 2. Positional accuracy (independently re-verified)

| Source of position | v1 claim | Audit finding | Stated in v2 |
|---|---|---|---|
| LiDAR / OSM surviving features (C) | exact | Building footprints and cellars confirmed in the DTM and class-6 points. Cellars re-profiled at Bldg 19 and the D.P.H. dwellings (~0.8 m deep), plus the third emplacement pit. | ±1–3 m |
| WWII site plan (D) | ±5–10 m | Residuals of the v1 transform at 7 LiDAR buildings (fog alarm 0.8, searchlights 1.9/2.2/2.7, power house 3.3, radar 4.3, B.O.P. 4.7 m). An independent re-fit moves plan features 3.1 m median, 4.9 m max (largest at the NNE wharf end). Scale 0.2014 vs 0.2024 m/px; rotation agrees within 0.4°; the plan's ASTRO NORTH arrow agrees within ~1°. All plan picks were overlaid on the plan and sit on the right symbols (pick P21 sits at its building's SW corner, ~14 m from the centroid: minor). | ±5 m |
| Heritage Resources sheets (H) | ±20–30 m | Independent re-fit with 6–7 control points per sheet: West RMS 11.3 m (leave-one-out 6–36 m); East RMS 13.3 m (leave-one-out up to 72 m at the extrapolated wharf). The v1 transform misfits these control points by 5–28 m. Moving all HR items to the re-fit would shift them 5–15 m (median 10 m), well inside the error, so positions were kept. GIF-to-page offset verified (993, 83); v1 used (994, 82) for one sheet (1 px, negligible). Item numbers re-read: no mis-transcriptions. | ±30 m (worse near the wharf) |
| Text-only zones (A) | search zones | Three zones were too tight for their wording and were widened: Holmes "east side" 60→120 m, the "north side" slip 50→120 m, gas house 25→45 m (also re-centred so it covers HR #11). | as drawn |
| Lat/long | EPSG:4326 | Now NAD83(CSRS) EPSG:4617 (~1 m difference). Island centre 45.2383 N, 66.0541 W confirmed. | |

**Markers in the water:** the wharves (plan) and the slip zone lie on the intertidal spit, which is expected. HR #32 and #33 (map numbers 75 and 76) fall below the 4.5 m contour, a schematic-sheet error; this is noted on both entries. The W3/W8 points and the breakwater are expected in the water.

## 3. Cartography checks

- North arrow: it points to grid north but was labelled "true north". Relabelled "grid north (true north within 0.3°)". Grid convergence was re-computed at 0.32°.
- The poster printed a "DROWNINGS (W) AND WRECKS" heading with no list under it. The list is now printed in the key column.
- Overlapping markers (old/new lighthouse 5.9 m apart, Bldg 15/HR #2, the lighthouse cluster, h18/Bldg 22): an automatic leader-line displacement was added. The true point is marked by a small black dot.
- The shoreline was described as "~4.5 m contour (about high water)". It now reads "approximate high water, not a surveyed shoreline".
- Scale bars (100 m main, 300 ft = 91.44 m, 2 km inset A, 200 m inset B), the 100 m EPSG:2953 grid and the tick labels were all checked: correct.
- Numbering: v2 numbers are consistent across the poster, the legend table (HTML/PDF) and the CSV. The CSV and table carry a V1_No column for cross-reference; numbers changed because of the two merges and three theme moves (Naval Quarters to military; Lightkeeper's Homes HR #13/#15 to lights); entries are now numbered continuously within each theme of the key.
- Spelling: "Marine Officer's Hospital" now matches the HR legend. "D.P.H. Dwellings" now matches the plan.

## 4. Every legend entry (v1 number → v2 number)

<details>
<summary>Show the full section (116 table rows)</summary>

Status codes: C confirmed, D on WWII plan, H Heritage Resources sheet, A approximate/text, L LiDAR anomaly, N not placed.

| v1 # | v2 # | Entry (v1 name) | Status | Outcome | Reason | Evidence |
|---|---|---|---|---|---|---|
| 1 | 1 | Lighthouse (present concrete tower) | C | **corrected (substantive)** | FHBRO wording made exact (Recognized FHB 14 Dec 2006, report 05-191). | web_social_findings.md l.123; TG 8 Jul 1960 |
| 2 | 2 | Site of the first lighthouse (1791 tower) | D | **corrected (substantive)** | Name/date conflation: v1 called the 1960-demolished tower "the first lighthouse (1791 tower)", but TJ 20 Oct 1875 says the original tower burned in 1832 and was rebuilt in 1833. Also removed the circular "consistent with 15-20 ft SE" claim (the control point was forced to that offset). (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; transcripts/batch3/1875-10-20_tj_p2.md; post1945/1960-07-08_timesglobe_p11.md; work/fit2.py CP list |
| 3 | 3 | Fog Alarm Building ("whistle house"), concrete | C | **corrected (substantive)** | Construction date: McDonald gives tender Jan 1940, contract 28 Mar 1940, in use Feb 1941 (v1 "1940-42"). 1954 fire: the article says the horn/plant was razed, not explicitly the building. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; mrs388 pp.12-13; post1945/1954-05-27_tj_p16.md |
| 4 | 4 | First steam fog alarm / 19th-c. fog-alarm engine house (site area) | H | **corrected (substantive)** | Dates restated with each source (1859/1860/1861 conflict kept visible); added TJ 1894 "southwestern corner" (supports the SW placement) and McDonald (old fog-alarm building still standing 1939). (Also citation wording updated.) | 1894-06-09_tj_p3.md l.51; mrs388 p.14 |
| 5 | 5 | Royal Artillery Battery ring around the lighthouse hill (HR #3) | C | **corrected (substantive)** | v1 said "19th c." while also saying the HR map gives no date; date removed. Added the 1960 photo caption describing the earthwork around the lighthouse. | 02/01 sheets; 1960-07-08_timesglobe_p11.md |
| 6 | 6 | Fog bell (before the steam alarm) | N | **corrected (substantive)** | Clarified which details are in which source; 1813-plan reference marked unverified. | 1954-05-27_tj_p16.md; 1894-06-09_tj_p3.md |
| 7 | 7 | Naval Signals station | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 8 | 8 | D/F (direction-finding) Station, Bldg 17 (Dept of Transport) | D | **corrected (substantive)** | Removed unsupported link between radio-beacon operator John Reid (1948) and this building; added 1984 direction-finder tower and the OSM ruin. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14; 1948-10-16_tj_p1 digest; 1984-08-18_tj_p13.md; osm_2953.json |
| 9 | 9 | Signal staff (flag signals) near the lighthouse | A | **corrected (substantive)** | Added the 1913 statement that complicates the placement (zone kept, status already approximate). | 1913-12-13_standard_p28.md; 1931-07-11_timesglobe_p6.md |
| 10 | 10 | Gas house and engineer's apartment, "west of the lighthouse" | A | **corrected (substantive)** | Zone r 25->45 m and re-centred: "west of the lighthouse" does not support a 25 m zone, and HR #11 lay outside the v1 zone. Added TJ 1894 "near the marine hospital". | 1894-06-09_tj_p3.md l.49; 1931-07-11_timesglobe_p6.md l.40 |
| 11 | 11 | Keepers' cottages / lightkeeper's residence (area) | A→N | **downgraded** | Approximate zone (r=30 m) rested only on unlabelled OSM ruins; the only mapped "Lightkeeper's Home" symbols (HR #13, #15) are elsewhere. Now recorded but not placed. | TJ 11 Dec 1976; TJ 18 Aug 1984 (no location); 02-west-map.gif #13/#15 |
| 12 | 12 | Keeper Holmes's house, "east side of the island" | A | **downgraded** | Zone radius 60->120 m: "east side of the Island" does not support a 60 m zone. | 1931-07-11_timesglobe_p6.md l.36 |
| 13 | 15 | Hospital, Bldg 19 (D.P.&N.H.) | C | **corrected (substantive)** | v1 date "Standing c.1941" contradicted by the dashed plan outline and TJ 1948 ("torn down in 1938"). "(D.P.&N.H.)" removed: row 19 of the plan legend is blank; only the map label "Hospital" is printed. LiDAR cellar re-measured: ~0.8 m deep hollow within 1 m of the plan point (confirmed). (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; plan legend crop; auditor DTM profile |
| 14 | — | Bldg 15 on c.1941 plan (vacant D.P.&N.H.) – see 1st Class Hospital | D→removed | **removed** | Duplicate: v1 had Bldg 15 (#14) and HR #2 1st Class Hospital (#21) as two markers 6 m apart for the same building. Merged into one entry. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14; plan Bldg 15; 01-east-map.gif #2 |
| 15 | 16 | Bldg 18, vacant D.P.&N.H. building | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 16 | 17 | D.P.&N.H. Dwellings (quarantine staff houses) | C | **corrected (substantive)** | Plan label reads "D.P.H. Dwellings", not "D.P.&N.H."; v1 note "dashed on plan = pre-existing civil buildings" is an interpretation not in the plan legend. Cellar confirmed (~0.8 m hollow, OSM ruin). (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; plan crop; auditor DTM profile |
| 17 | 18 | Bldg 20, Officers' Quarters & Mess (D.P.&N.H. dwelling drawing) | D | **corrected (substantive)** | "D.P.&N.H. Dwg" in the plan legend is the DRAWING-number column (D.P.&N.H. drawing), not "dwelling". Removed unsupported conjecture "possibly the former doctor's or quarantine residence". (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14; plan legend crop |
| 18 | 19 | Bldg 21, Power Station (D.P.&N.H.) by the wharves | D | **corrected (substantive)** | "(D.P.&N.H.)" clarified as drawing source per legend. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; plan legend crop |
| 19 | 20 | Incinerator (brick, on a bluff) | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. | mrs388 list of illustrations, fig. 3 |
| 20 | 42 | Naval Quarters | D | **corrected (substantive)** | Theme: "Naval Quarters" is a military building, not part of the quarantine station. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14; plan label |
| 21 | 21 | 1st Class Hospital (HR #2) = c.1941 plan Bldg 15 (vacant D.P.&N.H.) | D | **corrected (substantive)** | Merged with v1 #14; marker moved from the HR position to the plan position so the symbol (D, plan) matches its source; "documented by two independent maps" softened to "probable". (Also citation wording updated.) |  |
| 22 | 22 | Marine Officers' Hospital (HR #7) – East sheet | H | **corrected (substantive)** | Spelling as printed in the HR legend ("Marine Officer`s Hospital"); added the sheet as the location source. (Also citation wording updated.) | 01-east-page.png legend |
| 23 | 23 | Hospital Steward's Home (HR #6) | H | **OK** | Checked against cited sources; no change needed. |  |
| 24 | 24 | 2nd Class Hospital (HR #8) | H | **OK** | Checked against cited sources; no change needed. |  |
| 25 | 25 | Marine hospital | N | **corrected (substantive)** | Added the location clues found during the audit (still not placed). |  |
| 26 | 26 | 1847 fever hospitals (one burned, one torn down) | N | **OK** | Checked against cited sources; no change needed. |  |
| 27 | 27 | Smallpox hospital ("small house at the far end"; 20 beds in 1924) | H | **corrected (substantive)** | Misquote: v1 "small house at the far end" is not the 1902 wording. Note the 1902 house and the 1924 hospital may not be the same building. | 1902-12-27_tj_p9.md l.17 |
| 28 | 28 | Detention buildings 1st/2nd/3rd class | N | **corrected (substantive)** | Added the 1904 contract reference. | batch3/1909-11-19_standard_p2 |
| 29 | — | Disinfecting plant ("most modern in the world") | N→removed | **removed** | Duplicate: the 1922 disinfecting plant is HR #1A "Disinfecting Plant/Wharf", already placed (v1 #33). Merged. | 01-east-page.png legend; TJ 19 Jul 1924 (plant at the top of the wharf steps) |
| 30 | 29 | Bacteriological laboratory | N | **OK** | Checked against cited sources; no change needed. |  |
| 31 | 30 | Doctor's house (c.1872) and Dr Rutherford's large brick residence | N | **corrected (substantive)** | "c.1872" and the "Parks Canada NHS statement" citation are not supported by any source in hand; replaced with what the transcripts say. |  |
| 32 | 31 | School (blockhouse; "high mound among old battery earthworks") | N | **corrected (substantive)** | v1 conflated several school buildings under "blockhouse 1909-1948"; the 1909 school was in the assistant keeper's house. | batch4/1909-08-24_standard_p8.md; 1960-07-08_timesglobe_p11.md |
| 33 | 32 | Kerosene shower / delousing (HR #1A) | H | **corrected (substantive)** | Renamed to the HR legend wording ("Disinfecting Plant/Wharf") and merged v1 #29. (Also citation wording updated.) | 01-east-page.png legend; 1924-07-19_tj_p14.md l.58 |
| 34 | 33 | Celtic Cross (memorial to the Irish of 1847 and Dr J.P. Collins) | C | **corrected (substantive)** | Misquote: "on a knoll at the west end above the graves" is not in any source; replaced with the TJ 1976 wording. Added the conflicting credits. (Also citation wording updated.) | post1945/1976-12-11_tj_p15.md l.18 |
| 35 | 34 | Fenced cemetery plot (Catholic / Protestant / Jewish sections; OSM: Je | C | **OK** | Checked against cited sources; no change needed. |  |
| 36 | 35 | "Little graveyard at the western end" (1875) | A | **OK** | Checked against cited sources; no change needed. |  |
| 37 | 36 | Irish burial area "thought to be at the southeast corner" (1924 belief | A | **corrected (substantive)** | "~1,500 buried" restated: the 1875 figure is deaths, not burials. |  |
| 38 | 37 | "Six graveyards" (HR #31), probably on the West sheet with the Celtic  | H | **corrected (substantive)** | Name updated (sheet recovered: #31 is on the West sheet). Removed the unsupported date range "1830s-1900s". (Also citation wording updated.) |  |
| 39 | 38 | "Cemetery – Cimetière" label, WSW tip (HR West sheet) | H | **corrected (substantive)** | Over-claim removed: v1 said the label "supports the account that the WWII fog-alarm works were built in a graveyard"; TJ 1997 lists bunkers, munitions stores, gun emplacements and searchlight posts, not the fog alarm (that claim comes from the newirelandnb website). | 1997-07-03_tj_p3 digest; web_social_findings.md l.255 |
| 40 | 39 | "Cemetery – Cimetière" label, SSE shore near #33 (HR West sheet) | H | **OK** | Checked against cited sources; no change needed. |  |
| 41 | 40 | 1847 trench "just west of the quarantine hospital" (1894) | N | **OK** | Checked against cited sources; no change needed. |  |
| 42 | 41 | Unmarked Irish graves "below ... the sad little beach"; south-facing b | A | **OK** | Checked against cited sources; no change needed. |  |
| 43 | 43 | Gun No. 1, 6-inch battery (HR #22b) – west emplacement | C→D | **downgraded** | LiDAR claim not reproduced: the DTM at the plan point is a slight rise (+0.4 m relative to 6-9 m ring), not a pit. Status C->D. "350 ft from the south end" applies to the battery in 1939, not to this gun. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; auditor DTM profile; CATALOGUE.md l.340; mrs388 p.13 |
| 44 | 44 | 6-inch gun emplacement (centre; plan "Gun") – HR #17 | C→D | **downgraded** | LiDAR claim not reproduced (flat at plan point). Status C->D. Armament statement corrected to McDonald. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; auditor DTM profile; mrs388 pp.13-14 |
| 45 | 45 | Emplacement only, c.1941 (HR #21 gun circle) – probably Gun No. 2 posi | C | **corrected (substantive)** | Removed unsupported "probably Gun No. 2 position c.1942". LiDAR hollow confirmed by re-measurement. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; auditor DTM profile; mrs388 p.12 |
| 46 | 46 | Battery works linking the emplacements (magazines, trench; OSM "fort") | C | **OK** | Checked against cited sources; no change needed. |  |
| 47 | 47 | Bldg 24, B.O.P. = WWII observation post disguised as a summer cottage  | C | **corrected (substantive)** | v1 asserted the HR #20 identity in the name while the note called it unconfirmed; made consistent. Added McDonald dates. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3 |
| 48 | 48 | Bldg 22, B.O.P. Shelter | C | **corrected (substantive)** | Distance to the OSM ruin re-measured: 6.3 m, not ~3 m. (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; osm_2953.json |
| 49 | 49 | No. 1 C.A.S.L. (coast artillery searchlight), west tip | C | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Added McDonald searchlight date. | mrs388 list of illustrations, fig. 3 |
| 50 | 50 | No. 2 C.A.S.L. searchlight | C | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Added McDonald searchlight date. | mrs388 list of illustrations, fig. 3 |
| 51 | 51 | No. 3 C.A.S.L. searchlight | C | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Added McDonald searchlight date. | mrs388 list of illustrations, fig. 3 |
| 52 | 52 | Bldg 25, D.E.L. Power House (searchlight power) | C | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. | mrs388 list of illustrations, fig. 3 |
| 53 | 53 | Radar building | C | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 54 | 54 | Old Magazine (pre-WWII powder magazine) | C | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. | mrs388 list of illustrations, fig. 3 |
| 55 | 55 | Bldg 1, Master Gunner's Stores | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 56 | 56 | Bldg 23, Artificers' Workshop | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 57 | 57 | Coal Shed (west) | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 58 | 58 | Bldg 2, Other Ranks Quarters (96 men) | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 59 | 59 | Bldg 3, Other Ranks Mess | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 60 | 60 | Bldg 4, Canteen | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 61 | 61 | Bldg 5, Other Ranks Quarters (96 men) | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 62 | 62 | Bldg 26, R.C.E. Stores | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 63 | 63 | Bldg 6, Engineer Workshop | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 64 | 64 | Bldg 7, Administration & Lecture | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 65 | 65 | Bldg 8, Guard Room (gate) | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 66 | 66 | Bldg 9, Q.M. Stores | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 67 | 67 | Bldg 16, Recreation & Barber Shop | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 68 | 68 | Bldgs 10-14, W.O.'s & Sergeants' ablution, quarters and mess | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 69 | 69 | Stable | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 70 | 70 | Coal Shed (east) | D | **corrected (citation/wording only)** | Plan citation: McDonald credits fig. 3 only as "drawn by John Gasparac"; the "after DND Fort Record Book, c.1940-41" attribution and date are not printed on the plan or in the caption. Date "c.1941" is an inference; the plan is undated (it shows works in use by Feb 1941 and the later radar building). | mrs388 list of illustrations, fig. 3; McDonald 1978 pp.13-14 |
| 71 | 71 | WWI "horseshoe" gun emplacements (HR #26 and #27), western end | C→H | **downgraded** | Status C->H: legend entries for #26/#27 were never recovered; the WWI identification comes from a separate photo caption and the earthworks are unverified anomalies. Removed "WWII Nos. 1 and 2 guns placed beside them". (Also citation wording updated.) | 02-west-map.gif; CATALOGUE.md Fortress gallery captions |
| 72 | 72 | 18-Pounder Gun Platform (HR #10) | H | **corrected (substantive)** | Armament detail aligned with McDonald. | mrs388 pp.13-14 |
| 73 | 73 | Radar Battery Observation Post (HR #14) | H | **corrected (substantive)** | "Same building" softened to "probably". |  |
| 74 | 74 | D-shaped emplacement HR #29 (probably No. 1 searchlight) | H | **OK** | Checked against cited sources; no change needed. |  |
| 75 | 75 | D-shaped emplacement HR #32 (probably No. 2 searchlight) | H | **corrected (substantive)** | Flagged that the HR position falls in the intertidal zone. |  |
| 76 | 76 | D-shaped emplacement HR #33 (probably No. 3 searchlight) | H | **corrected (substantive)** | Flagged that the HR position falls in the intertidal zone. |  |
| 77 | 77 | Arc-shaped symbols HR #45 (legend not recovered; possibly emplacements | H | **OK** | Checked against cited sources; no change needed. |  |
| 78 | 78 | Duke of Kent fortifications / NCO and 2 men for guns and fort | N | **OK** | Checked against cited sources; no change needed. |  |
| 79 | 79 | War of 1812 battery, blockhouse and magazine (user's 1813 Ordnance pla | N | **corrected (substantive)** | Added the Raymond 1903 (1825 return) source. |  |
| 80 | 80 | Mid-19th-c. battery modernization; old cannons (one dated 1858) | N | **corrected (substantive)** | Added the 1875 battery description; citations made specific. |  |
| 81 | 81 | WWI heavy battery / 6th Canadian Siege Battery (formed on PI Mar 1916) | N | **corrected (substantive)** | Vague "TJ 1915" citation made specific. |  |
| 82 | 82 | Breakwater / causeway from Negro Point | C | **OK** | Checked against cited sources; no change needed. |  |
| 83 | 83 | Wharves and landing (NNE end); ~30 steps up from the wharf | C→D | **downgraded** | Status C->D: the marker comes from the plan; no surviving wharf is confirmed in the LiDAR (marker at -0.3 m, intertidal). Latimer wording corrected ("a wharf on the island", not "off the wharf"). (Also citation wording updated.) | mrs388 list of illustrations, fig. 3; batch4 digest (1958 quote) |
| 84 | 84 | "Doctor's landing" / east cove and Wilson's wooden railway | A | **OK** | Checked against cited sources; no change needed. |  |
| 85 | 85 | "The slip on the north side" (James Wilson drowned here, 3 Jul 1876) | A | **downgraded** | Zone radius 50->120 m: "north side" does not support a 50 m zone. | history_batch1_pre1900.md l.15 |
| 86 | 86 | Brick-lined road along the spine of the island | C | **corrected (substantive)** | Misquote ("brick-lined road along the spine of the island" is not the 1976 wording) and placement (v1 point was 24 m from the nearest mapped path). | 1976-12-11_tj_p15.md l.20; osm_2953.json |
| 87 | 87 | Helipad (modern) | C | **OK** | Checked against cited sources; no change needed. |  |
| 88 | 88 | Communication tower (modern) | C | **OK** | Checked against cited sources; no change needed. |  |
| 89 | 13 | Lightkeeper's Home (HR #13) | H | **corrected (substantive)** | HR #13 is drawn with DASHED lines (foundation), not solid "standing c.2000" as v1 said. Theme moved to lights. | 02-west-map.gif zoom |
| 90 | 14 | Lightkeeper's Home (HR #15) | H | **corrected (substantive)** | Theme moved to lights (lightkeeper's home). |  |
| 91 | 89 | Electrical Junction Box (HR #9) | H | **corrected (substantive)** | "20th c." not stated by any source. |  |
| 92 | 90 | HR #30 (structure standing c.2000; legend entry not recovered) | H | **OK** | Checked against cited sources; no change needed. |  |
| h18 | h18 | HR #18 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h23 | h23 | HR #23 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h24 | h24 | HR #24 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h34 | h34 | HR #34 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h35 | h35 | HR #35 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h36 | h36 | HR #36 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h37 | h37 | HR #37 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h38 | h38 | HR #38 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h39 | h39 | HR #39 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h40 | h40 | HR #40 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h41 | h41 | HR #41 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h42 | h42 | HR #42 (legend entry not recovered) | H | **corrected (substantive)** | v1 said "#40-42 are three solid buildings"; #41 is dashed (foundation). | 01-east-map.gif zoom |
| h43 | h43 | HR #43 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| h44 | h44 | HR #44 (legend entry not recovered) | H | **corrected (citation/wording only)** | Per-item solid/dashed reading added (v1 gave only the generic key). |  |
| L1 | L1 | LiDAR anomaly L1: Square U-shaped bank/enclosure ~8 x 8 m, open to the | L | **OK** | Checked against cited sources; no change needed. |  |
| L2 | L2 | LiDAR anomaly L2: Small rectangular U-shaped feature ~5 x 6 m | L | **OK** | Checked against cited sources; no change needed. |  |
| L3 | L3 | LiDAR anomaly L3: Small ring ~3 m across | L | **corrected (substantive)** | Description wrong: local-relief model shows a raised mound, not a ring/hollow. Marker moved 2.4 m to the mound centre. | auditor LRM zoom (/tmp check), DTM profile |
| L4 | L4 | LiDAR anomaly L4: Two small rings 4-5 m across, side by side | L | **corrected (substantive)** | Description wrong: local-relief model shows a raised mound, not a ring/hollow. Marker moved 1.6 m to the mound centre. | auditor LRM zoom (/tmp check), DTM profile |
| L5 | L5 | LiDAR anomaly L5: Raised rectilinear T-shaped feature ~10 m | L | **corrected (substantive)** | Description softened: the pattern is mixed raised/sunken, the T-shape is not clear. |  |
| L6 | L6 | LiDAR anomaly L6: Faint NE-SW linear marks on the west side of the fen | L | **OK** | Checked against cited sources; no change needed. |  |
| L7 | L7 | LiDAR anomaly L7: Ring/hollow ~6 m across | L | **corrected (substantive)** | Description wrong: local-relief model shows a raised mound, not a ring/hollow. Marker moved 3.8 m to the mound centre. | auditor LRM zoom (/tmp check), DTM profile |
| L8 | L8 | LiDAR anomaly L8: Ring/hollow ~7 m across | L | **corrected (substantive)** | Description wrong: local-relief model shows a raised mound, not a ring/hollow. Marker moved 0.6 m to the mound centre. | auditor LRM zoom (/tmp check), DTM profile |

</details>

## 5. Drownings and wrecks

| ID | Date | Event | v1 location | v2 location | Outcome | Reason / evidence |
|---|---|---|---|---|---|---|
| W1 | 14 Aug 1847 | Unnamed sick crewman of the brig Magnus (wrecked on the east | A | A r=150 | **corrected** | Source says "driven ashore on the east side": v1 had a point with no zone; now east-shore zone r=150 m. |
| W2 | Apr 1865 | One of three Carleton boys (boat swamped; keeper and an arti | A r=400 | A r=400 | **corrected** | Wording: the boys were returning from taking a soldier to the island. Ring radius 400 m is arbitrary (stated). |
| W3 | 3 Jul 1876 | James Wilson, 17, keeper's son, bathing at the slip on the n | A | A r=120 | **corrected** | "Slip on the north side" does not fix a point: zone r=120 m added. |
| W4 | 17 May 1878 | John Moran of Halifax, wherry capsized rowing to the island  | A r=500 | A r=500 | **OK** | Ring radius arbitrary (now stated in Note). |
| W5 | 30 Jul 1910 | Unidentified man found floating ~400 yards off the island | A r=366 | A r=700 | **corrected** | v1 ring of 366 m from the island CENTRE misrepresented "400 yards off the island" (measured from shore). Now outer limit ~700 m, stated as such. |
| W6 | 1 Feb 1924 | Schooner Maid of Scotland sunk by steamer Pereno/Perena ~3 m | A r=4828 | A r=4828 | **OK** | "About 3 miles off ... near the fairway buoy": ring OK, direction unknown. |
| W7 | 14 Apr 1943 | RCN harbour patrol craft capsized "off Partridge Island"; 6  | A r=1500 | A r=1500 | **OK** | "Off Partridge Island": 1.5 km zone is arbitrary (stated). |
| W8 | 21 Jul 1958 | James Richard Latimer, 4, son of assistant keeper Louis Lati | D | A r=40 | **corrected (downgraded D→A)** | Source says "fell off a wharf on the island" (more than one wharf); v1 status D (plan point) over-stated it. Now A with 40 m zone. Age: report says 4, headline 3. |
| W9 | 7 Jul 1960 | Lawrence Perry, 40, after ferrying workmen to the new lighth | A r=4828 | A r=4828 | **corrected** | Wording: "missing, presumed drowned"; boat found ~3 mi off. |
| W10 | Jun 1886 | Charles A. Barnes, 38, headed toward the island; found drown | N | N | **OK** | Not placed (OK). |
| S1 | Apr 1840 | Daniel McDougall taken from an upturned boat by the keeper ( | N | N | **corrected** | Quote corrected: "took Daniel McDougall from a boat, bottom up, off the east side" (keeper's journal). |
| S2 | 19 Dec 1861 | Ellen of Shepody capsized; crew saved by the keeper and the  | N | N | **corrected** | Rescuers: the then keeper and Mr. Doherty with his two sons. |
| S3 | 29 Dec 1866 | Schooner Laura R. of Joggins; crew rescued by lifeboat with  | N | N | **corrected** | Laura R. anchored at the eastern end; crew taken off by the Sand Point lifeboat, joined by the keeper. |
| S4 | Jul 1933 | Boat smashed at the island in a storm; occupants saved from  | N | removed | **removed** | REMOVED: the skiff was wrecked at Anthony's Cove; the Partridge Island fog horn was only heard (TG 3 Jul 1933). |
| S5 | 12 Sep 1950 | Keeper Edward Richard's 30-ft cruiser wrecked at Smuggler's  | N | N | **corrected** | The cruiser broke from its mooring at the island; wrecked at Smuggler's Cove near Saints' Rest, on the mainland. |
| S6 | 2-4 Jul 1967 | Coleman family (6): engine failed off the island in fog, wre | N | N | **OK** | OK (wrecked near Cape Spencer). |
| W11 | 14 Jan 1957 | Pilot Boat No. 1 cut down by the freighter Fort Avalon in se | — | A r=1000 | **added** | Marker = 1957 search datum "four miles south-southwest of Partridge Island", NOT a wreck position. The 1988 account says the boat was waiting at the fairway buoy; CBC 2023 says off Mispec (east of PI). Sources conflict. (TG 15 Jan 1957 p1; TJ 5 Nov 1988 p13; CBC 2023) |
| S7 | 19 Jun 1927 | Steamer Coban (Capt. Benjamin Pope) "ran ashore on the south | — | A r=80 | **added** | Zone on the SE (harbour-side) end of the south shore; exact rock not recorded. (TJ 20 Jun 1927 p12) |

All transcripts are under (1875-11-03 Daily Telegraph "keeper's journal" article for W1, W2, S1–S3; batch4 for 1957; batch3/1927-06-20_tj_p12.md for Coban).

## 6. Remaining field and archive checks (not resolvable from the box)

**Field (ground truth, non-intrusive walk-over only; Parks Canada / NHS permissions apply):**
1. Gun No. 1 and the centre gun: find the actual 6-in emplacements. LiDAR shows a deep hollow ~10 m W of the centre-gun plan point and partial arcs near Gun No. 1.
2. LiDAR mounds L3, L4, L7 and L8: check whether they are vegetation, rubble or built features. Check the L1/L2 U-shaped banks (candidate horseshoe emplacements).
3. Bldg 20 (Officers' Quarters): check the possible rectangular cellar.
4. Unlisted LiDAR building (92 m², ~12 m N of the Gun No. 1 plan point; also in OSM) and an unidentified class-6 structure at the NNE end (2535141, 7360124): identify both.
5. HR #32/#33 and the "Cemetery" label on the SSE shore: locate on the ground (the HR positions are in the intertidal zone).
6. Wharf remains at the NNE spit; the slip on the north side.

**Archive:**
1. The legend text for HR #17, 18, 21–24, 26, 27, 29, 30, 32–45 (Heritage Resources Saint John / J. Marriott): not recovered.
2. The original WWII plan (DND Fort Record Book / DHH) for its date and the meaning of its dashed outlines. TJ 1948 says the quarantine buildings were "torn down in 1938", which suggests the dashed buildings were already gone.
3. The 1813 Ordnance plan (fog bell, blockhouse, 1813 battery) and the DND plan/legend screenshots that the user mentioned: never on the box, so not audited.
4. Location of the 1840s–1890s marine hospital, the doctor's houses, the keepers' cottages and the blockhouse school: not shown on any recovered map.
5. The 1957 Pilot Boat No. 1 position: the 1957 search datum, the 1988 recollection (fairway buoy) and CBC 2023 (off Mispec) conflict. Check the Fort Avalon inquiry report.
6. Fog-alarm dates: the 1859, 1860 and 1861 accounts conflict, and HR gives 1942 for the building where McDonald gives 1940–41. Check the Department of Marine and Fisheries annual reports.

## 7. Files

- Regenerated (same names): Partridge_Island_Heritage_Map.png / .pdf (poster + 27-page legend), Partridge_Island_Map_Legend.csv, Partridge_Island_Map_Legend_Table.html / .pdf, Partridge_Island_Drownings_Wrecks.csv, Partridge_Island_features.json, layer_01–07 PNGs (the north label and plan caption are corrected on all of them).
- Previous versions: *_v1.* in this folder; v1 scripts and data in work/v1_backup/.
- Audit scripts: work/audit/fix_features.py (all data corrections, reproducible), hr_refit.py/json, plan_refit.py/json, write_audit.py; patched work/poster.py, table.py, drown.py, common.py, layers_png.py, anom.py.

---

<p align="center"><a href="README.md">↑ Maps &amp; Aerials</a> &nbsp;·&nbsp; <a href="../10-timeline/README.md">← 10. Timeline</a> &nbsp;·&nbsp; <a href="../README.md#contents">Contents</a> &nbsp;·&nbsp; <a href="../12-archive-and-sources/README.md">12. Archive &amp; Sources →</a></p>
