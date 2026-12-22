"""Word-level forced alignment (pocketsphinx, offline; pip install --break-system-packages pocketsphinx).
align.py guesses sentence starts from pauses and can drift 1-2 s; this gives real word times. plan.py uses it when available."""
import re, subprocess
SUB = {"midair": "mid air", "buttercream": "butter cream", "bridesmaids": "brides maids", "timeshare": "time share", "goddamn": "god damn", "dj": "d. j.", "meatloaf": "meat loaf",
       "clipboard": "clip board", "2003": "two thousand three",
       "5317": "five three one seven", "5371": "five three seven one", "shuffleboard": "shuffle board", "cinderblocks": "cinder blocks", "lawnmower": "lawn mower", "crockpot": "crock pot", "cook-off": "cook off"}

def words_of(sentence):
    """Same tokens as align.chunks."""
    w = re.findall(r"[\w',:\-!?\.\"]+", sentence.replace("’", "'"))
    return [x.strip('"') for x in w if x.strip('"')]

def falign(S, wav):
    """Returns (segs [(t0, t1)] per sentence, word start times per sentence, T)."""
    from pocketsphinx import Decoder
    from align import duration
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ar", "16000", "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout
    d = Decoder(samprate=16000, beam=1e-80, wbeam=1e-60, pbeam=1e-80); toks = []
    for i, s in enumerate(S):
        for j, w in enumerate(words_of(s)):
            for x in " ".join(SUB.get(p, p) for p in re.sub(r"[^\w'\-]", "", w.lower()).split("-")).split():
                if d.lookup_word(x) is None:
                    print("falign: unknown word (rough guess)", x); d.add_word(x, "AH", True)
                toks.append((i, j, x))
    d.set_align_text(" ".join(t[2] for t in toks)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    seg = [(s.start_frame / 100, s.end_frame / 100) for s in d.seg() if s.word[0] not in "<["]
    assert len(seg) == len(toks), "alignment failed"
    W = [[None] * len(words_of(s)) for s in S]
    for (i, j, _), (a, b) in zip(toks, seg):
        if W[i][j] is None: W[i][j] = a
    st = [max(0.0, w[0] - 0.06) for w in W]; st[0] = 0.0
    return list(zip(st, st[1:] + [seg[-1][1]])), W, duration(wav)

def captions(S, segs, W):
    """align.chunks groups, but each chunk starts when its first word is really spoken."""
    from align import chunks
    out = []
    for s, (a, b), w in zip(S, segs, W):
        n = 0
        for t, txt, hi in chunks(s, a, b):
            out.append((round(w[min(n, len(w) - 1)] if n else a, 3), txt, hi)); n += len(txt.split())
    return out
