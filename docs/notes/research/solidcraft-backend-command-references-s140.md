# CBPF SolidCraft backend command source references — S140 audit

Pinned CBPF source `e13ef0d45088fe1edb238e3d8f03b99a656af1f3`, issue #947. Inventory exact quoted registry-ID references in all 92 Python files under `src/cbpf/backend/solidcraft/`. Each command is recorded once per file with its first source line. A reference can occur in a command serializer, executor, parser, comment or stub; it is not evidence that the command executed or that the public contract covers its full parameter space. A missing literal is not a gap: command families may be constructed dynamically, and a high-level operation may lower to a different engine command. Dynamic serializer/prefix leads are listed separately for manual review. The evidence matrix remains authoritative for observed behavior.

Checkpoint: files 1–14 of 92; 14 read; 0 failures.

| CBPF source file | Registry command ID:first line | Dynamic construction leads (lines) | State |
| --- | --- | --- | --- |
| [__init__.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/__init__.py) | — | — | Read |
| [assembly_ownership.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/assembly_ownership.py) | — | — | Read |
| [backend.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/backend.py) | `file.export`:452 | — | Read |
| [commands/__init__.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/__init__.py) | — | — | Read |
| [commands/align.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/align.py) | `solid.align`:34 | — | Read |
| [commands/box.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/box.py) | `solid.box`:62 | — | Read |
| [commands/combine.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/combine.py) | `solid.combine`:29 | — | Read |
| [commands/command.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/command.py) | — | — | Read |
| [commands/component.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/component.py) | `component.create`:26, `component.activate`:38, `occurrence.copy`:52, `occurrence.move`:79 | — | Read |
| [commands/cone.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/cone.py) | `solid.cone`:44 | — | Read |
| [commands/construction_plane.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/construction_plane.py) | `construct.plane.offset`:24, `construct.plane.at_angle`:28 | — | Read |
| [commands/cylinder.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/cylinder.py) | `solid.cylinder`:42 | — | Read |
| [commands/edge_modifier.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/edge_modifier.py) | — | 62 | Read |
| [commands/extrude.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/extrude.py) | `solid.extrude`:73 | — | Read |
