# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: Prior test ideas only: output/parameter checks, deterministic splits and manifest metadata.
# GUIDANCE: These comments are not runnable or collected tests and do not verify a model in this scaffold.
# GUIDANCE: Choose meaningful assertions after defining your own model/data contracts.
# GUIDANCE: Extend with actual hash/content verification, leakage checks, negatives and device benchmarks.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# import importlib.util
# import json
# import sys
# import unittest
# from pathlib import Path
# sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
# from src.model import build_model
# spec=importlib.util.spec_from_file_location('fetcher','scripts/fetch_inaturalist.py')
# fetcher=importlib.util.module_from_spec(spec);spec.loader.exec_module(fetcher)
#
# class PipelineTests(unittest.TestCase):
#     def test_parameter_budget_and_output(self):
#         import torch
#         torch.set_num_threads(2)
#         for width in [1.0,.35]:
#             model=build_model(6,width=width).eval()
#             with torch.no_grad(): self.assertEqual(tuple(model(torch.zeros(1,3,160,160)).shape),(1,6))
#         with self.assertRaises(ValueError):build_model(6,max_parameters=10)
#     def test_split_determinism(self):
#         rows=[{'class_id':str(c),'observation_id':c*100+i} for c in range(2) for i in range(30)]
#         a=fetcher.split_rows([dict(r) for r in rows],42)
#         b=fetcher.split_rows([dict(r) for r in rows],42)
#         self.assertEqual(a,b)
#         for c in ['0','1']:
#             self.assertEqual({s:sum(r['split']==s and r['class_id']==c for r in a) for s in ['train','val','test']},{'train':18,'val':6,'test':6})
#     def test_manifest_when_present(self):
#         path=Path('data/manifest.jsonl')
#         if not path.exists():self.skipTest('Fetch or restore dataset first')
#         rows=[json.loads(line) for line in path.read_text().splitlines()]
#         for key in ['observation_id','photo_id','sha256']:
#             self.assertEqual(len({r[key] for r in rows}),len(rows))
#         for row in rows:
#             self.assertIn(row['license'],{'cc0','cc-by'})
#             self.assertTrue(row['attribution'])
#             self.assertFalse(any(k in row for k in ['latitude','longitude','location','geojson','user']))
#
# if __name__=='__main__':unittest.main()
# END EARLIER DRAFT
