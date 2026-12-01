"""Artfat H3 Sigmas (Lite): clean 4 / 6 / 8-step sigma grids for MiniMax H3 in one node, or your own."""
import re

import torch

import comfy.samplers
import nodes as comfy_nodes

SAMPLERS = ["h3_image"] + list(comfy.samplers.KSampler.SAMPLERS)

GRIDS = {
    "H3-Image": {
        "4": [1.0, 0.923077, 0.571429, 0.333333, 0.0],
        "6": [1.0, 0.9675, 0.8875, 0.75, 0.5328, 0.232, 0.0],
        "8": [1.0, 0.984753, 0.967905, 0.951688, 0.925372, 0.881923, 0.810083, 0.528718, 0.0],
    },
    "H3 video checkpoint": {
        "4": [1.0, 0.923077, 0.571429, 0.333333, 0.0],
        "6": [1.0, 0.979137, 0.957094, 0.925372, 0.857976, 0.622506, 0.0],
        "8": [1.0, 0.984753, 0.967905, 0.951688, 0.925372, 0.881923, 0.810083, 0.528718, 0.0],
    },
}


def parse_sigmas(text):
    parts = [p for p in re.split(r"[,\s;]+", (text or "").strip()) if p]
    if len(parts) < 2:
        raise ValueError("sigmas: need at least 2 values, e.g. '1, 0.9, 0.5, 0'")
    try:
        vals = [float(p) for p in parts]
    except ValueError:
        raise ValueError(f"sigmas: not a number in '{text}'")
    if any(not b < a for a, b in zip(vals, vals[1:])) or vals[-1] < 0 or vals[0] > 1.0 + 1e-6:
        raise ValueError("sigmas: values must go strictly down within 1 ... 0")
    return vals


class ArtfatH3SigmasLite:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "model_type": (list(GRIDS), {"tooltip": "H3-Image, or an H3 video checkpoint used for stills / clips"}),
            "steps": (["4", "6", "8", "manual"], {"default": "6",
                      "tooltip": "4 and 8 steps: use the matching Turbo Fusion LoRA (pruned, ~0.4)"}),
            "sigmas": ("STRING", {"default": "", "multiline": False,
                       "tooltip": "shows the grid of the chosen steps; edit it and steps switches to manual"}),
            "sampler": (SAMPLERS, {"default": "h3_image",
                        "tooltip": "h3_image = H3 Image Sampler (needs the comfyui-h3-sampler pack); or any standard one"}),
            "texture_from": ("FLOAT", {"default": 0.55, "min": 0.0, "max": 1.0, "step": 0.01,
                             "tooltip": "h3_image only: steps that start at or below this noise level draw texture. "
                                        "Above ~0.7 the skin gets dark specks"}),
            "eta": ("FLOAT", {"default": 0.65, "min": 0.0, "max": 1.0, "step": 0.01, "tooltip": "h3_image only"}),
            "detail": ("FLOAT", {"default": 0.10, "min": 0.0, "max": 0.5, "step": 0.01, "tooltip": "h3_image only"}),
        }}

    RETURN_TYPES = ("SIGMAS", "SAMPLER")
    RETURN_NAMES = ("SIGMAS", "SAMPLER")
    FUNCTION = "get"
    CATEGORY = "Artfat/H3"
    DESCRIPTION = "Clean 4 / 6 / 8-step sigmas and a sampler for MiniMax H3 (H3-Image or video checkpoints)."

    def get(self, model_type, steps, sigmas, sampler="h3_image", texture_from=0.55, eta=0.65, detail=0.10):
        vals = parse_sigmas(sigmas) if steps == "manual" else GRIDS[model_type][steps]
        if sampler == "h3_image":
            cls = comfy_nodes.NODE_CLASS_MAPPINGS.get("H3ImageSampler")
            if cls is None:
                raise RuntimeError("Sampler 'h3_image' needs the comfyui-h3-sampler pack (igorls). "
                                   "Install it or pick another sampler.")
            smp = cls().get_sampler(texture_from, eta, detail)[0]
        else:
            smp = comfy.samplers.sampler_object(sampler)
        return {"ui": {"artfat_lite_sigmas": vals}, "result": (torch.FloatTensor(vals), smp)}


NODE_CLASS_MAPPINGS = {"ArtfatH3SigmasLite": ArtfatH3SigmasLite}
NODE_DISPLAY_NAME_MAPPINGS = {"ArtfatH3SigmasLite": "Artfat H3 Sigmas (Lite)"}
