# Step0064 design log

Approved change 0087 on main (#262, #253, #260, #261).
Accepted S63 predecessor cd047683336d2860706256b99c048f342fed2e74; S63 tree identical to qualified candidate 3881a6cc80152b225d6b5756dc4b076f43ae3e96.
Production Forge pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
SolidCraft 0.54.1 and Mitcad pins unchanged.

## Production comparison — initial source audit

| Contract | Production evidence | DEV S63 evidence / gap |
| --- | --- | --- |
| Public fillet/chamfer signatures | frontend/shape.py blob 8541b1265072c9acf2ab33eeeec236bb13dad608; radius, distance, distance2, flip, edges=VERTICAL | Preserved; native flip rejected pending #184 |
| Cardinal face selection | frontend/selectors.py Edges.from_faces: largest planar matching cardinal face; replay.py _boundary_edge_refs blob 83f11aaa128a65fd95fb0e3a20d6ae6702a2cffa prefers native names then start/end/mid plane check | Unique exact matching normal required; numbered adjacency bug #253; multiple coplanar/stepped faces remain a distinct policy question |
| Named profile and vertex | production selectors document wildcard profile IDs and both sides; compilation to picks | Observed contour provenance, exact between() and frontend wildcard expansion in from_profile/from_vertices; cut-created named edges remain bounded |
| Straight/curved groups | production documented VERTICAL and cardinal pairs bounded to rectangular body | DEV ALL/HORIZONTAL/parallel and rotated groups extend contract; existing native tests retained |
| Native selection after blends/cuts | production Wall Hook source includes two fillets, cut, face chamfer and countersinks | Exact #253 observed nested face names with ~1; named source lineage remains bounded |
| Two-distance/flip | production public flip swaps face assignment; native vertical tie behavior requires distinction | Two-distance native proof retained, flip=True not qualified (#184); do not change defaults |
| Tangent chain | production consumer behavior needs command/geometry comparison | DEV explicitly sets tangent_chain=False; not equivalent to implicit propagation |
| Parameters/history | production native feature replay | DEV existing saved edits remain; Wall Hook full saved-edit proof pending |
| Composition | compare legacy equivalent, do not presume old + syntax | No generic union, approved S65 #260 |

## Accepted direction / candidate implementation

Native edge names use complete adjacent face names joined by a separator;
history can contain separators and repeated edges append ~N. Consider exact
and numbered interpretations against observed names, including genuine
face suffixes. Fail closed if distinct face adjacencies remain plausible.
Do not add production's coordinate fallback to normal lowering. Shared
backend resolver also serves named-edge evidence. No frontend or IR change.

## Qualification outstanding

Real Wall Hook source from catalog a0ddf862bec9273dde7ce1f475ab03cc3301835f
(blob a1b00de3afd364c98d9f6a0e299fcc8cb3b4310a) is retained as a native
regression fixture, with formatting only. Production saved model blob
72d9961eef9990259af7875d5e43245dcfa8051c is an independent authority;
connector could not read binary reference bytes. Do not equate bounds,
mesh volume or successful native commands with exact BRep comparison.
S65 covers grouped CornerBracket edges; #261 remains the full library audit.

Focused run 47090578098 passed 933 unit, 75 architecture, 314 native (including the full Wall Hook fixture, perimeter and saved chamfer edits), 26 composition and documentation checks. Red only on format and copied package metadata assertion; both corrected. Exact independent BRep comparison remains pending.

Production STEP blob 21eb544aef8ff4e80de28eb5db09ba4c9ea92eed was retrieved byte-identically (Git blob SHA verified); now retain it as an independent fixture. Compare native imported closed BRep in the saved/reopened design at 0.05 mm surface tolerance, spacing 0.25 mm, volume difference <= 0.05 mm³. These are explicit numerical comparison thresholds, not mathematical equality; region cuts are disabled to avoid expensive near-coincident Boolean instability. Save standalone model before reference import. Qualification of this new comparison is pending.
