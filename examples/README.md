# Independent demonstrations

These small examples are newly authored for the portfolio. They are not extracted from the studio's private skills.

`mesh_summary.py` reports base mesh polygon counts without modifying geometry. Open it in Blender's Text Editor, select a mesh in Object Mode and run the script. It does not evaluate modifiers or assess deformation quality.

The pure Python counting logic can be tested from the repository root with `python -m unittest discover -s tests`. Blender integration has not been independently validated.
