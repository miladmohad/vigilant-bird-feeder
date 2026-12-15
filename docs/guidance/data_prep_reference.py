# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: Study individual-photo licensing, bounded requests, attribution and observation-level splits.
# GUIDANCE: Choose your own scope privately. The earlier region/species configuration is deliberately excluded.
# GUIDANCE: The old numeric limits, sampling order and split ratios are examples, not project defaults.
# GUIDANCE: Before implementing: handle cached-file validation, near duplicates, source changes, and metadata privacy.
# GUIDANCE: This draft can leave small/rejected files on disk; design cleanup and provenance handling yourself.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# """Small licensed-photo fetcher. No login, secrets, or observation coordinates saved."""
# import argparse
# import hashlib
# import json
# import random
# import time
# import urllib.parse
# import urllib.request
# from datetime import datetime, timezone
# from pathlib import Path
# from PIL import Image
#
# LICENSES = {"cc0": "https://creativecommons.org/publicdomain/zero/1.0/", "cc-by": "https://creativecommons.org/licenses/by/4.0/"}
# USER_AGENT = "vigilant-bird-feeder-educational/0.1 (bounded dataset fetch)"
#
# def get(url, limit=12000000):
#     for attempt in range(4):
#         try:
#             with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=30) as response:
#                 data = response.read(limit + 1)
#                 if len(data) > limit:
#                     raise ValueError("Response exceeded size limit")
#                 return data
#         except urllib.error.HTTPError as error:
#             if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
#                 raise
#             time.sleep(min(30, 2 ** (attempt + 1)))
#     raise RuntimeError("No response")
#
# def split_rows(rows, seed):
#     # One photo per observation, globally unique photo IDs and byte hashes.
#     grouped = {}
#     for row in rows:
#         grouped.setdefault(row['class_id'], []).append(row)
#     for items in grouped.values():
#         items.sort(key=lambda r: r['observation_id'])
#         random.Random(seed).shuffle(items)
#         if len(items) < 10:
#             raise ValueError("Need at least 10 photos per class for a train/val/test smoke split")
#         holdout = max(2, round(len(items) * .2))
#         for i, row in enumerate(items):
#             row['split'] = 'test' if i < holdout else 'val' if i < holdout * 2 else 'train'
#     return rows
#
# def main():
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--config', default='configs/starter.json')
#     parser.add_argument('--per-class', type=int)
#     args = parser.parse_args()
#     config = json.loads(Path(args.config).read_text())
#     count = args.per_class or config['photos_per_class']
#     if count < 10 or count > 500:
#         parser.error('Use 10–500 per class; larger collections need a reviewed sampling plan')
#     if not set(config['licenses']).issubset(LICENSES):
#         parser.error('This fetcher accepts CC0 and CC-BY only')
#     rows, seen_ids, seen_hashes = [], set(), set()
#     for item in config['classes']:
#         accepted = 0
#         for page in range(1, 21):
#             query = urllib.parse.urlencode({
#                 'taxon_id': item['taxon_id'], 'place_id': ','.join(map(str, config['place_ids'])),
#                 'quality_grade': 'research', 'photos': 'true', 'photo_license': ','.join(config['licenses']),
#                 'captive': 'false', 'per_page': 100, 'page': page, 'order_by': 'id', 'order': 'desc',
#             })
#             result = json.loads(get('https://api.inaturalist.org/v1/observations?' + query))
#             time.sleep(1.1)  # Conservative pacing; images fetched serially as well.
#             if not result['results']:
#                 break
#             for obs in result['results']:
#                 taxon = obs.get('taxon') or {}
#                 if taxon.get('id') != item['taxon_id'] or obs.get('quality_grade') != 'research':
#                     continue
#                 for photo in obs.get('photos', []):
#                     license_code = photo.get('license_code')
#                     if license_code not in config['licenses'] or photo['id'] in seen_ids:
#                         continue
#                     url = photo['url'].replace('/square.', '/medium.')
#                     parsed = urllib.parse.urlparse(url)
#                     if parsed.scheme != 'https' or parsed.hostname not in {'inaturalist-open-data.s3.amazonaws.com', 'static.inaturalist.org'}:
#                         continue
#                     path = Path('data/images') / str(item['taxon_id']) / (str(photo['id']) + '.jpg')
#                     path.parent.mkdir(parents=True, exist_ok=True)
#                     try:
#                         blob = path.read_bytes() if path.exists() else get(url)
#                         digest = hashlib.sha256(blob).hexdigest()
#                         if digest in seen_hashes:
#                             continue
#                         path.write_bytes(blob)
#                         with Image.open(path) as image:
#                             image.verify()
#                         with Image.open(path) as image:
#                             if min(image.size) < 160:
#                                 continue
#                     except Exception as error:
#                         print('Skipped photo', photo['id'], type(error).__name__)
#                         continue
#                     rows.append({
#                         'class_id': str(item['taxon_id']), 'class_name': item['name'],
#                         'scientific_name': taxon['name'], 'observation_id': obs['id'],
#                         'observation_url': 'https://www.inaturalist.org/observations/' + str(obs['id']),
#                         'photo_id': photo['id'], 'photo_url': url,
#                         'attribution': photo.get('attribution', ''), 'license': license_code,
#                         'license_url': LICENSES[license_code], 'sha256': digest, 'path': path.as_posix(),
#                         'retrieved_utc': datetime.now(timezone.utc).isoformat(),
#                     })
#                     seen_ids.add(photo['id']); seen_hashes.add(digest)
#                     accepted += 1
#                     time.sleep(.3)
#                     break
#                 if accepted >= count:
#                     break
#             if accepted >= count:
#                 break
#         print(item['name'], accepted, flush=True)
#         if accepted < count:
#             raise RuntimeError('Insufficient licensed photos; reduce count or change region deliberately')
#     rows = split_rows(rows, config['seed'])
#     Path('data/manifest.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in rows))
#     Path('data/summary.json').write_text(json.dumps({
#         'images': len(rows), 'classes': config['classes'], 'licenses': config['licenses'],
#         'per_class': count, 'split_seed': config['seed'], 'source': 'iNaturalist API v1',
#         'purpose': 'Pipeline smoke dataset, not a validated recognition benchmark',
#     }, indent=2) + '\n')
#     print('Saved', len(rows), 'photos; manifest contains attribution but no coordinates.')
#
# if __name__ == '__main__':
#     main()
# END EARLIER DRAFT
