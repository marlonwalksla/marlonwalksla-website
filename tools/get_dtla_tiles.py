# Map data for build_dtla_print.py (Overture, credit OpenStreetMap). For the building outlines run it again with (('buildings',14),) as the list and bld.pkl as the output.
import requests,json,math,sys,collections
from pmtiles.reader import Reader
import mapbox_vector_tile as m, gzip, pickle
B='https://overturemaps-extras-us-west-2.s3.amazonaws.com/tiles/2026-12-16.0/'
out={}
s=requests.Session()
for f,z in (('transportation',14),('base',13)):
    def g(o,l,f=f):
        r=s.get(B+f+'.pmtiles',headers={'Range':f'bytes={o}-{o+l-1}'},timeout=60);r.raise_for_status();return r.content
    R=Reader(g);h=R.header();print(f,h['min_zoom'],h['max_zoom'])
    n=2**z
    X=lambda lo:int((lo+180)/360*n);Y=lambda la:int((1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n)
    for x in range(X(-118.262),X(-118.228)+1):
        for y in range(Y(34.068),Y(34.040)+1):
            d=R.get(z,x,y)
            if not d: continue
            if d[:2]==b'\x1f\x8b': d=gzip.decompress(d)
            t=m.decode(d,default_options={'y_coord_down':True})
            for ln,L in t.items():
                out.setdefault((f,ln),[]).append((z,x,y,L['extent'],L['features']))
pickle.dump(out,open('/tmp/dt/tiles.pkl','wb'))
for k,v in out.items():
    fs=[q for t in v for q in t[4]];print(k,len(fs),collections.Counter(str(q['properties'].get('class') or q['properties'].get('subtype')) for q in fs).most_common(14))
