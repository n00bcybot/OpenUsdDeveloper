from pxr import Usd

# -----------------------------------------------------------------------------------
file_name = 'createInMemory.usda'
file_path = "usd"
full_path = file_path + "/" + file_name
# ------------------------------------------------------------------------------------

# Create a new stage stored only in memory:
stage: Usd.Stage = Usd.Stage.CreateInMemory()

# Add a prim so the stage contains some data:
stage.DefinePrim("/World", "Xform")

# Print the stage's contents:
print("In-memory stage:")
print(stage.ExportToString(addSourceFileComment=False))

# Export the stage to disk if needed:
stage.Export(full_path)
