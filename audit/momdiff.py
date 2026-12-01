import plistlib,sys
def res(objs,o,stack=()):
    from plistlib import UID
    if isinstance(o,UID): return '<cycle %d>'%o.data if o.data in stack else res(objs,objs[o.data],stack+(o.data,))
    if isinstance(o,dict):
        if 'NS.keys' in o:
            return {str(res(objs,k,stack)):res(objs,v,stack) for k,v in zip(o['NS.keys'],o['NS.objects'])}
        if 'NS.objects' in o: return [res(objs,v,stack) for v in o['NS.objects']]
        return {k:res(objs,v,stack) for k,v in o.items() if k!='$class'}
    if isinstance(o,list): return [res(objs,v,stack) for v in o]
    return o
def load(p):
    d=plistlib.load(open(p,'rb')); return res(d['$objects'],d['$top']['root'])
def diff(a,b,path=''):
    if type(a)!=type(b): print(path,'TYPE',repr(a)[:100],repr(b)[:100]); return
    if isinstance(a,dict):
        for k in sorted(set(a)|set(b)):
            if k not in a: print(path+'/'+k,'only-linux',repr(b[k])[:150])
            elif k not in b: print(path+'/'+k,'only-apple',repr(a[k])[:150])
            else: diff(a[k],b[k],path+'/'+k)
    elif isinstance(a,list):
        if len(a)!=len(b): print(path,'LEN',len(a),len(b))
        for i,(x,y) in enumerate(zip(a,b)): diff(x,y,f'{path}[{i}]')
    elif a!=b: print(path,'apple=',repr(a)[:150],'linux=',repr(b)[:150])
if __name__=='__main__': diff(load(sys.argv[1]),load(sys.argv[2]))
