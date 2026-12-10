#!/usr/bin/env python3
"""Chuyển bài giảng PowerPoint của cô thành dữ liệu cho máy chiếu web 瑶瑶仙门.

Cách dùng:
    python3 tools/pptx2web.py "Bai_01.pptx" content/hsk-2 1

Kết quả:
    content/hsk-2/slides-1.json      dữ liệu các slide (vị trí, chữ, hình, hiệu ứng theo cú click, trigger, âm thanh)
    content/hsk-2/media/1/...        hình, GIF, âm thanh, video lấy từ file PPT
"""
import sys, os, re, json, io, hashlib
from lxml import etree
from pptx import Presentation
from PIL import Image

NS = {
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'p14': 'http://schemas.microsoft.com/office/powerpoint/2010/main',
}
A = '{%s}' % NS['a']; P = '{%s}' % NS['p']; R = '{%s}' % NS['r']


def q(el, path):
    r = el.xpath(path, namespaces=NS)
    return r[0] if r else None


class Conv:
    def __init__(self, path, outdir, key):
        self.prs = Presentation(path)
        self.W = self.prs.slide_width; self.H = self.prs.slide_height
        self.outdir = outdir; self.key = str(key)
        self.mdir = os.path.join(outdir, 'media', self.key)
        os.makedirs(self.mdir, exist_ok=True)
        self.saved = {}
        self.theme = self._theme()

    # ---------- màu ----------
    def _theme(self):
        master = self.prs.slide_masters[0]
        cmap = {}
        cm = q(etree.fromstring(etree.tostring(master._element)), './/p:clrMap')
        if cm is not None:
            cmap = dict(cm.attrib)
        th = None
        for rel in master.part.rels.values():
            if rel.reltype.endswith('/theme'):
                th = etree.fromstring(rel.target_part.blob)
        cols = {}
        if th is not None:
            cs = q(th, './/a:clrScheme')
            for c in cs:
                name = etree.QName(c).localname
                s = q(c, './a:srgbClr'); y = q(c, './a:sysClr')
                cols[name] = (s.get('val') if s is not None else (y.get('lastClr') if y is not None else '000000'))
        res = dict(cols)
        for k, v in cmap.items():
            if v in cols: res[k] = cols[v]
        return res

    def color(self, el):
        """el: phần tử chứa srgbClr/schemeClr/... → '#rrggbb' hoặc rgba()."""
        if el is None: return None
        c = None
        for tag in ('srgbClr', 'schemeClr', 'sysClr', 'prstClr'):
            c = q(el, './a:' + tag)
            if c is not None: break
        if c is None: return None
        tag = etree.QName(c).localname
        if tag == 'srgbClr': hx = c.get('val')
        elif tag == 'sysClr': hx = c.get('lastClr', '000000')
        elif tag == 'prstClr': hx = {'black': '000000', 'white': 'FFFFFF', 'red': 'FF0000'}.get(c.get('val'), '000000')
        else: hx = self.theme.get(c.get('val'), '000000')
        r, g, b = int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
        alpha = 1.0
        for m in c:
            n = etree.QName(m).localname; v = int(m.get('val', '0')) / 100000
            if n == 'lumMod': r, g, b = [x * v for x in (r, g, b)]
            elif n == 'lumOff': r, g, b = [x + 255 * v for x in (r, g, b)]
            elif n == 'tint': r, g, b = [x + (255 - x) * (1 - v) for x in (r, g, b)]
            elif n == 'shade': r, g, b = [x * v for x in (r, g, b)]
            elif n == 'alpha': alpha = v
        r, g, b = [max(0, min(255, int(round(x)))) for x in (r, g, b)]
        if alpha < 0.999: return 'rgba(%d,%d,%d,%.3f)' % (r, g, b, alpha)
        return '#%02x%02x%02x' % (r, g, b)

    # ---------- media ----------
    def save_part(self, part, kind='img', max_w_px=None):
        name = str(part.partname)
        cache_key = (name, max_w_px)
        if cache_key in self.saved: return self.saved[cache_key]
        blob = part.blob
        ext = os.path.splitext(name)[1].lower()
        h = hashlib.md5(blob).hexdigest()[:10]
        if kind == 'img' and ext in ('.png', '.jpg', '.jpeg', '.bmp', '.tif', '.tiff'):
            try:
                im = Image.open(io.BytesIO(blob))
                im.load()
                if max_w_px and im.width > max_w_px * 1.15:
                    im = im.resize((int(max_w_px), max(1, int(im.height * max_w_px / im.width))), Image.LANCZOS)
                if im.mode not in ('RGB', 'RGBA'): im = im.convert('RGBA')
                fn = '%s.webp' % h
                im.save(os.path.join(self.mdir, fn), 'WEBP', quality=82, method=5)
            except Exception:
                fn = '%s%s' % (h, ext); open(os.path.join(self.mdir, fn), 'wb').write(blob)
        elif ext in ('.emf', '.wmf'):
            fn = None
        else:
            fn = '%s%s' % (h, ext or '.bin'); open(os.path.join(self.mdir, fn), 'wb').write(blob)
        url = ('media/%s/%s' % (self.key, fn)) if fn else None
        self.saved[cache_key] = url
        return url

    # ---------- chữ ----------
    def text(self, txBody, scale=1.0):
        if txBody is None: return None
        bp = q(txBody, './a:bodyPr')
        body = {}
        if bp is not None:
            body['anchor'] = bp.get('anchor', 't')
            ins = {k: int(bp.get(k, d)) for k, d in (('lIns', 91440), ('tIns', 45720), ('rIns', 91440), ('bIns', 45720))}
            body['ins'] = [ins['tIns'] / self.H * 100, ins['rIns'] / self.W * 100, ins['bIns'] / self.H * 100, ins['lIns'] / self.W * 100]
            body['wrap'] = bp.get('wrap', 'square') != 'none'
            fa = q(bp, './a:normAutofit')
            if fa is not None and fa.get('fontScale'): scale *= int(fa.get('fontScale')) / 100000
            if bp.get('vert') in ('eaVert', 'vert', 'wordArtVert'): body['vert'] = 1
        paras = []
        any_text = False
        for p_ in txBody.findall(A + 'p'):
            pp = q(p_, './a:pPr'); para = {'runs': []}
            if pp is not None:
                if pp.get('algn'): para['al'] = pp.get('algn')
                ls = q(pp, './a:lnSpc/a:spcPct')
                if ls is not None: para['lh'] = int(ls.get('val')) / 100000
            end = q(p_, './a:endParaRPr')
            for r_ in p_:
                n = etree.QName(r_).localname
                if n == 'br': para['runs'].append({'t': '\n'}); continue
                if n not in ('r', 'fld'): continue
                t = ''.join(r_.xpath('./a:t/text()', namespaces=NS))
                if not t: continue
                any_text = any_text or bool(t.strip())
                rp = q(r_, './a:rPr'); run = {'t': t}
                if rp is not None:
                    if rp.get('sz'): run['sz'] = round(int(rp.get('sz')) / 100 * scale, 2)
                    if rp.get('b') == '1': run['b'] = 1
                    if rp.get('i') == '1': run['i'] = 1
                    if rp.get('u') and rp.get('u') != 'none': run['u'] = 1
                    if rp.get('baseline'): run['bl'] = int(rp.get('baseline')) / 1000
                    col = self.color(q(rp, './a:solidFill'))
                    if col: run['c'] = col
                    f = q(rp, './a:ea') if re.search(r'[　-鿿＀-￯]', t) else q(rp, './a:latin')
                    if f is None: f = q(rp, './a:latin') or q(rp, './a:ea')
                    if f is not None and f.get('typeface') and not f.get('typeface').startswith('+'): run['f'] = f.get('typeface')
                para['runs'].append(run)
            if not para['runs'] and end is not None and end.get('sz'):
                para['esz'] = round(int(end.get('sz')) / 100 * scale, 2)
            paras.append(para)
        if not any_text: return None
        body['p'] = paras
        return body

    # ---------- hình khối ----------
    def fill(self, spPr, slide, w_px):
        if spPr is None: return None
        if q(spPr, './a:noFill') is not None: return None
        sf = q(spPr, './a:solidFill')
        if sf is not None: return {'c': self.color(sf)}
        gf = q(spPr, './a:gradFill')
        if gf is not None:
            stops = []
            for gs in gf.xpath('./a:gsLst/a:gs', namespaces=NS):
                stops.append('%s %.0f%%' % (self.color(gs), int(gs.get('pos', '0')) / 1000))
            lin = q(gf, './a:lin'); ang = int(lin.get('ang', '0')) / 60000 if lin is not None else 90
            return {'g': 'linear-gradient(%.0fdeg,%s)' % (ang + 90, ','.join(stops))}
        bf = q(spPr, './a:blipFill')
        if bf is not None:
            blip = q(bf, './a:blip')
            rid = blip.get(R + 'embed') if blip is not None else None
            if rid and rid in slide.part.rels:
                return {'img': self.save_part(slide.part.rels[rid].target_part, 'img', w_px)}
        return None

    def line(self, spPr, style):
        ln = q(spPr, './a:ln') if spPr is not None else None
        if ln is not None and q(ln, './a:noFill') is not None: return None
        col = self.color(q(ln, './a:solidFill')) if ln is not None else None
        if col is None and style is not None:
            lr = q(style, './a:lnRef')
            if lr is not None and int(lr.get('idx', '0')) > 0 and (ln is None or q(ln, './a:solidFill') is None):
                col = self.color(lr)
        if col is None: return None
        w = int(ln.get('w', '12700')) if ln is not None else 12700
        dash = q(ln, './a:prstDash') if ln is not None else None
        return {'c': col, 'w': w / self.H * 100, 'd': (dash.get('val') if dash is not None and dash.get('val') != 'solid' else None)}

    def walk(self, tree, slide, tf):
        """tf: hàm đổi toạ độ con → toạ độ slide (EMU)."""
        out = []
        for el in tree:
            n = etree.QName(el).localname
            if n == 'grpSp':
                x = q(el, './p:grpSpPr/a:xfrm')
                if x is None: continue
                off = q(x, './a:off'); ext = q(x, './a:ext'); co = q(x, './a:chOff'); ce = q(x, './a:chExt')
                ox, oy, ex, ey = int(off.get('x')), int(off.get('y')), int(ext.get('cx')), int(ext.get('cy'))
                cx, cy, cex, cey = int(co.get('x')), int(co.get('y')), int(ce.get('cx')) or 1, int(ce.get('cy')) or 1
                def sub(x0, y0, w0, h0, tf=tf, ox=ox, oy=oy, ex=ex, ey=ey, cx=cx, cy=cy, cex=cex, cey=cey):
                    return tf(ox + (x0 - cx) * ex / cex, oy + (y0 - cy) * ey / cey, w0 * ex / cex, h0 * ey / cey)
                out.extend(self.walk(el, slide, sub))
            elif n in ('sp', 'pic', 'cxnSp'):
                e = self.shape(el, n, slide, tf)
                if e: out.append(e)
            elif n == 'graphicFrame':
                e = self.table(el, slide, tf)
                if e: out.append(e)
        return out

    def shape(self, el, kind, slide, tf):
        nv = q(el, './/p:cNvPr')
        sid = nv.get('id'); name = nv.get('name', '')
        if nv.get('hidden') == '1': return None
        spPr = q(el, './p:spPr')
        x = q(spPr, './a:xfrm') if spPr is not None else None
        ph = q(el, './/p:nvPr/p:ph')
        if x is None:
            if ph is None: return None
            # vị trí kế thừa từ bố cục: dùng python-pptx
            shp = next((s for s in slide.shapes if str(s.shape_id) == sid), None)
            if shp is None or shp.left is None: return None
            X, Y, Wd, Ht = shp.left, shp.top, shp.width, shp.height
            rot = 0; fh = fv = False
        else:
            off = q(x, './a:off'); ext = q(x, './a:ext')
            X, Y, Wd, Ht = int(off.get('x')), int(off.get('y')), int(ext.get('cx')), int(ext.get('cy'))
            rot = int(x.get('rot', '0')) / 60000; fh = x.get('flipH') == '1'; fv = x.get('flipV') == '1'
        X, Y, Wd, Ht = tf(X, Y, Wd, Ht)
        e = {'id': sid, 'n': name, 'x': round(X / self.W * 100, 3), 'y': round(Y / self.H * 100, 3),
             'w': round(Wd / self.W * 100, 3), 'h': round(Ht / self.H * 100, 3)}
        if rot: e['rot'] = round(rot, 2)
        if fh: e['fh'] = 1
        if fv: e['fv'] = 1
        w_px = Wd / self.W * 1920
        style = q(el, './p:style')
        if kind == 'pic':
            blip = q(el, './p:blipFill/a:blip')
            rid = blip.get(R + 'embed') if blip is not None else None
            if rid and rid in slide.part.rels:
                part = slide.part.rels[rid].target_part
                e['img'] = self.save_part(part, 'img', w_px)
                sr = q(el, './p:blipFill/a:srcRect')
                if sr is not None:
                    e['crop'] = [int(sr.get(k, '0')) / 100000 for k in ('l', 't', 'r', 'b')]
            # âm thanh / video gắn vào hình
            for m in el.iter():
                if not isinstance(m.tag, str): continue
                ln = etree.QName(m).localname
                if ln in ('audioFile', 'videoFile', 'media'):
                    for att in (R + 'link', R + 'embed'):
                        rr = m.get(att)
                        if rr and rr in slide.part.rels and not slide.part.rels[rr].is_external:
                            pn = str(slide.part.rels[rr].target_part.partname).lower()
                            url = self.save_part(slide.part.rels[rr].target_part, 'media')
                            if pn.endswith(('.mp4', '.m4v', '.mov', '.wmv')) or ln == 'videoFile': e['video'] = url
                            else: e['audio'] = url
            if not e.get('img') and not e.get('audio') and not e.get('video'): return None
            ln_ = self.line(spPr, style)
            if ln_: e['ln'] = ln_
        else:
            geom = q(spPr, './a:prstGeom') if spPr is not None else None
            g = geom.get('prst') if geom is not None else ('line' if kind == 'cxnSp' else 'rect')
            e['g'] = g
            if g == 'roundRect':
                gd = q(geom, './a:avLst/a:gd')
                adj = int(re.sub(r'\D', '', gd.get('fmla'))) / 100000 if gd is not None else 0.16667
                e['rad'] = adj
            fl = self.fill(spPr, slide, w_px)
            if fl is None and style is not None and q(spPr, './a:noFill') is None and kind == 'sp':
                fr = q(style, './a:fillRef')
                if fr is not None and int(fr.get('idx', '0')) > 0: fl = {'c': self.color(fr)}
            if fl: e['fill'] = fl
            ln_ = self.line(spPr, style)
            if ln_: e['ln'] = ln_
            tx = q(el, './p:txBody')
            t = self.text(tx)
            if t:
                if style is not None and q(style, './a:fontRef') is not None:
                    fc = self.color(q(style, './a:fontRef'))
                    if fc: t['dc'] = fc
                e['tx'] = t
            if ph is not None and not t and not fl: return None
            if not t and not fl and not ln_:
                # hình trong suốt: vẫn giữ nếu là nút bấm (trigger) — quyết định sau
                e['ghost'] = 1
        hl = q(el, './/p:cNvPr/a:hlinkClick')
        if hl is not None:
            act = hl.get('action', '')
            rid = hl.get(R + 'id')
            if 'hlinksldjump' in act and rid and rid in slide.part.rels:
                tgt = slide.part.rels[rid].target_part
                for i, s in enumerate(self.prs.slides):
                    if s.part is tgt: e['jump'] = i; break
            elif 'nextslide' in act: e['jump'] = 'next'
            elif 'previousslide' in act: e['jump'] = 'prev'
            elif rid and rid in slide.part.rels and slide.part.rels[rid].is_external:
                url = slide.part.rels[rid].target_ref
                if url.startswith('https://'): e['href'] = url
        return e

    def table(self, el, slide, tf):
        tbl = q(el, './/a:tbl')
        x = q(el, './p:xfrm')
        if tbl is None or x is None: return None
        nv = q(el, './/p:cNvPr')
        off = q(x, './a:off'); ext = q(x, './a:ext')
        X, Y, Wd, Ht = tf(int(off.get('x')), int(off.get('y')), int(ext.get('cx')), int(ext.get('cy')))
        cols = [int(g.get('w')) for g in tbl.xpath('./a:tblGrid/a:gridCol', namespaces=NS)]
        tw = sum(cols) or 1
        rows = []
        for tr in tbl.xpath('./a:tr', namespaces=NS):
            cells = []
            for tc in tr.xpath('./a:tc', namespaces=NS):
                if tc.get('hMerge') == '1' or tc.get('vMerge') == '1': cells.append(None); continue
                c = {}
                t = self.text(q(tc, './a:txBody'))
                tcp = q(tc, './a:tcPr')
                if t: c['tx'] = t
                if tcp is not None:
                    if tcp.get('anchor'): c['an'] = tcp.get('anchor')
                    f = self.color(q(tcp, './a:solidFill'))
                    if f: c['f'] = f
                    bd = {}
                    for side in ('lnL', 'lnR', 'lnT', 'lnB'):
                        l = q(tcp, './a:' + side)
                        if l is not None and q(l, './a:noFill') is None:
                            col = self.color(q(l, './a:solidFill'))
                            if col: bd[side[2]] = [col, int(l.get('w', '12700')) / self.H * 100]
                    if bd: c['bd'] = bd
                if tc.get('gridSpan'): c['cs'] = int(tc.get('gridSpan'))
                if tc.get('rowSpan'): c['rs'] = int(tc.get('rowSpan'))
                cells.append(c)
            rows.append({'h': int(tr.get('h', '0')), 'c': cells})
        th = sum(r['h'] for r in rows) or 1
        for r in rows: r['h'] = round(r['h'] / th * 100, 3)
        return {'id': nv.get('id'), 'n': nv.get('name', ''), 'x': round(X / self.W * 100, 3), 'y': round(Y / self.H * 100, 3),
                'w': round(Wd / self.W * 100, 3), 'h': round(Ht / self.H * 100, 3),
                'tbl': {'cols': [round(c / tw * 100, 3) for c in cols], 'rows': rows}}

    # ---------- hiệu ứng ----------
    def effects_in(self, node):
        out = []
        for ctn in node.iter(P + 'cTn'):
            pc = ctn.get('presetClass')
            if not pc: continue
            tgt = q(ctn, './/p:spTgt')
            if tgt is None: continue
            act = {'entr': 'show', 'exit': 'hide', 'mediacall': 'play'}.get(pc)
            if pc == 'mediacall':
                cmd = q(ctn, './/p:cmd')
                if cmd is not None and cmd.get('cmd', '').startswith(('pause', 'stop')): act = 'stop'
            if pc == 'emph': act = 'pulse'
            if pc == 'path': act = 'pulse'
            if act: out.append({'id': tgt.get('spid'), 'a': act})
        return out

    def timing(self, sl):
        t = q(sl, './p:timing')
        steps, triggers = [], {}
        if t is None: return steps, triggers
        main = q(t, './/p:cTn[@nodeType="mainSeq"]')
        if main is not None:
            lst = q(main, './p:childTnLst')
            for par in (lst if lst is not None else []):
                eff = self.effects_in(par)
                if eff: steps.append(eff)
        for seq in t.xpath('.//p:cTn[@nodeType="interactiveSeq"]', namespaces=NS):
            trg = q(seq, './p:stCondLst/p:cond/p:tgtEl/p:spTgt')
            if trg is None: continue
            eff = self.effects_in(q(seq, './p:childTnLst'))
            if eff: triggers.setdefault(trg.get('spid'), []).extend(eff)
        return steps, triggers

    def background(self, sl, slide):
        bg = q(sl, './p:cSld/p:bg/p:bgPr')
        if bg is None: return None
        return self.fill(bg, slide, 1920)

    def run(self):
        slides = []
        for i, slide in enumerate(self.prs.slides):
            sl = etree.fromstring(etree.tostring(slide._element))
            tree = q(sl, './p:cSld/p:spTree')
            els = self.walk(tree, slide, lambda x, y, w, h: (x, y, w, h))
            steps, triggers = self.timing(sl)
            # trạng thái ban đầu: hình có hiệu ứng xuất hiện ở lần đầu tiên thì ẩn
            first = {}
            for st in steps:
                for ef in st: first.setdefault(ef['id'], ef['a'])
            for eff in triggers.values():
                for ef in eff: first.setdefault(ef['id'], ef['a'])
            ids = {e['id'] for e in els}
            for e in els:
                if first.get(e['id']) == 'show': e['hid'] = 1
                if e['id'] in triggers: e['trg'] = 1
            # bỏ hình trong suốt không có vai trò
            els = [e for e in els if not (e.get('ghost') and not e.get('trg') and 'jump' not in e and 'href' not in e)]
            steps = [[ef for ef in st if ef['id'] in ids] for st in steps]
            steps = [st for st in steps if st]
            triggers = {k: [ef for ef in v if ef['id'] in ids] for k, v in triggers.items() if k in ids}
            s = {'els': els}
            bg = self.background(sl, slide)
            if bg: s['bg'] = bg
            if steps: s['steps'] = steps
            if triggers: s['trg'] = triggers
            notes = None
            if slide.has_notes_slide:
                nt = slide.notes_slide.notes_text_frame.text.strip() if slide.notes_slide.notes_text_frame else ''
                if nt: s['notes'] = nt
            slides.append(s)
        return {'ratio': self.W / self.H, 'slides': slides}


if __name__ == '__main__':
    src, outdir, key = sys.argv[1], sys.argv[2], sys.argv[3]
    c = Conv(src, outdir, key)
    data = c.run()
    fn = os.path.join(outdir, 'slides-%s.json' % key)
    json.dump(data, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    tot = sum(len(s['els']) for s in data['slides'])
    print('%d slide, %d hình khối, %d bước click → %s' % (len(data['slides']), tot, sum(len(s.get('steps', [])) for s in data['slides']), fn))
