# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: OPTIONAL FUTURE REFERENCE ONLY: static batch-one ONNX and CPU numerical comparison.
# GUIDANCE: The earlier opset/input shape are examples; verify your actual TX2 TensorRT and supported operators.
# GUIDANCE: Export is outside the current skeleton implementation. No exported model or deployment is included.
# GUIDANCE: A sample CPU comparison cannot establish real-device accuracy, operator support or sustained performance.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# import argparse
# import sys
# from pathlib import Path
# sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
# import numpy as np
# import onnx
# import onnxruntime as ort
# import torch
# from src.model import build_model
#
# def main():
#     p=argparse.ArgumentParser();p.add_argument('--checkpoint',default='runs/baseline/model.pt');args=p.parse_args()
#     c=torch.load(args.checkpoint,map_location='cpu',weights_only=True)
#     model=build_model(len(c['labels']),width=c['width'],max_parameters=c['max_parameters'])
#     model.load_state_dict(c['state_dict']);model.eval()
#     x=torch.randn(1,3,c['size'],c['size']);out=Path(args.checkpoint).with_suffix('.onnx')
#     torch.onnx.export(model,x,str(out),opset_version=11,input_names=['image'],output_names=['logits'],do_constant_folding=True)
#     onnx.checker.check_model(onnx.load(str(out)))
#     session=ort.InferenceSession(str(out),providers=['CPUExecutionProvider'])
#     actual=session.run(None,{'image':x.numpy()})[0]
#     with torch.no_grad():expected=model(x).numpy()
#     np.testing.assert_allclose(actual,expected,rtol=1e-3,atol=1e-4)
#     print('Static batch-one ONNX verified:',out,'(TensorRT TX2 validation still required)')
#
# if __name__=='__main__':main()
# END EARLIER DRAFT
