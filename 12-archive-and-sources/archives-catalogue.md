# Partridge Island (Saint John, NB): catalogue of archival holdings in Canadian federal and provincial archives

> [!NOTE]
> Catalogue of archive holdings about the island: what exists, where, whether it is digitized, and why it matters.

Compiled 21-22 November 2026 (Atlantic time) for the Partridge Island heritage group.

This covers **Partridge Island at the mouth of Saint John Harbour**. It does not cover Partridge Island at Parrsboro, NS, or the Partridge Island shell-midden site (BgDr48) near Deer Island in the Quoddy region, which turned up in the archaeology searches and is a different island.

This builds on `records_contamination_plans.md`, `maps_found/CATALOGUE.md`, `history_batch1_pre1900.md`, `web_social_findings.md` and `foghorn.md`, and does not repeat their detail. DND/RG 24 coast-defence records and the DHH Fort Record Book are listed **by reference only**, because another worker is covering them.

Machine-readable versions:
- `archives_catalogue.csv`: the 72 catalogue entries below.
- `archives_panb_items.csv`: about 400 item-level PANB descriptions mentioning the island, including all 252 P116 photos, with links and image URLs.
- `archives_canadiana_hits.csv`: 486 Canadiana government-publication volumes matching "Partridge Island" + quarantine.

## How the searches were done, and their limits

- **PANB:** searched systematically through the new collections search and its tree and record API (archives.gnb.ca). Keywords: Partridge, Partridge Is, quarantine, emigrant, ship fever, typhus, lazaretto, fog alarm, fog horn, fog whistle, Foulis, Celtic Cross, Harold Wright, Heritage Resources, Irish famine, Jean Sweet, orphan asylum, almshouse, Saint John harbo(u)r, lighthouse. That gave about 10,500 raw hits, cut to about 400 genuine Partridge Island items. Also searched: the Irish Portal RS555 finding aid with its page images, the "In the Wake of Dark Passage" galleries, and the database list.
  - PANB's own search says it "does not represent the entirety of our holdings", and its result paging was occasionally unstable. A few items may have been missed. Government-records (RS) trees could not be crawled through the API.
- **LAC:** Collection Search now puts automated requests behind a "human verification needed" gate (HTTP 403). I did not try to get past it. LAC records were found through search-engine indexes and Canadiana Héritage instead.
  - So **file-level RG17, RG42, RG12, RG76 and RG29 searches remain to be done** in person, through LAC Research Support, or by someone at a normal browser.
- **ArchivesCanada / MemoryNB (AtoM):** blocked by a browser-verification challenge. Not searched.
- **Canadiana.ca and Héritage:** searched directly.
- **Others:** NBM, UNB, McGill, Parks Canada, DFO WAVES, CRHP and publications.gc.ca were reached through web search and their public pages.
- **Conduct:** no logins, purchases, form submissions or contact with anyone. Read-only catalogue searches only.

---

## Part 1. Key findings (read first)

1. **A surveyed plan of the island that marks the 1847 burial pits is online now.**
   - **What it is:** PANB **P110\257** photographs the New Brunswick Museum's *"Plan of Partridge Island and the Site of the Works Thereon"*, signed by **Thomas O'Keleher**, Deputy Surveyor. PANB dates it 1848. Whalen (Archivaria 1980) dates the NBM plan *Crown Land Office, Fredericton, 6 Oct 1847*, and a copy went to London as CO 188/102, 27 Oct 1847, encl. 7.
   - **What it shows at the west end:** a yellow-shaded **"Grave yard"** (with an oval enclosure) and two red-shaded **"Pit No. 1"** and **"Pit No. 2"**. Its marginal note, as read from the scan, says:
     > "The grave yard shown above shaded yellow is where the deceased emigrants of late years are buried. Is rocky in general with very light soil. Pitts No. 1 & 2, shown above and shaded red, are those in which the bodies of the deceased emigrants of 1847 were hurled together. An awful circumstance!"
   - **What else is on it:** "sick houses" on the south shore, the fog bell near the middle, the lighthouse inside a fortified summit enclosure, the doctor's residence and garden on the north side, the old artillery barracks, the signal flag and landing steps on the east, and survey bearings and chainages around the whole shore.
   - **Why it matters:** this is the strongest evidence yet for *where* the 1847 dead lie: the west and south-west end, not the "south-east corner" belief of 1924. It also gives enough survey data to try georeferencing it onto the LiDAR map. Local copies: `PANB_images/PANB_P110-257.jpg` and the larger `PANB_IrishPortal_Quarantine_PI/04_Item-01-1-A-P110-257-Kelleher-Map-Partridge-Island.jpg`.
   - **What to order:** a full-resolution **colour** scan of the NBM original, because the yellow and red shading only shows in colour.
2. **There are 1983 and 1985 "burial site plans" of Partridge Island at PANB.**
   - **P211\2\13531**, *4 Burial Site Plans for Partridge Island, including a Site Map* (1985; "surficial features, topography, excavations").
   - **P211\1\4612**, *Copy 5 burial site plans; David Black – Hist. Resources; Partridge Island topography maps* (1983).
   - Both are negatives copying plans made by Saint John's heritage office around the time of the 1985 reinterment. They are not digitized. **These are the most direct modern burial-location surveys known to exist.** Order scans first.
3. **The whole RS555 immigration series is digitized page by page.** This includes the sub-series titled **"Partridge Island"**:
   - correspondence 1846-54 (93 pp.);
   - accounts 1846-54 (48 pp.);
   - the **Return of Deaths at Partridge Island Hospital, 1846** (signed G. J. Harding);
   - the Emigrant Hospital patient list 1847-49;
   - money and effects of deceased immigrants;
   - the 1842 relief catalogues, which record the **place of interment**.
   - **244 page images downloaded** to `PANB_RS555/`. They have not been read yet.
4. **The 1848 quarantine-station building plans are online.** These are John Cunningham's plans, PANB **MC90**, 26 Jan 1848: receiving house, stores, work rooms and police quarters, Plans 1-5. They sit alongside Perley's covering letter and Lt-Gov. Colebrooke's 15 Feb 1848 message to the House (**RS24 ME2 1848**), and the **16-page Board of Physicians report of 6 Sep 1847 (RS9)**. All are reproduced in PANB's "Quarantine Partridge Island" gallery. The earlier file said these were "not online". 66 gallery images and all their transcripts were downloaded to `PANB_IrishPortal_Quarantine_PI/`.
5. **P116, the Partridge Island (Heritage Resources Saint John) collection** of 252 photographs from about 1865 to 1964, is fully catalogued and viewable at PANB. Highlights:
   - the 1930 pipeline to the Quarantine Wharf;
   - the barracks and fog alarm;
   - the 1927 Celtic Cross dedication;
   - the 1963 site visit series.
   - Downloaded: 42 key P116 images, 29 P110 images and 19 other PANB photos: the 1915 quarantine buildings, an 1899 view, the lighthouse around 1910, the No. 9 Siege Battery in 1917, and the Partridge Island School.
6. **Other new leads:**
   - **LAC PA-041823**, a Department of the Interior photograph of the quarantine station.
   - **LAC RG8 II A (item 105011)**, an 1862 Ordnance barracks atlas with a plan of Partridge Island.
   - **McGill Osler Library P212**, the "Partridge Island Quarantine Station Collection" (1833 quarantine release note).
   - **PANB P211\2\12519**, a 1950 photo of the gravestone for the Jewish immigrants who passed through the island.
   - **PANB P366\3259**, a white cross grave marker in the island cemetery.
   - **PANB P415\298**, photos of the 1954 fog-horn fire.
   - **PANB RS541**, lighthouse administration 1812-1944, with 2 architectural drawings.
   - **PANB RS966**, the Heritage Branch, likely holding the 1988 designation file.
   - **PANB Saint John Burial Permits 1889-1919**, which should cover federal-era quarantine deaths.
7. **One caution.** PANB P110\544-546, *Plan for a Special Plot in Holy Cross Cemetery at Sand Cove* (about 290 names), came up next to the quarantine items. **Nothing links it to Partridge Island yet.** Check it before using it.

## Part 2. Top 15 items to order or visit (cemetery and burial evidence first, then the 1847 burial registers)

| # | Item | Where | Why first | Action |
|---|---|---|---|---|
| 1 | O'Keleher / Crown Land Office **Plan of Partridge Island**, 6 Oct 1847 (original) | NBM Archives (PANB copy P110\257) | Marks the "Grave yard" and 1847 **Pits 1 & 2** at the west end, with survey bearings | Order a hi-res colour scan; georeference to the LiDAR |
| 2 | **P211\2\13531** 4 Burial Site Plans + site map, 1985 | PANB | Modern burial-site and excavation plans | Order scans of 4 negatives |
| 3 | **P211\1\4612** 5 burial site plans + topography maps, 1983 | PANB | Earlier burial-site survey | Order scans |
| 4 | **RS555 B1c2** "Partridge Island" correspondence and accounts, 1846-54 (F16226 0027-0168) | PANB (online) | Health officers' letters and burial accounts | **Downloaded**: read all 141 pages for burial places, coffins, grave-digging |
| 5 | RS555 **B1c2c** Return of Deaths 1846; **B1c3** Emigrant Hospital patients 1847-49; **B1d1** 1842 catalogues (place of interment); **A** money and effects of the deceased | PANB (online) | Names of the dead; separates island deaths from city deaths | Partly downloaded; B1d1 still to fetch |
| 6 | **RS9** Executive Council: Board of Physicians report, 6 Sep 1847 | PANB (gallery images) | Eyewitness description of the burial ground beside the fever hospital | Read the transcripts in the gallery folder |
| 7 | **CO 188/100-102** (1847), 105 (1848) with enclosures (plan copy, medical reports) | TNA Kew / LAC MG11 microfilm | Second copy of the 1847 plan; Harding and Perley burial reports | Check LAC FA 90 for reels; or use Kew digitisation |
| 8 | NB **House of Assembly Journals** 1847-1849 appendices (health officer's reports, 18 Feb 1848 p.153) | Canadiana (online) | Official burial counts and works | Read the 1847-49 volumes in oocihm.9_00951 |
| 9 | **RG29** Quarantine Division registry files (T-12593 to T-12605) | LAC / Héritage (online) | Federal station files to 1942, incl. closure and grave fencing | Browse the reels for Saint John files |
| 10 | **RG8 II A** 1862 NB barracks atlas, plan of Partridge Island (item 105011) | LAC | Military plan between 1847 and the 1870s; may mark the graveyards | Order a copy of the PI sheet |
| 11 | **Sessional Papers** 1867-1941: Agriculture (quarantine) and Marine reports | Canadiana to 1900; later elsewhere | Annual deaths and burials at the station; cemetery fencing | Read the Saint John station reports |
| 12 | **Saint John Burial Permits 1889-1919** (RS315A) + Daniel F. Johnson | PANB (online indexes) | Federal-era deaths and burial places (Jewish and Eastern European section) | Search by place "Partridge Island" or "Quarantine" |
| 13 | **Diocese of Saint John** archives: Cathedral burial registers 1847; any 1985 reinterment file | Diocesan Archives, Bayard Dr. | Catholic burial entries for the island dead; the 1985 rite | Visit or write (draft via parent) |
| 14 | Parks Canada **CIS 2001** + HSMBC minutes 1974/83/84 + FHBRO 05-191 | Parks Canada, Gatineau | Any official cemetery boundary mapping | Informal request or ATIP |
| 15 | **RS966** Heritage Branch (1988 designation) + **RS541** lighthouse records (2 drawings) | PANB | Provincial designation file; pre-1867 station drawings | Ask PANB for the box list |

## Downloaded to - `PANB_RS555/`: 244 page images (about 88 MB) in 7 sub-folders, named by sub-series and microfilm frame (e.g. `RS555_F16226_0170.jpg`).
- `PANB_IrishPortal_Quarantine_PI/`: 66 gallery images (downsized to 3000 px, about 62 MB) plus `TRANSCRIPTS_and_captions.md`, which has every caption and transcript.
- `PANB_images/`: about 90 PANB photos (P110, P116 and others; about 22 MB). The key one is `PANB_P110-257.jpg`.
- `publications/`: the Whalen 1980 Archivaria article (PDF) and the 1788 Lighthouse Act (BNALD PDF).
- `raw/`: search harvests (JSON and HTML) for audit. `tools/`: the scripts used.


---

## Part 3. Full catalogue, by repository and theme

Each entry gives the reference, title, dates, what it is, whether it is digitized (with URL), the local copy if one was downloaded, why it matters, and a status: **NEW** = not in the earlier files; **Known** = already logged there (repeated here for completeness); **Lead** = a repository or series still to be searched.


### PANB (Provincial Archives of New Brunswick) (36 entries)


#### Quarantine & Irish 1847

<details>
<summary>Show the full section</summary>

- **RG3 RS555 (series)** — *Provincial Secretary: Immigration Administration Records* (1811-1901) [Known (deepened)] — **Top-15 #4**
  - What it is: 1 m textual, 9 microfilm reels (F16224-F16227 etc.). Finding aid online with linked page images. Sub-series B1 (Saint John) includes B1c 'Sick Immigrants': B1c1 General correspondence 1846-48, 1851-53; B1c2 'Partridge Island' (a) Correspondence 1846-54, (b) Accounts 1846-54, (c) Return of Deaths at Partridge Island Hospital 1846; B1c3 List of patients at Emigrants Hospital, Saint John 1847-49 (name, age, county of birth, date of death or discharge, ship, port of sailing, arrival). Also B1b2a ship arrival reports, B1b3 lists of passenger vessels (incl. the 31 May 1847 quarantine list), B1b4 Passengers Act violations, B1b5 'Aeolus', B1d1 catalogues of immigrants relieved, 1842 (includes 'names of deceased indigent immigrants, and place of interment'), A 'Money and effects of deceased immigrants' 1847-55, B1g reports on immigrant accommodations 1847.
  - Digitized: Y (whole series, page images via Irish Portal) — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/FindingAid.aspx?culture=en-CA
  - Local copy: `PANB_RS555/ (244 frames downloaded, see below)`
  - Why it matters: The core surviving provincial record of the quarantine station, 1846-54. Previously known as a lead only; it is now confirmed readable online page by page.

- **RS555 B1c2a (F16226 frames 0027-0119)** — *Partridge Island: Correspondence* (1846-1854) [NEW] — **Top-15 #5**
  - What it is: 93 page images.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16226&S=0027&E=0119
  - Local copy: `PANB_RS555/B1c2a_Partridge_Island_Correspondence_1846-54/ (93 JPG)`
  - Why it matters: Health officers' letters about the station: buildings, burials, staffing. The most likely place for a contemporary description of where and how the dead were buried.

- **RS555 B1c2b (F16226 0121-0168)** — *Partridge Island: Accounts* (1846-1854) [NEW]
  - What it is: 48 page images.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16226&S=0121&E=0168
  - Local copy: `PANB_RS555/B1c2b_Partridge_Island_Accounts_1846-54/ (48 JPG)`
  - Why it matters: Accounts usually itemise coffins, grave digging and burial labour, and the lumber for sheds. Indirect evidence for burial numbers and practice.

- **RS555 B1c2c (F16226 0170)** — *Return of Deaths at Partridge Island Hospital* (1846) [NEW]
  - What it is: 1 page. 'Return of passengers who have died in hospital at Partridge Island', May-June 1846: names, ages, ships, causes; signed G. J. Harding, Health Officer.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16226&S=0170&E=0170
  - Local copy: `PANB_RS555/B1c2c_Return_of_Deaths_PI_Hospital_1846/`
  - Why it matters: Named deaths and burials on the island in 1846, a year before the famine peak.

- **RS555 B1c3 (F16226 0173-0207)** — *List of Patients at Emigrants Hospital in Saint John* (1847-1849) [NEW]
  - What it is: 35 page images, nominal (name, age, county of birth, death or discharge date, ship, port, arrival).
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16226&S=0173&E=0207
  - Local copy: `PANB_RS555/B1c3_Emigrants_Hospital_Patients_1847-49/`
  - Why it matters: This is the mainland (Almshouse) Emigrant Hospital register, not the island's. It is a nominal register of patients, and it separates mainland deaths from island deaths.

- **RS555 B1c1 (F16225 1226-1275)** — *Sick Immigrants: General Correspondence* (1846-48, 1851-53) [NEW]
  - What it is: 50 page images. Includes Dr Robert Bayard to M. H. Perley, 7 Jul 1847, on sick emigrants.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16225&S=1226&E=1275
  - Local copy: `PANB_RS555/B1c1_Sick_Immigrants_General_Corr_1846-53/`
  - Why it matters: Context for the 1847 crisis on the island and in the city.

- **RS555 A (F16224 0278-0283)** — *Money and Effects of Deceased Immigrants* (1847-1855) [NEW]
  - What it is: 6 page images.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16224&S=0278&E=0283
  - Local copy: `PANB_RS555/A_Money_Effects_Deceased_Immigrants_1847-55/`
  - Why it matters: Names of people who died (many on the island) and what they left. Useful for identifying the dead.

- **RS555 B1g (F16226 0512-0522)** — *Reports Relating to Immigrant Accommodations in Saint John* (1847) [NEW]
  - What it is: 11 page images.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16226&S=0512&E=0522
  - Local copy: `PANB_RS555/B1g_Immigrant_Accommodations_SJ_1847/`
  - Why it matters: 1847 buildings and shed accommodation.

- **RS555 B1b3 (F16225 0906-0912)** — *Lists of Passenger Vessels to Saint John, incl. 'List of passenger vessels at Quarantine', 31 May 1847* (1841, 1847) [NEW]
  - What it is: 7 page images. The 31 May 1847 list is transcribed in the Irish Portal gallery.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16225&S=0906&E=0912
  - Why it matters: Shows which ships were held at the island at the height of 1847.

- **RS555 B1b5 (F16225 1161-1204)** — *Correspondence Relating to the ship 'Aeolus'* (1847-1848) [NEW]
  - What it is: 44 page images. Gore-Booth (Sligo) emigrants; Dr Harding's allegations; Common Council resolutions.
  - Digitized: Y — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16225&S=1161&E=1204
  - Why it matters: The best-documented 1847 ship case at Saint John.

- **RS9 Executive Council (cabinet) records, 14 Oct 1847** — *Report of the Saint John Board of Physicians inquiring into the state of sick emigrants on Partridge Island and at the Alms House, 6 Sep 1847* (1847) [NEW] — **Top-15 #6**
  - What it is: 16 pages, reproduced page by page in the Irish Portal 'Quarantine Partridge Island' gallery (items 19-34). Also enclosed in CO 188/101 (28 Sep 1847, encl. 3).
  - Digitized: Y (gallery images) — https://archives2.gnb.ca/irish/IWDP/Galleries/en/quarantine-partridge-island.html
  - Local copy: `PANB_IrishPortal_Quarantine_PI/19-34_*`
  - Why it matters: An eyewitness inspection of the island in 1847: sheds, the hospital beside the burial ground, burial practice and water from the well near the burial ground.

- **RS24 Legislative Assembly sessional records, ME2 1848** — *Perley to Saunders, 26 Jan 1848, forwarding finished plans; Lt-Gov. Colebrooke's message of 15 Feb 1848 laying before the House the plan and estimates for completing the quarantine establishment at Partridge Island* (1848) [NEW]
  - What it is: Reproduced in the Irish Portal gallery (items 43-51, 59-61). RS24 is indexed online for 1786-1833 only, so the 1848 papers have to be found by box.
  - Digitized: Y (gallery images) — https://archives2.gnb.ca/irish/IWDP/Galleries/en/quarantine-partridge-island.html
  - Why it matters: Places and costs the 1848 rebuild, which defines where the sheds and hospitals stood relative to the 1847 graves.

- **Irish Portal gallery 'In the Wake of Dark Passage: Quarantine Partridge Island'** — *68 captioned images with transcripts: O'Keleher plan; 31 May 1847 quarantine list; Bayard letter; 'True Liberator' extortion letters (Thorney Close from Donegal); NB Courier death reports; Board of Physicians report; Dr Collins' illness, death, obituary and funeral; Light Keeper's home where Collins died; Perley money and effects return; MC90 plans; Earl Grey letter; Robert Tyner (1934)* (1847-1934) [NEW]
  - What it is: Gallery XML parsed. All images and transcripts saved.
  - Digitized: Y — https://archives2.gnb.ca/irish/IWDP/Galleries/en/quarantine-partridge-island.html
  - Local copy: `PANB_IrishPortal_Quarantine_PI/ (66 images + TRANSCRIPTS_and_captions.md)`
  - Why it matters: A ready-made digitised dossier on the island in 1847.

- **Irish Portal galleries 'Aeolus' (59 items) and 'Arrival' (82 items)** — *Image and document galleries drawing on RS555 B1b5, B1b2a, B2b4, MC39 shipping registers and P110* (1846-1849) [NEW]
  - What it is: Not downloaded; linked.
  - Digitized: Y — https://archives2.gnb.ca/irish/IWDP/Galleries/en/aeolus.html
  - Why it matters: The 1847 voyages that ended at the island.

- **P110 (Project/Exhibition File photographs)** — *PI-related items: 202 Celtic Cross 1927; 216 Govt Immigration Agency passenger list 1847; 277 Quarantine reports from Health Officer; 292 Brig 'Herber' distress notice; 295 discharge of emigrants from PI; 315 vessels at PI; 317 drawing of the quarantine hospital, 1847; 462 patients admitted to the Emigrants Hospital, 1847; 464-466 'Aeolus' and Dr Harding; 467 letter re plans for new quarantine buildings; 627-637 ship reports and lists (RS555); 636 1846 return of deaths; 810 quarantine regulations; 828 Robert Tyner; 834 PI and fog alarm; 836 PI ship quarantine list 31 May 1847* (various) [NEW]
  - What it is: PANB copy photographs of documents and illustrations. Most are viewable; a few images fail to load (317, 466, 545, 636, 650, 828, 834).
  - Digitized: Y (mostly) — https://archives.gnb.ca/en-ca/collections/details?level=0&key=6422
  - Local copy: `PANB_images/PANB_P110-*.jpg (22 files)`
  - Why it matters: Copies of key documents in one place.

- **P774 Harding Family fonds** — *62 photographs incl. Dr William Stenning Harding (PI physician 1847 to the 1890s); family of Dr George J. Harding, Health Officer in 1847* (c.1860-1910) [NEW]
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=0&key=9495
  - Why it matters: Portraits of the 1847 health officers' family.

</details>

#### Cemeteries & burials

<details>
<summary>Show the full section</summary>

- **P110\257 (photo of NBM original)** — *Plan of Partridge Island and the Site of the Works Thereon, Thomas O'Keleher (Kelleher), 1848 [same plan Whalen 1980 dates Crown Land Office, Fredericton, 6 Oct 1847]* (1847-48 (photo n.d.)) [NEW] — **Top-15 #1**
  - What it is: PANB copy photograph of the NBM manuscript plan. Shows the lighthouse in its fortified enclosure, signal flag, fog bell, doctor's residence and garden, barn, old artillery barracks, landing steps, 'sick houses' along the south shore and, at the WEST END, a yellow-shaded 'Grave yard' with an oval enclosure plus two red-shaded 'Pit No. 1' and 'Pit No. 2'. Marginal P.S. (read from the scan): 'The grave yard shown above shaded yellow is where the deceased emigrants of late years are buried. Is rocky in general with very light soil. Pitts No. 1 & 2, shown above and shaded red, are those in which the bodies of the deceased emigrants of 1847 were hurled together. An awful circumstance!' Area given as 27 a. 3 r. 13 p., 'owned by Government and in charge of the Ordnance Department'. Bearings and chainages are written along the shore traverse.
  - Digitized: Y (1920x1280 photo of the plan) — https://archives.gnb.ca/en-ca/collections/details?level=5&key=906623
  - Local copy: `PANB_images/PANB_P110-257.jpg; also PANB_IrishPortal_Quarantine_PI/04_Item-01-1-A-P110-257-Kelleher-Map-Partridge-Island.jpg (higher resolution)`
  - Why it matters: THE single most important burial-location document found: a near-contemporary surveyed plan placing the 1847 mass-burial pits and the earlier emigrant graveyard at the west end, with survey bearings that could let it be georeferenced to the LiDAR. It settles the 'west end vs south-east corner' question for 1847 in favour of the west end and SW tip.

- **P211\2\13531** — *4 Burial Site Plans for Partridge Island, including a Site Map of Partridge Island* (1985) [NEW] — **Top-15 #2**
  - What it is: Photographic Services photographs (P211). Four plastic negatives copying burial-site plans. Scope: 'Surficial features, topography, excavations'. Not digitized online.
  - Digitized: N (negatives; order scans by reference) — https://archives.gnb.ca/en-ca/collections/details?level=5&key=795314
  - Why it matters: Probably the plans made for the 1985 reburial / memorial-marker work (Celtic Cross restoration, reinterment of exposed remains, Protestant and Jewish markers). A plan that maps excavations and burial sites in 1985 is the closest thing to a modern cemetery survey. Order first.

- **P211\1\4612** — *COPY 5 BURIAL SITE PLANS; DAVID BLACK - HIST. RESOURCES (Partridge Island topography maps)* (1983) [NEW] — **Top-15 #3**
  - What it is: Negative(s) in Photographic Services photographs, captioned 'Partridge Island topography maps'. 'Hist. Resources' probably means Saint John Heritage/Historic Resources (Harold Wright's office). 'David Black' is not identified; do NOT assume he is the UNB archaeologist D.W. Black, whose 'Partridge Island' midden (BgDr48) is a different island near Deer Island.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=5&key=787441
  - Why it matters: Five burial-site plans from 1983, before the 1985 work, may show the graveyard boundaries as they were understood (or surveyed) then. Order together with P211\2\13531.

- **P211\2\12519** — *Three men stand behind the gravestone dedicated to the Jewish immigrants that passed through Partridge Island* (1950) [NEW]
  - What it is: Plastic negative, Saint John Jewish community.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=5&key=794382
  - Why it matters: Dates a Jewish memorial stone on or for the island to 1950 or earlier, and may show its setting. Relevant to the Jewish section of the fenced cemetery.

- **P366\3259** — *A man standing with his hand on a white cross grave marker in the cemetery at the Irish Immigration Historic Site, Partridge Island / Brian Atkinson* (n.d. (c.1980s-90s)) [NEW]
  - What it is: Communications New Brunswick photographs.
  - Digitized: N (no image online) — https://archives.gnb.ca/en-ca/collections/details?level=5&key=803014
  - Why it matters: Shows a grave marker in situ within the cemetery. Could help fix the fenced plot's position.

- **RS555 B1d1 (F16226 0210-0287)** — *Catalogues of Immigrants Relieved on Poor and Immigrant Accounts* (1842) [NEW]
  - What it is: 78 page images. Per the finding aid this includes names of deceased indigent immigrants and their 'place of internment'.
  - Digitized: Y (not downloaded) — https://archives2.gnb.ca/Irish/Databases/ImmigrationRecords/Documents.aspx?culture=en-CA&F=16226&S=0210&E=0287
  - Why it matters: May name Partridge Island as a burial place for individuals in 1842. Check for 'Partridge Island' or 'Island' entries.

- **P110\544-546** — *Plan for a Special Plot in Holy Cross Cemetery at Sand Cove (3 pages, c.290 numbered names)* (n.d.) [NEW]
  - What it is: A plot plan listing names. Context not given.
  - Digitized: Y — https://archives.gnb.ca/en-ca/collections/details?level=5&key=906908
  - Local copy: `PANB_images/PANB_P110-544.jpg, -546.jpg`
  - Why it matters: Unverified lead: check whether this 'special plot' holds people moved from Partridge Island or the quarantine hospital. It may instead be an epidemic or pauper plot. Do not assume a link.

- **PANB databases** — *Saint John Burial Permits 1889-1919 (RS315A); NB Cemeteries database; Daniel F. Johnson newspaper vital statistics; Saint John Almshouse records (Irish Portal); Brenan Funeral Home (MC793)* (various) [NEW] — **Top-15 #12**
  - What it is: Online name-searchable databases. The Cemeteries database was not queryable here (ASP.NET postback).
  - Digitized: Y (indexes) — https://archives2.gnb.ca/Search/RS315A/Default.aspx?culture=en-CA
  - Why it matters: Burial permits 1889-1919 should record quarantine-station deaths and give a place of burial (island or city), covering the 1890-1914 Eastern European wave and the Jewish section.

</details>

#### Lighthouse & fog alarm


- **RG3 RS541** — *Provincial Secretary: Lighthouse Administration Records* (1812-1944) [NEW]
  - What it is: 30 cm textual + 2 architectural drawings. A. Correspondence 1830-69, 1944; B. Reports 1815-48; C. Accounts 1812-70; D. Lighthouses 1814-67. Finding aid available.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=2&key=755
  - Why it matters: Pre-Confederation lighthouse commissioners' records for Partridge Island: 1832 fire, 1840 daymark, 1841 keeper's house, 1859-60 steam whistle. The two drawings may be PI.

- **MC96** — *Thomas Timmis Vernon Smith fonds* (1857-1858) [NEW]
  - What it is: 2 architectural plans (Oromocto and New Canaan bridges). The biographical sketch credits Smith's automated steam foghorn, installed at Partridge Island in 1859.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=0&key=6890
  - Why it matters: Ties the PANB authority record to the T.T. Vernon Smith design (vs Foulis). The fonds itself has no foghorn drawing.

- **P4\3\48; P116\241; P116\22; P415\298; P93\SJ\190; P225\385** — *Fog alarm images: 'Original fog horn, Partridge Island' (1878-96); J. C. Miles sketch (c.1865); fog alarm at the barracks; 'Partridge Island fog horn burns, from pilot boat' (Feb 1954, 5 photos); HSMBC 'First Steam Fog Horn' plaque* (1865-1954) [NEW]
  - Digitized: Y (except P415\298) — https://archives.gnb.ca/en-ca/collections/details?level=5&key=558725
  - Why it matters: Visual evidence for the fog-alarm sites before and after the 1953-54 fire.

#### Military


- **P264\41; P264\232; P818 Gordon Boyd fonds** — *No. 9 Overseas Siege Battery, CEF, on Partridge Island, c.1917; Boyd album 1917-18* (1917-1918) [NEW]
  - Digitized: Y (P264); P818 album not online — https://archives.gnb.ca/en-ca/collections/details?level=5&key=996033
  - Why it matters: WWI garrison on the island. Siting of WWI guns versus graves. (WWII DND records are covered by the other worker.)

#### Heritage designation & Harold Wright


- **RG35 RS966** — *Heritage Branch Records* (1784-2013) [NEW] — **Top-15 #15**
  - What it is: 9.2 m textual, 415 photos, audio and video. Inventories, reports, plans, designation files (Historic Sites Branch RS310 before 1991). Master box list.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=2&key=5
  - Why it matters: Should hold the provincial historic-place designation file of 19 July 1988 and any provincial archaeology or heritage reports on the island. Ask PANB for the Partridge Island entries in the box list.

- **MC1357\MS3\C\5** — *Partridge Island (recording re potential tourist destination)* (1985) [NEW]
  - What it is: Textual file in MC1357.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=4&key=213527
  - Why it matters: 1985 development and tourism context, the same year as the reburial work.

- **MC2679 (Fundy Cable tapes) V19544, V18956; MC2963\MS7\F07297; P74\9-11** — *Harold Wright on Collector's Corner (Oct 1986); Remembrance Day commentary by Harold Wright (1993-96); 1975 TV news item with Harold Wright; Wright lecturing, 5 May 2008* (1975-2008) [NEW]
  - What it is: Audio-visual and photos.
  - Digitized: N (AV); Y (P74 photos) — https://archives.gnb.ca/en-ca/collections/details?level=5&key=519169
  - Why it matters: Oral record of Wright's own research.

#### Maps, plans & photos


- **MC90 John Cunningham fonds** — *Plans for the new Quarantine Station, Saint John: receiving house, stores, work rooms, police quarters (Plans No. 1-5)* (26 Jan 1848) [NEW]
  - What it is: Architectural plans by John Cunningham, sent by M. H. Perley to the Provincial Secretary. Five sheets are reproduced in the Irish Portal gallery. The fonds is dated [1822?], 1837-1848.
  - Digitized: Y (5 sheets in the gallery) — https://archives.gnb.ca/en-ca/collections/details?level=0&key=6884
  - Local copy: `PANB_IrishPortal_Quarantine_PI/62-66_Item-07-1-MC90-*`
  - Why it matters: Floor plans of the 1848 quarantine buildings. The earlier records file listed these only as 'NBM Cunningham drawings, not online'. PANB images are online now.

- **P116** — *Partridge Island (Heritage Resources Saint John) collection* ([ca.1865]-[ca.1964]) [NEW]
  - What it is: 252 photographs, all digitized. Includes the 1930 water pipeline from Negro Point to the Quarantine Wharf (P116\1-18), the wharf (1928, 1930), barracks and fog alarm (22-23), "Larry MacLaren's Dugout," 1923 (52; not on the island — a basement room at 101 Coburg Street, Saint John; see the military chapter), Celtic Cross 1927 dedication and 1936 (73-74, 254-260), lighthouse 1937 (75), WWI and WWII garrison images (183-192), the J. C. Miles sketch of the fog alarm c.1865 (241), and a 1963 visit series (243-253: stone with cross, climbing the cliff, buildings, steps and lighthouse).
  - Digitized: Y — https://archives.gnb.ca/en-ca/collections/details?level=0&key=6428
  - Local copy: `PANB_images/PANB_P116-*.jpg (42 selected); full list in archives_panb_items.csv`
  - Why it matters: Wright-era Heritage Resources photo collection, now fully catalogued online (catalogue records added Oct 2026). Good for building footprints and the cross's surroundings.

- **P60\141.1-3; P256\523; P193\34; P210\1745, 1770, 3147; P203\1; P12\100; P1\113.6; P46 (postcards); P3\71; P83\85; P256\605, 752; P341\157, 308, 323, 351; P120\24\142, 310; P194\1245, 2213, 2599; P61\413; P366\579, 741; P225\4771, 4789, 4790, 5214, 5370, 8158; P599 (Hodgson, 14 frames 1960-89); P238\956, 1057-58** — *Photographs of the island* (1851-1990) [NEW]
  - What it is: Highlights: quarantine buildings 1915 (P60\141.1-3); 1899 view from the water showing the buildings (P256\523); c.1895-98 view from the breakwater with the lighthouse (P193\34); lighthouse c.1910 (P210\1745); pupils of the Partridge Island School with teacher Jean MacCallum (P194\2213); 'Thomas McGowan of Partridge Island' (P61\413); aerials 1986 and 1990 (P366\741, 579); 1980s-90 slides of the quarantine station exterior (P225).
  - Digitized: Y (most) — https://archives.gnb.ca/en-ca/collections/search
  - Local copy: `PANB_images/ (selected)`
  - Why it matters: Dated building views to check against the 1924 plans, the Gasparac WWII plan and the LiDAR footprints.

- **MC3429\F02018; MC3429\F02011** — *Films: 'Saint John, 1947' (includes Partridge Island) and 'Saint John, 1933, 1950, 1947'* (1933-1950) [NEW]
  - What it is: Moving image.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/details?level=5&key=560297
  - Why it matters: Rare moving-image views of the station just after closure.

- **PANB cadastral map #165 (Partridge Island community page)** — *Cadastral map showing Partridge Island* (n.d.) [Known]
  - What it is: High-resolution download, 4912 x 3485.
  - Digitized: Y — https://archives.gnb.ca/en-ca/communities/saint-john/partridge-island
  - Why it matters: Grant boundaries (already in the maps catalogue as the PANB cadastral sheet).

### New Brunswick Museum Archives & Research Library (2 entries)


#### Cemeteries & burials


- **NBM Archives (original of PANB P110\257)** — *Plan of Partridge Island, and the works thereon, by order of Hon. Thomas Baillie, Surveyor General, Crown Land Office, Fredericton, 6 Oct 1847 (signed Thomas O'Keleher; PANB dates its copy 1848)* (1847) [NEW] — **Top-15 #1b**
  - What it is: The original manuscript plan, reproduced in Whalen, Archivaria 10 (1980), p.86, with the caption 'four fever sheds, the graveyard, and two pits'. A copy went to London as CO 188/102, 27 Oct 1847, encl. 7.
  - Digitized: N (print reproductions only) — https://archivaria.ca/index.php/archivaria/article/view/10812
  - Why it matters: Order a high-resolution colour scan. The yellow and red shading that marks the graveyard and pits only shows in colour, and the chainage figures need full resolution to georeference.

#### Maps, plans & photos


- **NBM: John Cunningham drawings 1848; PR2004-001.42.3-177 (1898 fog horn photo); 'Saint John: An Industrial City in Transition' item 1256; NBM-F25-62(4)** — *Quarantine buildings 1848; fog horn 1898; other views* (1848-2006) [Known]
  - What it is: Earlier passes logged these. NBM has no public online archival catalogue.
  - Digitized: Partial — http://website.nbm-mnb.ca/transition/english/details.asp?item=531
  - Why it matters: Architecture and the fog alarm.

### Library and Archives Canada (LAC) (13 entries)


#### Quarantine & Irish 1847


- **MG11 CO 188 (MIKAN 103928): CO 188/100-102 (1847), 105 (1848)** — *Colonial Office, New Brunswick original correspondence: Colebrooke's 1847 despatches with enclosures (Board of Physicians report, 28 Sep 1847 encl. 3; plan of Partridge Island, 27 Oct 1847 encl. 7; Harding and Perley reports)* (1847-1848) [NEW] — **Top-15 #7**
  - What it is: Originals at The National Archives (UK), Kew. LAC microfilm. Héritage carries only reels C-13942 to C-13954 of this series. Whether the 1847 volumes are among them was not confirmed; use LAC finding aid 90.
  - Digitized: Partial / unconfirmed — https://heritage.canadiana.ca/view/oocihm.lac_mikan_103928
  - Why it matters: A second copy of the 1847 plan and of the medical reports, possibly clearer than the NBM copy. Whalen's 1980 article is built on these volumes.

- **MG11 CO 193/39** — *New Brunswick Blue Books, 1856 (includes the Saint John Board of Health report, 1856)* (1856) [NEW]
  - What it is: LAC microfilm / TNA.
  - Digitized: N — https://archivaria.ca/index.php/archivaria/article/view/10812
  - Why it matters: Official 1847 death statistics, cited by Whalen.

- **RG29 sub-series 2, R227-141-2-E (MIKAN 193834)** — *Quarantine Division registry files (file blocks 408-3-1 to 423-3-1; vols 764-766, 769, 772-773)* (c.1870s-1930s) [Known] — **Top-15 #9**
  - What it is: Digitized on Héritage, reels T-12593 to T-12605 (e.g. T-12603). Covers the stations at Halifax, Saint John and others.
  - Digitized: Y (Héritage microfilm) — https://heritage.canadiana.ca/view/oocihm.lac_mikan_193834
  - Why it matters: Federal-era station administration, buildings and burials, including the 1938-42 closure. Browse the reels for files labelled Saint John or Partridge Island.

- **RG17 (Department of Agriculture, quarantine to 1918); RG76 (Immigration); RG29 other series** — *Federal quarantine and immigration administration, Saint John* (1867-1941) [Lead]
  - What it is: LAC Collection Search now puts automated requests behind a human-verification gate. File-level searching was not possible here; only search-engine-indexed records were seen.
  - Digitized: Unknown — https://recherche-collection-search.bac-lac.gc.ca/eng/Home/Search
  - Why it matters: Agriculture ran quarantine until 1918, so annual station reports, staff, building contracts and cemetery fencing should sit in RG17 general correspondence (indexed registers). Needs an in-person or Research Support search.

- **Passenger Lists 1865-1922 (Saint John from 1900); Immigrants at Canada (RG76)** — *LAC online databases* (1900-1935) [NEW]
  - Digitized: Y — https://recherche-collection-search.bac-lac.gc.ca/eng/Help/collectionsearchdatabases
  - Why it matters: Names of passengers detained at Saint John, 1900-1914.

#### Cemeteries & burials


- **C-35127** — *Photograph of the Celtic Cross with inscription ('...600 were buried on this Island')* (c.1927) [Known]
  - What it is: Cited by Whalen 1980 and New Ireland NB.
  - Digitized: N — https://recherche-collection-search.bac-lac.gc.ca/eng/home/record?app=FonAndCol&IdNumber=
  - Why it matters: The inscription is the source of the '600 buried' figure.

#### Lighthouse & fog alarm


- **Public Archives drawing of the first steam fog alarm (CHS Occasional Paper 9, fig. 13); 1880 lighthouse photo; MG27 I D15 (Tilley papers: Foulis letters 1859)** — *Fog alarm and lighthouse* (1859-1880) [Known]
  - What it is: Reference numbers not resolved; Collection Search blocked.
  - Digitized: N — http://parkscanadahistory.com/series/chs/9/chs9-1e.htm
  - Why it matters: The foghorn's origin.

#### Military


- **RG8 II A (item 105011), 'Ordnance Records. Reports and Returns'** — *Includes a plan of Partridge Island within the 1862 New Brunswick barracks atlas* (1862) [NEW] — **Top-15 #10**
  - What it is: Textual, architectural and cartographic.
  - Digitized: N — https://recherche-collection-search.bac-lac.gc.ca/eng/home/record?app=fonandcol&idnumber=105011
  - Why it matters: An 1862 Ordnance plan, between the 1847 and 1870s sources. May mark the graveyards. Also a lead for the user's '1813 plan'.

- **RG24 (Coast Defence 1939-45: vols 2269-2270, 2695, 2775) and DHH Fort Record Book (DHH 112.3A4 (D2))** — *[Listed by reference only; another worker is covering these]* (1939-1945) [Reference only]
  - Digitized: N — (no verified URL)
  - Why it matters: Whether the WWII works disturbed the graves.

#### Heritage designation & Harold Wright


- **RG84-A-2-a, vol. 1228, file HS6-194 (item 847038), microfilm T-14001** — *Historic Sites - Maritimes - Partridge Island Causeway - Island to St. John Link* (1954-1962) [Known]
  - What it is: Open.
  - Digitized: N (microfilm) — https://recherche-collection-search.bac-lac.gc.ca/eng/home/record?app=FonAndCol&IdNumber=847038
  - Why it matters: Mid-century access proposals.

#### Maps, plans & photos


- **RG11M 77803/39 (items 5203507, 5203510, 5203511); NMC 15993-15995** — *Partridge Island Quarantine Station: 1924 lighting and floor plans (hospital for major quarantine diseases; second-class detention building; new first-class detention building)* (1924) [Known]
  - What it is: Microfiche only.
  - Digitized: N — https://recherche-collection-search.bac-lac.gc.ca/eng/home/record?app=FonAndCol&IdNumber=5203507
  - Why it matters: Floor plans. Ask LAC for the full item list of the accession.

- **Item 3306467; copy negative PA-041823; Dept of the Interior acc. 1936-271, box 2677, N.B. 20-4-1** — *Partridge Island Quarantine Station, Saint John, N.B. (photograph)* (n.d. (pre-1936)) [NEW]
  - What it is: Copyright expired. No image online.
  - Digitized: N — https://central.bac-lac.gc.ca/.redirect?app=FonAndCol&id=3306467&lang=eng
  - Why it matters: A government photo of the station; order PA-041823.

- **Item 2837475 (C-008744); 3664289 (Admiralty chart 1551); 4125565 (NMC 607)** — *Mary G. Hall lithograph 1835; Admiralty chart; Bedell 1789 plan* (1789-1896) [Known]
  - Digitized: Partial — https://recherche-collection-search.bac-lac.gc.ca/eng/home/record?app=FonAndCol&IdNumber=2837475
  - Why it matters: Already in the maps catalogue.

### Canadiana.ca (digitized published government records) (4 entries)


#### Quarantine & Irish 1847


- **oocihm.9_00951** — *Journal of the House of Assembly of New Brunswick* (1810-1867 (52 volumes match 'Partridge Island' + quarantine)) [NEW] — **Top-15 #8**
  - What it is: Full text OCR. Includes the Health Officer's quarantine reports in appendices, the lighthouse commissioners' reports, the 1848 quarantine estimates (18 Feb 1848, p.153) and the 1854/1864 fog whistle committees.
  - Digitized: Y — https://www.canadiana.ca/view/oocihm.9_00951
  - Why it matters: Printed annual reports from the island's physicians, with 1847 burial figures.

- **oocihm.9_00948; 9_00913** — *Journal of the Legislative Council of NB (1831-67, 24 matches); Acts of the General Assembly of NB (1808-58, 37 matches)* (1808-1867) [NEW]
  - What it is: Full text.
  - Digitized: Y — https://www.canadiana.ca/view/oocihm.9_00948
  - Why it matters: Quarantine and lighthouse acts and their regulations.

- **oocihm.9_08052 (and Documents de la session 9_04051)** — *Sessional Papers of the Dominion of Canada* (1867-1900 (178 volumes match)) [NEW] — **Top-15 #11**
  - What it is: Annual reports of the Minister of Agriculture (Quarantine Saint John, the Medical Superintendent's report) and Marine and Fisheries (Partridge Island light and fog alarm). Canadiana's run ends c.1900; later years (1901-41) are in other digitized sets (Internet Archive / HathiTrust / DFO WAVES for Marine).
  - Digitized: Y — https://www.canadiana.ca/view/oocihm.9_08052_1
  - Why it matters: Yearly station returns: patients, deaths, burials, buildings. For the federal-era cemeteries this is the most systematic source.

- **Irish University Press British Parliamentary Papers, 'Emigration' volumes (aeu.00020...)** — *Emigration papers 1847-48 (copies of Colebrooke's despatches)* (1847-1849) [NEW]
  - Digitized: Y — https://www.canadiana.ca/search?q0.0=%22Partridge+Island%22+quarantine&collection=govpubs
  - Why it matters: Printed copies of CO 188 enclosures. Easier than microfilm.

### McGill University, Osler Library (1 entries)


#### Quarantine & Irish 1847


- **CA OSLER P212** — *Partridge Island Quarantine Station Collection* (1833) [NEW]
  - What it is: 0.2 cm: a doctor's note of 21 Aug 1833 allowing Mrs Campbell to leave quarantine, and a travel document (Belfast to Saint John) for her and two others. Purchased 2017.
  - Digitized: N — https://archivalcollections.library.mcgill.ca/index.php/partridge-island-quarantine-station-collection
  - Why it matters: The earliest original quarantine-release document found, and the only PI collection outside NB.

### National Library of Ireland (1 entries)


#### Quarantine & Irish 1847


- **vtls000926320** — *James P. Collins, M.D., 1824-1847* [NEW]
  - What it is: Catalogue record.
  - Digitized: Unknown — https://catalogue.nli.ie/Record/vtls000926320
  - Why it matters: Dr Collins, who died on the island in 1847.

### Canadian Museum of History (1 entries)


#### Maps, plans & photos


- **3274898** — *Vue de l'île Partridge avec le port en arrière-plan* (n.d.) [NEW]
  - Digitized: Y — https://www.historymuseum.ca/collections/archive/3274898
  - Why it matters: An extra view.

### Archivaria (journal) (1 entries)


#### Cemeteries & burials


- **Archivaria 10 (1980): 85-97** — *James M. Whalen, '"Allmost as bad as Ireland": Saint John, 1847'* (1980) [NEW]
  - What it is: Reproduces the NBM 6 Oct 1847 plan and cites CO 188/100-105, PANB Quarter Sessions, and Executive Council MG9A1 vol. 32. Describes mass burials (a huge pit for 40+ bodies in August 1847), the fever hospital 'adjacent to the burial ground', and the polluted well near the burial ground.
  - Digitized: Y (PDF downloaded) — https://archivaria.ca/index.php/archivaria/article/view/10812
  - Local copy: `publications/Archivaria_1980_Allmost_as_bad_as_Ireland_Saint_John_1847.pdf`
  - Why it matters: A scholarly key to the 1847 documents and their references.

### UNB Libraries (BNALD) (1 entries)


#### Lighthouse & fog alarm


- **28 Geo III c.4 (NB 1788)** — *An Act to provide for the Support of a Light House, to be built upon Partridge Island* (1788) [NEW]
  - What it is: Transcription PDF.
  - Digitized: Y — https://bnald.lib.unb.ca/legislation/act-provide-support-light-house-be-built-upon-partridge-island
  - Local copy: `publications/BNALD_NB_1788_c4_Lighthouse_Act.pdf`
  - Why it matters: The founding act.

### UNB Archives & Special Collections (1 entries)


#### Heritage designation & Harold Wright


- **(no PI fonds found)** — *Search of UNB's holdings via the web index found no Partridge Island fonds. UNB's NBLE bibliography cites the Nellie McGowan diary (1902, ed. Wright 1984).* [Checked]
  - Digitized: N/A — https://nble.lib.unb.ca/browse/m/william-murdoch
  - Why it matters: Low priority.

### Parks Canada / HSMBC / FHBRO (1 entries)


#### Heritage designation & Harold Wright


- **DFHD 191; FHBRO 05-191; CIS March 2001; HSMBC minutes May 1974, June 1983, June 1984; MRS 388; CHS Occ. Paper 9** — *Designation and management records* (1974-2006) [Known] — **Top-15 #14**
  - What it is: Only MRS 388, CHS 9 and the FHBRO character statement are online. No HSMBC agenda paper was found online.
  - Digitized: Partial — http://parkscanadahistory.com/series/mrs/388.pdf
  - Why it matters: The national designation rationale and any CIS cemetery mapping.

### DFO / CCG (WAVES library) (1 entries)


#### Lighthouse & fog alarm


- **List of Lights 1904 (353027), 1906 (353031); Marine annual report 1932-33 Part 2; Notices to Mariners** — *Light and fog-alarm technical records* (1904-2005) [Known]
  - Digitized: Y — https://waves-vagues.dfo-mpo.gc.ca/Library/353027.pdf
  - Why it matters: Already used in foghorn.md.

### Canadian Register of Historic Places (1 entries)


#### Heritage designation & Harold Wright


- **CRHP 12721** — *Partridge Island (provincial designation 19 Jul 1988; NHS 1974)* (1974-1988) [Known]
  - Digitized: Y — https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=12721
  - Why it matters: Character-defining elements, including the cemeteries.

### Saint John Free Public Library (local history room) (1 entries)


#### Heritage designation & Harold Wright


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — (no verified URL)
  - Why it matters: Clippings, the PIRP publications (Nellie McGowan diary 1984, Wright's books) and city directories. No online catalogue of archival files was found.

### Diocese of Saint John (Roman Catholic) Archives, Bayard Drive (1 entries)


#### Cemeteries & burials


- **(no online catalogue / not searched)** — *Holdings to request* [Lead] — **Top-15 #13**
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — (no verified URL)
  - Why it matters: Burial registers of the Cathedral (1847 burials of Irish dead, priests' visits to the island, and possibly the 1985 reinterment rite). Not online; contact required.

### Anglican Diocese of Fredericton Archives (deposited at PANB) (1 entries)


#### Cemeteries & burials


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — https://archives.gnb.ca/en-ca/collections/search
  - Why it matters: Trinity and St John's (Stone Church) burial registers. Protestant island burials may be recorded.

### Saint John Jewish Historical Museum, 91 Leinster St (1 entries)


#### Cemeteries & burials


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — (no verified URL)
  - Why it matters: Records of the Jewish section and the c.1950 memorial stone (cf. PANB P211\2\12519).

### Heritage Resources / City of Saint John (Harold Wright & Partridge Island Research Project files) (1 entries)


#### Cemeteries & burials


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — https://saintjohn.ca
  - Why it matters: Wright and PIRP working files, the six-graveyard numbered map, and 1983-85 burial plans (the originals of the PANB P211 copies). Parts were transferred to PANB as P116, P180, P243, P372 and P796.

### Nova Scotia Archives (1 entries)


#### Heritage designation & Harold Wright


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — https://archives.novascotia.ca
  - Why it matters: Not searched in depth. Low relevance (Halifax quarantine comparisons only).

### ArchivesCanada / MemoryNB / Council of Archives NB (AtoM) (1 entries)


#### Heritage designation & Harold Wright


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — https://archivescanada.accesstomemory.ca
  - Why it matters: Blocked by a browser-verification challenge from this machine. Not searched. Repeat by hand.

### Irish Canadian Cultural Association of NB (1 entries)


#### Heritage designation & Harold Wright


- **(no online catalogue / not searched)** — *Holdings to request* [Lead]
  - What it is: Contact needed; nothing was submitted.
  - Digitized: N — (no verified URL)
  - Why it matters: Holds commemorative records (1985 restoration, annual pilgrimage). Not an archive with an online catalogue.

---

## Part 4. Gaps still open

- **LAC file-level searching** (RG17 Agriculture general correspondence registers, RG42 and RG12 lighthouse files, RG76 Saint John immigration agent, RG11 Chief Architect correspondence) is blocked here by LAC's human-verification gate. Do it at a normal browser or through LAC Research Support.
- **ArchivesCanada / MemoryNB (AtoM)** were blocked by a browser check. Repeat by hand.
- **PANB government series trees** (RS555, RS541, RS966, RS9, RS24 for 1847-49) could not be expanded through the API. Their finding aids have to be requested or viewed in person, except RS555, which is fully online.
- **The NB Cemeteries database** could not be queried automatically.
- **No archive holds an 1847 burial register for the island itself** that I could find. The nearest are the RS555 death return (1846), the Emigrant Hospital list (1847-49, mainland), newspaper death lists (NB Courier 1847), and the plan's pits.

---

<p align="center"><a href="README.md">↑ Archive &amp; Sources</a> &nbsp;·&nbsp; <a href="../11-maps-and-aerials/README.md">← 11. Maps &amp; Aerials</a> &nbsp;·&nbsp; <a href="../README.md#contents">Contents</a> &nbsp;·&nbsp; <a href="../13-open-questions/README.md">13. Open Questions →</a></p>
