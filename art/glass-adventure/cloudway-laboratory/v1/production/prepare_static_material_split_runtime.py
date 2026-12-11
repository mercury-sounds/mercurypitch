#!/usr/bin/env python3
"""Build source-preserving Frost Lily and Aurora runtime-v2 material regions."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
from typing import Any

import bpy
import numpy as np


HERE = Path(__file__).resolve().parent


def load_module(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load {path.name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STATIC = load_module("cloudway_prepare_static_runtime", HERE / "prepare_static_runtime.py")
DENSE = load_module("cloudway_prepare_dense_master", HERE / "prepare_dense_master.py")
SOURCE = STATIC.SOURCE
RESOLUTION = (1100, 820)
METALLIC_SAMPLE_WEIGHTS = (0.0, 0.18, 0.45)

ASSETS: dict[str, dict[str, Any]] = {
    "frost-lily-step": {
        "denseMasterSha256": "23509d843bc518cdc721ed8e1f1ea986fb25b54add5fbeec462fc023b20c585b",
        "donorSha256": "8ac87902a43f9be9e7735726b8504ccce6716eb3086d439d07a1f1dd8d0eb5f4",
        "triangles": 355_472,
        "bundleId": "cloudway-lab-frost-lily-step-v1",
        "rootNode": "CloudwayLab_FrostLilyStep",
        "opaqueMaterial": "CloudwayLab_FrostLilyStep__opaque_trim",
        "glassMaterial": "CloudwayLab_FrostLilyStep__glass",
        "metallicThreshold": 0.65,
        "rejectedThreshold": 0.65,
        "cornerMinimumX": 0.62,
        "cornerMinimumY": 0.88,
        "targetGlass": {
            "transmission": 0.58,
            "roughness": 0.2,
            "thickness": 0.09,
            "ior": 1.45,
        },
        "selectionStatement": (
            "Provider metallic samples select the gold cage faces. A tight four-corner "
            "geometry seed retains the non-metallic pearl/inlay faces belonging to those "
            "same cages; the broad slab and frost-flower field remain glass."
        ),
        "rejectedStatement": (
            "Metallic-only selection was rejected because it cut non-metallic pearl faces "
            "out of the four otherwise opaque corner assemblies."
        ),
    },
    "aurora-glide-raft": {
        "denseMasterSha256": "e64ae128be996d8b41d5b0215d1788a05eab050b0aa2dec7a7fe4b21052ab607",
        "donorSha256": "f498f437f77eb68975affe6190faae0c78931a890a7563ace6c3946f7adaa17a",
        "triangles": 302_054,
        "bundleId": "cloudway-lab-aurora-glide-raft-v1",
        "rootNode": "CloudwayLab_AuroraGlideRaft",
        "opaqueMaterial": "CloudwayLab_AuroraGlideRaft__opaque_trim",
        "glassMaterial": "CloudwayLab_AuroraGlideRaft__glass",
        "metallicThreshold": 0.45,
        "rejectedThreshold": 0.65,
        "cornerMinimumX": 0.90,
        "cornerMinimumY": 0.38,
        "targetGlass": {
            "transmission": 0.54,
            "roughness": 0.16,
            "thickness": 0.08,
            "ior": 1.42,
        },
        "selectionStatement": (
            "Provider metallic samples select the thin gold top inlay and rim. A tight "
            "four-corner geometry seed retains every face of the gold caps; the broad "
            "turquoise body remains glass."
        ),
        "rejectedStatement": (
            "A 0.65 metallic cutoff was rejected in the matched top mask because it left "
            "visible gaps through the authored gold inlay."
        ),
    },
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def paths(asset_id: str) -> dict[str, Path]:
    runtime_dir = SOURCE / "runtime" / asset_id
    proof_dir = SOURCE / "proofs" / "runtime" / asset_id / "runtime-v2"
    return {
        "master": SOURCE / "blender" / asset_id / f"{asset_id}-dense-master.blend",
        "runtimeV1": runtime_dir / f"{asset_id}-runtime-v1.glb",
        "runtime": runtime_dir / f"{asset_id}-runtime-v2.glb",
        "workingBlend": runtime_dir / f"{asset_id}-runtime-v2.blend",
        "sourceReport": runtime_dir / f"{asset_id}-runtime-v2.json",
        "mirrorReport": HERE / "reports" / f"{asset_id}-runtime-v2.json",
        "proofDir": proof_dir,
    }


def mesh_arrays(
    obj: bpy.types.Object,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    mesh = obj.data
    mesh.calc_loop_triangles()
    require(
        len(mesh.polygons) == len(mesh.loop_triangles)
        and all(polygon.loop_total == 3 for polygon in mesh.polygons),
        "Dense provider mesh must stay triangulated",
    )
    polygon_indices = np.empty(len(mesh.loop_triangles), dtype=np.int32)
    mesh.loop_triangles.foreach_get("polygon_index", polygon_indices)
    require(
        np.array_equal(polygon_indices, np.arange(len(mesh.polygons), dtype=np.int32)),
        "Loop-triangle and polygon order differ",
    )
    positions = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", positions)
    positions = positions.reshape((-1, 3))
    triangles = np.empty(len(mesh.loop_triangles) * 3, dtype=np.int32)
    mesh.loop_triangles.foreach_get("vertices", triangles)
    triangles = triangles.reshape((-1, 3))
    loops = np.empty(len(mesh.loop_triangles) * 3, dtype=np.int32)
    mesh.loop_triangles.foreach_get("loops", loops)
    loops = loops.reshape((-1, 3))
    uv_layer = mesh.uv_layers.active
    require(uv_layer is not None, "Dense provider mesh has no active UV layer")
    loop_uvs = np.empty(len(mesh.loops) * 2, dtype=np.float32)
    uv_layer.data.foreach_get("uv", loop_uvs)
    loop_uvs = loop_uvs.reshape((-1, 2))
    return positions, triangles, loops, loop_uvs


def geometry_fingerprint(obj: bpy.types.Object) -> dict[str, Any]:
    positions, triangles, loops, loop_uvs = mesh_arrays(obj)
    mesh = obj.data
    corner_normals = np.empty(len(mesh.corner_normals) * 3, dtype=np.float32)
    mesh.corner_normals.foreach_get("vector", corner_normals)
    corner_normals = corner_normals.reshape((-1, 3))

    def array_digest(value: np.ndarray) -> str:
        return hashlib.sha256(value.tobytes(order="C")).hexdigest()

    return {
        "vertices": len(positions),
        "triangles": len(triangles),
        "loops": len(loop_uvs),
        "positionsSha256": array_digest(positions),
        "triangleIndicesSha256": array_digest(triangles),
        "loopIndicesSha256": array_digest(loops),
        "loopUvsSha256": array_digest(loop_uvs),
        "cornerNormalsSha256": array_digest(corner_normals),
    }


def triangle_world_centres(
    obj: bpy.types.Object, positions: np.ndarray, triangles: np.ndarray
) -> np.ndarray:
    matrix = np.asarray([list(row) for row in obj.matrix_world], dtype=np.float64)
    world = np.column_stack((positions, np.ones(len(positions), dtype=np.float32))) @ matrix.T
    return world[triangles, :3].mean(axis=1)


def sample_provider_metallic(
    asset_id: str, triangle_loops: np.ndarray, loop_uvs: np.ndarray
) -> tuple[np.ndarray, dict[str, Any]]:
    image = bpy.data.images.get(f"{asset_id}__metallic")
    require(image is not None, f"Missing packed metallic provider map for {asset_id}")
    width, height = map(int, image.size)
    triangle_uvs = loop_uvs[triangle_loops]
    centres = triangle_uvs.mean(axis=1)
    samples = [centres]
    for centre_weight in METALLIC_SAMPLE_WEIGHTS[1:]:
        samples.extend(
            triangle_uvs[:, index, :] * (1.0 - centre_weight)
            + centres * centre_weight
            for index in range(3)
        )
    sample_uvs = np.stack(samples, axis=1)
    pixels = np.empty(width * height * 4, dtype=np.float32)
    image.pixels.foreach_get(pixels)
    pixels = pixels.reshape((height, width, 4))
    wrapped = np.mod(sample_uvs, 1.0)
    xs = np.minimum((wrapped[..., 0] * width).astype(np.int32), width - 1)
    ys = np.minimum((wrapped[..., 1] * height).astype(np.int32), height - 1)
    values = pixels[ys, xs, 0]
    del pixels
    scores = np.median(values, axis=1)
    return scores, {
        "image": image.name,
        "sourceDimensions": [width, height],
        "samplesPerFace": int(values.shape[1]),
        "sampleLocations": (
            "UV centroid plus each UV vertex moved 18% and 45% toward the centroid; "
            "the per-face score is the seven-sample median"
        ),
        "scorePercentiles": {
            str(percentile): round(float(np.percentile(scores, percentile)), 6)
            for percentile in (0, 1, 5, 25, 50, 75, 90, 95, 99, 100)
        },
    }


def face_region_masks(
    asset_id: str, obj: bpy.types.Object, config: dict[str, Any]
) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    positions, triangles, loops, loop_uvs = mesh_arrays(obj)
    scores, sampling = sample_provider_metallic(asset_id, loops, loop_uvs)
    centres = triangle_world_centres(obj, positions, triangles)
    corner = (
        (np.abs(centres[:, 0]) >= float(config["cornerMinimumX"]))
        & (np.abs(centres[:, 1]) >= float(config["cornerMinimumY"]))
    )
    threshold = float(config["metallicThreshold"])
    rejected_threshold = float(config["rejectedThreshold"])
    provider_region = scores >= threshold
    opaque = provider_region | corner
    rejected = (scores >= rejected_threshold) | (
        corner if asset_id == "aurora-glide-raft" else False
    )
    opaque_indices = np.flatnonzero(opaque).astype(np.int32)
    glass_indices = np.flatnonzero(~opaque).astype(np.int32)
    require(len(opaque_indices) > 0 and len(glass_indices) > 0, "Both roles need faces")
    require(len(opaque_indices) + len(glass_indices) == len(triangles), "Region partition lost faces")
    ambiguous = (~corner) & (np.abs(scores - threshold) <= 0.05)
    selection = {
        "kind": "deterministic-uv-provider-map-plus-corner-seed",
        "statement": config["selectionStatement"],
        "providerMap": sampling,
        "metallicThresholdInclusive": threshold,
        "cornerSeed": {
            "absoluteWorldXMinimumMetres": config["cornerMinimumX"],
            "absoluteWorldYMinimumMetres": config["cornerMinimumY"],
            "scope": "Only faces inside all four corner rectangles; used to keep complete authored caps/cages including their non-metallic inlays.",
        },
        "faces": {
            "total": len(triangles),
            "opaque": len(opaque_indices),
            "glass": len(glass_indices),
            "providerThreshold": int(np.count_nonzero(provider_region)),
            "cornerSeed": int(np.count_nonzero(corner)),
            "cornerSeedAdded": int(np.count_nonzero(corner & ~provider_region)),
            "ambiguousWithinThresholdPlusOrMinus0.05OutsideCornerSeed": int(
                np.count_nonzero(ambiguous)
            ),
        },
        "faceIndexSha256": {
            "opaque": hashlib.sha256(opaque_indices.tobytes()).hexdigest(),
            "glass": hashlib.sha256(glass_indices.tobytes()).hexdigest(),
        },
        "rejectedCandidate": {
            "statement": config["rejectedStatement"],
            "metallicThresholdInclusive": rejected_threshold,
            "opaqueFaces": int(np.count_nonzero(rejected)),
            "glassFaces": int(np.count_nonzero(~rejected)),
        },
    }
    return opaque, rejected, selection


def socket(shader: bpy.types.Node, name: str) -> bpy.types.NodeSocket:
    result = shader.inputs.get(name)
    require(result is not None, f"{shader.name}: missing Principled input {name}")
    return result


def disconnect(material: bpy.types.Material, target: bpy.types.NodeSocket) -> None:
    require(material.node_tree is not None, f"{material.name}: node tree absent")
    for link in list(target.links):
        material.node_tree.links.remove(link)


def configure_materials(
    obj: bpy.types.Object, config: dict[str, Any], opaque_faces: np.ndarray
) -> tuple[bpy.types.Material, bpy.types.Material, dict[str, Any]]:
    provider = STATIC.provider_material(obj)
    opaque = provider.copy()
    opaque.name = config["opaqueMaterial"]
    opaque["semanticRole"] = "opaque-trim-provider-pbr"
    opaque_shader = STATIC.principled_node(opaque)
    opaque_transmission = socket(opaque_shader, "Transmission Weight")
    disconnect(opaque, opaque_transmission)
    opaque_transmission.default_value = 0.0
    socket(opaque_shader, "Alpha").default_value = 1.0

    glass = provider.copy()
    glass.name = config["glassMaterial"]
    glass["semanticRole"] = "transmissive-glass-provider-color-normal"
    glass_shader = STATIC.principled_node(glass)
    metallic = socket(glass_shader, "Metallic")
    roughness = socket(glass_shader, "Roughness")
    transmission = socket(glass_shader, "Transmission Weight")
    ior = socket(glass_shader, "IOR")
    disconnect(glass, metallic)
    disconnect(glass, roughness)
    disconnect(glass, transmission)
    disconnect(glass, ior)
    target = config["targetGlass"]
    metallic.default_value = 0.0
    roughness.default_value = float(target["roughness"])
    transmission.default_value = float(target["transmission"])
    ior.default_value = float(target["ior"])
    socket(glass_shader, "Alpha").default_value = 1.0

    mesh = obj.data
    mesh.materials.clear()
    mesh.materials.append(glass)
    mesh.materials.append(opaque)
    for polygon, is_opaque in zip(mesh.polygons, opaque_faces, strict=True):
        polygon.material_index = 1 if is_opaque else 0
    return glass, opaque, {
        "opaque": {
            "name": opaque.name,
            "providerNodeTreeCopied": True,
            "providerBaseColorConnected": bool(socket(opaque_shader, "Base Color").is_linked),
            "providerMetallicConnected": bool(socket(opaque_shader, "Metallic").is_linked),
            "providerRoughnessConnected": bool(socket(opaque_shader, "Roughness").is_linked),
            "providerNormalConnected": bool(socket(opaque_shader, "Normal").is_linked),
            "transmission": float(opaque_transmission.default_value),
        },
        "glass": {
            "name": glass.name,
            "providerNodeTreeCopied": True,
            "providerBaseColorConnected": bool(socket(glass_shader, "Base Color").is_linked),
            "providerMetallicConnected": bool(metallic.is_linked),
            "providerRoughnessConnected": bool(roughness.is_linked),
            "providerNormalConnected": bool(socket(glass_shader, "Normal").is_linked),
            "metallic": float(metallic.default_value),
            "roughness": float(roughness.default_value),
            "transmission": float(transmission.default_value),
            "ior": float(ior.default_value),
            "authoredThicknessMetres": float(target["thickness"]),
        },
    }


def emission_material(name: str, color: tuple[float, float, float]) -> bpy.types.Material:
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    require(material.node_tree is not None, f"{name}: node tree absent")
    nodes = material.node_tree.nodes
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    shader = nodes.new("ShaderNodeEmission")
    shader.inputs["Color"].default_value = (*color, 1.0)
    shader.inputs["Strength"].default_value = 1.0
    material.node_tree.links.new(shader.outputs["Emission"], output.inputs["Surface"])
    return material


def render_mask_proofs(
    asset_id: str,
    obj: bpy.types.Object,
    glass: bpy.types.Material,
    opaque: bpy.types.Material,
    accepted: np.ndarray,
    rejected: np.ndarray,
    proof_dir: Path,
) -> dict[str, Any]:
    proof_dir.mkdir(parents=True, exist_ok=True)
    mesh = obj.data
    mask_glass = emission_material(f"{asset_id}__mask_glass", (0.0, 0.52, 0.85))
    mask_opaque = emission_material(f"{asset_id}__mask_opaque", (1.0, 0.12, 0.015))
    mesh.materials[0] = mask_glass
    mesh.materials[1] = mask_opaque
    positions, _triangles, _loops, _uvs = mesh_arrays(obj)
    matrix = np.asarray([list(row) for row in obj.matrix_world], dtype=np.float64)
    world = np.column_stack((positions, np.ones(len(positions), dtype=np.float32))) @ matrix.T
    bounds = (world[:, :3].min(axis=0), world[:, :3].max(axis=0))
    scene = bpy.context.scene
    scene.render.resolution_x = RESOLUTION[0]
    scene.render.resolution_y = RESOLUTION[1]
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.dither_intensity = 0.0
    scene.view_settings.look = "AgX - Medium High Contrast"
    camera = scene.camera
    require(camera is not None, "Packed master proof camera is absent")
    DENSE.configure_view(camera, "top", bounds)
    records: dict[str, Any] = {}
    for name, region in (("accepted", accepted), ("rejected", rejected)):
        for polygon, is_opaque in zip(mesh.polygons, region, strict=True):
            polygon.material_index = 1 if is_opaque else 0
        target = proof_dir / f"semantic-mask-{name}-top.png"
        DENSE.render_atomic(scene, target)
        records[name] = DENSE.file_record(target, RESOLUTION)
    for polygon, is_opaque in zip(mesh.polygons, accepted, strict=True):
        polygon.material_index = 1 if is_opaque else 0
    mesh.materials[0] = glass
    mesh.materials[1] = opaque
    return records


def metadata_for(
    asset_id: str,
    config: dict[str, Any],
    catalogue_config: dict[str, Any],
    master: Path,
    geometry: dict[str, Any],
    textures: list[dict[str, Any]],
) -> dict[str, Any]:
    material = dict(catalogue_config["material"])
    material["kind"] = "authored-pbr-regions"
    material["appearanceStatus"] = "reviewed-authored-pbr-regions"
    material["roles"] = {
        "opaque": [config["opaqueMaterial"]],
        "glass": [config["glassMaterial"]],
    }
    return {
        "schema": "cloudway-lab-static-v1",
        "assetId": asset_id,
        "kind": catalogue_config["kind"],
        "coordinates": {
            "upAxis": "+Y",
            "units": "metres",
            "origin": "landing-or-resting-datum",
        },
        "contact": catalogue_config["contact"],
        "material": material,
        "source": {
            "denseMaster": STATIC.logical_path(master),
            "denseMasterSha256": STATIC.digest(master),
            "donorSha256": config["donorSha256"],
        },
        "geometry": geometry,
        "textures": textures,
    }


def verify_glb_materials(document: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    materials = {material.get("name"): material for material in document.get("materials", [])}
    expected = {config["opaqueMaterial"], config["glassMaterial"]}
    require(set(materials) == expected, f"Runtime material set differs: {sorted(materials)}")
    glass = materials[config["glassMaterial"]]
    opaque = materials[config["opaqueMaterial"]]
    glass_pbr = glass.get("pbrMetallicRoughness", {})
    target = config["targetGlass"]
    transmission = (
        glass.get("extensions", {})
        .get("KHR_materials_transmission", {})
        .get("transmissionFactor", 0.0)
    )
    ior = glass.get("extensions", {}).get("KHR_materials_ior", {}).get("ior", 1.5)
    require(glass.get("alphaMode", "OPAQUE") == "OPAQUE", "Glass surface must export OPAQUE")
    require(
        abs(float(glass_pbr.get("metallicFactor", 1.0))) <= 1e-8,
        "Glass metallic factor is not zero",
    )
    require(
        math.isclose(float(transmission), float(target["transmission"]), abs_tol=1e-6),
        "Glass transmission differs",
    )
    require(math.isclose(float(ior), float(target["ior"]), abs_tol=1e-6), "Glass IOR differs")
    require(opaque.get("alphaMode", "OPAQUE") == "OPAQUE", "Trim surface must export OPAQUE")
    require(
        "KHR_materials_transmission" not in opaque.get("extensions", {}),
        "Opaque trim unexpectedly exported transmission",
    )
    return {
        "names": sorted(materials),
        "glass": {
            "alphaMode": glass.get("alphaMode", "OPAQUE"),
            "metallicFactor": glass_pbr.get("metallicFactor", 1.0),
            "roughnessFactor": glass_pbr.get("roughnessFactor", 1.0),
            "transmissionFactor": transmission,
            "ior": ior,
            "extensions": sorted(glass.get("extensions", {})),
        },
        "opaque": {
            "alphaMode": opaque.get("alphaMode", "OPAQUE"),
            "extensions": sorted(opaque.get("extensions", {})),
        },
    }


def build(asset_id: str) -> dict[str, Any]:
    require(asset_id in ASSETS, f"Unsupported material split asset {asset_id}")
    config = ASSETS[asset_id]
    resolved = paths(asset_id)
    for key in ("runtime", "workingBlend", "sourceReport", "proofDir"):
        resolved[key].parent.mkdir(parents=True, exist_ok=True)
    require(resolved["master"].is_file(), f"Missing dense master {resolved['master']}")
    require(resolved["runtimeV1"].is_file(), f"Missing current runtime {resolved['runtimeV1']}")
    require(
        STATIC.digest(resolved["master"]) == config["denseMasterSha256"],
        "Immutable packed dense master differs",
    )
    catalogue = STATIC.load_catalogue()
    catalogue_config = STATIC.asset_config(catalogue, asset_id)
    require(catalogue_config["bundleId"] == config["bundleId"], "Logical bundle ID changed")
    require(catalogue_config["rootNode"] == config["rootNode"], "Runtime root changed")
    require(catalogue_config["material"]["targetGlass"] == config["targetGlass"], "Glass target changed")

    bpy.ops.wm.open_mainfile(filepath=str(resolved["master"]), load_ui=False)
    bpy.context.preferences.filepaths.save_version = 0
    obj = bpy.data.objects.get(f"{asset_id}__normalized_review")
    require(obj is not None and obj.type == "MESH", "Normalized dense review object is absent")
    geometry_before = STATIC.geometry_record(obj)
    require(geometry_before["triangles"] == config["triangles"], "Dense triangle count changed")
    fingerprint_before = geometry_fingerprint(obj)
    contact_audit = STATIC.certify_contact(obj, catalogue_config["contact"])
    accepted, rejected, selection = face_region_masks(asset_id, obj, config)
    glass, opaque, material_record = configure_materials(obj, config, accepted)

    root = bpy.data.objects.new(config["rootNode"], None)
    bpy.context.scene.collection.objects.link(root)
    root.location = (0.0, 0.0, 0.0)
    root.rotation_euler = (0.0, 0.0, 0.0)
    root.scale = (1.0, 1.0, 1.0)
    obj.parent = root
    obj.name = f"{config['rootNode']}__authored_regions"
    obj.hide_render = False
    obj.hide_set(False)
    obj["regionSelection"] = "deterministic provider-metallic UV samples plus reviewed corner seed"
    obj["sourceTopologyChanged"] = False

    texture_records = STATIC.resize_images(asset_id, catalogue_config["textures"])
    metadata = metadata_for(
        asset_id,
        config,
        catalogue_config,
        resolved["master"],
        geometry_before,
        texture_records,
    )
    root[catalogue["metadataKey"]] = json.dumps(metadata, separators=(",", ":"))
    contact = catalogue_config["contact"]
    root["collider_json"] = json.dumps(
        {
            "shape": "box",
            "width": contact["width"],
            "depth": contact["depth"],
            "height": contact["height"],
            "topY": contact["topY"],
            "center": [0, -contact["height"] / 2, 0],
        },
        separators=(",", ":"),
    )
    root["logical_bundle_id"] = config["bundleId"]

    mask_proofs = render_mask_proofs(
        asset_id,
        obj,
        glass,
        opaque,
        accepted,
        rejected,
        resolved["proofDir"],
    )
    geometry_after = STATIC.geometry_record(obj)
    fingerprint_after = geometry_fingerprint(obj)
    require(geometry_after == geometry_before, "Material split changed dense geometry")
    require(fingerprint_after == fingerprint_before, "Material split changed topology, UVs, or normals")

    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(
        filepath=str(resolved["workingBlend"]),
        check_existing=False,
        compress=True,
    )
    STATIC.export_runtime(
        resolved["runtime"],
        [root],
        int(catalogue_config["textures"]["quality"]),
    )
    document = STATIC.glb_json(resolved["runtime"])
    required_extensions = sorted(document.get("extensionsRequired", []))
    require("EXT_meshopt_compression" in required_extensions, "Runtime GLB lacks meshopt")
    require(STATIC.glb_triangle_count(document) == config["triangles"], "Runtime triangles changed")
    material_glb = verify_glb_materials(document, config)
    resource_budget = STATIC.glb_resource_budget(document)
    require(
        STATIC.digest(resolved["master"]) == config["denseMasterSha256"],
        "Dense master changed during derivative build",
    )
    texture_by_role = {row["role"]: row for row in texture_records}
    base_texture_bytes = sum(
        int(texture_by_role[role]["runtimeDimensions"][0])
        * int(texture_by_role[role]["runtimeDimensions"][1])
        * 4
        for role in ("base_color", "normal", "metallic")
    )
    report = {
        "schema": 2,
        "assetId": asset_id,
        "status": "runtime-v2 material split prepared; fresh-reopen audit required",
        "scope": (
            "Dense topology, UVs, split normals, contact, orientation, root name, and logical "
            "bundle identity are preserved. Only deterministic face material indices and the "
            "glass material policy differ from runtime-v1."
        ),
        "source": {
            **metadata["source"],
            "runtimeV1": STATIC.logical_path(resolved["runtimeV1"]),
            "runtimeV1Sha256": STATIC.digest(resolved["runtimeV1"]),
            "denseMasterUnchangedAfterBuild": True,
        },
        "runtime": {
            "file": STATIC.logical_path(resolved["runtime"]),
            "bytes": resolved["runtime"].stat().st_size,
            "sha256": STATIC.digest(resolved["runtime"]),
            "workingBlend": {
                "file": STATIC.logical_path(resolved["workingBlend"]),
                "bytes": resolved["workingBlend"].stat().st_size,
                "sha256": STATIC.digest(resolved["workingBlend"]),
                "packed": True,
            },
            "bundleId": config["bundleId"],
            "rootNode": config["rootNode"],
            "requiredExtensions": required_extensions,
            "materials": material_glb,
            "resourceBudget": {
                **resource_budget,
                "estimatedRgba8BaseLevelTextureBytes": base_texture_bytes,
                "estimatedRgba8MipmappedTextureBytes": math.ceil(base_texture_bytes * 4 / 3),
            },
        },
        "metadata": metadata,
        "geometry": {
            **geometry_before,
            "fingerprint": fingerprint_before,
            "triangleCountPreserved": True,
            "uvsPreserved": True,
            "cornerNormalsPreserved": True,
            "topologyMutation": False,
        },
        "materials": {
            "kind": "authored-pbr-regions",
            "roles": metadata["material"]["roles"],
            "selection": selection,
            "bindings": material_record,
        },
        "textures": {
            "policy": catalogue_config["textures"],
            "images": texture_records,
            "sourceMapsUnchanged": True,
        },
        "contact": {"declaration": contact, "audit": contact_audit},
        "proofs": {
            "directory": STATIC.logical_path(resolved["proofDir"]),
            "semanticMask": mask_proofs,
            "colors": {"opaque": "orange", "glass": "cyan"},
        },
        "rebuild": (
            "rtk proxy flock -w 1200 /tmp/glass-cloudway-blender.lock timeout 1200 "
            "env ALSOFT_DRIVERS=null /usr/bin/blender --background --factory-startup "
            "--python-exit-code 1 --python "
            "art/glass-adventure/cloudway-laboratory/v1/production/prepare_static_material_split_runtime.py "
            f"-- --asset {asset_id}"
        ),
        "tool": {"blender": bpy.app.version_string, "numpy": np.__version__},
    }
    STATIC.durable_json(resolved["sourceReport"], report)
    STATIC.durable_json(resolved["mirrorReport"], report)
    require(
        STATIC.digest(resolved["sourceReport"]) == STATIC.digest(resolved["mirrorReport"]),
        "Runtime report mirror differs",
    )
    print(json.dumps(report, indent=2))
    return report


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--asset", choices=sorted(ASSETS), required=True)
    values = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    return parser.parse_args(values)


if __name__ == "__main__":
    options = arguments()
    build(options.asset)
