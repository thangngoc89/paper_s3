# 🧩 Minimal Reproducible CLI — STL ↔ PLY Conversion

This repository provides minimal, version-locked command-line tools used in the **STL/PLY reproducibility study**.  
Each tool performs a round-trip conversion (**STL → PLY → STL**) using a specific backend (`Trimesh`, `PyMeshLab`, or `Blender 3.6/4.4`) and produces deterministic, self-contained outputs under `workdir/output_*`.

---

## 🗂 Repository Structure

```
├── blender-3.6.21-linux-x64/         # Blender 3.6.21 binary
├── blender-4.4.3-linux-x64/          # Blender 4.4.3 binary
├── workdir/
│   ├── input/                        # contains sample.stl
│   ├── output_trimesh/               # generated output
│   ├── output_meshlab/               # generated output
│   ├── output_blender_3.6/           # generated output
│   └── output_blender_4.4/           # generated output
├── blender36_convert_single.py       # Blender 3.6 helper
├── blender44_convert_single.py       # Blender 4.4 helper
├── cli_convert_trimesh.py            # CLI using Trimesh
├── cli_convert_meshlab.py            # CLI using PyMeshLab
├── cli_convert_blender.py            # CLI using Blender 3.6 / 4.4
├── pyproject.toml                    # Environment definition
├── uv.lock                           # Fully pinned dependency lock
├── mise.toml                         # Task runner config (optional)
└── README.md                         # This file
```

## ⚙️ Environment Setup

All experiment was performed in Ubuntu 22.04.5 LTS (Jammy Jellyfish)

The project uses **[uv](https://docs.astral.sh/uv/)** for fully reproducible dependency management.  
All packages and versions are locked in `uv.lock`.

```bash
uv venv
uv sync --frozen
```

## 🧱 Blender Setup

Download and extract the verified Blender builds from the official archive:

- Blender 3.6.21: https://download.blender.org/release/Blender3.6/blender-3.6.21-linux-x64.tar.xz
- Blender 4.4.3: https://download.blender.org/release/Blender4.4/blender-4.4.3-linux-x64.tar.xz

Extract both archives in the project root:

```bash
tar -xf blender-3.6.21-linux-x64.tar.xz
tar -xf blender-4.4.3-linux-x64.tar.xz
```

Make sure the resulting folder names match:

```
blender-3.6.21-linux-x64/
blender-4.4.3-linux-x64/
```

## ▶️ Running the Converters

Each converter reads from `./workdir/input` and writes outputs to its corresponding subfolder under `./workdir/.`

The sample file `workdir/input/sample.stl` is provided for demonstration.

### 1️⃣ Trimesh

```bash
python cli_convert_trimesh.py
```

Outputs → workdir/output_trimesh/

### 2️⃣ PyMeshLab

```bash
python cli_convert_meshlab.py
```

Outputs → workdir/output_meshlab/

### 3️⃣ Blender 3.6

```bash
python cli_convert_blender.py --ver 3.6
```

Outputs → workdir/output_blender_3.6/

### 4️⃣ Blender 4.4

```bash
python cli_convert_blender.py --ver 4.4
```

Outputs → workdir/output_blender_4.4/

## 📦 Expected Outputs

```
workdir/
├── input/
│   └── sample.stl
├── output_trimesh/
│   ├── sample_temp.ply
│   └── sample_final.stl
├── output_meshlab/
│   ├── sample_temp.ply
│   └── sample_final.stl
├── output_blender_3.6/
│   ├── sample_temp.ply
│   └── sample_final.stl
└── output_blender_4.4/
    ├── sample_temp.ply
    └── sample_final.stl
```

Expected MD5 Checksums

| File                                  | MD5 Checksum                       |
| ------------------------------------- | ---------------------------------- |
| `output_blender_3.6/sample_final.stl` | `9e2bfdffd2d576e1db1010144b403103` |
| `output_blender_3.6/sample_temp.ply`  | `4b4a27d38466c2ec5c33cb83f42f96d8` |
| `output_blender_4.4/sample_final.stl` | `3c9161dbf9fd9ef628d530d5cd8c9340` |
| `output_blender_4.4/sample_temp.ply`  | `360a6c2cb5bf96cf474156955a5b1567` |
| `output_meshlab/sample_final.stl`     | `adff7e05f1781b5e7614cb739e126119` |
| `output_meshlab/sample_temp.ply`      | `55f4a6af0f4ef3796bd30507780e65c3` |
| `output_trimesh/sample_final.stl`     | `d43f68fcf33e498aa22fa4e929ec9155` |
| `output_trimesh/sample_temp.ply`      | `f730e2b5253923614dcd010413f581d3` |

You could run `python compute_md5.py` to generate the MD5 checksums.