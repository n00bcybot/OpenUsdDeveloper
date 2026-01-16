from pxr import Usd

# -----------------------------------------------------------------------------------
file_name = 'hello.usda'
file_path = "usd"
full_path = file_path + "/" + file_name
# ------------------------------------------------------------------------------------

# Create new stage with name and path
stage: Usd.Stage = Usd.Stage.CreateNew(full_path)

# Open an existing USD stage from disk:
stage.Open(full_path)

# Add a simple prim, so we can see a change in the saved file:
stage.DefinePrim("/World", "Xform")

# Save the stage back to disk:
stage.Save()

# Print the stage as text, so we can inspect the result:
print(stage.ExportToString(addSourceFileComment=False))
