"""Minimal SF2 reader: extracts melodic preset zones -> sample regions."""
import struct, numpy as np

def _chunks(b, off, end):
    while off < end:
        cid = b[off:off+4]; sz = struct.unpack_from('<I', b, off+4)[0]
        yield cid, off+8, sz
        off += 8 + sz + (sz & 1)

class SF2:
    def __init__(self, path):
        b = open(path, 'rb').read()
        self.smpl = None; pd = {}
        for cid, o, sz in _chunks(b, 12, len(b)):
            if cid == b'LIST':
                typ = b[o:o+4]
                for c2, o2, s2 in _chunks(b, o+4, o+sz):
                    if typ == b'sdta' and c2 == b'smpl':
                        self.smpl = np.frombuffer(b, dtype='<i2', count=s2//2, offset=o2).astype(np.float32)/32768.0
                    elif typ == b'pdta':
                        pd[c2] = (o2, s2)
        def recs(name, fmt):
            o, s = pd[name]; n = struct.calcsize(fmt)
            return [struct.unpack_from(fmt, b, o+i*n) for i in range(s//n)]
        self.phdr = recs(b'phdr', '<20sHHHIII')
        self.pbag = recs(b'pbag', '<HH'); self.pgen = recs(b'pgen', '<Hh')
        self.inst = recs(b'inst', '<20sH'); self.ibag = recs(b'ibag', '<HH'); self.igen = recs(b'igen', '<Hh')
        self.shdr = recs(b'shdr', '<20sIIIIIBbHH')

    def _zones(self, bags, gens, a, b):
        zs = []
        for i in range(a, b):
            g0 = bags[i][0]; g1 = bags[i+1][0]
            d = {}
            for op, amt in gens[g0:g1]:
                d[op] = amt
            zs.append(d)
        return zs

    def preset_regions(self, bank, prog):
        """Return list of dict regions with sample data for a preset."""
        for pi, ph in enumerate(self.phdr[:-1]):
            if ph[1] == prog and ph[2] == bank:
                zs = self._zones(self.pbag, self.pgen, ph[3], self.phdr[pi+1][3])
                out = []
                pglobal = zs[0] if zs and 41 not in zs[0] else {}
                for z in zs:
                    if 41 not in z: continue
                    ii = z[41]
                    iz = self._zones(self.ibag, self.igen, self.inst[ii][1], self.inst[ii+1][1])
                    iglob = iz[0] if iz and 53 not in iz[0] else {}
                    for y in iz:
                        if 53 not in y: continue
                        g = dict(iglob); g.update(y)
                        pk = z.get(43, (0, 127)); ik = g.get(43, (0, 127))
                        pv = z.get(44, (0, 127)); iv = g.get(44, (0, 127))
                        def rng(v): return (v & 255, v >> 8 & 255) if isinstance(v, int) else (0, 127)
                        k = (max(rng(pk)[0], rng(ik)[0]), min(rng(pk)[1], rng(ik)[1]))
                        v = (max(rng(pv)[0], rng(iv)[0]), min(rng(pv)[1], rng(iv)[1]))
                        sh = self.shdr[g[53]]
                        st, en, ls, le = sh[1], sh[2], sh[3], sh[4]
                        gen = lambda op, d=0: g.get(op, d)
                        root = gen(58, -1); root = sh[6] if root < 0 else root
                        out.append(dict(key=k, vel=v, data=self.smpl[st:en].copy(), loop=(ls-st, le-st), sr=sh[5],
                                        root=root, tune=gen(52,0)*1.0 + gen(51,0)*100 + sh[7], loopmode=gen(54,0)&3,
                                        atten=gen(48,0)/10.0, pan=gen(17,0),
                                        decay=gen(36,-12000) if 36 in g else -12000, hold=gen(35,-12000), rel=gen(38,-12000),
                                        sus=gen(37,0), name=sh[0].split(b'\0')[0].decode('latin1')))
                return out
        return []

    def list_presets(self):
        return [(p[1], p[2], p[0].split(b'\0')[0].decode('latin1')) for p in self.phdr[:-1]]
