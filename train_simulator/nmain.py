from ursina import *
import numpy as np

app = Ursina()
window.color = color.rgb(150,180,255)
window.title = "Train Simulator - First Person"

# -----------------------------------
# GROUND
# -----------------------------------
ground = Entity(
    model='plane',
    scale=(500,1,500),
    color=color.rgb(200,120,80),
    y=0
)
# ground.color = color.rgb(120,120,120)


# -----------------------------------
# RAILWAY PATH (FLAT)
# -----------------------------------
rail_points = [
    Vec3(0,0,0),
    Vec3(0,0,-80),
    Vec3(0,0,-160),
    Vec3(20,0,-260),
    Vec3(20,0,-360),
    Vec3(0,0,-520),
    Vec3(-20,0,-680),
    Vec3(-20,0,-850),
    Vec3(0,0,-1000)
]

# -----------------------------------
# INVISIBLE TRAIN (Camera sits on it)
# -----------------------------------
train = Entity(
    model=None,      # invisible
    position=rail_points[0],
    y=1.2            # camera height (like real train)
)

train_speed = 20
segment_index = 0
distance_on_segment = 0


# -----------------------------------
# BUILD FLAT RAIL TRACK
# -----------------------------------
# def make_track():
#     for i in range(len(rail_points)-1):
#         p1 = rail_points[i]
#         p2 = rail_points[i+1]

#         length = distance(p1, p2)
#         mid = (p1 + p2) / 2

#         rail = Entity(
#             model='cube',
#             scale=(2,0.15,length),
#             color=color.dark_gray,
#             position=mid + Vec3(0,0.08,0)
#         )

#         # Force perfectly flat rotation
#         flat_target = Vec3(p2.x, rail.y, p2.z)
#         rail.look_at(flat_target)

#         rail.rotation_x = 0
#         rail.rotation_z = 0
track_tex = load_texture('ballast_texture.jpg')   # put your file in the same folder

def make_track():
    for i in range(len(rail_points)-1):
        p1 = rail_points[i]
        p2 = rail_points[i+1]

        length = distance(p1, p2)
        mid = (p1 + p2) / 2

        # Track strip with texture
        track = Entity(
            model='cube',
            scale=(3, 0.15, length),   # wider than before to fit rails + sleepers
            texture=track_tex,
            position=mid + Vec3(0, 0.08, 0)
        )

        # Align with path
        track.look_at(p2)
        track.rotation_x = 0
        track.rotation_z = 0
        # track.texture_scale = (1, length/10)
# def make_track():
#     rail_width = 0.15
#     rail_height = 0.2
#     rail_spacing = 1.2   # distance between the two rails
#     sleeper_spacing = 2  # distance between sleepers

#     for i in range(len(rail_points)-1):
#         p1 = rail_points[i]
#         p2 = rail_points[i+1]

#         length = distance(p1, p2)
#         mid = (p1 + p2) / 2

#         # Direction vector
#         direction = (p2 - p1).normalized()

#         # Rails (two parallel strips)
#         for offset in [-rail_spacing/2, rail_spacing/2]:
#             rail = Entity(
#                 model='cube',
#                 scale=(rail_width, rail_height, length),
#                 color=color.gray,
#                 position=mid + Vec3(offset, 0.1, 0)
#             )
#             flat_target = Vec3(p2.x + offset, rail.y, p2.z)
#             rail.look_at(flat_target)
#             rail.rotation_x = 0
#             rail.rotation_z = 0

#         # Sleepers (wooden ties)
#         num_sleepers = int(length / sleeper_spacing)
#         for j in range(num_sleepers+1):
#             pos = p1 + direction * (j * sleeper_spacing)
#             sleeper = Entity(
#                 model='cube',
#                 scale=(rail_spacing+0.5, 0.1, 0.3),
#                 color=color.rgb(120, 70, 40),  # brown wood
#                 position=pos + Vec3(0, 0.05, 0)
#             )
#             sleeper.look_at(p2)
#             sleeper.rotation_x = 0
#             sleeper.rotation_z = 0




make_track()


# -----------------------------------
# WORLD OBJECTS
# -----------------------------------
def place_world():
    for p in rail_points:

        # Trees left
        for i in range(3):
            Entity(
                model='cube',
                color=color.green,
                scale=(1,3,1),
                position=p + Vec3(-10 - i*2,1.5,random.uniform(-5,5))
            )

        # Houses right
        for i in range(2):
            Entity(
                model='cube',
                scale=(4,4,4),
                color=color.orange,
                position=p + Vec3(12 + i*8,2,random.uniform(-5,5))
            )

place_world()


# -----------------------------------
# CAMERA = FIRST PERSON TRAIN VIEW
# -----------------------------------
camera.parent = train
camera.position = Vec3(0, 1.5, 2)   # front of train
camera.rotation_x = 0               # level
camera.fov = 85                     # wide view like real train


# -----------------------------------
# MOVEMENT
# -----------------------------------
def update():
    global segment_index, distance_on_segment

    if segment_index >= len(rail_points)-1:
        return

    p1 = rail_points[segment_index]
    p2 = rail_points[segment_index+1]
    direction = (p2 - p1).normalized()
    segment_length = distance(p1, p2)

    distance_on_segment += train_speed * time.dt

    if distance_on_segment >= segment_length:
        distance_on_segment = 0
        segment_index += 1
        if segment_index >= len(rail_points)-1:
            return
        p1 = rail_points[segment_index]
        p2 = rail_points[segment_index+1]
        direction = (p2 - p1).normalized()

    train.position = p1 + direction * distance_on_segment + Vec3(0,1.2,0)
    train.look_at(p2)
    train.rotation_x = 0   # keep train level


app.run()
