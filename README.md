# Artfat H3 Sigmas (Lite)

One small node for MiniMax H3 in ComfyUI: clean **4 / 6 / 8-step sigmas** and the **sampler** in one place.

- **model_type**: `H3-Image` or `H3 video checkpoint` (stills or clips on an H3 video model).
- **steps**: `4`, `6`, `8` or `manual`. The **sigmas** field fills in by itself; type your own numbers and steps switches to manual.
- **sampler**: `h3_image` (finer skin texture, needs [comfyui-h3-sampler](https://github.com/igorls/comfyui-h3-sampler)) or any standard ComfyUI sampler (`euler`, `lcm` …).
- **texture_from / eta / detail**: used only by `h3_image`. Keep **texture_from at 0.70 or lower**: higher values start the texture too early and put dark specks on the skin.

Outputs: **SIGMAS** and **SAMPLER** → `SamplerCustomAdvanced`.

## Steps and turbo LoRAs

| Steps | Turbo LoRA (our pick) | Note |
|---|---|---|
| 4 | [Turbo Fusion 4-step, pruned](https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion) | fastest |
| 6 | none needed | H3-Image's own 6-step grid |
| 8 | [Turbo Fusion 8-step, pruned](https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion) | most detail |

Any turbo LoRA made for the same step count works too.

## Install

ComfyUI-Manager → search **Artfat H3 Sigmas** → Install. Or **Install via Git URL**:

```
https://github.com/artfat-creator/comfyui-artfat-h3-sigmas-lite
```

Restart ComfyUI. The node is in **Artfat/H3**.

## Links

**Artfat AI** · [YouTube](https://www.youtube.com/@ArtfatAi) · [Skool](https://www.skool.com/artfat-ai-6792) · [Discord](https://discord.gg/96JC8txDs) · [Civitai](https://civitai.com/user/Artfat) · [X](https://x.com/ArtfatAi)

MIT License.
