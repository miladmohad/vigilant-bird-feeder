# Public repository boundary

Keep public: generic source, placeholders, high-level hardware constraints,
redacted documentation and intentionally reviewed non-sensitive results.

Keep private: home/neighborhood location, camera footage, GPS/EXIF, camera URLs,
IP addresses, device serials, account details, Wi-Fi credentials, tokens, keys,
private configs and unreviewed logs/notebook outputs.

`.gitignore` is a convenience, not access control. It does not protect files already
tracked or prevent force-adds. Inspect `git status`, `git diff --cached --stat`, and
`git diff --cached` before every push. Check filenames, notebook metadata and image
metadata as well as visible text. Never assume a private Codespace makes committed
files private when the repository is public.

If later using iNaturalist, inspect the individual photo license and retain creator
credit/source/license records. An observation license is not necessarily its photo
license. Avoid storing coordinates or full raw API responses in the public tree;
source links can themselves reveal observation locations. No iNaturalist data or
manifest is included in this skeleton.

Use no public port forwarding for camera, SSH or notebooks. No network service,
cloud deployment or camera access is configured here. If a secret reaches public
Git, revoke it; removing the current file alone does not remove historical exposure.
