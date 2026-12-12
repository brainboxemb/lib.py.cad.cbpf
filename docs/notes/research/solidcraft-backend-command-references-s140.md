# CBPF SolidCraft backend command source references — S140 audit

Pinned CBPF source `e13ef0d45088fe1edb238e3d8f03b99a656af1f3`, issue #947. Inventory exact quoted registry-ID references in all 92 Python files under `src/cbpf/backend/solidcraft/`. Each command is recorded once per file with its first source line. A reference can occur in a command serializer, executor, parser, comment or stub; it is not evidence that the command executed or that the public contract covers its full parameter space. A missing literal is not a gap: command families may be constructed dynamically, and a high-level operation may lower to a different engine command. Dynamic serializer/prefix leads are listed separately for manual review. The evidence matrix remains authoritative for observed behavior.

Checkpoint: files 1–28 of 92; 28 read; 0 failures.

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
| [commands/hole.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/hole.py) | `solid.hole`:50, `sketch.point`:61 | — | Read |
| [commands/joint.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/joint.py) | `occurrence.ground`:19, `joint.create`:54, `joint.inspect`:65 | — | Read |
| [commands/loft.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/loft.py) | `solid.loft`:41 | — | Read |
| [commands/mirror.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/mirror.py) | `solid.mirror`:37, `solid.remove`:57 | — | Read |
| [commands/move.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/move.py) | `solid.move`:26 | — | Read |
| [commands/naming.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/naming.py) | `solid.move`:32, `body.rename`:53 | — | Read |
| [commands/parameters.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/parameters.py) | `parameters.add`:20, `parameters.change`:38 | — | Read |
| [commands/pattern.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/pattern.py) | — | 55 | Read |
| [commands/plastic.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/plastic.py) | — | 36 | Read |
| [commands/revolve.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/revolve.py) | `solid.revolve`:47 | — | Read |
| [commands/rotate.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/rotate.py) | `solid.move`:40 | — | Read |
| [commands/sheet_metal.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py) | `sheet.manage_rules`:22, `sheet.flange`:75, `sheet.fold`:127, `sheet.hem`:201, `sheet.path_flange`:246, `sheet.perforate`:279 | — | Read |
| [commands/shell.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/shell.py) | `solid.shell`:35 | — | Read |
| [commands/sketch.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py) | `sketch.create`:29, `sketch.text`:95, `sketch.rectangle.center`:121, `sketch.circle.center`:137, `sketch.rectangle.rounded`:186, `sketch.ellipse`:203, `sketch.polygon.circumscribed`:252, `sketch.draw.dimensioned`:255, `sketch.constraint.horizontal_vertical`:373, `sketch.line`:423, `sketch.arc.tangent`:455, `sketch.arc.three_point`:488, `sketch.fillet`:534, `sketch.constraint.fix`:548, `sketch.dimension`:563, `sketch.finish`:579 | 257, 262, 311, 348 | Read |
