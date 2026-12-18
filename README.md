# SCG-HMH Concepts - Latest Papers Archive (deduplicated)

This repository holds the **latest published version of every paper** in the SCG-HMH Zenodo community, grouped by concept, with **no duplicate files**. It was assembled on 18 December 2026 from:

- Zenodo community: https://zenodo.org/communities/scg-hmh
- YouTube channel: https://www.youtube.com/@morgansmart_SCG-HMH_Generator
- Website: https://the-scg-hmh-concepts.co.uk

## How it was deduplicated

1. The community held **49 records** counting every version, belonging to **40 distinct papers (Zenodo concepts)**. For each paper only its latest published version is used; the 9 superseded older versions are listed at the end of [MANIFEST.md](MANIFEST.md).
2. **9 records** whose files are an exact subset of a later record were left out, because all of their files are already in a later record.
3. Where the same file (same MD5) still appeared in more than one record, **only the copy in the newest record** was kept, and the earlier copies were removed (77 duplicate copies).

The result is **31 record folders** holding **155 files**, all byte-distinct. **Every file from all 40 latest community records is still present exactly once**; only repeated copies were removed. [MANIFEST.md](MANIFEST.md) lists every removed copy and where the kept copy is.

## Where Guardian and the Gigafactory concept are

- **Guardian** (18644753, *Proactive Healthcare - Fighting the affects of aging*): its 3 files are inside record **18916931**, in `02_TITAN_Starship_and_Space_Habitats/2026-03-09_18916931_consolidated-concepts-what-i-think-the-future-should-look-like/` (the files named "Proactive Healthcare - Fighting the affects of aging ...").
- **The SCG-HMH Giga factory Concept** (18925333): all of its files are also inside 18916931, but 11 of its 20 files were repeated again in the newer bench-scale prototype record 19171590. Because the newest copy is the one kept, its files are now split: **9 in 18916931** (`02_TITAN_Starship_and_Space_Habitats/2026-03-09_18916931_.../`) and **11 in 19171590** (`01_Generator_and_Gigafactory/2026-03-23_19171590_single-module-bench-scale-prototype/`). MANIFEST.md lists each Gigafactory file and where it is.

## Folder guide

| Folder | Contents | Record folders |
|---|---|---:|
| [01_Generator_and_Gigafactory](01_Generator_and_Gigafactory/) | The SCG-HMH generator: framework papers, bench-scale prototype (which also holds part of the Gigafactory files), 4x module, stripped-nuclei extension, cryocompressor, closed derivative chains v6-v8, and the whole-system ionisation-threshold paper | 17 |
| [02_TITAN_Starship_and_Space_Habitats](02_TITAN_Starship_and_Space_Habitats/) | The SCG-HMH spaceship, TITAN starship integration, and the consolidated-concepts records (including the Guardian files and part of the Gigafactory files) | 6 |
| [03_Time_Travel_and_Unified_Field_Theory](03_Time_Travel_and_Unified_Field_Theory/) | Time travel / closed timelike curves, DPMG, the negative-energy dominant vacuum, the paired-field unified framework, solar wind and coronal heating | 5 |
| [04_Magnets_and_HTS_Manufacturing](04_Magnets_and_HTS_Manufacturing/) | Unified UK HTS scale-manufacturing platform, rare-earth-free magnets, and Cryo-CMOS integration (open prior-art release, 14 Dec 2026) | 1 |
| [05_Additional_Community_Works](05_Additional_Community_Works/) | The Morgan-Ara partnership record / Continuity Seed (22113919) and *Sentience and the Cogito* (24067443) | 2 |

Each paper sits in its own folder named `<publication date>_<Zenodo record ID>_<short title>`, and the files inside keep their original Zenodo filenames. Because duplicates were removed, a record folder holds only the files of that record that are not repeated in a newer record.

## Files

- [MANIFEST.md](MANIFEST.md): every included record with category, title, publication date, record ID, DOI, concept DOI, authors and kept files with size and MD5; the records left out; every removed duplicate copy; and the superseded versions.
- [CHECKSUMS_MD5.txt](CHECKSUMS_MD5.txt): MD5 of every paper file, in `md5sum -c` format. Run `md5sum -c CHECKSUMS_MD5.txt` from the repository root to verify.
- [LICENSE](LICENSE): CC BY 4.0 licence notice.

## Licence and attribution

All records in the SCG-HMH community are published on Zenodo under **Creative Commons Attribution 4.0 International (CC BY 4.0)**: https://creativecommons.org/licenses/by/4.0/

You may share and adapt this material for any purpose, including commercially, as long as you give appropriate credit to the authors (Morgan Elliott Smart, with co-authors as listed on each record), link to the licence, and say if changes were made. Please cite each paper by its Zenodo DOI, which is listed in MANIFEST.md.

## Notes

- Files are copied exactly as published on Zenodo; nothing has been edited. Original spellings in titles and filenames are kept.
