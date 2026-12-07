import sys; sys.path.insert(0, "/home/claude/deadhead-dale/studio")
import bpy, importlib, json
ep = importlib.import_module(sys.argv[1]); k = int(sys.argv[2])
P = json.load(open(f"/home/claude/deadhead-dale/studio/{sys.argv[1]}_plan.json")); N = P["shots"][k]["n"]
ep.build(ep.SHOTS[k][1], N)
sc = bpy.context.scene; sc.render.resolution_percentage = 30
for j, fr in enumerate([0.12, 0.4, 0.7, 0.95]):
    sc.frame_set(max(1, int(N * fr)))
    sc.render.filepath = f"/home/claude/deadhead-dale/studio/prev/{sys.argv[1]}_{k:02d}_{j}.png"
    bpy.ops.render.render(write_still=True)
