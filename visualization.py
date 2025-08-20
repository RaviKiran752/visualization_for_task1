import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

BRICK_MM = (200, 100, 100)

def draw_cuboid(ax, x, y, z, dx, dy, dz, color='red'):
    verts = np.array([
        [x, y, z],
        [x+dx, y, z],
        [x+dx, y+dy, z],
        [x, y+dy, z],
        [x, y, z+dz],
        [x+dx, y, z+dz],
        [x+dx, y+dy, z+dz],
        [x, y+dy, z+dz]
    ])
    faces = [
        [verts[j] for j in [0,1,2,3]],
        [verts[j] for j in [4,5,6,7]],
        [verts[j] for j in [0,1,5,4]],
        [verts[j] for j in [2,3,7,6]],
        [verts[j] for j in [1,2,6,5]],
        [verts[j] for j in [0,3,7,4]]
    ]
    poly = Poly3DCollection(faces, facecolors=color, edgecolors='k', alpha=0.8)
    ax.add_collection3d(poly)

def plot_all_red(placements):
    dx, dy, dz = BRICK_MM
    fig = plt.figure(figsize=(14,10))
    ax = fig.add_subplot(111, projection='3d')

    all_x, all_y, all_z = [], [], []

    # draw every placement
    for (x_mm, y_mm, z_mm), _, _ in placements:
        draw_cuboid(ax, x_mm, y_mm, z_mm, dx, dy, dz, color='red')
        all_x.extend([x_mm, x_mm+dx])
        all_y.extend([y_mm, y_mm+dy])
        all_z.extend([z_mm, z_mm+dz])

    # set axis limits
    ax.set_xlim(min(all_x)-50, max(all_x)+50)
    ax.set_ylim(min(all_y)-50, max(all_y)+50)
    ax.set_zlim(min(all_z)-50, max(all_z)+50)

    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm)")
    ax.set_zlabel("Z (mm)")
    ax.set_title(f"Cuboid Placements (all red, total {len(placements)})")
    plt.show()

plot_all_red(placements)  
