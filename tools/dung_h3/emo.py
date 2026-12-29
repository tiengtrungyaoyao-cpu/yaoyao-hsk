import json,re,sys
i=json.load(open('/tmp/fe/package/icons.json')); k=set(i['icons'])|set(i.get('aliases',{}))
for f in sys.argv[1:]:
    for m in re.findall(r"\('E', '([^']+)'",open(f).read()):
        for x in m.split('+'):
            if x not in k: print('thiếu',x,[y for y in k if x.split('-')[0] in y][:8])
