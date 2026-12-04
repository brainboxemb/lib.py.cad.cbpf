# Step0038 — Source-first model loading (candidate)

```python
from forge.forge import Forge

forge = Forge()
ir = forge.load_model("from forge import Box\nmodel = Box(20, 10, 5)")
```

For existing files use `forge.load_file_model(path)`. Both use the same
source compiler. `load_model` accepts text or bytes, and optional
`filename="model.py"` labels diagnostics without opening a file.
The default logical label is `<model>`. No path guessing or compatibility
alias. Native transport is a separate step.
