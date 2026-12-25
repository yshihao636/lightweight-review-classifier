# Lightweight Review Classifier

Zero-dependency lexical baseline for binary sentiment classification (`positive` / `negative`) on developer tool reviews.

## Python API
```python
from model import predict_label, predict_batch

label = predict_label("Clean interface and reliable metrics export")
# -> "positive"
```
