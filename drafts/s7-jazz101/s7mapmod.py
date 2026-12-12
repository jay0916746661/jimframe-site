"""S7 印刷風 OSM 3D 地圖模組：MapScene(...).masks(t) → 粉/藍遮罩（地圖窗大小）、標記點、路名點"""
import glob, math
import xml.etree.ElementTree as ET
import numpy as np, cv2
from PIL import Image, ImageDraw
RW = {'trunk': 22, 'primary': 22, 'secondary': 16, 'tertiary': 12, 'residential': 7, 'unclassified': 7, 'living_street': 6, 'service': 3.5}
PITCH = math.radians(52)

class MapScene:
    def __init__(s, pattern, target_way=None, target_pt=None, roads=(), MW=1080, MH=1150, MY=330, yaw0=-25, yaw1=-7, zoom0=0.9, zoom1=1.65, off0=(-60, -180), boost=1.6):
        nodes, ways = {}, {}
        for f in glob.glob(pattern):
            r = ET.parse(f).getroot()
            for n in r.iter('node'): nodes[n.get('id')] = (float(n.get('lat')), float(n.get('lon')))
            for w in r.iter('way'): ways[w.get('id')] = ([n.get('ref') for n in w.iter('nd')], {t.get('k'): t.get('v') for t in w.iter('tag')})
        if target_way:
            ll = np.array([nodes[r] for r in ways[target_way][0] if r in nodes]); lat0, lon0 = ll[:-1].mean(0)
        else: lat0, lon0 = target_pt
        cl = math.cos(math.radians(lat0))
        xy = lambda la, lo: ((lo - lon0) * 111320 * cl, (la - lat0) * 110574)
        s.roads, s.blds, s.hi = [], [], []; s.tgt = None
        for wid, (refs, t) in ways.items():
            pts = [xy(*nodes[r]) for r in refs if r in nodes]
            if len(pts) < 2: continue
            if 'building' in t and len(pts) >= 4:
                try: h = float(t['height'].split()[0]) if 'height' in t else float(t['building:levels']) * 3.3 if 'building:levels' in t else 10 + int(wid) % 16
                except Exception: h = 15
                s.blds.append((np.array(pts), h, wid))
                if wid == target_way: s.tgt = wid
            elif t.get('highway') in RW:
                s.roads.append((np.array(pts), RW[t['highway']]))
                if t.get('name', '') in roads: s.hi.append(np.array(pts))
        if s.tgt is None:
            for P, h, wid in s.blds:
                if cv2.pointPolygonTest(P.astype(np.float32), (0.0, 0.0), False) >= 0: s.tgt = wid; break
        s.MW, s.MH, s.MY = MW, MH, MY; s.SS = 1.5
        s.yaw0, s.yaw1, s.z0, s.z1, s.off0, s.boost = yaw0, yaw1, zoom0, zoom1, off0, boost

    def cam(s, t):
        e = 1 - (1 - min(t / 4.0, 1)) ** 3
        return dict(yaw=math.radians(s.yaw0 + (s.yaw1 - s.yaw0) * e), s=(s.z0 + (s.z1 - s.z0) * e) * s.SS,
                    cx=s.off0[0] * (1 - e), cy=s.off0[1] * (1 - e) + 40)

    def proj(s, P, z, c):
        x = P[:, 0] - c['cx']; y = P[:, 1] - c['cy']; cy_, sy = math.cos(c['yaw']), math.sin(c['yaw'])
        xr = x * cy_ - y * sy; yr = x * sy + y * cy_
        return np.stack([s.MW * s.SS / 2 + c['s'] * xr, s.MH * s.SS * 0.58 - c['s'] * (yr * math.cos(PITCH) + z * math.sin(PITCH))], 1), yr

    def masks(s, t, grow_at=1.0):
        c = s.cam(t); SS = s.SS; w, h = int(s.MW * SS), int(s.MH * SS)
        blue = Image.new('L', (w, h), 0); pink = Image.new('L', (w, h), 0); db, dp = ImageDraw.Draw(blue), ImageDraw.Draw(pink)
        R = 750
        for P, rw in s.roads:
            if np.min(np.hypot(P[:, 0] - c['cx'], P[:, 1] - c['cy'])) > R: continue
            S, _ = s.proj(P, 0, c); db.line([tuple(q) for q in S], fill=255, width=max(1, int(rw * c['s'] * 0.9)), joint='curve')
        items = []
        for P, hh, wid in s.blds:
            if np.hypot(P[:, 0].mean() - c['cx'], P[:, 1].mean() - c['cy']) > R: continue
            _, yr = s.proj(P, 0, c); items.append((yr.mean(), P, hh, wid))
        items.sort(key=lambda a: -a[0]); TG = None
        for _, P, hh, wid in items:
            if wid == s.tgt: TG = (P, hh); continue
            B, _ = s.proj(P, 0, c); T, _ = s.proj(P, hh, c)
            for i in range(len(P) - 1):
                q = [tuple(B[i]), tuple(B[i + 1]), tuple(T[i + 1]), tuple(T[i])]
                dp.polygon(q, fill=255 if (P[i + 1, 0] - P[i, 0]) > 0 else 170); db.polygon(q, fill=0)
            roof = [tuple(q) for q in T]; dp.polygon(roof, fill=0); db.polygon(roof, fill=0); db.line(roof + [roof[0]], fill=200, width=2)
        g = min(max((t - grow_at) / 1.5, 0), 1); lab = None
        for P in s.hi:
            S, _ = s.proj(P, 0, c); k = max(2, int(len(S) * g))
            if g > 0:
                seg = [tuple(q) for q in S[:k]]; dp.line(seg, fill=255, width=int(9 * SS)); db.line(seg, fill=255, width=int(9 * SS))
            for q in S:
                if 0.12 * w < q[0] < 0.55 * w and 0.70 * h < q[1] < 0.92 * h: lab = (q[0] / SS, q[1] / SS + s.MY)
        TH = 0
        if TG is not None:
            P, hh = TG; TH = max(hh, 30) * s.boost
            B, _ = s.proj(P, 0, c); T, _ = s.proj(P, TH, c)
            for i in range(len(P) - 1):
                q = [tuple(B[i]), tuple(B[i + 1]), tuple(T[i + 1]), tuple(T[i])]; dp.polygon(q, fill=255); db.polygon(q, fill=255)
            roof = [tuple(q) for q in T]; dp.polygon(roof, fill=255); db.polygon(roof, fill=120)
        tp, _ = s.proj(np.array([[0.0, 0.0]]), TH + 4, c)
        bm = cv2.resize(np.array(blue), (s.MW, s.MH), interpolation=cv2.INTER_AREA)
        pm = cv2.resize(np.array(pink), (s.MW, s.MH), interpolation=cv2.INTER_AREA)
        return pm, bm, (tp[0, 0] / SS, tp[0, 1] / SS + s.MY), lab
