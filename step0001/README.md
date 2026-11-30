# Step 0001 — One box without a backend

Run the actual [example](examples/single_box.py):

```python
from forge import Box

model = Box(60, 40, 10)
```

Install only the library with Python 3.12: `python -m pip install ./step0001/cadlib`.
Then run `python step0001/examples/single_box.py`. The script intentionally
has no external side effects. Inspect `model.to_ir()` for the immutable intent.

## Architecture

```text
forge/__init__.py  -> frontend.py (Box) -> ir.py (BoxIR)
```

Three library modules, two classes. Box holds one BoxIR; the latter owns
validation. No base class, engine, backend, global context or runtime.
Dimensions are mm along XYZ, centered in XY and based at Z=0. This is a
semantic contract, not verified CAD geometry in this step.

The root runner performs static, unit, integration and documentation gates.
See [step0000](../step0000/README.md). Generated evidence is in
build/step0001/; inspect the IR, API reference, concepts, JUnit and coverage.
The public API extraction is static; concept grouping is owned by
api-concepts.yml. See [change 0002](../docs/changes/0002-step0001-single-box.md).
