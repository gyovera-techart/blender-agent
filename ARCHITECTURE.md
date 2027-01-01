# Architecture

BlenderAgent is a research and production workflow, not a standalone autonomous agent distribution.

Human direction → task planning → specialized skill selection → Blender Python execution → technical validation → human review → skill refinement.

Execution uses Blender native APIs, including bpy, BMesh and node systems. OpenWebUI integration was explored separately as a tool-call bridge. The local model, bridge configuration and Blender runtime are external dependencies, not bundled services. The remote runtime experiment in vertex-3d-runtime is a separate project.

Human approval remains required for artistic decisions and production asset changes.
