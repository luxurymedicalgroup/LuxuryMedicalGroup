import re,os,html,json
SITE="https://www.luxurymedicalgroup.com"
T=open('locations/boston/index.html',encoding='utf-8').read()
GOLD=re.search(r'<a data-booknow href="[^"]*" style="([^"]*)"',T).group(1)
H2='<h2 data-polished style="margin: 18px 0 0; font-family: Jost, system-ui, sans-serif; font-weight: 500; font-size: 31px; color: #F4EFE6">%s</h2>'
CARD='<li style="border: 1px solid rgba(232,214,170,0.14); background: #0E0E12; padding: 24px; display: flex; flex-direction: column; gap: 6px"><span style="color: #D6B06A; font-family: Jost, system-ui, sans-serif; font-size: 22px">%s</span><strong style="color: #F4EFE6; font-weight: 600">%s</strong><span style="font-size: 15px; color: #9C978E">%s</span></li>'
PILL='<a href="%s" style="border: 1px solid rgba(232,214,170,0.28); border-radius: 999px; color: #D8D3C9; text-decoration: none; padding: 10px 18px; font-size: 14px">%s</a>'
FAQ='<details%s style="border-bottom: 1px solid rgba(232,214,170,0.14); padding: 16px 0"><summary style="font-weight: 500; color: #F4EFE6">%s</summary><p style="margin: 10px 0 0">%s</p></details>'
CITIES=[("london","London","London and the Home Counties","Greater London"),("manchester","Manchester","Greater Manchester","Greater Manchester"),("birmingham","Birmingham","the West Midlands","the West Midlands"),("edinburgh","Edinburgh","Edinburgh and the Lothians","Scotland"),("glasgow","Glasgow","Glasgow and the Clyde Valley","Scotland"),("liverpool","Liverpool","Merseyside","Merseyside"),("leeds","Leeds","West Yorkshire","West Yorkshire"),("bristol","Bristol","Bristol and the South West","the South West"),("sheffield","Sheffield","South Yorkshire","South Yorkshire"),("newcastle","Newcastle","Tyne and Wear","the North East"),("cardiff","Cardiff","Cardiff and South Wales","Wales"),("nottingham","Nottingham","Nottinghamshire","the East Midlands"),("leicester","Leicester","Leicestershire","the East Midlands"),("brighton","Brighton","Brighton and Hove and Sussex","the South East"),("aberdeen","Aberdeen","Aberdeen and Aberdeenshire","Scotland")]
OFFER="We offer reta in Great Britain. We do not offer semaglutide or tirzepatide in Great Britain."
def fix(s,depth):
    if depth==3:
        for a in ('href="../../','src="../../','data-base="../../','href=\'../../'):
            s=s.replace(a,a.replace('../../','../../../'))
    return s
def build(path,depth,title,desc,h1,eyebrow,crumb,body,faqs,ld_name):
    s=T
    url="%s/locations/%s/"%(SITE,path)
    e=html.escape
    s=re.sub(r'<title>.*?</title>','<title>%s</title>'%e(title),s,1,re.S)
    s=re.sub(r'(<meta name="description" content=")[^"]*','\\g<1>'+e(desc),s,1)
    s=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>'+e(title),s,1)
    s=re.sub(r'(<meta property="og:description" content=")[^"]*','\\g<1>'+e(desc),s,1)
    s=re.sub(r'(<link rel="canonical" href=")[^"]*','\\g<1>'+url,s,1)
    s=re.sub(r'(<meta property="og:url" content=")[^"]*','\\g<1>'+url,s,1)
    crumbs=[("Home",SITE+"/"),("Locations",SITE+"/locations/"),("United Kingdom",SITE+"/locations/uk/")]
    if depth==3: crumbs.append((crumb,url))
    ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":ld_name,"provider":{"@id":SITE+"/#org"},"areaServed":{"@type":"Country","name":"United Kingdom"},"availableChannel":{"@type":"ServiceChannel","name":"Telehealth"},"url":url},
     {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]},
     {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]}
    a=s.find('<script type="application/ld+json">');b=s.find('</script>',a)
    s=s[:a]+'<script type="application/ld+json">'+json.dumps(ld)+s[b:]
    m=s.find('<main id="main">');en=s.find('</main>')
    bc='<a href="../../" style="color: #9C978E; text-decoration: none">Home</a> / <a href="../../locations/" style="color: #9C978E; text-decoration: none">Locations</a> / '
    if depth==3: bc+='<a href="../" style="color: #9C978E; text-decoration: none">United Kingdom</a> / '+crumb
    else: bc+='United Kingdom'
    hero=('<main id="main">\n<section data-fx style="max-width: 1000px; margin: 0 auto; padding: 72px 32px 40px; display: flex; flex-direction: column; gap: 20px">\n'
     '<nav aria-label="Breadcrumb" style="font-size: 13px; color: #8E8A82">%s</nav>\n<span style="color: #D6B06A; font-size: 12px; letter-spacing: 0.24em; text-transform: uppercase">%s</span>\n'
     '<h1 style="margin: 0; font-family: Jost, system-ui, sans-serif; font-weight: 500; font-size: 47px; line-height: 1.12; text-transform: uppercase; letter-spacing: 0.04em">%s</h1><div><a data-booknow href="../../booking.html" style="%s">Book now</a></div>\n%s\n</section>\n'
     '<section style="max-width: 1000px; margin: 0 auto; padding: 24px 32px 56px; display: flex; flex-direction: column; gap: 18px; font-size: 17px; color: #D8D3C9">\n')%(bc,e(eyebrow),e(h1),GOLD,body[0])
    steps=''.join(CARD%x for x in [("01","Free consultation","A private call about your goals and health history."),("02","Clinical assessment","Our team reviews your intake and talks through your options with you."),("03","Delivery","Where an order is appropriate, it is shipped in temperature-controlled packaging."),("04","Ongoing check-ins","Your care coordinator checks in regularly. We reply in 1 hour or less, 8 AM to 11 PM Mountain time, daily.")])
    faqh=''.join(FAQ%(' open' if i==0 else '',e(q),e(a)) for i,(q,a) in enumerate(faqs))
    pills=''.join(PILL%(u,n) for u,n in body[1])
    main=hero+body[2]+H2%'How care works'+'\n<ol style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px">\n'+steps+'\n</ol>\n'+H2%'Prices'+'\n<p style="margin: 0">Book a free consultation and our team will walk you through your options.</p>\n'+H2%'Frequently asked questions'+'\n'+faqh+'\n<div style="display: flex; flex-wrap: wrap; gap: 10px">'+pills+'</div>\n<div style="margin-top: 8px"><a href="../../booking.html" style="%s">Book now</a></div>\n</section>\n'%GOLD
    s=s[:m]+main+s[en:]
    s=fix(s,depth)
    d='locations/'+path
    os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w',encoding='utf-8').write(s)
P=lambda t:'<p style="margin: 0">%s</p>'%t
FAQ_COMMON=lambda place:[("Do you offer reta in %s?"%place,"Yes. We offer reta in Great Britain. We do not offer semaglutide or tirzepatide in Great Britain."),
 ("Do you have a clinic I can visit in %s?"%place,"No. We are a Denver, Colorado based telehealth practice, so consultations, check-ins and support happen by video, phone and text."),
 ("How do I get started?","Book a free consultation. Our team will explain next steps and your options.")]
# hub
cityPills=[("%s/"%c[0],c[1]) for c in CITIES]
hubbody=(P("Luxury Medical Group provides telehealth wellness care to clients across Great Britain. %s Every client starts with a free consultation, with a care coordinator checking in along the way."%OFFER),
 cityPills,
 H2%'Reta in Great Britain'+P("We offer reta in Great Britain. We do not offer semaglutide or tirzepatide in Great Britain.")+H2%'Where we serve'+P("Care is by telehealth, so we serve England, Scotland and Wales, including London, Manchester, Birmingham, Edinburgh, Glasgow, Liverpool, Leeds, Bristol, Sheffield, Newcastle, Cardiff, Nottingham, Leicester, Brighton and Aberdeen."))
build('uk',2,"Telehealth Wellness Care in Great Britain | Luxury Medical Group","Luxury Medical Group offers reta in Great Britain by telehealth. Free consultation. We do not offer semaglutide or tirzepatide in Great Britain.","Telehealth wellness care in Great Britain","Great Britain · Telehealth","United Kingdom",hubbody,FAQ_COMMON("Great Britain"),"Telehealth wellness care in Great Britain")
for slug,name,area,region in CITIES:
    others=[("../%s/"%c[0],c[1]) for c in CITIES if c[0]!=slug]
    body=(P("Luxury Medical Group offers telehealth wellness care in %s, %s. %s Visits happen by video or phone from home, with no clinic to travel to."%(name,area,OFFER)),
      [("../","Great Britain hub")]+others,
      H2%('Reta in %s'%name)+P("We offer reta in Great Britain, including %s. We do not offer semaglutide or tirzepatide in Great Britain."%name)+H2%('Care by telehealth in %s'%name)+P("Whether you are in %s or elsewhere in %s, your consultation, check-ins and support all happen remotely, so care fits around work and family."%(name,region)))
    build('uk/'+slug,3,"Telehealth Wellness Care in %s | Luxury Medical Group"%name,"Luxury Medical Group offers reta in %s and across Great Britain by telehealth. Free consultation. No semaglutide or tirzepatide."%name,"Telehealth wellness care in %s"%name,"%s · Telehealth"%name,name,body,FAQ_COMMON(name),"Telehealth wellness care in %s, %s"%(name,area))
print('ok')
# strip quiz/pricing script (US prices) from UK pages
import glob
for f in glob.glob('locations/uk/**/index.html',recursive=True):
    s=open(f,encoding='utf-8').read()
    for m in list(re.finditer(r'<script>(?:(?!</script>).)*?Suggested membership.*?</script>',s,re.S)):
        s=s.replace(m.group(0),'')
    open(f,'w',encoding='utf-8').write(s)
