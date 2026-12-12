# Modeling command review queue — S140

Issue #947. Derived from the pinned [command comparison](solidcraft-command-comparison-s140.md), all 377 modeling-candidate IDs exactly once. SolidCraft 0.61.0 and CBPF S140 revisions are unchanged. This is a rule-based routing pass, not an assertion-level review or an approved scope decision. The category and work package are proposed; a command may belong to more than one package. H means host/editor review, not an accepted exclusion. A source lead does not establish a public API, and a missing lead does not establish a gap. The source comparison retains exact test links and backend paths.

## Routing totals

| Review queue | IDs |
| --- | ---: |
| Assembly and ownership | 59 |
| Host | 52 |
| Result and material | 5 |
| Parameters and history | 39 |
| Associative references | 47 |
| Solid geometry | 29 |
| Plastic features | 7 |
| Sheet metal | 21 |
| Sketch geometry | 76 |
| Sketch constraints | 25 |
| Repetition | 7 |
| Body transformation | 3 |
| Profile and extent | 6 |
| Scope review | 1 |
| Total | 377 |

## Per-command routing

| Command | Registry family | Review queue | Proposed package | Direct test bodies | Source discovery | Next review |
| --- | --- | --- | --- | ---: | --- | --- |
| `assembly.constraint.create` | joints::constraint | Assembly and ownership | P2/P5 | 20 | Review | Separate definition, placement, independent copy and live assembly motion |
| `assembly.constraint.edit` | joints::constraint | Assembly and ownership | P2/P5 | 2 | Review | Separate definition, placement, independent copy and live assembly motion |
| `body.collision` | component | Assembly and ownership | P2/P5 | 15 | Review | Separate definition, placement, independent copy and live assembly motion |
| `body.edge_lines` | component | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `body.remove_history` | remove_history | Result and material | P2 | 14 | Review | Check target participation, consumed roots and result cardinality |
| `body.triangle_edges` | component | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `browser.reparent` | component | Assembly and ownership | P2/P5 | 9 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.activate` | component | Assembly and ownership | P2/P5 | 457 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `component.activate.parent` | component | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `component.break_link` | component_link | Assembly and ownership | P2/P5 | 9 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.capture_position` | component | Assembly and ownership | P2/P5 | 61 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.copies` | component_link | Assembly and ownership | P2/P5 | 1 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.copy_bodies` | component | Assembly and ownership | P2/P5 | 4 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.create` | component | Assembly and ownership | P2/P5 | 472 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `component.cycle_color` | component | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `component.delete` | component | Assembly and ownership | P2/P5 | 22 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.edit_in_place` | component | Host | H | — | Review | Separate interactive workflow from declarative authored behavior |
| `component.extract` | component_link | Assembly and ownership | P2/P5 | 1 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.finish_edit` | component | Host | H | — | Review | Separate interactive workflow from declarative authored behavior |
| `component.from_bodies` | component | Assembly and ownership | P2/P5 | 11 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.hide_history` | component | Host | H | — | Review | Separate interactive workflow from declarative authored behavior |
| `component.insert_design` | component_link | Assembly and ownership | P2/P5 | 174 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.link_mode` | component_link | Assembly and ownership | P2/P5 | 14 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.links` | component_link | Assembly and ownership | P2/P5 | 11 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.list` | component | Assembly and ownership | P2/P5 | 5 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `component.mirror` | component | Assembly and ownership | P2/P5 | 14 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.move_bodies` | component | Assembly and ownership | P2/P5 | 46 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.move_features` | component | Assembly and ownership | P2/P5 | 14 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.move_sketches` | component | Assembly and ownership | P2/P5 | 2 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.move_sketches.to_parts` | component | Assembly and ownership | P2/P5 | 1 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.paste_from_design` | component | Assembly and ownership | P2/P5 | 4 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.paste_new` | component | Assembly and ownership | P2/P5 | 44 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.physical_override` | component | Assembly and ownership | P2/P5 | 14 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.properties` | component | Assembly and ownership | P2/P5 | 53 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.relink` | component_link | Assembly and ownership | P2/P5 | 36 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.rename` | component | Assembly and ownership | P2/P5 | 18 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.replace_with_link` | component_link | Assembly and ownership | P2/P5 | 3 | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.revert_position` | component | Host | H | 15 | Review | Separate interactive workflow from declarative authored behavior |
| `component.set_color` | component | Assembly and ownership | P2/P5 | — | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.set_link_parameters` | component_link | Assembly and ownership | P2/P5 | — | Review | Separate definition, placement, independent copy and live assembly motion |
| `component.show_history` | component | Host | H | — | Review | Separate interactive workflow from declarative authored behavior |
| `component.unlock` | component | Host | H | 2 | Review | Separate interactive workflow from declarative authored behavior |
| `component.update_links` | component_link | Assembly and ownership | P2/P5 | 64 | Review | Separate definition, placement, independent copy and live assembly motion |
| `config.activate` | config | Parameters and history | P1/P2/P5 | 16 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `config.column` | config | Parameters and history | P1/P2/P5 | 2 | Review | Separate declarative authoring and saved replay from editing UI |
| `config.configure` | config | Parameters and history | P1/P2/P5 | 20 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `config.preview` | config | Parameters and history | P1/P2/P5 | — | Review | Separate declarative authoring and saved replay from editing UI |
| `config.row` | config | Parameters and history | P1/P2/P5 | 32 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `config.rule` | config | Parameters and history | P1/P2/P5 | 1 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `config.rules` | config | Parameters and history | P1/P2/P5 | — | Review | Separate declarative authoring and saved replay from editing UI |
| `config.table` | config | Parameters and history | P1/P2/P5 | — | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `config.update_from_design` | config | Parameters and history | P1/P2/P5 | — | Review | Separate declarative authoring and saved replay from editing UI |
| `construct.axis` | construct_auto | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.axis.edge` | construct | Associative references | P4 | 2 | Review | Verify owner, topology and dependency replay |
| `construct.axis.normal_to_face` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.axis.through_cylinder` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.axis.two_planes` | construct | Associative references | P4 | 2 | Review | Verify owner, topology and dependency replay |
| `construct.axis.two_points` | construct | Associative references | P4 | 17 | Review | Verify owner, topology and dependency replay |
| `construct.plane` | construct_auto | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.plane.along_path` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.plane.at_angle` | features | Associative references | P4 | 6 | Literal lead | Verify owner, topology and dependency replay |
| `construct.plane.axis_point` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.plane.midplane` | construct | Associative references | P4 | 1 | Review | Verify owner, topology and dependency replay |
| `construct.plane.offset` | features | Associative references | P4 | 40 | Literal lead | Verify owner, topology and dependency replay |
| `construct.plane.perpendicular` | construct | Associative references | P4 | 2 | Review | Verify owner, topology and dependency replay |
| `construct.plane.square_to_line` | construct | Associative references | P4 | 1 | Review | Verify owner, topology and dependency replay |
| `construct.plane.tangent` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.plane.three_points` | construct | Associative references | P4 | 1 | Review | Verify owner, topology and dependency replay |
| `construct.plane.two_edges` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.point` | construct_auto | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.point.along_path` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.point.average` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.point.center` | construct | Associative references | P4 | 2 | Review | Verify owner, topology and dependency replay |
| `construct.point.edge_plane` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.point.three_planes` | construct | Associative references | P4 | 1 | Review | Verify owner, topology and dependency replay |
| `construct.point.two_edges` | construct | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `construct.point.vertex` | construct | Associative references | P4 | 7 | Review | Verify owner, topology and dependency replay |
| `edit.checkpoint` | edit | Host | H | 11 | Review | Separate interactive workflow from declarative authored behavior |
| `edit.redo` | edit | Host | H | 248 | Review | Separate interactive workflow from declarative authored behavior |
| `edit.repeat` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `edit.restore_checkpoint` | edit | Host | H | 11 | Review | Separate interactive workflow from declarative authored behavior |
| `edit.undo` | edit | Host | H | 585 | Review | Separate interactive workflow from declarative authored behavior |
| `expr.evaluate` | parameters | Parameters and history | P1/P2/P5 | 12 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `face.delete` | features | Solid geometry | P4 | 2 | Review | Read exact feature assertions, verify selection and feature composition |
| `inspect.free_occurrences` | free_occurrences | Assembly and ownership | P2/P5 | — | Review | Separate definition, placement, independent copy and live assembly motion |
| `inspect.interference` | joints | Assembly and ownership | P2/P5 | 29 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.as_built` | joints | Assembly and ownership | P2/P5 | 44 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.cam` | joints | Assembly and ownership | P2/P5 | 16 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.create` | joints | Assembly and ownership | P2/P5 | 228 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `joint.delete` | joints | Assembly and ownership | P2/P5 | 25 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.drive` | joints | Assembly and ownership | P2/P5 | 187 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.dynamics` | joints | Assembly and ownership | P2/P5 | 13 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.edit` | joints | Assembly and ownership | P2/P5 | 77 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.gear` | joints | Assembly and ownership | P2/P5 | 14 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.inspect` | joints | Assembly and ownership | P2/P5 | 23 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `joint.limits` | joints | Assembly and ownership | P2/P5 | 39 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.list` | joints | Assembly and ownership | P2/P5 | 49 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.motion_link` | joints | Assembly and ownership | P2/P5 | 26 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.origin` | joints | Assembly and ownership | P2/P5 | 42 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.origin_frame` | joints | Assembly and ownership | P2/P5 | 1 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.rack_pinion` | joints | Assembly and ownership | P2/P5 | 9 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.reach` | joints | Assembly and ownership | P2/P5 | 11 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.rigid_group` | joints | Assembly and ownership | P2/P5 | 5 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.screw` | joints | Assembly and ownership | P2/P5 | 8 | Review | Separate definition, placement, independent copy and live assembly motion |
| `joint.solve` | joints | Assembly and ownership | P2/P5 | 31 | Review | Separate definition, placement, independent copy and live assembly motion |
| `named_selection.apply` | named_selection | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `named_selection.delete` | named_selection | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `named_selection.list` | named_selection | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `named_selection.rename` | named_selection | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `named_selection.save` | named_selection | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `named_selection.update` | named_selection | Associative references | P4 | — | Review | Verify owner, topology and dependency replay |
| `occurrence.align` | component | Assembly and ownership | P2/P5 | 7 | Review | Separate definition, placement, independent copy and live assembly motion |
| `occurrence.copy` | component | Assembly and ownership | P2/P5 | 140 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `occurrence.drag` | component | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `occurrence.ground` | component | Assembly and ownership | P2/P5 | 112 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `occurrence.move` | component | Assembly and ownership | P2/P5 | 284 | Literal lead | Separate definition, placement, independent copy and live assembly motion |
| `occurrence.properties` | component | Assembly and ownership | P2/P5 | 31 | Review | Separate definition, placement, independent copy and live assembly motion |
| `occurrence.reparent` | component | Assembly and ownership | P2/P5 | 16 | Review | Separate definition, placement, independent copy and live assembly motion |
| `parameters.add` | parameters | Parameters and history | P1/P2/P5 | 263 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `parameters.change` | parameters | Parameters and history | P1/P2/P5 | 418 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `parameters.comment` | parameters | Parameters and history | P1/P2/P5 | 2 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.complete` | parameters | Parameters and history | P1/P2/P5 | 5 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.delete` | parameters | Parameters and history | P1/P2/P5 | 18 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.export` | parameters | Parameters and history | P1/P2/P5 | 11 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.favorite` | parameters | Parameters and history | P1/P2/P5 | 3 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.graph` | parameters | Parameters and history | P1/P2/P5 | 3 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.import` | parameters | Parameters and history | P1/P2/P5 | 25 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.list` | parameters | Parameters and history | P1/P2/P5 | 39 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.move` | parameters | Parameters and history | P1/P2/P5 | 2 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.name_driven` | parameters | Parameters and history | P1/P2/P5 | 1 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.rename` | parameters | Parameters and history | P1/P2/P5 | 35 | Review | Separate declarative authoring and saved replay from editing UI |
| `parameters.users` | parameters | Parameters and history | P1/P2/P5 | 15 | Review | Separate declarative authoring and saved replay from editing UI |
| `plastic.assign_rule` | plastic | Plastic features | P1/P4 | 1 | Review | Check additive feature reuse and rule/parameter options |
| `plastic.boss` | plastic | Plastic features | P1/P4 | — | Dynamic lead | Check additive feature reuse and rule/parameter options |
| `plastic.lip` | plastic | Plastic features | P1/P4 | — | Dynamic lead | Check additive feature reuse and rule/parameter options |
| `plastic.manage_rules` | plastic | Plastic features | P1/P4 | 4 | Review | Check additive feature reuse and rule/parameter options |
| `plastic.rest` | plastic | Plastic features | P1/P4 | — | Dynamic lead | Check additive feature reuse and rule/parameter options |
| `plastic.rules` | plastic | Plastic features | P1/P4 | 2 | Review | Check additive feature reuse and rule/parameter options |
| `plastic.snap_fit` | plastic | Plastic features | P1/P4 | — | Dynamic lead | Check additive feature reuse and rule/parameter options |
| `select.all` | edit | Host | H | 4 | Review | Separate interactive workflow from declarative authored behavior |
| `select.boundary` | edit | Host | H | 2 | Review | Separate interactive workflow from declarative authored behavior |
| `select.clear` | edit | Host | H | 6 | Review | Separate interactive workflow from declarative authored behavior |
| `select.edge_loop` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `select.filter` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `select.invert` | edit | Host | H | 3 | Review | Separate interactive workflow from declarative authored behavior |
| `select.mode` | edit | Host | H | 2 | Review | Separate interactive workflow from declarative authored behavior |
| `select.parallel_edges` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `select.same_look` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `select.set` | edit | Host | H | 39 | Review | Separate interactive workflow from declarative authored behavior |
| `select.sharp_edges` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `selection.delete` | delete | Host | H | 43 | Review | Separate interactive workflow from declarative authored behavior |
| `sheet.bead` | sheet | Sheet metal | P2/P4 | 3 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.convert` | sheet | Sheet metal | P2/P4 | 53 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.corner_join` | sheet | Sheet metal | P2/P4 | 1 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.export_bend_table` | sheet | Sheet metal | P2/P4 | 8 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.export_dxf` | sheet | Sheet metal | P2/P4 | 61 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.flange` | sheet | Sheet metal | P2/P4 | 266 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.flat_pattern` | sheet | Sheet metal | P2/P4 | 30 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.fold` | sheet | Sheet metal | P2/P4 | 78 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.hardware` | sheet | Sheet metal | P2/P4 | 20 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.hem` | sheet | Sheet metal | P2/P4 | 15 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.jog` | sheet | Sheet metal | P2/P4 | — | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.manage_rules` | sheet | Sheet metal | P2/P4 | 107 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.measure_body` | sheet | Sheet metal | P2/P4 | 4 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.path_flange` | sheet | Sheet metal | P2/P4 | 3 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.perforate` | sheet | Sheet metal | P2/P4 | 17 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.recognize` | sheet | Sheet metal | P2/P4 | 46 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.refold` | sheet | Sheet metal | P2/P4 | 123 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.rule_library` | sheet | Sheet metal | P2/P4 | 1 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.rules` | sheet | Sheet metal | P2/P4 | 10 | Literal lead | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.tab` | sheet | Sheet metal | P2/P4 | — | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sheet.unfold` | sheet | Sheet metal | P2/P4 | 150 | Review | Distinguish formed/flat authoring, body pieces, export and rule management |
| `sketch.arc.center_point` | sketch | Sketch geometry | P4 | 85 | Review | Compare primitives, curve modification and authored identity |
| `sketch.arc.tangent` | sketch_create | Sketch geometry | P4 | 8 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.arc.three_point` | sketch | Sketch geometry | P4 | 62 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.auto_constrain` | sketch_constraints | Sketch constraints | P4/P5 | 8 | Review | Separate associative authoring from solver/UI editing |
| `sketch.auto_constrain_from_datum` | sketch_constraints | Sketch constraints | P4/P5 | 1 | Review | Separate associative authoring from solver/UI editing |
| `sketch.auto_project` | sketch_project | Associative references | P4 | 2 | Review | Verify owner, topology and dependency replay |
| `sketch.blend_curve` | sketch_create | Sketch geometry | P4 | 4 | Review | Compare primitives, curve modification and authored identity |
| `sketch.break` | sketch_modify | Sketch geometry | P4 | 44 | Review | Compare primitives, curve modification and authored identity |
| `sketch.break_link` | sketch_project | Associative references | P4 | 6 | Review | Verify owner, topology and dependency replay |
| `sketch.cancel` | sketch | Host | H | 22 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.centerline` | sketch_create | Sketch geometry | P4 | 8 | Review | Compare primitives, curve modification and authored identity |
| `sketch.chain` | sketch | Sketch geometry | P4 | 5 | Review | Compare primitives, curve modification and authored identity |
| `sketch.chamfer.distance_angle` | sketch_modify | Sketch geometry | P4 | 9 | Review | Compare primitives, curve modification and authored identity |
| `sketch.chamfer.equal_distance` | sketch_modify | Sketch geometry | P4 | 23 | Review | Compare primitives, curve modification and authored identity |
| `sketch.chamfer.two_distance` | sketch_modify | Sketch geometry | P4 | 10 | Review | Compare primitives, curve modification and authored identity |
| `sketch.circle.center` | sketch | Sketch geometry | P4 | 306 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.circle.three_point` | sketch | Sketch geometry | P4 | 4 | Review | Compare primitives, curve modification and authored identity |
| `sketch.circle.three_tangent` | sketch_create | Sketch geometry | P4 | 2 | Review | Compare primitives, curve modification and authored identity |
| `sketch.circle.two_point` | sketch | Sketch geometry | P4 | 5 | Review | Compare primitives, curve modification and authored identity |
| `sketch.circle.two_tangent` | sketch_create | Sketch geometry | P4 | 4 | Review | Compare primitives, curve modification and authored identity |
| `sketch.conic` | sketch_create | Sketch geometry | P4 | 24 | Review | Compare primitives, curve modification and authored identity |
| `sketch.constrainer` | sketch_constraints | Sketch constraints | P4/P5 | 1 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.coincident` | sketch | Sketch constraints | P4/P5 | 80 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.collinear` | sketch | Sketch constraints | P4/P5 | 6 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.concentric` | sketch | Sketch constraints | P4/P5 | 9 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.curvature` | sketch_constraints | Sketch constraints | P4/P5 | 2 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.equal` | sketch | Sketch constraints | P4/P5 | 23 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.fix` | sketch | Sketch constraints | P4/P5 | 126 | Literal lead | Separate associative authoring from solver/UI editing |
| `sketch.constraint.horizontal` | sketch | Sketch constraints | P4/P5 | 7 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.horizontal_vertical` | sketch | Sketch constraints | P4/P5 | 41 | Literal lead | Separate associative authoring from solver/UI editing |
| `sketch.constraint.midpoint` | sketch | Sketch constraints | P4/P5 | 18 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.parallel` | sketch | Sketch constraints | P4/P5 | 21 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.perpendicular` | sketch | Sketch constraints | P4/P5 | 13 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.pierce` | sketch_pierce | Sketch constraints | P4/P5 | — | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.polygon` | sketch_constraints | Sketch constraints | P4/P5 | 2 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.symmetry` | sketch | Sketch constraints | P4/P5 | 34 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.tangent` | sketch | Sketch constraints | P4/P5 | 23 | Review | Separate associative authoring from solver/UI editing |
| `sketch.constraint.vertical` | sketch | Sketch constraints | P4/P5 | 6 | Review | Separate associative authoring from solver/UI editing |
| `sketch.construction` | sketch | Sketch geometry | P4 | 15 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.create` | sketch | Sketch geometry | P4 | 972 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.crosshairs` | sketch_construction | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.delete` | sketch | Sketch geometry | P4 | 62 | Review | Compare primitives, curve modification and authored identity |
| `sketch.detach_point` | sketch | Sketch geometry | P4 | 4 | Review | Compare primitives, curve modification and authored identity |
| `sketch.dimension` | sketch | Sketch constraints | P4/P5 | 228 | Literal lead | Separate associative authoring from solver/UI editing |
| `sketch.dimension_text` | sketch | Host | H | 4 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.dimension_tolerance` | sketch | Sketch constraints | P4/P5 | 3 | Review | Separate associative authoring from solver/UI editing |
| `sketch.drag` | sketch | Host | H | 63 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.drag_end` | sketch | Host | H | 17 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.draw.dimensioned` | sketch | Sketch geometry | P4 | 17 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.edit` | sketch | Host | H | 96 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.edit_text` | sketch_create | Sketch geometry | P4 | 13 | Review | Compare primitives, curve modification and authored identity |
| `sketch.ellipse` | sketch_create | Sketch geometry | P4 | 46 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.equation_curve` | sketch_equation | Sketch geometry | P4 | 24 | Review | Compare primitives, curve modification and authored identity |
| `sketch.equation_curve.edit` | sketch_equation | Sketch geometry | P4 | 10 | Review | Compare primitives, curve modification and authored identity |
| `sketch.extend` | sketch_modify | Sketch geometry | P4 | 49 | Review | Compare primitives, curve modification and authored identity |
| `sketch.fillet` | sketch_modify | Sketch geometry | P4 | 85 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.finish` | sketch | Sketch geometry | P4 | 950 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.finish_auto_constrain` | sketch_constraints | Sketch constraints | P4/P5 | 3 | Review | Separate associative authoring from solver/UI editing |
| `sketch.fit_curves_to_section` | sketch_project | Sketch geometry | P4 | 1 | Review | Compare primitives, curve modification and authored identity |
| `sketch.freeze_link` | sketch_links | Associative references | P4 | 9 | Review | Verify owner, topology and dependency replay |
| `sketch.glyphs` | sketch_constraints | Host | H | 5 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.group.close` | sketch_group | Host | H | 7 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.group.make` | sketch_group | Sketch geometry | P4 | 11 | Review | Compare primitives, curve modification and authored identity |
| `sketch.group.open` | sketch_group | Host | H | 10 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.group.properties` | sketch_group | Sketch geometry | P4 | 3 | Review | Compare primitives, curve modification and authored identity |
| `sketch.group.ungroup` | sketch_group | Sketch geometry | P4 | 3 | Review | Compare primitives, curve modification and authored identity |
| `sketch.include_3d` | sketch_project | Associative references | P4 | 11 | Review | Verify owner, topology and dependency replay |
| `sketch.infinite` | sketch_create | Sketch geometry | P4 | 10 | Review | Compare primitives, curve modification and authored identity |
| `sketch.intersect` | sketch_project | Associative references | P4 | 16 | Review | Verify owner, topology and dependency replay |
| `sketch.intersection_curve` | sketch_project | Associative references | P4 | 8 | Review | Verify owner, topology and dependency replay |
| `sketch.isoparametric_curve` | sketch_project | Associative references | P4 | 1 | Review | Verify owner, topology and dependency replay |
| `sketch.line` | sketch | Sketch geometry | P4 | 740 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.line.midpoint` | sketch_create | Sketch geometry | P4 | 7 | Review | Compare primitives, curve modification and authored identity |
| `sketch.link_visibility` | sketch_links | Associative references | P4 | 3 | Review | Verify owner, topology and dependency replay |
| `sketch.loose_ends` | sketch_ends | Sketch geometry | P4 | — | Review | Compare primitives, curve modification and authored identity |
| `sketch.loose_ends.tie` | sketch_ends | Sketch geometry | P4 | — | Review | Compare primitives, curve modification and authored identity |
| `sketch.merge_lines` | sketch_merge_lines | Sketch geometry | P4 | 9 | Review | Compare primitives, curve modification and authored identity |
| `sketch.mirror` | sketch_modify | Repetition | P1/P3 | 16 | Literal lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `sketch.move` | sketch_modify | Sketch geometry | P4 | 58 | Review | Compare primitives, curve modification and authored identity |
| `sketch.move_point` | sketch | Sketch geometry | P4 | 28 | Review | Compare primitives, curve modification and authored identity |
| `sketch.move_points` | sketch | Sketch geometry | P4 | 3 | Review | Compare primitives, curve modification and authored identity |
| `sketch.offset` | sketch_modify | Sketch geometry | P4 | 81 | Review | Compare primitives, curve modification and authored identity |
| `sketch.offset.break` | sketch_modify | Sketch geometry | P4 | 6 | Review | Compare primitives, curve modification and authored identity |
| `sketch.options` | sketch | Sketch geometry | P4 | 104 | Review | Compare primitives, curve modification and authored identity |
| `sketch.pattern.circular` | sketch_modify | Repetition | P1/P3 | 23 | Literal lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `sketch.pattern.rectangular` | sketch_modify | Repetition | P1/P3 | 28 | Literal lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `sketch.point` | sketch | Sketch geometry | P4 | 112 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.point.divide` | sketch_divide | Sketch geometry | P4 | 1 | Review | Compare primitives, curve modification and authored identity |
| `sketch.polygon.circumscribed` | sketch | Sketch geometry | P4 | 8 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.polygon.edge` | sketch | Sketch geometry | P4 | 3 | Review | Compare primitives, curve modification and authored identity |
| `sketch.polygon.inscribed` | sketch | Sketch geometry | P4 | 11 | Review | Compare primitives, curve modification and authored identity |
| `sketch.project` | sketch_project | Associative references | P4 | 101 | Review | Verify owner, topology and dependency replay |
| `sketch.project_to_surface` | sketch_project | Associative references | P4 | 6 | Review | Verify owner, topology and dependency replay |
| `sketch.rectangle.center` | sketch | Sketch geometry | P4 | 32 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.rectangle.edge_center` | sketch | Sketch geometry | P4 | — | Review | Compare primitives, curve modification and authored identity |
| `sketch.rectangle.rounded` | sketch | Sketch geometry | P4 | 8 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.rectangle.three_point` | sketch | Sketch geometry | P4 | 2 | Review | Compare primitives, curve modification and authored identity |
| `sketch.rectangle.two_point` | sketch | Sketch geometry | P4 | 389 | Review | Compare primitives, curve modification and authored identity |
| `sketch.references` | sketch_links | Associative references | P4 | 9 | Review | Verify owner, topology and dependency replay |
| `sketch.remove_link` | sketch_links | Associative references | P4 | 4 | Review | Verify owner, topology and dependency replay |
| `sketch.repair_link` | sketch_links | Associative references | P4 | 8 | Review | Verify owner, topology and dependency replay |
| `sketch.resume_link` | sketch_links | Associative references | P4 | 5 | Review | Verify owner, topology and dependency replay |
| `sketch.scale` | sketch_modify | Sketch geometry | P4 | 11 | Review | Compare primitives, curve modification and authored identity |
| `sketch.set_color` | sketch | Host | H | — | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.slot.arc_center` | sketch_create | Sketch geometry | P4 | 5 | Dynamic lead | Compare primitives, curve modification and authored identity |
| `sketch.slot.arc_three_point` | sketch_create | Sketch geometry | P4 | 4 | Dynamic lead | Compare primitives, curve modification and authored identity |
| `sketch.slot.center_point` | sketch_create | Sketch geometry | P4 | 8 | Dynamic lead | Compare primitives, curve modification and authored identity |
| `sketch.slot.center_to_center` | sketch | Sketch geometry | P4 | 9 | Dynamic lead | Compare primitives, curve modification and authored identity |
| `sketch.slot.overall` | sketch | Sketch geometry | P4 | 9 | Dynamic lead | Compare primitives, curve modification and authored identity |
| `sketch.snap` | sketch_constraints | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `sketch.solve` | sketch | Sketch constraints | P4/P5 | 7 | Review | Separate associative authoring from solver/UI editing |
| `sketch.spline.control_knots` | sketch_create | Sketch geometry | P4 | — | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.control_point` | sketch_create | Sketch geometry | P4 | 39 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.control_point_5` | sketch_create | Sketch geometry | P4 | 8 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.control_polygon` | sketch_create | Sketch geometry | P4 | — | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.fit_point` | sketch_create | Sketch geometry | P4 | 76 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.fit_tolerance` | sketch_create | Sketch geometry | P4 | — | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.handles` | sketch_create | Sketch geometry | P4 | 7 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.insert_point` | sketch_create | Sketch geometry | P4 | 3 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.remove_point` | sketch_create | Sketch geometry | P4 | 3 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.reset_handles` | sketch_create | Sketch geometry | P4 | 1 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spline.reverse` | sketch_create | Sketch geometry | P4 | 1 | Review | Compare primitives, curve modification and authored identity |
| `sketch.spun_profile` | sketch_project | Associative references | P4 | 1 | Review | Verify owner, topology and dependency replay |
| `sketch.text` | sketch_create | Sketch geometry | P4 | 43 | Literal lead | Compare primitives, curve modification and authored identity |
| `sketch.toggle_diameter` | sketch_constraints | Sketch constraints | P4/P5 | 3 | Review | Separate associative authoring from solver/UI editing |
| `sketch.toggle_driven` | sketch_constraints | Sketch constraints | P4/P5 | 13 | Review | Separate associative authoring from solver/UI editing |
| `sketch.transform` | sketch_modify | Sketch geometry | P4 | 16 | Review | Compare primitives, curve modification and authored identity |
| `sketch.trim` | sketch_modify | Sketch geometry | P4 | 58 | Review | Compare primitives, curve modification and authored identity |
| `sketch.trim.path` | sketch_modify | Sketch geometry | P4 | 6 | Review | Compare primitives, curve modification and authored identity |
| `sketch.unlink_curve_group` | sketch | Sketch geometry | P4 | 2 | Review | Compare primitives, curve modification and authored identity |
| `sketch.update_references` | sketch_links | Associative references | P4 | 19 | Review | Verify owner, topology and dependency replay |
| `solid.align` | features_more | Body transformation | P2 | 11 | Literal lead | Check replacement/copy and placement frame |
| `solid.boundary_fill` | features_more | Result and material | P2 | — | Review | Check target participation, consumed roots and result cardinality |
| `solid.bounding_solid` | features | Solid geometry | P4 | 6 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.box` | features | Solid geometry | P4 | 1207 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.cell_grid` | cell_grid | Solid geometry | P4 | 1 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.chamfer` | features | Solid geometry | P4 | 46 | Dynamic lead | Read exact feature assertions, verify selection and feature composition |
| `solid.coil` | features_more | Profile and extent | P2/P4 | 33 | Review | Check profiles, path/axis, extent, operation and cardinality |
| `solid.combine` | features | Result and material | P2 | 34 | Literal lead | Check target participation, consumed roots and result cardinality |
| `solid.cone` | features | Solid geometry | P4 | 4 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.cylinder` | features | Solid geometry | P4 | 290 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.dogbone` | dogbone | Solid geometry | P4 | 1 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.dome` | features_more | Solid geometry | P4 | 5 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.draft` | features | Solid geometry | P4 | 15 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.emboss` | features_more | Solid geometry | P4 | 55 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.extrude` | features | Profile and extent | P2/P4 | 390 | Literal lead | Check profiles, path/axis, extent, operation and cardinality |
| `solid.fillet` | features | Solid geometry | P4 | 139 | Dynamic lead | Read exact feature assertions, verify selection and feature composition |
| `solid.finger_joint` | features | Solid geometry | P4 | — | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.hole` | features | Solid geometry | P4 | 108 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.loft` | features | Profile and extent | P2/P4 | 28 | Literal lead | Check profiles, path/axis, extent, operation and cardinality |
| `solid.loft.handles` | loft_handles | Solid geometry | P4 | 1 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.mirror` | features | Repetition | P1/P3 | 100 | Literal lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `solid.move` | features | Body transformation | P2 | 86 | Literal lead | Check replacement/copy and placement frame |
| `solid.offset_face` | features | Solid geometry | P4 | 23 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.pattern.circular` | features | Repetition | P1/P3 | 52 | Dynamic lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `solid.pattern.path` | features | Repetition | P1/P3 | 22 | Dynamic lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `solid.pattern.rectangular` | features | Repetition | P1/P3 | 172 | Dynamic lead | Separate applied source selection, body/sketch membership and repeat geometry |
| `solid.pipe` | features | Profile and extent | P2/P4 | 10 | Review | Check profiles, path/axis, extent, operation and cardinality |
| `solid.press_pull` | features | Solid geometry | P4 | 3 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.remove` | features_more | Result and material | P2 | 11 | Literal lead | Check target participation, consumed roots and result cardinality |
| `solid.replace_face` | features_more | Solid geometry | P4 | 3 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.revolve` | features | Profile and extent | P2/P4 | 28 | Literal lead | Check profiles, path/axis, extent, operation and cardinality |
| `solid.rib` | features_more | Solid geometry | P4 | 16 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.scale` | features | Body transformation | P2 | — | Review | Check replacement/copy and placement frame |
| `solid.shell` | features | Solid geometry | P4 | 16 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.sphere` | features | Solid geometry | P4 | 30 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.split_body` | features | Result and material | P2 | 1 | Review | Check target participation, consumed roots and result cardinality |
| `solid.split_face` | features | Solid geometry | P4 | 7 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.sweep` | features | Profile and extent | P2/P4 | 10 | Review | Check profiles, path/axis, extent, operation and cardinality |
| `solid.tab_slot` | tab_slot | Solid geometry | P4 | — | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.thread` | features | Solid geometry | P4 | 18 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.torus` | features | Solid geometry | P4 | 3 | Literal lead | Read exact feature assertions, verify selection and feature composition |
| `solid.transform_face` | features | Solid geometry | P4 | 4 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.vertex_chamfer` | vertex_chamfer | Solid geometry | P4 | — | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.web` | features_more | Solid geometry | P4 | 2 | Review | Read exact feature assertions, verify selection and feature composition |
| `solid.wedge` | features | Solid geometry | P4 | 1 | Review | Read exact feature assertions, verify selection and feature composition |
| `surface.loft.handles` | loft_handles | Scope review | P5 | — | Review | Review actual command contract |
| `timeline.compute_all` | edit | Parameters and history | P1/P2/P5 | 9 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.delete` | edit | Parameters and history | P1/P2/P5 | 78 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.dependents` | edit | Parameters and history | P1/P2/P5 | 2 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.edit` | edit | Parameters and history | P1/P2/P5 | 90 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.group` | edit | Parameters and history | P1/P2/P5 | 19 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.inspect` | edit | Parameters and history | P1/P2/P5 | 25 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `timeline.move_many` | edit | Parameters and history | P1/P2/P5 | 11 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.move_to_group` | edit | Parameters and history | P1/P2/P5 | 5 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.play` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.redefine` | edit | Parameters and history | P1/P2/P5 | 111 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.rename` | edit | Parameters and history | P1/P2/P5 | 20 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.rename_group` | edit | Parameters and history | P1/P2/P5 | 3 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.reorder` | edit | Parameters and history | P1/P2/P5 | 26 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.reorder_many` | edit | Parameters and history | P1/P2/P5 | 7 | Review | Separate declarative authoring and saved replay from editing UI |
| `timeline.roll_to` | edit | Host | H | 41 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.roll_to_end` | edit | Host | H | 2 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.roll_to_start` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.rollback` | edit | Host | H | 42 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.step_back` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.step_forward` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `timeline.suppress` | edit | Parameters and history | P1/P2/P5 | 85 | Literal lead | Separate declarative authoring and saved replay from editing UI |
| `timeline.ungroup` | edit | Parameters and history | P1/P2/P5 | 6 | Review | Separate declarative authoring and saved replay from editing UI |
| `ui.appBarCustomize` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `ui.appBarReset` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `ui.assistant` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `ui.dialog_ok` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `ui.palette` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |
| `ui.toggle_visibility` | edit | Host | H | 1 | Review | Separate interactive workflow from declarative authored behavior |

## Review rule

For each candidate, expand relevant behavior rather than reproducing every command or test. Record exact upstream assertions; match the public CBPF class, method and supported arguments; read the corresponding specification and TEST IDs; separate verified subset, explicit restriction, missing public contract, unresolved evidence and proposed exclusion. Commands used only for observation or authoring implementation need not become public methods. Preserve all existing test assertions and use the existing test infrastructure.
