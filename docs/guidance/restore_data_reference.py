# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: Illustrates restoring a reviewed manifest with host/path checks and SHA-256 verification.
# GUIDANCE: No manifest, observation links, photos, private path values or original region config is supplied.
# GUIDANCE: Review current licensing and unavailable/changed-source behavior before writing your restore tool.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# """Restore exactly the public manifest's licensed photos and verify hashes."""
# import hashlib
# import json
# import time
# from pathlib import Path
# from urllib.parse import urlparse
# from fetch_inaturalist import get
#
# def main():
#     rows = [json.loads(line) for line in Path('data/manifest.jsonl').read_text().splitlines()]
#     for row in rows:
#         path = Path(row['path'])
#         if path.is_absolute() or '..' in path.parts or path.parts[:2] != ('data', 'images'):
#             raise ValueError('Unsafe manifest path')
#         u = urlparse(row['photo_url'])
#         if u.scheme != 'https' or u.hostname not in {'inaturalist-open-data.s3.amazonaws.com', 'static.inaturalist.org'}:
#             raise ValueError('Unexpected photo host')
#         if row['license'] not in {'cc0', 'cc-by'}:
#             raise ValueError('Unapproved license')
#         blob = path.read_bytes() if path.exists() else get(row['photo_url'])
#         if hashlib.sha256(blob).hexdigest() != row['sha256']:
#             raise ValueError('Photo changed: review licensing/content and regenerate manifest deliberately')
#         path.parent.mkdir(parents=True, exist_ok=True); path.write_bytes(blob)
#         time.sleep(.3)
#     print('Verified/restored', len(rows), 'photos')
#
# if __name__ == '__main__':
#     main()
# END EARLIER DRAFT
