---
title: "Modeling Guide"
---

Choose a task to see the model, runnable Python and expected result.
The walkthroughs use the same examples and contracts as the API reference.

Snapshot: **step0136** · Qualification: **Candidate — passed; not an accepted release**

{{< forge-routes >}}

{{< forge-route "../specifications/features/configuration/" "Create two sizes of the same plate" "Use one parametric model for multiple sizes or options. A configuration is a named set of parameter values and feature states, not a second body." >}}

{{< forge-route "../specifications/features/shape-composition/" "Create a stepped block with a through hole" "Build a part from separate shapes. Place the upper shape on the lower shape, join them, and use the top of the combined solid for the next operation." >}}

{{< forge-route "../specifications/primitives3d/box/" "Create a rectangular plate" "Create rectangular stock with known length, width and height. Choose the center, a face center, an edge midpoint or a corner as the origin so the model can be placed and resized from a known point." >}}

{{< /forge-routes >}}

More operations are available in the [Cheatsheet](../cheatsheet/) and [API Reference](../api/). Browse [all specifications](../specifications/) for the full contracts.
