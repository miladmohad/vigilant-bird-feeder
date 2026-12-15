# COMMENTED GUIDANCE ONLY — no executable statements.
# Origin: earlier local draft before the skeleton-only scope correction.
# Nothing here is imported by the project, setup, tests, or devcontainer.
# Do not uncomment wholesale: choose your design and implement it in src/bird_feeder/.
#
# GUIDANCE: HISTORICAL OPTION ONLY: the earlier draft used torchvision MobileNetV2.
# GUIDANCE: This is not a selected architecture or a recommendation to retain it.
# GUIDANCE: The previous width and 2,500,000-parameter limit are historical examples, not current requirements.
# GUIDANCE: Choose your own architecture and measured TX2 memory/latency/parameter budget first.
# GUIDANCE: Pretrained weights, their license, operators and target compatibility require your own review.
#
# BEGIN EARLIER DRAFT (every original line is commented)
# """ReLU6 MobileNetV2 backbone: avoid newer operators on legacy TensorRT."""
# from torch import nn
# from torchvision.models import mobilenet_v2, MobileNet_V2_Weights
#
# def build_model(classes, pretrained=False, width=1.0, max_parameters=2500000):
#     if pretrained and width != 1.0:
#         raise ValueError('torchvision pretrained MobileNetV2 weights require width=1.0')
#     model = mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT if pretrained else None, width_mult=width)
#     model.classifier[1] = nn.Linear(model.last_channel, classes)
#     parameters = sum(p.numel() for p in model.parameters())
#     if parameters > max_parameters:
#         raise ValueError('Parameter budget exceeded: %d > %d' % (parameters, max_parameters))
#     return model
# END EARLIER DRAFT
