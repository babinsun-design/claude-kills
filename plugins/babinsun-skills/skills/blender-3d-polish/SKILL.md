---
name: "blender-3d-polish"
description: "Upgrade images, stills and clips made under video-studio into 3D animation with better textures in Blender: depth parallax, 3D scenes, PBR materials, lighting, camera moves, then composite."
---

# Blender 3D Polish (post-production for video-studio)

This skill takes pictures and clips that video-studio already produced (map stills, characters, b-roll frames, rendered scenes) and lifts them into real 3D motion with richer surfaces. It runs between **Step 4 (Build the picture)** and **Step 8 (Edit and assemble)** of the master skill. The master keeps ownership of story, voice, sound, captions and the final cut. This skill only returns better picture.

## What Blender can and cannot do (say this honestly)
Blender does not turn a flat video into true 3D by itself. It gives you four real methods. Pick per shot, and state which one you used.

1. **Depth parallax (2.5D) for a still or a frame.** Put the image on a subdivided plane, push it into relief with a depth map, and move a camera with perspective. Good for map stills, portraits, scene art. Limit: large camera moves show stretching, so keep moves small (about 5 to 15 degrees of orbit, a slow dolly).
2. **Layered cut-out depth.** Split the image into foreground, midground and background layers (masks), place them at different distances, add a moving camera. Best for characters over a map. Needs clean masks.
3. **Rebuild the scene in 3D (best quality).** Build the subject from data: extruded countries and states from the GeoJSON in `video-studio-assets\map-data\`, characters from the Character Bank (see `blender-3d-characters`). The original frame becomes the design reference, not the render.
4. **Video on a 3D surface.** Put an existing clip on a screen, a map table or a wall inside a 3D set so the camera can move around it. Use when the footage itself must stay as it is.

Textures and finish (apply to methods 1 to 4): PBR materials (colour, roughness, bump or normal, displacement), real light with soft shadow, depth of field, subtle film grain, bloom on lights, colour management set to AgX or Filmic.

## Preflight (do this first, every run)
1. **Blender MCP.** If Blender tools are present, call the scene-info tool (`get_objects_summary`). If it answers, use the MCP for building and for small test renders. If it says it cannot connect at localhost:9876, the add-on is not running: tell the user to open Blender, then in the 3D view sidebar start the MCP server. Do not retry the same failing call more than once.
2. **Blender command line on the PC.** If a PC shell is available (`device_bash`), run `blender --version`. If found, you can render without the GUI: write a Python script and run `blender -b scene.blend -P script.py` or `blender -b -P script.py -- args`. Long renders belong here, not through the MCP socket.
3. **Neither is available.** Do not pretend. Write the finished bpy script and a short run note ("open Blender, Scripting tab, Open, Run Script" or the command line), save them in `video-studio-assets\blender\`, and tell the user the picture was not upgraded this run. The cloud workspace has no Blender and no network to install it.
4. **Version.** Read the Blender version. Code for 4.2 to 4.5 and 5.x differs a little (for example the Eevee engine id: try `BLENDER_EEVEE_NEXT`, fall back to `BLENDER_EEVEE`). Test with one frame before the full render.
5. **Folders.** Inputs come from the PC folder `video-studio-assets\outputs\` (or the uploaded files). Write results to `video-studio-assets\outputs\blender\<video-slug>\`. Textures and models go in `video-studio-assets\textures\` and `video-studio-assets\blender\`. Never overwrite the original; work on copies and keep the originals.

## Workflow
1. **Shot list.** For each shot that needs upgrade, decide the method (1 to 4), the camera move (push-in, slow orbit, pan, tilt-down reveal), the duration, and the look. Keep it to the shots that gain from 3D. A talking-head style cut or a caption card stays as it is.
2. **Look bible (once per video).** One palette, one light direction, one lens (35 to 50 mm equivalent), one grain level, one grade. Reuse it on every shot so the video feels like one world. For maps, use the Look Dial from the master skill (warm sand and teal for the Middle East and so on).
3. **Test frame first.** Build the hardest shot, render one frame, look at it with the Read tool, and fix it before the rest. Check the first-second frame against the quality gate below.
4. **Build by method.**
   - *Depth parallax:* plane (aspect 9:16), subdivide (about 200 by 350 cuts or a Subdivision Surface), Displace modifier driven by a depth image. Get the depth map from a depth model if one is installed (Depth Anything, MiDaS); if not, use a layered cut-out (method 2) or a luminance-plus-blur fake depth and keep the camera move small. Say which was used.
   - *Layered cut-out:* one plane per layer, separated on Z, camera with real perspective, slight rotation, parallax comes free. Feather mask edges by 1 to 2 px to avoid halos.
   - *Scene rebuild:* extrude country polygons from GeoJSON (height from 0.02 to 0.1 of the map width, higher for the focus country, lower for the rest), bevel edges lightly, give each country its own material colour (see Country colours in the master skill), add state or province borders as thin raised or inset lines, add the sea as a large plane with a depth gradient and soft normal-map waves. Labels: flat text objects lying on the surface or billboards facing the camera, in the brand font.
   - *Video on surface:* video as an Image Texture set to Movie, a plane or curved screen, emission low so it does not blow out, a real set around it.
5. **Textures and materials.** Prefer real PBR sets (CC0 from Poly Haven or ambientCG) that the user has placed in `video-studio-assets\textures\`. If none are there, use procedural materials: Noise or Musgrave into Bump, ColorRamp into base colour, roughness 0.4 to 0.7. Never use a flat single-colour material on a large surface. Tile textures with Mapping, set the scale so detail reads at 1080 wide, and avoid visible repeats.
6. **Light.** One key light (area or sun) at 30 to 50 degrees, one soft fill, one rim from behind for edge separation. Add a world HDRI or a gradient world so shadows are not black. Soft shadows, no pure black.
7. **Camera.** Perspective camera, focal 35 to 50 mm. Keyframe position and rotation with ease in and out (Bezier handles), never linear. Add slight handheld drift (noise modifier on rotation, under 0.3 degrees) when the shot is longer than 2 seconds. Enable depth of field with the focus on the subject.
8. **Render settings.**
   - Resolution 1080 by 1920, 30 fps, PNG sequence (not an mp4), colour depth 8 bit for normal shots and 16 bit for heavy grades.
   - Engine: **Eevee** for speed on most shots (soft shadows, bloom, screen-space reflection on). **Cycles** only for hero stills or close-ups of materials, with denoise on and a sample cap (64 to 128).
   - Overlay shots (characters, labels): turn on Film Transparent, save RGBA, so FFmpeg can composite them over a map.
   - Time guard: render a single frame first, multiply by the frame count, and tell the user if the estimate is over about 20 minutes. Offer a lower-sample or half-resolution draft.
9. **Composite and return.** Encode the sequence with FFmpeg (`-framerate 30`, yuv420p, crf 18 with `-preset veryfast`), add grain and the final grade in FFmpeg if not done in Blender, then hand it back to the master skill for voice, sound, captions and the final cut. Captions and on-screen text are added in FFmpeg after the render, never baked into the 3D, so they stay sharp and inside the safe zone.
10. **Save the scene.** Keep the .blend file and the script in `video-studio-assets\blender\<video-slug>\` so a shot can be re-rendered or edited later. Log in the Topic Log row's Notes cell that the video used Blender polish and the method.

## Rules
- **No likeness of living leaders.** Same rule as the Character System: name tag, flag colours and role props only.
- **No copyrighted characters, logos or scanned artworks** as textures. Use CC0 or self-made textures.
- **Do not stretch.** If a depth-parallax shot shows tearing or stretched faces at the end of the move, shorten the move or switch to method 2 or 3.
- **Keep the originals.** Every upgrade is a new file next to the original.
- **Say what is real.** In the hand-off note state which shots were upgraded, with which method, which engine, render time, and what stayed 2D.

## Quality check (before returning the picture)
Look at the first frame, one mid-move frame and the last frame of each shot with the Read tool.
- **Depth:** can you point to a foreground, midground and background? Is there real shadow and overlap?
- **Texture:** zoom to 100 percent. Is there detail (grain, bump, roughness change), or is it flat plastic? Any visible tiling?
- **Edges:** no halos, no shimmering, no stretched pixels.
- **Motion:** eased start and stop, no judder, no sudden speed change between frames.
- **Look match:** palette, light direction and grain match the other shots.
- **AI-look test (master skill):** warm light with cool shadow, no uniform neon glow, no plastic skin, nothing perfectly symmetrical. Fix and re-render if it fails.
- **Safe zone:** the main subject stays inside the 9:16 safe zone, away from the top 12 percent and bottom 18 percent.

## Honest limits
- Blender must be installed on the user's PC and the MCP server running, or the command line must work. Without it, this skill produces the script and a run note only.
- Depth parallax from a single image is an approximation. For a moving video, apply it to key frames or short shots, not long ones.
- Rendering costs the user's PC time and power. Always estimate first.
- Sub-skills and files must exist on the PC: the Character Bank, GeoJSON map data and flag icons are in `video-studio-assets`. If a needed file is missing, say which one and carry on with the fallback.