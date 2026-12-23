# Provenance

Retrieved 23 December 2026, User-Agent `DataHub (+https://datahub.io)`. No key, login or consent notice.

| File | URL | Last modified | sha256 |
| --- | --- | --- | --- |
| MB_SMB_D_BMB_ann.csv | https://thredds.geus.dk/thredds/fileServer/MassBalance/MB_SMB_D_BMB_ann.csv | 22 December 2026, 07:57 UTC | 8768b08b3d4ee9bbf86225bf5947434ee064be728e404ae07b39682589d90b64 |

`last-modified.json` holds the date the server gave for the file; the build uses it to tell which years are over.

## Terms

- Dataset page (https://doi.org/10.22008/FK2/OHI23Z, version 895.1): "License/Data Use Agreement: CC-BY 4.0", linking to http://creativecommons.org/licenses/by/4.0. "Our Community Norms as well as good scientific practices expect that proper credit is given via citation."
- Citation asked for: "When citing this product please include this phrase: PROMICE mass balance product (Larsen et al., 2026, Mankoff et al. 2021)."
- THREDDS catalog, Mass balance: rights "Freely available".

## Why THREDDS and not the Dataverse files

https://dataverse.geus.dk/robots.txt has "Disallow: /" for every user agent, with only the home page, dataset pages, dataverse pages, site map and thumbnails allowed. `/api/`, where the files are, is not allowed, so no file was fetched from there. The dataset page itself says "Daily updates have been moved to the GEUS thredds server: https://thredds.geus.dk/". That server has no robots.txt (404) and shows no terms or consent notice against scripts. Its general notice reserves the right to block addresses "that cause excessive traffic"; this job makes one 29 KB request a month.

The two copies can differ: Dataverse is refreshed once a year, THREDDS daily.

## Left out

- The daily file (MB_SMB_D_BMB.csv): surface errors are negative on days of net melt (3,070 days) and basal melt is zero on three days in February 2026. The yearly surface error is the sum of those signed daily errors, which is why it is too small in heavy-melt years.
- Region and sector files: NetCDF only, 8 MB and 18 MB.
- The columns for the three weather models. Before 1986 they only repeat the reconstruction.
