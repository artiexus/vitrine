# Vitrine

A small browser viewer for 3D models that come in variants. You export each part of a model as an FBX,
list the choices in `config.json`, and people can switch between the options, orbit around the model and zoom
in on details. It can also pack everything into **one HTML file**, optionally password protected, that opens by
double-click, from an e-mail attachment or from any web server.

![The sample model in the viewer](docs/screenshot.png)

Built on [three.js](https://threejs.org) (included in `lib/`). No build step, no npm, no server code.

## Try it

- **Windows:** double-click `start_viewer.bat`.
- **macOS / Linux:** run `./start_viewer.sh`.

Both start a small local web server (it needs Python 3) and open `http://localhost:8765/viewer.html`. Opening
`viewer.html` straight from disk does not work: browsers will not let a page read the FBX files next to it.

The sample is a park bench with two seat styles and three armrest options.

## Use it with your own model

1. **Export the parts.** Make one FBX per part that changes, plus one for the parts that never change. Export them
   all from the same scene **without moving anything**: the viewer places every file at the origin, so they line up
   exactly as they do in your scene. Any unit works (mm, cm, m, inches); the viewer reads it from the FBX.
2. **Put them in `parts/`.**
3. **Edit `config.json`:**

```jsonc
{
  "title": "My model",
  "subtitle": "Shown under the title",
  "choices": [                                // one row of buttons per choice
    {
      "id": "size", "label": "Size",
      "reframe": true,                        // re-frame the camera when this choice changes
      "default": "tall",
      "options": [
        {"id": "tall",  "label": "Tall",  "note": "13 m", "parts": ["body_tall"]},
        {"id": "short", "label": "Short", "note": "10 m", "parts": ["body_short"]}
      ]
    }
  ],
  "always": ["base"],                         // shown with every choice
  "parts": {
    "body_tall":  {"file": "body_tall.fbx",  "label": "Tall body"},
    "body_short": {"file": "body_short.fbx", "label": "Short body"},
    "base":       {"file": "base.fbx",       "label": "Base", "optional": true}
  },
  "materials": {
    "Aluminium": {"color": [0.83, 0.84, 0.85], "metalness": 1, "roughness": 0.22}
  }
}
```

An option can show several parts, or none (`"parts": []`). Heavy geometry that is the same in every option belongs
in an `always` part, so it is stored once.

Other settings: `grade` (height of the ground in metres), `exposure`, `envIntensity`, `background`, `unitScale`
(for FBX files that don't say what unit they're in) and a per-part `scale` that overrides everything.

### Materials go by name

FBX can't carry V-Ray, Corona or Physical material settings in a form a web viewer can read, so the viewer reads
only each material's **name** and looks it up under `materials` in `config.json`:

| Key | Meaning |
|---|---|
| `color` | Linear RGB, 0 to 1 |
| `metalness`, `roughness` | 0 to 1 |
| `maps` | Optional `{"color": "textures/x.jpg", "roughness": "textures/y.jpg"}`, paths in this folder |
| `emissive`, `emissiveIntensity` | For lights and screens |
| `opacity` | Below 1 makes it see-through (glass, lenses) |

Upper/lower case and punctuation don't matter, and a longer name that starts with a known one (`Aluminium_2`) falls
back to it. A name that isn't listed keeps the FBX's own colour and shows as a dull plastic, with a warning in the
browser console.

## Sharing it

### One file, with an optional password

1. Open `make_standalone.html` in your browser.
2. Press **Choose the viewer folder** and pick this folder. The browser asks to confirm an "upload": nothing is
   uploaded, the page only reads the files.
3. Optionally swap in a different FBX for any part, without changing `parts/`.
4. Type a password twice, or leave it empty.
5. Press **Build and download**.

The result holds the viewer and every model. With a password, the models are encrypted inside the file
(AES-256-GCM, key derived with PBKDF2-SHA-256, 600,000 rounds), and the page shows only a password box until the
right one is typed.

- Use a long password. Anyone with the file can keep guessing offline, so length is the protection.
- A protected file must be opened from a disk or over `https://`. Browsers won't decrypt on plain `http://`.
- There's no "forgot password". Build the file again with a new one; that's also how you withdraw access.

To host it, name it `index.html` and upload it to an https folder.

### The whole folder on a web server

Upload the folder and share `.../viewer.html`. Replacing an FBX on the server updates the model for everyone on
their next reload. These are plain files, so any password has to come from the server: see
`hosting/htaccess_example.txt` for Apache, or use your host's "password protect directory" setting.

## Moving around

| | |
|---|---|
| Click | Centre on that spot |
| Double-click | Centre and zoom in close |
| Left-drag | Orbit around the centre |
| Wheel | Zoom |
| Right-drag or Shift+drag | Pan |
| Touch | Tap to centre, drag to orbit, pinch to zoom |

## Files

| Path | What it is |
|---|---|
| `viewer.html` | The viewer |
| `config.json` | Parts, choices and materials |
| `parts/` | The FBX files |
| `env.hdr` | Environment lighting for reflections ([Poly Haven](https://polyhaven.com), CC0) |
| `lib/` | three.js r160 (MIT, see `lib/LICENSE`) |
| `make_standalone.html`, `standalone_shell.html` | The single-file builder and the wrapper it puts around `viewer.html` |
| `start_viewer.bat`, `start_viewer.sh` | Local server launchers |
| `tools/make_sample.py` | Rebuilds the sample bench in Blender: `blender -b --factory-startup --python tools/make_sample.py` |
| `hosting/` | Example server password setup |

## Licence

MIT. See [LICENSE](LICENSE). three.js is MIT; the HDRI is CC0.
