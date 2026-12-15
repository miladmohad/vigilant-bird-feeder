# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: Illustrates offline still-image preprocessing and a closed-set candidate score.
# GUIDANCE: No model, private image, live stream address or camera integration is provided.
# GUIDANCE: Match preprocessing exactly to your eventual training pipeline; avoid duplicated divergent transforms.
# GUIDANCE: Softmax is not a calibrated bird-presence/unknown-species detector. Design that policy separately.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# """Run on a private still image; no camera app or stream credentials required."""
# import argparse,json
# from pathlib import Path
# import numpy as np
# import onnxruntime as ort
# from PIL import Image
#
# def main():
#     p=argparse.ArgumentParser();p.add_argument('image');p.add_argument('--model',default='runs/baseline/model.onnx');p.add_argument('--metrics',default='runs/baseline/metrics.json');args=p.parse_args()
#     info=json.loads(Path(args.metrics).read_text())['metadata'];size=info['size']
#     # Match validation: short side size+24, aspect preserving, then center crop.
#     with Image.open(args.image) as im:
#         im=im.convert('RGB');w,h=im.size;scale=(size+24)/min(w,h)
#         im=im.resize((int(w*scale),int(h*scale)),Image.Resampling.BILINEAR)
#         left=(im.width-size)//2;top=(im.height-size)//2
#         x=np.asarray(im.crop((left,top,left+size,top+size)),dtype=np.float32)/255
#     x=((x-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32)).transpose(2,0,1)[None]
#     logits=ort.InferenceSession(args.model,providers=['CPUExecutionProvider']).run(None,{'image':x})[0][0]
#     scores=np.exp(logits-logits.max());scores/=scores.sum();i=int(scores.argmax());label=info['labels'][i]
#     print(json.dumps({'candidate':info['class_names'][label],'score':float(scores[i]),'warning':'Closed-set candidate only; confidence does not establish bird presence.'}))
#
# if __name__=='__main__':main()
# END EARLIER DRAFT
