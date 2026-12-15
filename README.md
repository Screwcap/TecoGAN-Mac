# TecoGAN Mac

**Open-source macOS video-enhancement exploration | Early-stage starter, not yet a TecoGAN port**

**Initiated by:** Andrew Fritz, Screwcap Games  
**Educational inspiration:** MIT xPRO, *Designing and Building AI Products and Services*, including the course exercise exploring temporal-coherence GANs (TecoGAN). This is an **independent community project**, not developed, sponsored, reviewed, or endorsed by MIT or MIT xPRO.

**License:** [MIT License](LICENSE). Anyone may use, copy, modify, distribute, publish, or sell this project’s original code, including for commercial purposes, provided the license and copyright notice are preserved. Contributions and forks are welcome. Third-party dependencies, models, pretrained weights, upstream code, and film footage may have **separate licenses and rights**; the MIT License here does not relicense those materials.



Goal: test genuine TecoGAN temporal video super-resolution on Apple Silicon (M4 Pro, 24 GB). This is **not yet a working TecoGAN implementation**. The current CLI provides a verified video input/output pipeline and a **non-AI Lanczos upscale baseline** for future model comparisons.

## What is ready

- Read video properties with `ffprobe`.
- Upscale video 2× or 4× with FFmpeg Lanczos as a **comparison baseline only**, preserving audio where present.
- Check Mac Apple Silicon/MPS and FFmpeg compatibility. PyTorch is optional for these baseline tasks.
- Test input: *Aunt Joan 1942.mp4* (provided separately; not included in the starter to avoid redistributing family footage), 960×720, 30 fps, 17.66 seconds.

## macOS setup

1. Open **Terminal**.
2. Install FFmpeg (Homebrew required): `brew install ffmpeg`. If you don't have Homebrew: https://brew.sh
3. Run in the unzipped folder:

```bash
python3 tecogan_mac.py doctor
python3 tecogan_mac.py info "/path/to/Aunt Joan 1942.mp4"
python3 tecogan_mac.py baseline "/path/to/Aunt Joan 1942.mp4" "aunt_joan_baseline_2x.mp4" --scale 2 --seconds 5
```

The last command creates a 5-second **ordinary Lanczos-upscaled** video. It is not AI restoration and cannot recover missing image detail.

## Next engineering gates (not completed)

1. Select a vetted PyTorch TecoGAN implementation and obtain its **real pretrained weights** consistent with the license.
2. Confirm recurrent temporal inference on Apple MPS, including optical flow and `grid_sample` compatibility. If unsupported, try targeted CPU fallback; no claim of native GPU acceleration until verified on an actual Mac.
3. Compare real TecoGAN output with both the original and baseline on the same 5-second sample, checking temporal flicker, invented details, and runtime.
4. Then build the SwiftUI drag-and-drop Mac GUI with real processing progress and comparison playback.

## Safety and source integrity

- Don't describe baseline output as GAN enhancement. AI can hallucinate historical details.
- Keep original film intact; output derived files separately.
- Avoid uploading personal/family film or model weights to a public GitHub repository without permission and license review.

## Upstream references

- TecoGAN original: https://github.com/thunil/TecoGAN
- Windows app used by MIT: https://github.com/Sanaxen/tecoGAN_app
- Candidate PyTorch port (not yet validated on MPS): https://github.com/skycrapers/TecoGAN-PyTorch

## Community and credits

This experiment began when Andrew Fritz, a hotel entrepreneur and independent software creator, encountered a Windows-only TecoGAN demonstration in an MIT xPRO course and asked a practical question: **why not make an accessible version for Mac users and share it?**

The project aims to make temporal video enhancement approachable for students, archival-film enthusiasts, and developers. Its original source code is openly available under the MIT License. Pull requests, bug reports, documentation, compatible model integrations, and reproducible tests are encouraged.

**Academic inspiration:** MIT xPRO, *Designing and Building AI Products and Services*. Course materials are **not** included, reproduced, or licensed as part of this repository. MIT and MIT xPRO are trademarks of their respective owners.

**Technical credit:** TecoGAN research and upstream source projects are linked above. Any future incorporation of their source code or trained weights requires a separate license check and clear attribution in the applicable files.

**Film rights:** The family film *Aunt Joan 1942* is a private test asset and is not part of the open-source release. Do not upload its frames, stills, or derivatives without authorization.
