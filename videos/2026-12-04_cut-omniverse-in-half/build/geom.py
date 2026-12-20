"""Layout numbers shared by the Blender sword renders and the frame compositor (no heavy imports)."""
W, H, FPS = 1920, 1080, 30
P = 720                      # the tile (the 'piece') is a P x P square on screen
CX, CY = 690, 500            # tile centre
PXU = P / 2                  # pixels per Blender unit in the tile plane (tile half-width = 1 unit)
CAM_D = 6.0                  # sword camera distance from the tile plane
SW_X1 = 1136                 # sword renders cover x in [0, SW_X1)
TX0, TY0 = CX - P // 2, CY - P // 2
HUD_X = 1140                 # left edge of the read-out column
