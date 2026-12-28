# Lightweight Review Classifier

> 此为 [ScholarAgent](https://github.com/yshihao636/ScholarAgent) 演示工作流的最小可控测试夹具，仅验证流程契约，不代表大规模真实基准。
> Minimal controlled test fixture for the [ScholarAgent](https://github.com/yshihao636/ScholarAgent) demo workflow (contract verification only, not a large-scale benchmark).

Zero-dependency lexical baseline for binary sentiment classification (`positive` / `negative`) on developer tool reviews.

## Python API
```python
from model import predict_label, predict_batch

label = predict_label("Clean interface and reliable metrics export")
# -> "positive"
```
