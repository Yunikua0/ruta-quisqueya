"""Genera index.html para GitHub Pages a partir del HTML del artefacto.
Uso: build.py <artefacto.html> <repo>"""
import sys,os,json,time
S=os.path.dirname(os.path.abspath(__file__))
src=open(sys.argv[1]).read().split('\n');repo=sys.argv[2]
head=open(os.path.join(S,'pages-head.html')).read().rstrip('\n').split('\n')
build=time.strftime('%Y%m%d%H%M%S',time.gmtime())
tail=open(os.path.join(S,'pages-tail.html')).read().replace('__BUILD__',build).rstrip('\n').split('\n')
i=next(k for k,l in enumerate(src) if l=='</style>')
body=src[i+1:]
while body and body[0]=='':body=body[1:]
while body and body[-1]=='':body.pop()
out=head+src[:i+1]+['</head>','<body>']+body+tail+['</body>','</html>','']
open(os.path.join(repo,'index.html'),'w').write('\n'.join(out))
open(os.path.join(repo,'version.json'),'w').write(json.dumps({'build':build})+'\n')
print(build)
