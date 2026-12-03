import re,sys
d='/home/claude/hiaura/project/'
src=open(d+'Main.dc.html').read()
parts={
 'MainMobile.dc.html':('aurais.me — мобильная, часть 1','#interview,#why,#prices,#examples,#faq,.fin,footer,.launcher{display:none!important}'),
 'MainMobile2.dc.html':('aurais.me — мобильная, часть 2','.hdr,#top,section.mq,#how,#formats,#examples,#faq,.fin,footer,.launcher{display:none!important}'),
 'MainMobile3.dc.html':('aurais.me — мобильная, часть 3','.hdr,#top,section.mq,#how,#formats,#interview,#why,#prices{display:none!important}'),
}
for f,(t,css) in parts.items():
    s=re.sub(r'<title>[^<]*</title>',f'<title>{t}</title>',src,count=1)
    s=s.replace('</style>',css+'\n</style>',1)
    h=int(sys.argv[1+list(parts).index(f)])
    s=re.sub(r'"\$preview":\{"width":\d+,"height":\d+\}',f'"$preview":{{"width":390,"height":{h}}}',s,count=1)
    open(d+f,'w').write(s)
