import ast
import re
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "src/cbpf"


def test_layer_dependencies() -> None:
    allowed = {
        "ir/profile_path.py": {
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.operations.history",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "dataclasses",
        },
        "frontend/primitives3d/coil.py": {
            "cbpf.frontend.operations.profile_path",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.geometry.axis",
        },
        "frontend/operations/profile_path.py": {
            "__future__",
            "cbpf.frontend.authoring",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.coordinates",
            "cbpf.ir.profile_path",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.axis",
            "typing",
        },
        "backend/solidcraft/translators/profile_path.py": {
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.backend.solidcraft.commands.profile_path",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.section_feature",
            "cbpf.ir.profile_path",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "dataclasses",
        },
        "backend/solidcraft/commands/profile_path.py": {
            "cbpf.backend.solidcraft.commands.command",
            "dataclasses",
        },
        "frontend/operations/pattern.py": {
            "cbpf.frontend.authoring",
            "cbpf.frontend.features.feature",
            "cbpf.frontend.primitives3d.hole",
            "cbpf.frontend.primitives3d.plastic",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.ir.operations.history",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
            "__future__",
            "typing",
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.parameters",
            "cbpf.frontend.pattern_inputs",
            "cbpf.frontend.shapes.shape2d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.sketch_pattern",
            "cbpf.shared.geometry.axis",
            "cbpf.shared.geometry.vector",
        },
        "frontend/operations/sheet_metal.py": {
            "__future__",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives2d.path",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.shape",
            "cbpf.ir.sheet_metal",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
        },
        "frontend/operations/modifiers.py": {
            "__future__",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.construction_plane",
            "cbpf.frontend.named_references",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.plane",
        },
        "frontend/operations/transforms.py": {
            "__future__",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.construction_plane",
            "cbpf.frontend.features.feature",
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives3d.hole",
            "cbpf.frontend.primitives3d.plastic",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.transformations.rotation",
            "cbpf.ir.operations.history",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.scale_pivot",
        },
        "frontend/operations/placement.py": {
            "__future__",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.components.component",
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.parameters",
            "cbpf.ir.component",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.anchor_frame",
            "cbpf.shared.geometry.vector",
        },
        "frontend/operations/revolve.py": {
            "__future__",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.axis_line",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.construction_plane",
            "cbpf.ir.revolve",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.axis",
        },
        "frontend/operations/extrusion.py": {
            "__future__",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.shapes.shape2d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.geometry",
            "dataclasses",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.ir.profile_selection",
            "cbpf.ir.sketch",
            "cbpf.shared.geometry.direction",
            "cbpf.frontend.construction_plane",
            "cbpf.frontend.parameters",
            "cbpf.ir.construction_plane",
            "cbpf.ir.coordinates",
            "cbpf.ir.extrude",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
        },
        "shared/geometry/keep.py": {"enum"},
        "shared/geometry/scale_pivot.py": {
            "dataclasses",
            "typing",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.anchor",
        },
        "frontend/parameters/edits.py": {
            "cbpf.frontend.authoring",
            "cbpf.frontend.parameters.expressions",
            "cbpf.ir.parameter_edits",
            "cbpf.ir.scalar",
        },
        "ir/parameter_edits.py": {
            "dataclasses",
            "cbpf.ir.parameter",
            "cbpf.ir.parameter_units",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "frontend/pattern_inputs.py": {
            "cbpf.frontend.parameters",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "frontend/coordinates.py": {
            "math",
            "cbpf.frontend.parameters",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/sheet_metal.py": {
            "__future__",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.extrude",
            "cbpf.ir.operations.history",
            "cbpf.ir.operations.origin",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.primitives3d.cylinder",
            "cbpf.ir.primitives3d.hole",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_pattern",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.faces",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "dataclasses",
            "typing",
        },
        "backend/solidcraft/commands/sheet_metal.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry",
        },
        "backend/solidcraft/translators/sheet_metal.py": {
            "cbpf.backend.solidcraft.commands.sheet_metal",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.scalar",
            "cbpf.ir.sheet_metal",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "dataclasses",
        },
        "ir/primitives3d/plastic.py": {
            "cbpf.ir.operations.history",
            "__future__",
            "dataclasses",
            "typing",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.operations.origin",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.faces",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.vector",
        },
        "frontend/primitives3d/plastic.py": {
            "cbpf.frontend.authoring",
            "cbpf.frontend.operations",
            "cbpf.ir.operations.history",
            "__future__",
            "dataclasses",
            "cbpf.frontend.parameters",
            "cbpf.ir.coordinates",
            "cbpf.ir.primitives3d.plastic",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/commands/plastic.py": {
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/translators/plastic.py": {
            "typing",
            "cbpf.backend.solidcraft.commands.plastic",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.primitives3d.plastic",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.diagnostics",
        },
        "frontend/operations/loft.py": {
            "cbpf.frontend.authoring",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.loft",
            "cbpf.shared.diagnostics",
        },
        "ir/loft.py": {
            "cbpf.ir.coordinates",
            "cbpf.ir.operations.history",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "dataclasses",
            "typing",
        },
        "backend/solidcraft/commands/loft.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/loft.py": {
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.backend.solidcraft.translators.section_feature",
            "cbpf.shared.diagnostics",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.loft",
            "cbpf.ir.loft",
            "cbpf.ir.sketch",
        },
        "frontend/axis_line.py": {
            "dataclasses",
            "cbpf.frontend.parameters",
            "cbpf.ir.coordinates",
            "cbpf.ir.revolve",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "ir/revolve.py": {
            "cbpf.ir.construction_plane",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.operations.history",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.vector",
            "dataclasses",
        },
        "backend/solidcraft/commands/revolve.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/revolve.py": {
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.backend.solidcraft.translators.section_feature",
            "cbpf.shared.diagnostics",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.revolve",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.revolve",
            "cbpf.ir.sketch",
        },
        "backend/transport.py": {"cbpf.backend.core.transport"},
        "shared/geometry/anchor_frame.py": {
            "__future__",
            "math",
            "dataclasses",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/commands/joint.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/joints.py": {
            "__future__",
            "math",
            "collections.abc",
            "typing",
            "cbpf.backend.core.assembly",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.backend.solidcraft.commands.joint",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.ir.component",
            "cbpf.ir.coordinates",
            "cbpf.ir.pose",
            "cbpf.ir.scalar",
            "cbpf.shared.geometry.anchor_frame",
            "cbpf.shared.geometry.frame",
        },
        "backend/core/assembly.py": {
            "cbpf.shared.diagnostics",
            "dataclasses",
            "cbpf.ir.component",
            "cbpf.ir.pose",
        },
        "backend/core/transport.py": {
            "__future__",
            "abc",
            "subprocess",
            "tempfile",
            "queue",
            "threading",
            "typing",
            "cbpf.shared.diagnostics",
        },
        "backend/core/mcp_session.py": {
            "json",
            "typing",
            "cbpf.backend.core.transport",
            "cbpf.shared.diagnostics",
            "cbpf.shared.logging",
        },
        "backend/mitcad/__init__.py": {
            "cbpf.backend.mitcad.backend",
            "cbpf.backend.mitcad.connector",
        },
        "backend/mitcad/connector.py": {
            "pathlib",
            "cbpf.backend.core.transport",
        },
        "backend/mitcad/session.py": {
            "json",
            "typing",
            "cbpf.backend.core.mcp_session",
            "cbpf.backend.core.transport",
            "cbpf.shared.diagnostics",
            "cbpf.shared.logging",
        },
        "backend/mitcad/plan.py": {
            "dataclasses",
            "cbpf.ir.component",
            "cbpf.ir.model",
            "cbpf.ir.parameter",
            "cbpf.ir.primitives3d",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "backend/mitcad/topology.py": {
            "math",
            "typing",
            "cbpf.backend.core.references",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
        },
        "backend/mitcad/backend.py": {
            "json",
            "math",
            "pathlib",
            "typing",
            "uuid",
            "cbpf.backend",
            "cbpf.backend.core.execution",
            "cbpf.backend.mitcad.connector",
            "cbpf.backend.mitcad.plan",
            "cbpf.backend.mitcad.session",
            "cbpf.backend.mitcad.topology",
            "cbpf.backend.core.transport",
            "cbpf.ir.model",
            "cbpf.ir.primitives3d",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.logging",
        },
        "frontend/primitives3d/hole.py": {
            "cbpf.frontend.authoring",
            "cbpf.frontend.operations",
            "cbpf.ir.operations.history",
            "cbpf.frontend.transformations.rotation",
            "cbpf.ir.scalar",
            "cbpf.shared.geometry.rotation",
            "cbpf.ir.coordinates",
            "cbpf.ir.primitives3d.hole",
            "__future__",
            "dataclasses",
            "typing",
            "cbpf.frontend.parameters",
            "cbpf.ir.dimensions",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/commands/hole.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry.frame",
        },
        "shared/geometry/edges.py": {
            "cbpf.shared.geometry.contour_reference",
            "__future__",
            "math",
            "dataclasses",
            "typing",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.faces",
            "cbpf.shared.geometry.anchor",
            "cbpf.shared.geometry.axis",
            "cbpf.shared.geometry.vector",
        },
        "backend/solidcraft/edges.py": {
            "collections.abc",
            "math",
            "typing",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "backend/solidcraft/commands/edge_modifier.py": {
            "typing",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry",
        },
        "frontend/named_references.py": {
            "cbpf.ir.shape",
            "cbpf.ir.operations.profile",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.contour_reference",
            "collections.abc",
            "typing",
        },
        "frontend/provenance.py": {
            "cbpf.ir.operations.profile",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
        },
        "shared/geometry/contour_reference.py": {"dataclasses"},
        "backend/solidcraft/named_edges.py": {
            "__future__",
            "abc",
            "cbpf.backend.solidcraft.edges",
            "cbpf.backend.solidcraft.translators.extrude",
            "cbpf.ir.extrude",
            "cbpf.ir.operations.history",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.revolve",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.rotation",
            "collections.abc",
            "dataclasses",
            "math",
            "typing",
        },
        "frontend/features/feature.py": {
            "cbpf.ir.operations.history",
            "cbpf.ir.configuration",
            "__future__",
            "contextvars",
            "dataclasses",
            "types",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/commands/pattern.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "ir/parameter_units.py": {
            "collections.abc",
            "dataclasses",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/commands/parameters.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/parameters.py": {
            "cbpf.ir.parameter_edits",
            "cbpf.backend.solidcraft.commands.parameters",
            "cbpf.ir.parameter",
            "cbpf.ir.parameter_units",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "compilation/__init__.py": set(),
        "compilation/compiler.py": {
            "cbpf.frontend.shapes.shape",
            "cbpf.ir.shape",
            "cbpf.ir.exploded_view",
            "cbpf.frontend.parameters",
            "cbpf.ir.parameter",
            "cbpf.ir.parameter_edits",
            "cbpf.ir.parameter_units",
            "cbpf.ir.drawing",
            "__future__",
            "re",
            "cbpf.frontend.authoring",
            "cbpf.frontend.components.component",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.component",
            "cbpf.ir.model",
            "cbpf.compilation.loader",
            "cbpf.shared.diagnostics",
        },
        "compilation/loader.py": {
            "cbpf.ir.parameter",
            "__future__",
            "typing",
            "logging",
            "collections.abc",
            "cbpf.compilation.root_parameter_binding",
            "cbpf.frontend.components.parameters",
            "dataclasses",
            "pathlib",
            "cbpf.frontend.parameters",
            "cbpf.ir.model",
            "cbpf.compilation.parser",
            "cbpf.compilation.preprocessor",
            "cbpf.shared.diagnostics",
        },
        "compilation/parser.py": {
            "cbpf.ir.parameter",
            "__future__",
            "ast",
            "typing",
            "pathlib",
            "cbpf.shared.diagnostics",
        },
        "compilation/root_parameter_binding.py": {
            "inspect",
            "collections.abc",
            "cbpf.frontend.parameters",
            "cbpf.ir.parameter",
            "cbpf.shared.diagnostics",
        },
        "compilation/preprocessor.py": {"ast", "cbpf.compilation.parser"},
        "frontend/parameters/__init__.py": {"cbpf.frontend.parameters.expressions"},
        "frontend/parameters/expressions.py": {
            "enum",
            "__future__",
            "collections.abc",
            "contextlib",
            "contextvars",
            "dataclasses",
            "typing",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "ir/sketch_pattern.py": {
            "typing",
            "cbpf.ir.geometry",
            "cbpf.ir.operations.history",
            "__future__",
            "abc",
            "cbpf.ir.primitives2d.circle",
            "cbpf.ir.pattern_quantities",
            "math",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/sketch_grid.py": {
            "math",
            "dataclasses",
            "typing",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/commands/sketch_pattern.py": {
            "cbpf.backend.solidcraft.sketch_grid",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.sketch_pattern",
        },
        "backend/solidcraft/pattern_alignment.py": {"cbpf.ir.pattern_quantities"},
        "backend/solidcraft/translators/sketch_pattern.py": {
            "cbpf.shared.diagnostics",
            "cbpf.ir.pattern_quantities",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.backend.solidcraft.pattern_alignment",
            "cbpf.backend.solidcraft.sketch_grid",
            "cbpf.backend.solidcraft.commands.sketch_pattern",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch_pattern",
        },
        "ir/scalar.py": {
            "builtins",
            "__future__",
            "math",
            "abc",
            "dataclasses",
            "typing",
            "cbpf.shared.diagnostics",
        },
        "ir/parameter.py": {
            "math",
            "dataclasses",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "frontend/parameters/cadmath.py": {
            "typing",
            "cbpf.frontend.parameters.expressions",
            "cbpf.ir.scalar",
        },
        "frontend/parameters/compensation.py": {
            "math",
            "dataclasses",
            "cbpf.frontend.parameters.expressions",
            "cbpf.shared.diagnostics",
        },
        "frontend/components/properties.py": {
            "dataclasses",
            "cbpf.frontend.parameters.compensation",
            "cbpf.ir.presentation",
            "cbpf.shared.diagnostics",
        },
        "__init__.py": {
            "cbpf.frontend",
            "cbpf.frontend.axis_line",
            "cbpf.frontend.components.component",
            "cbpf.frontend.components.properties",
            "cbpf.frontend.features.feature",
            "cbpf.frontend.operations.extrusion",
            "cbpf.frontend.operations.loft",
            "cbpf.frontend.parameters",
            "cbpf.frontend.parameters.compensation",
            "cbpf.frontend.presentation",
            "cbpf.frontend.primitives3d",
            "cbpf.frontend.primitives3d.plastic",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.ir.component",
            "cbpf.ir.drawing",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.anchor_frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.scale_pivot",
        },
        "__main__.py": {
            "logging",
            "os",
            "argparse",
            "json",
            "sys",
            "contextlib",
            "dataclasses",
            "cbpf.backend.solidcraft",
            "pathlib",
            "cbpf.forge",
            "cbpf.shared.diagnostics",
        },
        "forge.py": {
            "glob",
            "importlib",
            "cbpf.shared.logging",
            "__future__",
            "sys",
            "typing",
            "cbpf.compilation.compiler",
            "cbpf.ir.component",
            "logging",
            "collections.abc",
            "contextlib",
            "cbpf.run_log",
            "cbpf.frontend.authoring",
            "cbpf.frontend.components.component",
            "re",
            "cbpf.compilation.loader",
            "traceback",
            "types",
            "pathlib",
            "cbpf.frontend.shapes.shape2d",
            "cbpf.backend",
            "cbpf.ir.model",
            "cbpf.shared.diagnostics",
        },
        "run_log.py": {
            "json",
            "logging",
            "datetime",
            "pathlib",
            "cbpf.shared.diagnostics",
        },
        "shared/__init__.py": set(),
        "shared/logging.py": {"sys", "typing"},
        "shared/diagnostics.py": {"__future__", "typing", "pathlib"},
        "frontend/__init__.py": {
            "cbpf.frontend.components.component",
            "cbpf.frontend.construction.path",
            "cbpf.frontend.primitives2d",
            "cbpf.frontend.primitives3d",
            "cbpf.frontend.sketches.sketch",
        },
        "frontend/operations/__init__.py": {"cbpf.frontend.operations.application"},
        "frontend/operations/application.py": {
            "cbpf.frontend.authoring",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.diagnostics",
            "__future__",
            "dataclasses",
            "typing",
            "cbpf.ir.operations.history",
            "cbpf.ir.shape",
        },
        "ir/operations/history.py": {
            "cbpf.ir.dimensions",
            "cbpf.ir.geometry",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.scale_pivot",
            "cbpf.ir.coordinates",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.keep",
            "cbpf.ir.primitives3d.box",
            "__future__",
            "abc",
            "collections.abc",
            "dataclasses",
            "enum",
            "typing",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
        },
        "frontend/authoring.py": {
            "collections.abc",
            "contextlib",
            "contextvars",
            "dataclasses",
            "cbpf.shared.diagnostics",
        },
        "frontend/transformations/rotation.py": {
            "cbpf.frontend.parameters",
            "typing",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "frontend/components/parameters.py": {
            "dataclasses",
            "types",
            "enum",
            "inspect",
            "collections.abc",
            "contextlib",
            "contextvars",
            "typing",
            "cbpf.frontend.parameters",
            "cbpf.shared.diagnostics",
        },
        "frontend/components/__init__.py": set(),
        "frontend/features/__init__.py": set(),
        "frontend/transformations/__init__.py": set(),
        "frontend/construction/component.py": {
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.operations.placement",
            "cbpf.shared.diagnostics",
            "__future__",
            "collections.abc",
            "contextlib",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.components.component",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.ir.component",
            "cbpf.ir.configuration",
        },
        "frontend/components/component.py": {
            "cbpf.frontend.operations.placement",
            "cbpf.frontend.construction.component",
            "abc",
            "cbpf.frontend.parameters.compensation",
            "cbpf.frontend.components.properties",
            "cbpf.ir.exploded_view",
            "cbpf.shared.geometry.anchor_frame",
            "cbpf.frontend.parameters.edits",
            "cbpf.ir.parameter_edits",
            "cbpf.ir.drawing",
            "cbpf.ir.assembly_placement",
            "cbpf.ir.shape",
            "cbpf.ir.presentation",
            "cbpf.frontend.configuration",
            "cbpf.frontend.features.feature",
            "cbpf.frontend.parameters",
            "cbpf.ir.configuration",
            "cbpf.frontend.components.parameters",
            "cbpf.frontend.transformations.rotation",
            "cbpf.shared.geometry",
            "dataclasses",
            "inspect",
            "typing",
            "cbpf.shared.geometry.vector",
            "__future__",
            "collections.abc",
            "functools",
            "contextlib",
            "types",
            "cbpf.frontend.authoring",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.construction.sketch",
            "cbpf.ir.component",
            "cbpf.shared.diagnostics",
        },
        "ir/assembly_placement.py": {
            "cbpf.ir.operations.origin",
            "math",
            "typing",
            "cbpf.ir.component",
            "cbpf.ir.coordinates",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.rotation",
            "cbpf.ir.pose",
            "cbpf.ir.parameter",
        },
        "ir/pose.py": {
            "cbpf.ir.scalar",
            "dataclasses",
            "cbpf.ir.component",
            "cbpf.shared.geometry.rotation",
            "__future__",
            "typing",
            "cbpf.ir.coordinates",
        },
        "shared/geometry/rotation.py": {"math"},
        "shared/geometry/faces.py": {"enum"},
        "backend/solidcraft/hole_entry.py": {
            "math",
            "typing",
            "cbpf.backend.core.references",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/pattern_sources.py": {
            "cbpf.shared.geometry",
            "cbpf.ir.operations.history",
            "math",
            "cbpf.ir.shape",
        },
        "backend/solidcraft/shell_faces.py": {
            "cbpf.ir.operations.history",
            "math",
            "typing",
            "cbpf.backend.solidcraft.faces",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.faces",
            "cbpf.shared.geometry.frame",
            "cbpf.backend.solidcraft.translators.primitives3d.primitive",
            "cbpf.ir.extrude",
            "cbpf.ir.primitives3d",
            "cbpf.ir.sketch",
        },
        "backend/solidcraft/faces.py": {
            "cbpf.shared.geometry.faces",
            "cbpf.backend.core.references",
            "math",
            "dataclasses",
            "typing",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/commands/rotate.py": {
            "cbpf.ir.operations.history",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry.rotation",
        },
        "ir/component.py": {
            "cbpf.ir.geometry",
            "cbpf.ir.pose",
            "abc",
            "cbpf.ir.pattern_quantities",
            "cbpf.shared.geometry.keep",
            "cbpf.ir.operations.history",
            "math",
            "cbpf.shared.geometry.anchor_frame",
            "cbpf.shared.geometry.anchor",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.ir.presentation",
            "cbpf.ir.sketch",
            "cbpf.shared.geometry.vector",
            "__future__",
            "dataclasses",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.ir.assembly_placement",
        },
        "backend/solidcraft/commands/naming.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/scale.py": {
            "cbpf.ir.operations.history",
            "typing",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/commands/split.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.construction_plane",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.plane",
        },
        "backend/solidcraft/commands/mirror.py": {
            "cbpf.ir.construction_plane",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry",
        },
        "backend/solidcraft/commands/component.py": {
            "cbpf.ir.pose",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "frontend/sketches/sketch.py": {
            "cbpf.frontend.operations",
            "cbpf.frontend.operations.sheet_metal",
            "cbpf.frontend.operations.revolve",
            "__future__",
            "cbpf.frontend.authoring",
            "cbpf.frontend.axis_line",
            "cbpf.frontend.construction.path",
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.operations.extrusion",
            "cbpf.frontend.operations.pattern",
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives2d.path",
            "cbpf.frontend.shapes.shape2d",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.ir.profile_selection",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_pattern",
            "cbpf.shared.geometry.axis",
            "cbpf.shared.geometry.direction",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.vector",
            "dataclasses",
            "types",
            "typing",
        },
        "frontend/primitives2d/__init__.py": {
            "cbpf.frontend.construction.path_elements",
            "cbpf.frontend.primitives2d.circle",
            "cbpf.frontend.primitives2d.ellipse",
            "cbpf.frontend.primitives2d.path",
            "cbpf.frontend.primitives2d.polygon",
            "cbpf.frontend.primitives2d.rectangle",
            "cbpf.frontend.primitives2d.regular_polygon",
            "cbpf.frontend.primitives2d.rounded_rectangle",
            "cbpf.frontend.primitives2d.slot",
            "cbpf.frontend.primitives2d.text",
            "cbpf.frontend.shapes.shape2d",
        },
        "frontend/primitives2d/slot.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
        },
        "frontend/shapes/shape2d.py": {
            "cbpf.shared.geometry.contour_reference",
            "cbpf.frontend.shapes.shape",
            "cbpf.frontend.parameters",
            "__future__",
            "copy",
            "typing",
            "cbpf.frontend.authoring",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.construction.sketch",
            "cbpf.ir.extrude",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.direction",
            "cbpf.frontend.operations.extrusion",
        },
        "frontend/primitives2d/path.py": {
            "cbpf.frontend.operations.sheet_metal",
            "__future__",
            "cbpf.frontend.authoring",
            "cbpf.frontend.construction.path",
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.named_references",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.operations.profile",
            "cbpf.ir.primitives2d.path",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.axis",
            "collections.abc",
            "copy",
            "typing",
        },
        "frontend/primitives2d/polygon.py": {
            "cbpf.frontend.construction.path",
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives2d.path",
            "cbpf.frontend.shapes.shape2d",
            "collections.abc",
        },
        "frontend/primitives2d/rounded_rectangle.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
        },
        "frontend/primitives2d/ellipse.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
        },
        "frontend/primitives2d/regular_polygon.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
        },
        "backend/solidcraft/translators/primitives2d/rounded_rectangle.py": {
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
        },
        "backend/solidcraft/translators/primitives2d/ellipse.py": {
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
        },
        "backend/solidcraft/translators/primitives2d/regular_polygon.py": {
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "math",
        },
        "frontend/primitives2d/rectangle.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
        },
        "frontend/primitives2d/circle.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
        },
        "frontend/primitives3d/__init__.py": {
            "cbpf.frontend.primitives3d.coil",
            "cbpf.frontend.primitives3d.tapered_box",
            "cbpf.frontend.primitives3d.tube",
            "cbpf.frontend.primitives3d.box",
            "cbpf.frontend.primitives3d.cylinder",
            "cbpf.frontend.primitives3d.cone",
            "cbpf.frontend.primitives3d.torus",
            "cbpf.frontend.primitives3d.sphere",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.primitives3d.hole",
        },
        "frontend/primitives3d/box.py": {
            "cbpf.frontend.construction.primitives3d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.geometry",
        },
        "frontend/shapes/__init__.py": set(),
        "frontend/shapes/shape.py": {
            "cbpf.ir.geometry",
            "__future__",
            "abc",
            "typing",
        },
        "frontend/shapes/shape3d.py": {
            "cbpf.shared.geometry.contour_reference",
            "cbpf.frontend.operations.modifiers",
            "cbpf.frontend.operations.pattern",
            "cbpf.frontend.operations.transforms",
            "cbpf.frontend.operations.application",
            "cbpf.frontend.operations.sheet_metal",
            "__future__",
            "cbpf.frontend.authoring",
            "cbpf.frontend.configuration",
            "cbpf.frontend.features.feature",
            "cbpf.frontend.named_references",
            "cbpf.frontend.operations",
            "cbpf.frontend.parameters",
            "cbpf.frontend.parameters.edits",
            "cbpf.frontend.primitives2d.path",
            "cbpf.frontend.primitives3d.hole",
            "cbpf.frontend.primitives3d.plastic",
            "cbpf.frontend.provenance",
            "cbpf.frontend.shapes.shape",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.component",
            "cbpf.ir.configuration",
            "cbpf.ir.operations.history",
            "cbpf.ir.parameter_edits",
            "cbpf.ir.presentation",
            "cbpf.ir.shape",
            "cbpf.ir.sheet_metal",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.scale_pivot",
            "dataclasses",
            "fnmatch",
            "typing",
        },
        "frontend/primitives3d/cone.py": {
            "cbpf.frontend.construction.primitives3d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.geometry",
        },
        "frontend/primitives3d/tapered_box.py": {
            "cbpf.frontend.parameters.cadmath",
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives2d.rectangle",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "frontend/primitives3d/tube.py": {
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives2d.ellipse",
            "cbpf.frontend.primitives3d.box",
            "cbpf.frontend.primitives3d.cylinder",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "frontend/primitives3d/torus.py": {
            "cbpf.frontend.construction.primitives3d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.geometry",
        },
        "frontend/primitives3d/cylinder.py": {
            "cbpf.frontend.construction.primitives3d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.geometry",
        },
        "frontend/primitives3d/sphere.py": {
            "cbpf.frontend.construction.primitives3d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape3d",
            "cbpf.shared.geometry",
        },
        "shared/geometry/__init__.py": {
            "cbpf.shared.geometry.keep",
            "cbpf.shared.geometry.edges",
            "cbpf.shared.geometry.faces",
            "cbpf.shared.geometry.direction",
            "cbpf.shared.geometry.anchor",
            "cbpf.shared.geometry.axis",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.vector",
        },
        "shared/geometry/anchor.py": {"__future__", "enum", "cbpf.shared.diagnostics"},
        "shared/geometry/axis.py": {"enum", "cbpf.shared.geometry.vector"},
        "shared/geometry/direction.py": {"enum"},
        "ir/profile_selection.py": {
            "collections.abc",
            "cbpf.ir.primitives2d.circle",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.pattern_quantities",
            "math",
            "dataclasses",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_pattern",
            "cbpf.shared.diagnostics",
        },
        "ir/extrude.py": {
            "cbpf.ir.construction_plane",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.geometry",
            "cbpf.ir.operations.history",
            "cbpf.ir.profile_selection",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.direction",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "dataclasses",
            "math",
            "typing",
        },
        "backend/solidcraft/commands/draft.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.shape",
            "cbpf.ir.construction_plane",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/commands/shell.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.shape",
        },
        "backend/solidcraft/commands/extrude.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/datum.py": {
            "math",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.faces",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.primitives3d",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
        },
        "backend/solidcraft/translators/extrude.py": {
            "cbpf.shared.geometry.frame",
            "cbpf.backend.solidcraft.translators.datum",
            "cbpf.ir.shape",
            "cbpf.ir.profile_selection",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "math",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.direction",
            "cbpf.shared.geometry.plane",
            "cbpf.ir.extrude",
            "cbpf.ir.sketch",
            "cbpf.backend.solidcraft.translators.primitives2d.text",
            "cbpf.ir.construction_plane",
        },
        "shared/geometry/plane.py": {
            "__future__",
            "dataclasses",
            "math",
            "typing",
            "cbpf.shared.diagnostics",
            "enum",
            "cbpf.shared.geometry.frame",
        },
        "shared/geometry/frame.py": {"__future__", "math", "dataclasses"},
        "shared/geometry/vector.py": {
            "math",
            "dataclasses",
            "cbpf.shared.diagnostics",
        },
        "ir/__init__.py": {
            "cbpf.ir.component",
            "cbpf.ir.extrude",
            "cbpf.ir.geometry",
            "cbpf.ir.loft",
            "cbpf.ir.model",
            "cbpf.ir.primitives3d",
            "cbpf.ir.revolve",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
        },
        "ir/primitives3d/__init__.py": {
            "cbpf.ir.primitives3d.box",
            "cbpf.ir.primitives3d.cone",
            "cbpf.ir.primitives3d.cylinder",
            "cbpf.ir.primitives3d.primitive",
            "cbpf.ir.primitives3d.sphere",
            "cbpf.ir.primitives3d.torus",
        },
        "ir/primitives3d/primitive.py": {
            "cbpf.ir.coordinates",
            "cbpf.shared.geometry.scale_pivot",
            "cbpf.shared.diagnostics",
            "abc",
            "cbpf.ir.scalar",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
            "cbpf.ir.operations.history",
        },
        "ir/dimensions.py": {"math", "cbpf.shared.diagnostics", "cbpf.ir.scalar"},
        "ir/pattern_quantities.py": {
            "math",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "ir/primitives3d/cone.py": {
            "math",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.ir.primitives3d.primitive",
            "cbpf.shared.geometry.frame",
        },
        "ir/primitives3d/torus.py": {
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.ir.primitives3d.primitive",
        },
        "ir/primitives3d/cylinder.py": {
            "cbpf.ir.scalar",
            "dataclasses",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives3d.primitive",
            "cbpf.shared.geometry.frame",
            "math",
        },
        "ir/primitives3d/sphere.py": {
            "cbpf.shared.geometry.frame",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.ir.primitives3d.primitive",
        },
        "ir/primitives3d/box.py": {
            "cbpf.shared.geometry",
            "typing",
            "cbpf.ir.shape",
            "math",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.ir.primitives3d.primitive",
        },
        "ir/automatic_patterns.py": {
            "dataclasses",
            "cbpf.ir.component",
            "cbpf.ir.configuration",
            "cbpf.ir.extrude",
            "cbpf.ir.operations.history",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sheet_metal",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_pattern",
        },
        "ir/configuration.py": {
            "cbpf.ir.primitives3d.box",
            "cbpf.ir.sheet_metal",
            "cbpf.ir.operations.history",
            "cbpf.ir.component",
            "math",
            "dataclasses",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
        },
        "frontend/configuration.py": {
            "cbpf.ir.parameter_units",
            "cbpf.shared.diagnostics",
            "cbpf.ir.sheet_metal",
            "cbpf.ir.shape",
            "cbpf.ir.scalar",
            "cbpf.frontend.features.feature",
            "cbpf.frontend.parameters",
            "cbpf.ir.configuration",
            "cbpf.ir.parameter",
        },
        "backend/solidcraft/configuration.py": {
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.backend.solidcraft.results",
            "collections.abc",
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.configuration",
            "cbpf.ir.parameter",
            "cbpf.shared.diagnostics",
        },
        "ir/model.py": {
            "cbpf.ir.automatic_patterns",
            "cbpf.ir.exploded_view",
            "cbpf.ir.parameter_edits",
            "cbpf.ir.drawing",
            "cbpf.ir.configuration",
            "cbpf.ir.parameter_units",
            "dataclasses",
            "cbpf.ir.parameter",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.ir.component",
            "cbpf.shared.diagnostics",
        },
        "ir/primitives2d/__init__.py": set(),
        "ir/geometry.py": {
            "__future__",
            "abc",
            "cbpf.ir.operations.history",
            "cbpf.ir.primitives2d.profile",
            "typing",
        },
        "ir/primitives2d/profile.py": {
            "abc",
            "cbpf.ir.geometry",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "math",
            "typing",
        },
        "ir/primitives2d/rectangle.py": {
            "typing",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/primitives2d/circle.py": {
            "typing",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/primitives2d/rounded_rectangle.py": {
            "typing",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/primitives2d/text.py": {
            "typing",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "frontend/primitives2d/text.py": {
            "cbpf.frontend.construction.primitives2d",
            "cbpf.frontend.parameters",
            "cbpf.frontend.shapes.shape2d",
            "cbpf.frontend.construction.sketch",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/translators/primitives2d/text.py": {
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.ir.sketch",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
        },
        "backend/solidcraft/text.py": {
            "math",
            "typing",
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.shared.diagnostics",
        },
        "ir/primitives2d/ellipse.py": {
            "typing",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/primitives2d/regular_polygon.py": {
            "typing",
            "dataclasses",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/primitives2d/slot.py": {
            "math",
            "dataclasses",
            "typing",
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
        },
        "ir/operations/profile.py": {
            "cbpf.ir.geometry",
            "cbpf.ir.operations.history",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.axis",
            "dataclasses",
        },
        "ir/sketch_reference.py": {
            "__future__",
            "cbpf.ir.extrude",
            "cbpf.ir.geometry",
            "cbpf.ir.operations.history",
            "cbpf.ir.primitives2d.circle",
            "cbpf.ir.primitives2d.ellipse",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
            "dataclasses",
            "typing",
        },
        "ir/sketch_dimensions.py": {
            "__future__",
            "abc",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.operations.history",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_reference",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
            "dataclasses",
            "math",
            "typing",
        },
        "ir/sketch.py": {
            "__future__",
            "cbpf.ir.construction_plane",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.geometry",
            "cbpf.ir.operations.history",
            "cbpf.ir.operations.profile",
            "cbpf.ir.primitives2d.circle",
            "cbpf.ir.primitives2d.ellipse",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.primitives2d.rectangle",
            "cbpf.ir.primitives2d.regular_polygon",
            "cbpf.ir.primitives2d.rounded_rectangle",
            "cbpf.ir.primitives2d.slot",
            "cbpf.ir.primitives2d.text",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch_dimensions",
            "cbpf.ir.sketch_pattern",
            "cbpf.ir.sketch_reference",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.rotation",
            "dataclasses",
            "typing",
        },
        "ir/operations/__init__.py": set(),
        "ir/operations/origin.py": {
            "cbpf.ir.coordinates",
            "cbpf.shared.geometry.frame",
            "__future__",
            "abc",
            "typing",
            "cbpf.ir.shape",
            "cbpf.ir.operations.history",
        },
        "frontend/sketches/__init__.py": set(),
        "frontend/construction/sketch.py": {
            "__future__",
            "cbpf.frontend.authoring",
            "cbpf.frontend.construction.path",
            "cbpf.frontend.construction_plane",
            "cbpf.frontend.parameters",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_pattern",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
            "contextvars",
            "typing",
        },
        "backend/solidcraft/translators/primitives2d/path.py": {
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
        },
        "frontend/construction/path.py": {
            "__future__",
            "cbpf.frontend.construction.path_elements",
            "cbpf.frontend.construction.sketch",
            "cbpf.frontend.coordinates",
            "cbpf.frontend.parameters",
            "cbpf.frontend.primitives2d.path",
            "cbpf.frontend.sketches.sketch",
            "cbpf.ir.parameter",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "collections.abc",
            "typing",
        },
        "frontend/construction/path_elements.py": {
            "cbpf.frontend.coordinates",
            "cbpf.frontend.parameters",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "dataclasses",
        },
        "ir/primitives2d/path.py": {
            "cbpf.ir.dimensions",
            "cbpf.ir.primitives2d.profile",
            "cbpf.ir.scalar",
            "dataclasses",
            "typing",
        },
        "frontend/construction/__init__.py": set(),
        "frontend/construction/primitives2d.py": {
            "typing",
            "cbpf.frontend.parameters",
            "cbpf.ir.coordinates",
            "cbpf.ir.sketch",
        },
        "frontend/construction/primitives3d.py": {
            "cbpf.frontend.parameters",
            "cbpf.ir",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
        },
        "frontend/construction_plane.py": {
            "cbpf.frontend.parameters",
            "cbpf.ir.construction_plane",
            "cbpf.ir.coordinates",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
        },
        "ir/construction_plane.py": {
            "dataclasses",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.rotation",
        },
        "backend/solidcraft/commands/construction_plane.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/construction_plane.py": {
            "cbpf.backend.solidcraft.commands.construction_plane",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.construction_plane",
            "cbpf.shared.geometry.plane",
        },
        "ir/coordinates.py": {
            "math",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.rotation",
        },
        "ir/primitives3d/hole.py": {
            "cbpf.ir.operations.history",
            "__future__",
            "dataclasses",
            "enum",
            "typing",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.operations.origin",
            "cbpf.ir.scalar",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
            "cbpf.ir.shape",
        },
        "frontend/presentation.py": {"cbpf.ir.presentation"},
        "ir/drawing.py": {
            "__future__",
            "math",
            "re",
            "dataclasses",
            "typing",
            "cbpf.ir.component",
            "cbpf.shared.diagnostics",
        },
        "ir/exploded_view.py": {
            "math",
            "dataclasses",
            "cbpf.ir.component",
            "cbpf.shared.diagnostics",
        },
        "ir/presentation.py": {"math", "re", "dataclasses", "cbpf.shared.diagnostics"},
        "backend/solidcraft/drawing.py": {
            "collections.abc",
            "contextlib",
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.drawing",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/presentation.py": {
            "cbpf.ir.exploded_view",
            "math",
            "cbpf.ir.component",
            "collections.abc",
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.presentation",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
        },
        "ir/shape.py": {
            "__future__",
            "abc",
            "cbpf.ir.construction_plane",
            "cbpf.ir.coordinates",
            "cbpf.ir.dimensions",
            "cbpf.ir.extrude",
            "cbpf.ir.geometry",
            "cbpf.ir.operations.history",
            "cbpf.ir.operations.origin",
            "cbpf.ir.operations.profile",
            "cbpf.ir.pattern_quantities",
            "cbpf.ir.presentation",
            "cbpf.ir.primitives3d",
            "cbpf.ir.primitives3d.hole",
            "cbpf.ir.primitives3d.plastic",
            "cbpf.ir.primitives3d.primitive",
            "cbpf.ir.revolve",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.faces",
            "cbpf.shared.geometry.frame",
            "cbpf.shared.geometry.plane",
            "cbpf.shared.geometry.rotation",
            "cbpf.shared.geometry.scale_pivot",
            "dataclasses",
            "math",
            "typing",
        },
        "backend/core/execution.py": {
            "dataclasses",
            "collections.abc",
            "typing",
            "cbpf.shared.diagnostics",
        },
        "backend/core/references.py": {
            "cbpf.shared.geometry.faces",
            "cbpf.ir.extrude",
            "cbpf.ir.sketch",
            "cbpf.shared.geometry.plane",
            "math",
            "collections.abc",
            "dataclasses",
            "typing",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.frame",
        },
        "backend/__init__.py": {"cbpf.backend.core.contracts"},
        "backend/core/__init__.py": set(),
        "backend/core/contracts.py": {
            "cbpf.shared.diagnostics",
            "__future__",
            "typing",
            "cbpf.shared.logging",
            "cbpf.ir.pose",
            "abc",
            "dataclasses",
            "logging",
            "pathlib",
            "cbpf.ir.model",
        },
        "backend/solidcraft/__init__.py": {
            "cbpf.backend.solidcraft.embedded_connector",
            "cbpf.backend.solidcraft.backend",
            "cbpf.backend.solidcraft.connector",
            "cbpf.backend.core.stub_connector",
        },
        "backend/solidcraft/embedded_connector.py": {
            "json",
            "collections.abc",
            "typing",
            "cbpf.shared.diagnostics",
            "cbpf.shared.logging",
        },
        "backend/solidcraft/session.py": {
            "typing",
            "cbpf.backend.core.mcp_session",
            "cbpf.backend.core.transport",
            "cbpf.shared.logging",
        },
        "backend/solidcraft/connector.py": {
            "__future__",
            "typing",
            "pathlib",
            "cbpf.backend.core.transport",
        },
        "backend/core/stub_connector.py": {
            "json",
            "copy",
            "typing",
            "cbpf.shared.diagnostics",
            "cbpf.backend.core.transport",
        },
        "backend/solidcraft/assembly_ownership.py": {
            "typing",
            "cbpf.backend.core.contracts",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/results.py": {
            "cbpf.shared.geometry",
            "cbpf.backend.solidcraft.commands.scale",
            "cbpf.backend.solidcraft.commands.split",
            "cbpf.backend.solidcraft.commands.draft",
            "cbpf.backend.solidcraft.commands.cone",
            "cbpf.backend.solidcraft.commands.cylinder",
            "dataclasses",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.commands.align",
            "cbpf.backend.solidcraft.commands.edge_modifier",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.backend.solidcraft.commands.hole",
            "cbpf.backend.solidcraft.commands.loft",
            "cbpf.backend.solidcraft.commands.mirror",
            "cbpf.backend.solidcraft.commands.naming",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.backend.solidcraft.commands.plastic",
            "cbpf.backend.solidcraft.commands.revolve",
            "cbpf.backend.solidcraft.commands.rotate",
            "cbpf.backend.solidcraft.commands.shell",
            "collections.abc",
            "typing",
            "cbpf.shared.diagnostics",
            "math",
            "cbpf.backend.solidcraft.commands.sheet_metal",
        },
        "backend/solidcraft/backend.py": {
            "__future__",
            "base64",
            "cbpf.backend",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.configuration",
            "cbpf.backend.solidcraft.connector",
            "cbpf.backend.solidcraft.drawing",
            "cbpf.backend.solidcraft.embedded_connector",
            "cbpf.backend.solidcraft.executors.assembly",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.executors.parameters",
            "cbpf.backend.solidcraft.executors.sketch",
            "cbpf.backend.solidcraft.executors.solid",
            "cbpf.backend.solidcraft.presentation",
            "cbpf.backend.solidcraft.results",
            "cbpf.backend.solidcraft.session",
            "cbpf.backend.solidcraft.translators",
            "cbpf.backend.solidcraft.translators.datum",
            "cbpf.ir.component",
            "cbpf.ir.model",
            "cbpf.ir.presentation",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.logging",
            "json",
            "math",
            "pathlib",
            "tempfile",
            "typing",
            "uuid",
        },
        "backend/solidcraft/executors/__init__.py": set(),
        "backend/solidcraft/executors/context.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.translators.construction_plane",
            "cbpf.ir.construction_plane",
            "__future__",
            "cbpf.backend",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.embedded_connector",
            "cbpf.backend.solidcraft.session",
            "cbpf.shared.diagnostics",
            "cbpf.shared.logging",
            "json",
            "math",
            "typing",
        },
        "backend/solidcraft/executors/sketch.py": {
            "__future__",
            "cbpf.backend.solidcraft.commands.hole",
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.commands.sketch_pattern",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.faces",
            "cbpf.backend.solidcraft.sketch_dimensions",
            "cbpf.backend.solidcraft.sketch_projection",
            "cbpf.backend.solidcraft.text",
            "cbpf.backend.solidcraft.translators",
            "cbpf.backend.solidcraft.translators.datum",
            "cbpf.ir.construction_plane",
            "cbpf.ir.profile_selection",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.frame",
            "dataclasses",
            "math",
        },
        "backend/solidcraft/executors/solid.py": {
            "cbpf.backend.solidcraft.commands.profile_path",
            "cbpf.ir.scalar",
            "cbpf.shared.geometry.plane",
            "cbpf.backend.solidcraft.commands.move",
            "cbpf.shared.geometry",
            "cbpf.backend.solidcraft.commands.scale",
            "cbpf.backend.solidcraft.commands.split",
            "cbpf.backend.solidcraft.commands.draft",
            "cbpf.backend.solidcraft.sketch_projection",
            "cbpf.backend.solidcraft.commands.box",
            "cbpf.ir.construction_plane",
            "__future__",
            "cbpf.backend.core.execution",
            "cbpf.backend.solidcraft.commands.align",
            "cbpf.backend.solidcraft.commands.edge_modifier",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.backend.solidcraft.commands.hole",
            "cbpf.backend.solidcraft.commands.loft",
            "cbpf.backend.solidcraft.commands.mirror",
            "cbpf.backend.solidcraft.commands.naming",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.backend.solidcraft.commands.plastic",
            "cbpf.backend.solidcraft.commands.revolve",
            "cbpf.backend.solidcraft.commands.sheet_metal",
            "cbpf.backend.solidcraft.commands.shell",
            "cbpf.backend.solidcraft.configuration",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.executors.sheet_metal",
            "cbpf.backend.solidcraft.executors.sketch",
            "cbpf.backend.solidcraft.executors.topology",
            "cbpf.backend.solidcraft.faces",
            "cbpf.backend.solidcraft.hole_entry",
            "cbpf.backend.solidcraft.presentation",
            "cbpf.backend.solidcraft.results",
            "cbpf.backend.solidcraft.shell_faces",
            "cbpf.backend.solidcraft.translators",
            "cbpf.ir.component",
            "cbpf.ir.configuration",
            "cbpf.ir.model",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "collections.abc",
            "dataclasses",
            "math",
        },
        "backend/solidcraft/executors/topology.py": {
            "math",
            "cbpf.backend.solidcraft.commands.scale",
            "cbpf.shared.diagnostics",
            "cbpf.backend.solidcraft.commands.draft",
            "__future__",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.commands.edge_modifier",
            "cbpf.backend.solidcraft.commands.sheet_metal",
            "cbpf.shared.geometry",
            "cbpf.backend.solidcraft.commands.shell",
            "cbpf.backend.solidcraft.edges",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.faces",
            "cbpf.backend.solidcraft.named_edges",
            "cbpf.backend.solidcraft.results",
            "cbpf.backend.solidcraft.shell_faces",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.ir.shape",
            "cbpf.shared.geometry.faces",
            "dataclasses",
            "typing",
        },
        "backend/solidcraft/executors/sheet_metal.py": {
            "__future__",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.backend.solidcraft.commands.sheet_metal",
            "cbpf.backend.solidcraft.configuration",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.executors.sketch",
            "cbpf.backend.solidcraft.results",
            "cbpf.backend.solidcraft.translators.sheet_metal",
            "cbpf.ir.sketch",
            "dataclasses",
            "typing",
        },
        "backend/solidcraft/executors/assembly.py": {
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.ir.scalar",
            "cbpf.backend.solidcraft.joints",
            "__future__",
            "cbpf.backend",
            "cbpf.backend.core.assembly",
            "cbpf.backend.solidcraft.assembly_ownership",
            "cbpf.backend.solidcraft.commands.component",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.executors.solid",
            "cbpf.backend.solidcraft.translators",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.component",
            "cbpf.ir.configuration",
            "cbpf.ir.model",
            "cbpf.ir.parameter_units",
            "cbpf.ir.pose",
            "cbpf.ir.presentation",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "math",
        },
        "backend/solidcraft/executors/parameters.py": {
            "__future__",
            "cbpf.backend.solidcraft.executors.context",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.model",
            "cbpf.shared.diagnostics",
            "math",
        },
        "backend/solidcraft/commands/__init__.py": {
            "cbpf.backend.solidcraft.commands.box",
            "cbpf.backend.solidcraft.commands.combine",
            "cbpf.backend.solidcraft.commands.cylinder",
            "cbpf.backend.solidcraft.commands.sphere",
            "cbpf.backend.solidcraft.commands.move",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/command.py": {
            "abc",
            "dataclasses",
            "__future__",
            "typing",
            "cbpf.ir.operations.history",
        },
        "backend/solidcraft/sketch_projection.py": {
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.ir.sketch_reference",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/sketch_dimensions.py": {
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.ir.primitives2d.path",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.ir.sketch_dimensions",
            "cbpf.ir.sketch_reference",
            "cbpf.shared.diagnostics",
            "dataclasses",
            "math",
            "typing",
        },
        "backend/solidcraft/commands/sketch.py": {
            "cbpf.ir.construction_plane",
            "__future__",
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/box.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/combine.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/cone.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/torus.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/cylinder.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/align.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/move.py": {
            "cbpf.ir.operations.history",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/commands/sphere.py": {
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
        },
        "backend/solidcraft/translators/__init__.py": {
            "cbpf.backend.solidcraft.translators.shape",
            "cbpf.backend.solidcraft.translators.sketch",
        },
        "backend/solidcraft/translators/plan.py": {
            "cbpf.backend.solidcraft.translators.section_feature",
            "collections.abc",
            "cbpf.backend.core.execution",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.backend.solidcraft.commands.pattern",
            "typing",
            "cbpf.shared.diagnostics",
            "dataclasses",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.backend.solidcraft.named_edges",
            "cbpf.backend.solidcraft.translators.extrude",
            "cbpf.ir.presentation",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.rotation",
            "cbpf.backend.solidcraft.translators.sheet_metal",
            "cbpf.backend.solidcraft.commands.combine",
            "cbpf.backend.solidcraft.pattern_sources",
            "cbpf.ir.operations.history",
        },
        "backend/solidcraft/translators/patterns.py": {
            "math",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.backend.solidcraft.pattern_alignment",
            "cbpf.backend.solidcraft.pattern_sources",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/translators/modifiers.py": {
            "cbpf.shared.geometry.contour_reference",
            "cbpf.backend.solidcraft.commands.mirror",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.backend.solidcraft.commands.draft",
            "cbpf.backend.solidcraft.commands.extrude",
            "collections.abc",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.commands.edge_modifier",
            "cbpf.backend.solidcraft.commands.hole",
            "cbpf.backend.solidcraft.commands.rotate",
            "cbpf.backend.solidcraft.commands.shell",
            "cbpf.backend.solidcraft.named_edges",
            "cbpf.backend.solidcraft.translators.extrude",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.backend.solidcraft.translators.plastic",
            "cbpf.ir.extrude",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.shared.geometry.rotation",
            "cbpf.shared.geometry.plane",
            "cbpf.ir.operations.history",
        },
        "backend/solidcraft/translators/transforms.py": {
            "cbpf.backend.solidcraft.pattern_sources",
            "cbpf.shared.diagnostics",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.commands.mirror",
            "cbpf.backend.solidcraft.commands.naming",
            "cbpf.backend.solidcraft.commands.rotate",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.shared.geometry.rotation",
        },
        "backend/solidcraft/translators/booleans.py": {
            "cbpf.backend.solidcraft.translators.sketch_features",
            "cbpf.ir.primitives3d.primitive",
            "cbpf.ir.construction_plane",
            "cbpf.backend.solidcraft.translators.patterns",
            "cbpf.ir.sheet_metal",
            "collections.abc",
            "dataclasses",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.translators.extrude",
            "cbpf.backend.solidcraft.translators.loft",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.backend.solidcraft.translators.revolve",
            "cbpf.ir.extrude",
            "cbpf.ir.loft",
            "cbpf.ir.primitives3d",
            "cbpf.ir.revolve",
            "cbpf.ir.scalar",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry",
            "cbpf.backend.solidcraft.translators.primitives3d.primitive",
        },
        "backend/solidcraft/translators/section_feature.py": {
            "abc",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.ir.sketch",
        },
        "backend/solidcraft/translators/sketch_features.py": {
            "cbpf.backend.solidcraft.translators.profile_path",
            "cbpf.ir.profile_path",
            "typing",
            "cbpf.backend.solidcraft.translators.section_feature",
            "cbpf.ir.operations.history",
            "collections.abc",
            "dataclasses",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.translators.extrude",
            "cbpf.backend.solidcraft.translators.loft",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.backend.solidcraft.translators.revolve",
            "cbpf.ir.extrude",
            "cbpf.ir.loft",
            "cbpf.ir.revolve",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/translators/shape.py": {
            "cbpf.ir.primitives3d.primitive",
            "cbpf.backend.core.execution",
            "cbpf.shared.geometry.scale_pivot",
            "cbpf.backend.solidcraft.commands.scale",
            "cbpf.backend.solidcraft.commands.split",
            "cbpf.ir.configuration",
            "cbpf.backend.solidcraft.commands.cylinder",
            "cbpf.backend.solidcraft.commands.sheet_metal",
            "cbpf.backend.solidcraft.translators.sketch_features",
            "cbpf.backend.solidcraft.translators.booleans",
            "cbpf.backend.solidcraft.translators.transforms",
            "cbpf.backend.solidcraft.translators.modifiers",
            "cbpf.backend.solidcraft.translators.patterns",
            "cbpf.backend.solidcraft.translators.plan",
            "cbpf.backend.solidcraft.commands.extrude",
            "cbpf.ir.operations.history",
            "cbpf.ir.component",
            "cbpf.backend.solidcraft.translators.plastic",
            "cbpf.backend.solidcraft.translators.loft",
            "cbpf.ir.loft",
            "cbpf.backend.solidcraft.translators.revolve",
            "cbpf.ir.revolve",
            "cbpf.backend.solidcraft.commands.shell",
            "cbpf.ir.presentation",
            "cbpf.backend.solidcraft.presentation",
            "cbpf.backend.core.references",
            "cbpf.shared.geometry.frame",
            "cbpf.backend.solidcraft.commands.align",
            "cbpf.ir.primitives3d",
            "cbpf.shared.geometry",
            "cbpf.backend.solidcraft.commands.hole",
            "cbpf.backend.solidcraft.pattern_alignment",
            "cbpf.backend.solidcraft.named_edges",
            "cbpf.backend.solidcraft.commands.edge_modifier",
            "math",
            "cbpf.backend.solidcraft.commands.pattern",
            "cbpf.ir.dimensions",
            "cbpf.ir.scalar",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.shared.geometry.rotation",
            "cbpf.backend.solidcraft.commands.mirror",
            "cbpf.backend.solidcraft.commands.naming",
            "cbpf.backend.solidcraft.commands.rotate",
            "cbpf.backend.solidcraft.translators.extrude",
            "cbpf.ir.extrude",
            "dataclasses",
            "typing",
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.translators.primitives3d.box",
            "cbpf.backend.solidcraft.translators.primitives3d.cylinder",
            "cbpf.backend.solidcraft.translators.primitives3d.cone",
            "cbpf.backend.solidcraft.translators.primitives3d.torus",
            "cbpf.backend.solidcraft.translators.primitives3d.primitive",
            "cbpf.backend.solidcraft.translators.primitives3d.sphere",
            "cbpf.shared.diagnostics",
            "cbpf.ir.model",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.ir.sheet_metal",
            "cbpf.backend.solidcraft.translators.sheet_metal",
        },
        "backend/solidcraft/translators/sketch.py": {
            "cbpf.backend.solidcraft.commands",
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.faces",
            "cbpf.backend.solidcraft.translators.datum",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.circle",
            "cbpf.backend.solidcraft.translators.primitives2d.ellipse",
            "cbpf.backend.solidcraft.translators.primitives2d.path",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.backend.solidcraft.translators.primitives2d.rectangle",
            "cbpf.backend.solidcraft.translators.primitives2d.regular_polygon",
            "cbpf.backend.solidcraft.translators.primitives2d.rounded_rectangle",
            "cbpf.backend.solidcraft.translators.primitives2d.slot",
            "cbpf.backend.solidcraft.translators.primitives2d.text",
            "cbpf.backend.solidcraft.translators.sketch_pattern",
            "cbpf.ir.construction_plane",
            "cbpf.ir.shape",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
            "cbpf.shared.geometry.plane",
            "dataclasses",
            "typing",
        },
        "backend/solidcraft/translators/primitives3d/__init__.py": set(),
        "backend/solidcraft/translators/primitives2d/__init__.py": set(),
        "backend/solidcraft/translators/primitives3d/primitive.py": {
            "cbpf.ir.shape",
            "abc",
            "typing",
            "cbpf.backend.solidcraft.commands.command",
            "cbpf.shared.geometry.frame",
            "cbpf.ir.primitives3d",
            "cbpf.ir.scalar",
        },
        "backend/solidcraft/translators/primitives2d/slot.py": {
            "math",
            "cbpf.backend.solidcraft.commands.sketch",
            "cbpf.backend.solidcraft.translators.parameters",
            "cbpf.backend.solidcraft.translators.primitives2d.primitive",
            "cbpf.ir.parameter",
            "cbpf.ir.scalar",
            "cbpf.ir.sketch",
            "cbpf.shared.diagnostics",
        },
        "backend/solidcraft/translators/primitives2d/primitive.py": {
            "abc",
            "typing",
            "cbpf.backend.solidcraft.commands.sketch",
        },
        **{
            f"backend/solidcraft/translators/primitives3d/{name}.py": {
                f"cbpf.backend.solidcraft.commands.{name}",
                "cbpf.ir.shape",
                "cbpf.backend.solidcraft.translators.primitives3d.primitive",
                "cbpf.backend.solidcraft.translators.parameters",
                "cbpf.ir.scalar",
                "cbpf.shared.geometry.frame",
                "cbpf.shared.geometry",
                f"cbpf.ir.primitives3d.{name}",
            }
            for name in ("box", "cone", "cylinder", "sphere", "torus")
        },
        **{
            f"backend/solidcraft/translators/primitives2d/{name}.py": {
                "cbpf.backend.solidcraft.commands.sketch",
                "cbpf.backend.solidcraft.translators.primitives2d.primitive",
                "cbpf.backend.solidcraft.translators.parameters",
                "cbpf.ir.sketch",
            }
            for name in ("rectangle", "circle")
        },
    }
    assert {str(p.relative_to(SOURCE)) for p in SOURCE.rglob("*.py")} == set(allowed)
    for name, imports in allowed.items():
        tree = ast.parse((SOURCE / name).read_text(encoding="utf-8"))
        actual = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                actual.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                assert node.level == 0
                actual.add(node.module)
        assert actual <= imports


def test_body_facade_has_no_runtime_primitive_imports() -> None:
    """The common body facade cannot initialize concrete primitive packages."""
    tree = ast.parse(
        (SOURCE / "frontend/shapes/shape3d.py").read_text(encoding="utf-8")
    )
    prefix = "cbpf.frontend.primitives3d"
    for statement in tree.body:
        if (
            isinstance(statement, ast.If)
            and isinstance(statement.test, ast.Name)
            and statement.test.id == "TYPE_CHECKING"
        ):
            roots = statement.orelse
        else:
            roots = [statement]
        for root in roots:
            for node in ast.walk(root):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    modules = [node.module]
                else:
                    continue
                assert not any(
                    module == prefix or (module or "").startswith(prefix + ".")
                    for module in modules
                )


def test_sketch_builder_has_no_runtime_reverse_import() -> None:
    """The construction scope must not initialize its public Sketch owner."""
    tree = ast.parse(
        (SOURCE / "frontend/construction/sketch.py").read_text(encoding="utf-8")
    )
    for statement in tree.body:
        if (
            isinstance(statement, ast.If)
            and isinstance(statement.test, ast.Name)
            and statement.test.id == "TYPE_CHECKING"
        ):
            roots = statement.orelse
        else:
            roots = [statement]
        for root in roots:
            for node in ast.walk(root):
                if isinstance(node, ast.ImportFrom):
                    assert not (node.module or "").startswith("cbpf.frontend.sketches")
                elif isinstance(node, ast.Import):
                    assert all(
                        not alias.name.startswith("cbpf.frontend.sketches")
                        for alias in node.names
                    )


def test_public_definitions_precede_private_helpers() -> None:
    def violations(scope: ast.Module | ast.ClassDef) -> list[str]:
        # A required base is a high-level prerequisite, not a trailing helper.
        required_bases = {
            base.id
            for node in scope.body
            if isinstance(node, ast.ClassDef) and not node.name.startswith("_")
            for base in node.bases
            if isinstance(base, ast.Name)
        }
        private_seen = False
        misplaced = []
        for node in scope.body:
            if not isinstance(node, (ast.ClassDef, ast.FunctionDef)):
                continue
            if isinstance(node, ast.ClassDef) and node.name in required_bases:
                if node.name.startswith("_"):
                    continue
            if node.name.startswith("_") and not node.name.startswith("__"):
                private_seen = True
            elif not node.name.startswith("_") and private_seen:
                misplaced.append(node.name)
        return misplaced

    assert not violations(ast.parse("class _Base: pass\nclass Part(_Base): pass"))
    assert violations(ast.parse("class _Other: pass\nclass Part: pass")) == ["Part"]
    assert violations(
        ast.parse("class _Base: pass\ndef _helper(): pass\nclass Part(_Base): pass")
    ) == ["Part"]
    assert violations(ast.parse("def _helper(): pass\ndef operation(): pass")) == [
        "operation"
    ]
    for path in SOURCE.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        scopes = [tree, *(n for n in tree.body if isinstance(n, ast.ClassDef))]
        for scope in scopes:
            assert not (misplaced := violations(scope)), (path, misplaced)


def test_solidcraft_executors_have_one_way_dependencies() -> None:
    """No extracted executor may depend on the coordinating backend or a peer cycle."""
    prefix = "cbpf.backend.solidcraft.executors"
    allowed = {
        "context": set(),
        "parameters": {"context"},
        "sketch": {"context"},
        "solid": {"context", "sketch", "sheet_metal", "topology"},
        "topology": {"context"},
        "sheet_metal": {"context", "sketch"},
        "assembly": {"context", "solid"},
        "__init__": set(),
    }
    directory = SOURCE / "backend/solidcraft/executors"
    assert {path.stem for path in directory.glob("*.py")} == set(allowed)
    for path in directory.glob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                assert node.level == 0
                modules = [node.module]
            else:
                continue
            for module in modules:
                assert module is not None
                assert module != "cbpf.backend.solidcraft.backend"
                assert module != "cbpf.backend.solidcraft"
                if module.startswith(prefix + "."):
                    assert module.rsplit(".", 1)[-1] in allowed[path.stem]


def test_engine_has_no_concrete_geometry_dependency() -> None:
    for name in ("forge.py", "__main__.py", "backend/solidcraft/backend.py"):
        tree = ast.parse((SOURCE / name).read_text(encoding="utf-8"))
        assert not any(
            isinstance(node, ast.Name)
            and node.id
            in {
                "Box",
                "BoxIR",
                "BoxCommand",
                "BooleanShape",
                "BooleanIR",
                "Move3DIR",
                "Cylinder",
                "CylinderIR",
                "Sphere",
                "SphereIR",
                "Cone",
                "ConeIR",
                "ConeCommand",
                "Torus",
                "TorusIR",
                "TorusCommand",
                "CylinderCommand",
                "SphereCommand",
            }
            for node in ast.walk(tree)
        )


def test_package_dependency_boundaries() -> None:
    for path in SOURCE.rglob("*.py"):
        module = ".".join(("cbpf", *path.relative_to(SOURCE).with_suffix("").parts))
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            imports: list[str] = []
            if isinstance(node, ast.Import):
                imports = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                assert node.level == 0
                assert node.module is not None
                imports = [node.module]
            for imported in imports:
                assert _allowed_boundary(module, imported), (module, imported)


def test_backend_test_adapter_boundaries() -> None:
    """Given: Owned backend unit and integration test modules.
    When: Inspect their direct imports and explicit adapter directories.
    Then: Shared core tests remain neutral and adapter tests never mix adapters.
    """
    adapters = {"solidcraft", "mitcad"}
    tests = SOURCE.parents[1] / "tests"
    for root in (tests / "unit/backend", tests / "integration/backend"):
        for path in root.rglob("*.py"):
            imports: set[str] = set()
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.update(alias.name for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imports.add(node.module)
                    imports.update(
                        f"{node.module}.{alias.name}" for alias in node.names
                    )
            used = {
                name.split(".")[2]
                for name in imports
                if name.startswith("cbpf.backend.") and name.split(".")[2] in adapters
            }
            relative = path.relative_to(root)
            owner = relative.parts[0]
            assert len(relative.parts) > 1 and owner in adapters | {"core"}, path
            assert len(used) <= 1, (path, used)
            if owner in adapters:
                assert used <= {owner}, (path, used)
            elif owner == "core":
                assert not used, (path, used)


def test_boundary_policy_examples() -> None:
    """Check policy independently of the current production imports."""
    assert _allowed_boundary("cbpf.backend.core.execution", "cbpf.shared.diagnostics")
    assert _allowed_boundary("cbpf.backend.core.contracts", "cbpf.ir.model")
    assert _allowed_boundary("cbpf.backend.solidcraft.backend", "cbpf.backend.core")
    assert _allowed_boundary("cbpf.backend.mitcad.backend", "cbpf.backend")
    assert _allowed_boundary("cbpf.frontend.shapes.shape3d", "cbpf.ir.shape")
    assert not _allowed_boundary("cbpf.backend.core.execution", "cbpf.backend.mitcad")
    assert not _allowed_boundary("cbpf.backend.core.transport", "cbpf.ir.shape")
    assert not _allowed_boundary("cbpf.backend.core.contracts", "cbpf")
    assert not _allowed_boundary(
        "cbpf.backend.solidcraft.backend", "cbpf.backend.mitcad"
    )
    assert not _allowed_boundary("cbpf.backend.mitcad.backend", "cbpf.frontend")
    assert not _allowed_boundary(
        "cbpf.backend.solidcraft.backend", "cbpf.compilation.compiler"
    )
    assert not _allowed_boundary("cbpf.ir.shape", "cbpf.frontend")
    assert not _allowed_boundary("cbpf.ir.shape", "cbpf.backend")
    assert not _allowed_boundary("cbpf.shared.geometry", "cbpf.ir.shape")
    assert not _allowed_boundary("cbpf.frontend.shapes.shape3d", "cbpf.backend")
    assert not _allowed_boundary("cbpf.frontend.parameters.cadmath", "cbpf")
    assert _allowed_boundary("cbpf.compilation.compiler", "cbpf.frontend.authoring")
    assert _allowed_boundary("cbpf.compilation.loader", "cbpf.ir.model")
    assert not _allowed_boundary("cbpf.compilation.compiler", "cbpf.forge")
    assert not _allowed_boundary("cbpf.compilation.loader", "cbpf.backend")
    assert not _allowed_boundary("cbpf.ir.shape", "cbpf.compilation.parser")
    assert not _allowed_boundary("cbpf.shared.geometry", "cbpf.compilation.loader")
    assert not _allowed_boundary(
        "cbpf.frontend.shapes.shape3d", "cbpf.compilation.loader"
    )


def test_retired_pattern_selection_paths_are_absent() -> None:
    """Given: The unified applied-operation selection contract.
    When: Inspect the active production and test source trees.
    Then: No former filtered history, alternate selector or mode flag remains.
    """
    retired = re.compile(
        r"\b(?:LegacyPatternRole|legacy_pattern_role|legacy_pattern_history|"
        r"cut_history|pattern_history|source_step|operation_ref|"
        r"direct_pattern_sources|is_direct_pattern_source|"
        r"history_offset|at_history_offset|operation_offsets|resolve_operation_refs|"
        r"_scale_pivot_relative|PrimitiveIR|has_scale_history)\b"
    )
    remaining = []
    for root in (SOURCE, SOURCE.parents[1] / "tests"):
        for path in sorted(root.rglob("*.py")):
            if path == Path(__file__).resolve():
                continue
            for line, content in enumerate(
                path.read_text(encoding="utf-8").splitlines(), start=1
            ):
                if match := retired.search(content):
                    remaining.append((str(path), line, match.group()))
    assert not remaining, remaining


def test_retired_backend_forwarding_modules_are_absent() -> None:
    """Given: The original backend core execution and transport owners.
    When: Inspect the retired module paths and current source imports.
    Then: No forwarding module or import of a retired path remains.
    """
    retired = (
        "backend/execution.py",
        "backend/references.py",
        "backend/mcp_session.py",
        "backend/stub_connector.py",
        "backend/solidcraft/stub_connector.py",
    )
    assert all(not (SOURCE / path).exists() for path in retired)
    imports = re.compile(
        r"\bcbpf\.backend\.(?:execution|references|mcp_session|"
        r"stub_connector|solidcraft\.stub_connector)\b"
    )
    remaining = []
    for root in (SOURCE, SOURCE.parents[1] / "tests"):
        for path in sorted(root.rglob("*.py")):
            if path == Path(__file__).resolve():
                continue
            for line, content in enumerate(
                path.read_text(encoding="utf-8").splitlines(), start=1
            ):
                if match := imports.search(content):
                    remaining.append((str(path), line, match.group()))
    assert not remaining, remaining


def test_retired_frontend_shape_modules_are_absent() -> None:
    """Require the new geometry package without forwarding modules."""
    assert not (SOURCE / "frontend/bodies").exists()
    assert not (SOURCE / "frontend/primitives2d/shape.py").exists()
    assert not (SOURCE / "frontend/operations/creation.py").exists()
    assert not (SOURCE / "frontend/sketch.py").exists()
    retired = (
        "cbpf.frontend." + "bodies.shape",
        "cbpf.frontend." + "primitives2d.shape",
        "cbpf.frontend." + "operations.creation",
    )
    stale_paths = []
    for root in (SOURCE, SOURCE.parents[1] / "tests"):
        for path in root.rglob("*.py"):
            if path == Path(__file__).resolve():
                continue
            if any(name in path.read_text(encoding="utf-8") for name in retired):
                stale_paths.append(path)
    assert not stale_paths, "\n".join(str(path) for path in sorted(stale_paths))


def test_retired_ir_geometry_and_operation_names_are_absent() -> None:
    """Reject obsolete type names in product source and all active tests."""
    retired = {
        "ProfileIR",
        "SketchEntityIR",
        "AuthoredOperationIR",
        "AuthoredOriginIR",
        "RigidDatumOperationIR",
        "BodyMoveIR",
        "ProfileMoveIR",
        "ContourIR",
        "ContourVertexIR",
        "OpenChainIR",
        "OpenSketchChain",
        "SketchChain",
        "Contour2D",
    }
    tests = Path(__file__).resolve().parents[1]
    for path in (*SOURCE.rglob("*.py"), *tests.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names = {
            node.id if isinstance(node, ast.Name) else node.name
            for node in ast.walk(tree)
            if isinstance(node, (ast.Name, ast.ClassDef, ast.alias))
        }
        assert not (names & retired), (path, names & retired)


def _allowed_boundary(module: str, imported: str) -> bool:
    def belongs(name: str, package: str) -> bool:
        return name == package or name.startswith(package + ".")

    def imports_any(*packages: str) -> bool:
        return any(belongs(imported, package) for package in packages)

    if belongs(module, "cbpf.backend.core"):
        if imported == "cbpf" or imports_any(
            "cbpf.frontend",
            "cbpf.forge",
            "cbpf.compilation",
            "cbpf.backend.solidcraft",
            "cbpf.backend.mitcad",
        ):
            return False
        if imports_any("cbpf.backend") and not imports_any("cbpf.backend.core"):
            return False
        if module in {
            "cbpf.backend.core.transport",
            "cbpf.backend.core.mcp_session",
            "cbpf.backend.core.stub_connector",
        }:
            return not imports_any("cbpf.ir")
    for adapter, other in (("solidcraft", "mitcad"), ("mitcad", "solidcraft")):
        if belongs(module, f"cbpf.backend.{adapter}"):
            return imported != "cbpf" and not imports_any(
                f"cbpf.backend.{other}",
                "cbpf.frontend",
                "cbpf.forge",
                "cbpf.compilation",
            )
    if belongs(module, "cbpf.ir"):
        return imported != "cbpf" and not imports_any(
            "cbpf.frontend", "cbpf.backend", "cbpf.compilation", "cbpf.forge"
        )
    if belongs(module, "cbpf.frontend"):
        return imported != "cbpf" and not imports_any(
            "cbpf.backend", "cbpf.forge", "cbpf.compilation"
        )
    if belongs(module, "cbpf.compilation"):
        return imported != "cbpf" and not imports_any("cbpf.backend", "cbpf.forge")
    if belongs(module, "cbpf.shared"):
        return imported != "cbpf" and not imports_any(
            "cbpf.ir",
            "cbpf.frontend",
            "cbpf.backend",
            "cbpf.compilation",
            "cbpf.forge",
        )
    return True
