"""Preview one shot at several fractions in one go: pvone.py ep k N frac..."""
import sys, importlib, time; sys.path.insert(0, "/home/claude/deadhead-dale/studio")
import bpy, kit
ep = importlib.import_module(sys.argv[1]); k = int(sys.argv[2]); N = int(sys.argv[3]); t = time.time()
ep.build(ep.SHOTS[k][1], N); kit.trim_shadows(); sc = bpy.context.scene; sc.render.resolution_percentage = 50; tb = time.time() - t
for j, fr in enumerate(sys.argv[4:]):
    sc.frame_set(max(1, int(N * float(fr)))); sc.render.filepath = f"/home/claude/deadhead-dale/studio/prev/{sys.argv[1]}_{k:02d}_{j}.png"; bpy.ops.render.render(write_still=True)
print("PV", k, N, round(tb, 1), round((time.time() - t - tb) / max(1, len(sys.argv) - 4), 2))
