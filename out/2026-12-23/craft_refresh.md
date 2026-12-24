## Craft refresh
Focus: the studio light and matte rounded materials the last three decks (Dec 15 to 17, kit vehicles in TXT.studio) leaned on.
- Contact shadows read as soft halos and suit simple objects on simple floors; under a busy kit scene they become a grey blob, so pair them with one real soft cast shadow from the key. https://discourse.threejs.org/t/performant-soft-shadows-three-js/27777/2
- PCSS contact-hardening shadows soften with distance from the caster, which keeps a tabletop object grounded. https://threejs.org/manual/pages/shadows.html
- A clay or vinyl toy look comes from one shadow-casting directional key, low or no flat ambient, and roughness tuning rather than lower exposure, which reads dirty. https://forum.babylonjs.com/t/how-to-achieve-a-clay-render-look/19953
- Lowering exposure to tame overexposed highlights muddies a render; fix the light and roughness. https://discourse.threejs.org/t/how-to-achieve-an-effect-like-what-you-see-in-blender-or-3d-viewer/60236.md
