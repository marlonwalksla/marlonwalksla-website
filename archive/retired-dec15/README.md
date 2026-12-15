# Retired Dec 15, 2026 (Sunlit Wave 3 teardown, test branch)
- `global-vars.css`: no page loads it (its rules were copied into site.css on Oct 30; the Sunlit pages use sunlit-core.css).
- `map-v2.html`, `passport-collections.json`, `passports.json`: the old LA Map embed and its data. /maps and /mapa-los-angeles 301 to /guides and /guias, so nothing reads them. This removes the last raw.githubusercontent.com fetch for passport data.
These still exist on `main` and `live` until Marlon approves the go-live; delete them there in the same release.
