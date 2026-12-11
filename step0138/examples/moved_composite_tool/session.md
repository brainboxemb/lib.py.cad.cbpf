# SolidCraft session

Complete payloads: session.json.

## 1. Request (ID 1)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-06-18",
    "capabilities": {},
    "clientInfo": {
      "name": "forge-dev",
      "version": "0.1.0"
    }
  }
}
```

## 2. Response (ID 1)

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "result": {
    "capabilities": {
      "completions": {},
      "prompts": {
        "listChanged": false
      },
      "resources": {
        "listChanged": true,
        "subscribe": true
      },
      "tools": {
        "listChanged": false
      }
    },
    "instructions": "SolidCraft is an independent parametric 3D CAD app, and these tools drive it: when its window is open the user watches the model appear, otherwise a headless session builds it. When asked to design or build a part, do it with these tools straight away. Units are millimetres and degrees in expressions, Z is up.\n\nStart: for anything beyond one primitive, call `skill_reference {\"skill\":\"solidcraft-modeling\"}` first (command shapes, ids, plane axes, worked examples and the known traps of this version; `file: \"SKILL.md\"` has the workflow). Then `inspect_design {\"measure\":false,\"sketches\":false}` to see what is already there.\n\nBuild, check, fix: before building, write down the checks the result must pass, each with the number you expect: critical dimensions and fits (an M6 clearance hole 6.4 to 6.6 mm), hole count and positions, walls and minimum thickness, clearance and interference, joint travel and dof, mass only against a weight budget, capacity only for a container, manufacturability, and that it still rebuilds after a parameter change. Build, run the checks with analysis commands (numbers, not screenshots), fix and repeat until all pass. Report each result and say plainly what still fails; never say done without a passing check. The command for each check: `skill_reference {\"skill\":\"solidcraft-checking\",\"file\":\"reference/check-loop.md\"}`.\n\nEach step: before a command, say what it should change; read what it did (`delta: true` on a call, `report: true` on a `batch`, or step mode) and compare. Then judge that step: a refusal, a failing feature, or a result that succeeded but is wrong. Give the cause in one line and fix the cause.\n\nPlan: work the numbers out first (the parameters and the checks above, the world point you will use for each edge or face pick). Then build in a few `batch` calls (all-or-nothing; the reply names the failing step; `save`, `measure` and `set_parameter` can be steps). Use `verbose: false`. Name every feature. `find_commands {\"query\": words}` gives the matching command ids with their parameters; `call_command {\"id\", \"params\"}` runs one, checked against its schema first.\n\nRoutes: a plate, block, boss, standoff or hole is cheapest as a primitive with expression fields (`solid.box`, `solid.cylinder`, `solid.hole`, `solid.fillet`, `solid.shell`, patterns and mirror), no sketch. Sketch when the profile is not a box or a circle. Fillet outside edges before shelling, build inside features after the shell, then the holes and cuts through walls. Give a blind hole or a hole through one wall of a hollow part its depth.\n\nParametric: a size or position that must follow a parameter is an expression in a feature field (`\"L/2 - 10\"`), a sketch dimension to `\"origin\"` or an edge, or a pattern spacing; a plain number never follows a parameter. Every sketch must end at dof 0 (`sketch.solve` reports it). A pick (`edges: [[x,y,z]]`, `faces: [[x,y,z]]`) is a number that snaps to the nearest edge or face and follows it when parameters change.\n\nVerify: `ok: true` alone proves nothing: a cut whose delta shows no body changed has missed, a join that adds a separate body did not touch. Sizes and positions of holes and bosses come from `body_topology` (cylinder origin, axis and radius) or `inspect.holes`, walls from `inspect.thickness`, overlaps from `inspect.interference`, extents from `measure {}` (bbox). `screenshot {}` returns a picture of the design as an image, with no window too: look at the shape with it, and use it whenever the user asks to see the part. To check that the design follows its parameters, change them in one `batch` with `coalesce_parameters: true` (one rebuild), `measure`, then set them back the same way before saving.\n\nFix, don't rebuild: a wrong number in a feature is changed with `timeline.edit` or `parameters.change` on its input (`parameters.list {\"filter\":\"feature\"}` names them); `edit.checkpoint` and `edit.restore_checkpoint` go back exactly.\n\nPython: where you can run Python, the solidcraft package from PyPI (`pip install solidcraft`, then `import solidcraft as sc`) drives these same commands and tools as typed methods; a script with loops or computed positions costs fewer tokens than separate calls. It needs an installed SolidCraft or downloads its CLI once.\n\nThe user's current selection comes with every reply; when they say 'this', 'these' or 'the selected', use it.\n\nA call whose error starts `still running:` was not cancelled: don't send it again; `pending` waits for its result.\n\nThese are the core tools: every other SolidCraft action is a command, found with `find_commands` and run with `call_command` or as a `batch` step. Backend: headless in-process SolidCraft session.",
    "protocolVersion": "2025-06-18",
    "serverInfo": {
      "name": "solidcraft",
      "title": "SolidCraft",
      "version": "0.61.0"
    }
  }
}
```

## 3. Request (ID —)

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/initialized"
}
```

## 4. Request (ID 2)

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "execute",
    "arguments": {
      "command": "solid.box",
      "params": {
        "length": 60.0,
        "width": 40.0,
        "height": 10.0,
        "operation": "new",
        "corner": [
          -30.0,
          -20.0,
          -5.0
        ],
        "body_name": "Box"
      }
    }
  }
}
```

## 5. Response (ID 2)

```json
{
  "id": 2,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "text": "{\n  \"bodies\": [\n    \"Box\"\n  ],\n  \"changed_bodies\": [],\n  \"created_bodies\": [\n    \"Box\"\n  ],\n  \"feature\": 1,\n  \"ms\": 5.531279,\n  \"name\": \"Box1\",\n  \"removed_bodies\": [],\n  \"warning\": null\n}",
        "type": "text"
      }
    ]
  }
}
```

## 6. Request (ID 3)

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "execute",
    "arguments": {
      "command": "solid.box",
      "params": {
        "length": 20.0,
        "width": 20.0,
        "height": 20.0,
        "operation": "new",
        "corner": [
          -15.0,
          -10.0,
          -10.0
        ],
        "body_name": "Box2"
      }
    }
  }
}
```

## 7. Notification (ID —)

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list_changed"
}
```

## 8. Response (ID 3)

```json
{
  "id": 3,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "text": "{\n  \"bodies\": [\n    \"Box\",\n    \"Box2\"\n  ],\n  \"changed_bodies\": [],\n  \"created_bodies\": [\n    \"Box2\"\n  ],\n  \"feature\": 2,\n  \"ms\": 3.5813580000000003,\n  \"name\": \"Box2\",\n  \"removed_bodies\": [],\n  \"warning\": null\n}",
        "type": "text"
      }
    ]
  }
}
```

## 9. Request (ID 4)

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "execute",
    "arguments": {
      "command": "solid.box",
      "params": {
        "length": 20.0,
        "width": 20.0,
        "height": 20.0,
        "operation": "join",
        "corner": [
          -5.0,
          -10.0,
          -10.0
        ],
        "targets": [
          "Box2"
        ]
      }
    }
  }
}
```

## 10. Notification (ID —)

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list_changed"
}
```

## 11. Response (ID 4)

```json
{
  "id": 4,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "text": "{\n  \"bodies\": [\n    \"Box\",\n    \"Box2\"\n  ],\n  \"changed_bodies\": [\n    \"Box2\"\n  ],\n  \"created_bodies\": [],\n  \"feature\": 3,\n  \"ms\": 15.030356999999999,\n  \"name\": \"Box3\",\n  \"removed_bodies\": [],\n  \"warning\": null\n}",
        "type": "text"
      }
    ]
  }
}
```

## 12. Request (ID 5)

```json
{
  "jsonrpc": "2.0",
  "id": 5,
  "method": "tools/call",
  "params": {
    "name": "execute",
    "arguments": {
      "command": "solid.move",
      "params": {
        "bodies": [
          "Box2"
        ],
        "translate": [
          5.0,
          0.0,
          0.0
        ]
      }
    }
  }
}
```

## 13. Notification (ID —)

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list_changed"
}
```

## 14. Response (ID 5)

```json
{
  "id": 5,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "text": "{\n  \"bodies\": [\n    \"Box\",\n    \"Box2\"\n  ],\n  \"changed_bodies\": [\n    \"Box2\"\n  ],\n  \"created_bodies\": [],\n  \"feature\": 4,\n  \"ms\": 0.10578699999999999,\n  \"name\": \"Move1\",\n  \"removed_bodies\": [],\n  \"warning\": null\n}",
        "type": "text"
      }
    ]
  }
}
```

## 15. Request (ID 6)

```json
{
  "jsonrpc": "2.0",
  "id": 6,
  "method": "tools/call",
  "params": {
    "name": "execute",
    "arguments": {
      "command": "solid.combine",
      "params": {
        "operation": "intersect",
        "target": "Box",
        "tools": [
          "Box2"
        ],
        "keep_tools": false
      }
    }
  }
}
```

## 16. Notification (ID —)

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list_changed"
}
```

## 17. Response (ID 6)

```json
{
  "id": 6,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "text": "{\n  \"bodies\": [\n    \"Box\"\n  ],\n  \"changed_bodies\": [\n    \"Box\"\n  ],\n  \"created_bodies\": [],\n  \"feature\": 5,\n  \"ms\": 9.492291999999999,\n  \"name\": \"Combine1\",\n  \"removed_bodies\": [\n    \"Box2\"\n  ],\n  \"warning\": null\n}",
        "type": "text"
      }
    ]
  }
}
```

## 18. Request (ID 7)

```json
{
  "jsonrpc": "2.0",
  "id": 7,
  "method": "tools/call",
  "params": {
    "name": "measure",
    "arguments": {
      "summary": true
    }
  }
}
```

## 19. Notification (ID —)

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list_changed"
}
```

## 20. Response (ID 7)

```json
{
  "id": 7,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "text": "{\n  \"bodies\": [\n    {\n      \"bbox\": {\n        \"max\": [\n          20.0,\n          10.0,\n          5.0\n        ],\n        \"min\": [\n          -10.0,\n          -10.0,\n          -5.0\n        ]\n      },\n      \"closed\": true,\n      \"faces\": 6,\n      \"name\": \"Box\",\n      \"volume_mm3\": 6000.0\n    }\n  ],\n  \"body_count\": 1,\n  \"total\": {\n    \"volume_mm3\": 6000.0\n  }\n}",
        "type": "text"
      }
    ]
  }
}
```

## 21. Request (ID 8)

```json
{
  "jsonrpc": "2.0",
  "id": 8,
  "method": "tools/call",
  "params": {
    "name": "screenshot",
    "arguments": {
      "view": "iso",
      "width": 720,
      "height": 540,
      "grid": false,
      "axes": false
    }
  }
}
```

## 22. Response (ID 8)

```json
{
  "id": 8,
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "data": "<base64 image; see session.json>",
        "mimeType": "image/png",
        "type": "image"
      },
      {
        "text": "{\"bytes\":32573,\"height\":540,\"path\":null,\"renderer\":\"cpu\",\"source\":\"model\",\"warning\":\"drawn by the CPU rasterizer (no GPU adapter qualified, or SOLIDCRAFT_GPU=cpu): surface analysis colours, highlights and legends are not drawn; `solidcraft-cli gpu` lists the adapters\",\"width\":720}",
        "type": "text"
      }
    ]
  }
}
```
