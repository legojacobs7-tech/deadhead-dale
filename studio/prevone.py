import sys; sys.path.insert(0, "/home/claude/deadhead-dale/studio")
import bpy, importlib, json
ep = importlib.import_module(sys.argv[1]); k = int(sys.argv[2]); fr = float(sys.argv[3])
P = json.load(open(f"/home/claude/deadhead-dale/studio/{sys.argv[1]}_plan.json")); N = P["shots"][k]["n"]
ep.build(ep.SHOTS[k][1], N)
sc = bpy.context.scene; sc.render.resolution_percentage = 40
sc.frame_set(max(1, int(N * fr))); sc.render.filepath = f"/home/claude/deadhead-dale/studio/prev/one_{k}_{fr}.png"
bpy.ops.render.render(write_still=True)
