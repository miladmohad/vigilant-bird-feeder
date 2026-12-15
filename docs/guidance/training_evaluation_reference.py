# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: Study preprocessing, frozen features/BN, validation-based checkpoints and a held-out confusion matrix.
# GUIDANCE: The earlier hyperparameters, framework, ImageNet normalization and architecture are not selected for you.
# GUIDANCE: The prior draft bundles evaluation at the end of training; your skeleton has separate train/evaluate stubs.
# GUIDANCE: Review crop effects on small birds, observer/site/time leakage, unknown classes and per-class reporting.
# GUIDANCE: A fine-tuning optimizer/learning-rate policy and input/argument validation still need deliberate design.
# GUIDANCE: No training, fine-tuning or checkpoint evaluation was run from this draft.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# import argparse
# import json
# import random
# import sys
# from pathlib import Path
# sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
# import torch
# from PIL import Image
# from torch.utils.data import Dataset, DataLoader
# from torchvision import transforms
# from src.model import build_model
#
# class Birds(Dataset):
#     def __init__(self, rows, labels, training, size):
#         self.rows, self.labels = rows, labels
#         ops = [transforms.RandomResizedCrop(size, scale=(.7, 1)), transforms.RandomHorizontalFlip()] if training else [transforms.Resize(size + 24), transforms.CenterCrop(size)]
#         self.transform = transforms.Compose(ops + [transforms.ToTensor(), transforms.Normalize([.485,.456,.406], [.229,.224,.225])])
#     def __len__(self): return len(self.rows)
#     def __getitem__(self, index):
#         row = self.rows[index]
#         with Image.open(row['path']) as image: tensor = self.transform(image.convert('RGB'))
#         return tensor, self.labels.index(row['class_id'])
#
# def main():
#     p = argparse.ArgumentParser()
#     p.add_argument('--epochs', type=int, default=5); p.add_argument('--batch-size', type=int, default=8)
#     p.add_argument('--size', type=int, default=160); p.add_argument('--width', type=float, default=1.0)
#     p.add_argument('--max-parameters', type=int, default=2500000)
#     p.add_argument('--scratch', action='store_true', help='No pretrained weight download; narrower models require this')
#     p.add_argument('--fine-tune', action='store_true'); p.add_argument('--out', default='runs/baseline')
#     args = p.parse_args()
#     random.seed(42); torch.manual_seed(42); torch.set_num_threads(2)
#     rows = [json.loads(line) for line in Path('data/manifest.jsonl').read_text().splitlines()]
#     labels = sorted({r['class_id'] for r in rows})
#     for split in ('train', 'val', 'test'):
#         for label in labels:
#             if not any(r['class_id']==label and r['split']==split for r in rows): raise ValueError('Missing class in split')
#     loaders = {split: DataLoader(Birds([r for r in rows if r['split']==split], labels, split=='train', args.size), batch_size=args.batch_size, shuffle=split=='train', num_workers=0) for split in ('train','val','test')}
#     model = build_model(len(labels), pretrained=not args.scratch, width=args.width, max_parameters=args.max_parameters)
#     if not args.fine_tune:
#         for param in model.features.parameters(): param.requires_grad = False
#     optimizer = torch.optim.Adam((p for p in model.parameters() if p.requires_grad), lr=1e-3)
#     loss_fn = torch.nn.CrossEntropyLoss()
#     out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
#     metadata = {'labels': labels, 'class_names': {r['class_id']:r['class_name'] for r in rows}, 'size':args.size, 'width':args.width, 'parameters':sum(p.numel() for p in model.parameters()), 'trainable_parameters':sum(p.numel() for p in model.parameters() if p.requires_grad), 'max_parameters':args.max_parameters, 'pretrained':not args.scratch}
#     print(metadata, flush=True)
#     history=[]; best=-1
#     for epoch in range(args.epochs):
#         record={'epoch':epoch+1}
#         for split in ('train','val'):
#             model.train(split=='train')
#             if split=='train' and not args.fine_tune: model.features.eval()  # Freeze BN statistics too.
#             correct=total=0; loss_sum=0.
#             with torch.set_grad_enabled(split=='train'):
#                 for images, target in loaders[split]:
#                     prediction=model(images); loss=loss_fn(prediction,target)
#                     if split=='train': optimizer.zero_grad();loss.backward();optimizer.step()
#                     correct+=(prediction.argmax(1)==target).sum().item();total+=len(target);loss_sum+=loss.item()*len(target)
#             record[split+'_accuracy']=correct/total;record[split+'_loss']=loss_sum/total
#         history.append(record);print(record,flush=True)
#         if record['val_accuracy']>best:
#             best=record['val_accuracy'];torch.save({'state_dict':model.state_dict(),**metadata},out/'model.pt')
#     checkpoint=torch.load(out/'model.pt',map_location='cpu',weights_only=True);model.load_state_dict(checkpoint['state_dict']);model.eval()
#     confusion=torch.zeros(len(labels),len(labels),dtype=torch.int64)
#     with torch.no_grad():
#         for images,target in loaders['test']:
#             for truth,pred in zip(target,model(images).argmax(1)):confusion[truth,pred]+=1
#     metrics={'metadata':metadata,'history':history,'test_accuracy':confusion.diag().sum().item()/confusion.sum().item(),'test_confusion_matrix':confusion.tolist(),'label_order':labels,'warning':'Tiny pilot set; not a deployment accuracy claim'}
#     (out/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
#     print('Saved model and held-out test metrics to',out)
#
# if __name__=='__main__':main()
# END EARLIER DRAFT
