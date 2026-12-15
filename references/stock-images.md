# Stock images

Read this when a page needs a photograph, illustration or artwork you don't have. The Unsplash connector is one source; these are the others. The rules in `visuals.md` still decide *what* the image is (one sentence, the physical subject, one decisive photo); this file decides *where* to find it.

Search sources with `curl`/`Invoke-RestMethod`. Always **download** the chosen file into the project's images folder (never hotlink; Pixabay URLs expire). Keep a credit note (source, author, licence, page URL) next to the image or in the project's notes/client doc.

Pick the source by need:
- Modern lifestyle / business / product photos: Unsplash connector, Pixabay, Pexels
- Illustrations / vectors: Pixabay (`image_type=illustration` or `vector`), Unsplash `search_illustrations`
- Places, landmarks, historic / documentary: Wikimedia Commons, Openverse
- Classic paintings, artefacts, textures with character: The Met, Art Institute of Chicago

Search 2–3 sources, compare, then choose. Prefer landscape ≥1920px wide for heroes.

## Keys

Use the environment variable first. If it isn't set in the current shell, read the user-level value:
PowerShell: `[Environment]::GetEnvironmentVariable('PIXABAY_API_KEY','User')`.
If it isn't set on this machine at all, use the stored key below. This repo is private on purpose: the user chose to keep the keys here so the skill works on every laptop. Never copy these keys into a project, a page, a published artifact, a commit to any other repo, or an outside request other than the API they belong to. If this repo is ever made public, rotate the keys first.

- `PIXABAY_API_KEY`: stored key `50229569-a1a181eccf90c25b702752116`
- `PEXELS_API_KEY`: no stored key yet. If missing, skip Pexels and say so.

## Endpoints

**Pixabay** (licence: Pixabay Content License, no credit required)
`https://pixabay.com/api/?key=$KEY&q=QUERY&image_type=photo&orientation=horizontal&min_width=1920&safesearch=true&per_page=20`
Use `largeImageURL` (1280px) or `imageURL`/`fullHDURL` if present. `pageURL`, `user` for credit.

**Pexels** (Pexels License, credit appreciated)
`curl -H "Authorization: $PEXELS_API_KEY" "https://api.pexels.com/v1/search?query=QUERY&orientation=landscape&per_page=20"`
Use `photos[].src.original` or `src.large2x`; `photographer`, `url` for credit.

**Wikimedia Commons** (no key; licences vary: CC BY / BY-SA need attribution, check each)
`https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrsearch=QUERY&gsrlimit=20&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1920`
Licence in `extmetadata.LicenseShortName`, author in `extmetadata.Artist`. Send a User-Agent header (generic, e.g. `stock-images-skill/1.0`). Use curl (Bash), not Windows PowerShell 5.1. As of 2026-12-16 this machine's network resets TLS connections to commons.wikimedia.org: if it fails, use Openverse instead (it indexes most Commons images).

**Openverse** (no key, rate-limited; aggregates CC images)
`https://api.openverse.org/v1/images/?q=QUERY&license_type=commercial&size=large&page_size=20`
Use `url`; `license`, `creator`, `foreign_landing_url`, `attribution` for credit.

**The Met Open Access** (no key; use only `isPublicDomain: true`, CC0)
1. `https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&q=QUERY&limit=20&offset=0` → `objectIDs` (the old v1/search was retired 2026-10-01)
2. `https://collectionapi.metmuseum.org/public/collection/v1/objects/ID` → `primaryImage` (full), `title`, `artistDisplayName`. Fetch only the first ~10 IDs.

**Art Institute of Chicago** (no key; use only `is_public_domain: true`, CC0)
`https://api.artic.edu/api/v1/artworks/search?q=QUERY&query[term][is_public_domain]=true&fields=id,title,artist_display,image_id,is_public_domain&limit=20`
Image: `https://www.artic.edu/iiif/2/IMAGE_ID/full/1686,/0/default.jpg` (or `843,` for smaller).

## Rules

- Never use an image whose licence is unclear, non-commercial (NC) or no-derivatives (ND) for client sites.
- Don't use images showing recognisable brands/logos or identifiable people in sensitive contexts.
- Look at the downloaded image (Read tool) before using it, to confirm it fits.
- Optimise for web after download if large (convert to WebP / resize) when the project allows.
