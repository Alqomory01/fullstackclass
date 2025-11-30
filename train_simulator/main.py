from ursina import *

app = Ursina()
window.color = color.rgb(150,180,255)
window.title = "Train Simulator (Fixed Ground Level)"

# --------------------------------------
# GROUND PLANE
# --------------------------------------
ground = Entity(model='plane', scale=(500,1,500), color=color.rgb(60,150,60), y=-0.5)

# --------------------------------------
# RAIL PATH
# --------------------------------------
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

# --------------------------------------
# TRAIN ENTITY (sits on the rail)
# --------------------------------------
train = Entity(
    model='cube',
    color=color.azure,
    scale=(2,1,5),
    y=0.5        # Train sits on top of ground
)

camera_offset = Vec3(0,4,10)
train_speed = 15
path_index = 0
distance_on_segment = 0

# --------------------------------------
# CREATE RAIL TRACK (ALIGNED WITH GROUND)
# --------------------------------------
def make_track():
    for i in range(len(rail_points)-1):
        p1 = rail_points[i]
        p2 = rail_points[i+1]

        length = distance(p1, p2)
        mid = (p1 + p2) / 2

        rail = Entity(
            model='cube',
            color=color.gray,
            scale=(4,0.2,length),
            position=mid + Vec3(0,0.1,0)
        )

        # Force perfectly flat alignment
        flat_target = Vec3(p2.x, rail.y, p2.z)  # same height = no tilting
        rail.look_at(flat_target)
        rail.rotation_x = 0
        rail.rotation_z = 0

make_track()

# --------------------------------------
# WORLD OBJECTS (NOW ON GROUND)
# --------------------------------------
def place_world_objects():
    for p in rail_points:

        # STATIONS
        if p.z in [0, -260, -680]:
            Entity(model='cube', scale=(20,2,8), position=p + Vec3(15,1,0), color=color.rgb(200,200,200))
            Text("STATION", position=p + Vec3(15,3,0), world_space=True, scale=2, color=color.black)

        # TREES (left)
        for i in range(3):
            Entity(
                model='cube',
                color=color.green,
                scale=(1,3,1),
                position=p + Vec3(-10 - i*2,1.5,random.uniform(-5,5))
            )

        # HOUSES (right)
        for i in range(2):
            Entity(
                model='cube',
                color=color.orange,
                scale=(4,4,4),
                position=p + Vec3(15 + i*8,2,random.uniform(-5,5))
            )

place_world_objects()

# --------------------------------------
# TRAIN MOVEMENT
# --------------------------------------
def update():
    global path_index, distance_on_segment

    if path_index >= len(rail_points)-1:
        return

    p1 = rail_points[path_index]
    p2 = rail_points[path_index+1]

    segment_length = distance(p1, p2)
    direction = (p2 - p1).normalized()

    distance_on_segment += train_speed * time.dt

    # Move to next segment
    if distance_on_segment >= segment_length:
        path_index += 1
        distance_on_segment = 0

        if path_index >= len(rail_points)-1:
            return

        p1 = rail_points[path_index]
        p2 = rail_points[path_index+1]
        direction = (p2 - p1).normalized()

    # Move train
    train.position = p1 + direction * distance_on_segment + Vec3(0,0.5,0)
    train.look_at(p2)

    # Move camera behind train
    camera.position = train.position + (train.back * 10) + Vec3(0,4,0)
    camera.look_at(train)

# --------------------------------------
app.run()
