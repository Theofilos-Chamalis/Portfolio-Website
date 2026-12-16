# Builds index.html and evo-ptt.html from src/. Run from the repo root: python3 src/build.py
import json,math,re,html
R='https://www.cs.uoi.gr/~thchama/'
rd=lambda p:open('src/'+p,encoding='utf8').read()
css=re.sub(r'\n+','',rd('site.css'))
# px in the source becomes rem, so the whole page scales with html{font-size}. Hairlines and media queries stay in px.
css=re.sub(r'(@media\([^)]*\))|(?<![\w.])(\d*\.?\d+)px',lambda m:m[1] or (m[0] if float(m[2])<4 or float(m[2])>900 and float(m[2])!=1200 else f'{float(m[2])/16:.5g}rem'.replace('0.','.',1) if float(m[2])<16 else f'{float(m[2])/16:.5g}rem'),css)
J=[('Newcode','https://newcode.ai/','Oct 2026 to present','Senior Full Stack AI Developer · Oslo, remote','I work across Nova and Aurora, which lawyers use to analyse documents and automate their work. I built Scheduled from end to end, along with integrations that file AI results into law firms&rsquo; document management systems, and shipped its worker to staging, production and customer environments.','','','Python, FastAPI, LangGraph, PostgreSQL, Next.js, Kubernetes, ArgoCD, Helm'),
('Evolvium Solutions (EVO PTT)','https://evolvium.evoptt.com/','Oct 2016 to present','Founder &amp; CTO · Sofia, remote','I bootstrapped the company and built EVO PTT from the first line of code into a profitable product. Since 2023 a team runs daily operations, while I lead the architecture and keep building the platform.','150+','companies on private servers','Node.js, TypeScript, Vue, Next.js, MongoDB, Docker, Android'),
('Vee, AI for Good','https://vee.com/','Sep 2024 to Sep 2026','Team Lead, Senior Full Stack Developer · New York, remote','Promoted to team lead after four months, I led 3 developers on Donna, an AI agent for nonprofits, and designed its core architecture of event-driven microservices. I also built and extended Maggie, the AI agent that runs nonprofits&rsquo; social media.','','','Next.js, Node.js, NestJS, GraphQL, Google Cloud (GKE), ArgoCD, Terraform'),
('EF Education First','https://www.ef.com/','Apr 2023 to Sep 2024','Senior Full Stack Developer · Zurich, remote','Web applications for more than 500,000 users. On the rebranded Destination Pages we cut load times by 32%, made page builds 4 times faster and took about 0.5 seconds off mean API latency.','32%','faster page loads','Next.js, TypeScript, Tailwind CSS, Node.js, AWS, Terraform, Storyblok'),
('Crowdlinker','','Jun 2021 to Apr 2023','Senior Full Stack Developer · Toronto, remote','Web and mobile apps for MLSE (engagement up about 20%), Yumba (restaurant orders up about 16%) and Omstars (retention up about 25%), from the frontend to the microservices behind it.','+25%','user retention for Omstars','Next.js, React Native, TypeScript, Node.js, AWS Serverless'),
('VieConnect','','Apr 2017 to Jun 2021','Founding Full Stack Engineer, Team Lead · Toulouse, hybrid','I led development of SECCO, a connected care platform: web app, mobile app, event-driven backend and a metrics collector on small devices in each home. Team lead from June 2018, I hired and managed 8 developers and ran CI/CD and IT.','80+','nursing homes in France','React, React Native, Node.js, AWS Lambda, Raspberry Pi')]
O=[('Greek Army','','Dec 2015 to Aug 2016','IT Administrator','During military service I looked after the computers, servers and network of the Klisaris camp in Serres.','',''),
('University of Ioannina','','Dec 2013 to Dec 2015','Graduate Teaching Assistant','Computational Mathematics (2013 to 2014) and Probability &amp; Statistics (2014 to 2015), in the Computer Science and Engineering Department.','',''),
('Terracom Informatics','','Nov 2014 to Mar 2015','Android &amp; Web Developer · Ioannina','I built QR-PTT, a push-to-talk Android app for guards and lone workers, and worked on the QR-PTT and QR-Patrol websites.','',''),
('Zosimea Public Historical Library','','Feb 2014 to Jun 2014','IT and Security Specialist, volunteer','Network security for the library&rsquo;s computers and tablets, plus daily IT support.','','')]
def job(j):
    n,u,w,r,t,b,c,*k=j; n=f'<a href="{u}">{n}</a>' if u else n
    return f'<li><span class="when">{w}</span><div><h3>{n}</h3><p class="role">{r}</p><p>{t}</p>'+(f'<p class="st">Built with {k[0]}</p>' if k else '')+'</div>'+(f'<div class="num"><div class="big">{b}</div><span>{c}</span></div>' if b else '')+'</li>'
W=[('vee-maggie-ai-agent','Maggie, for Vee','https://vee.com/','AI agent that writes and manages social media for nonprofits.',428),
('vee-grant-ai-agent','Grant, for Vee','https://vee.com/','AI agent that finds and writes grant applications.',428),
('ef-education-first','EF Destination Pages','https://www.ef.com/','Rebranded destination pages for many markets, rebuilt for speed.',428),
('yumba-meal-delivery','Yumba','https://www.yumba.ca/','Chef-cooked meal delivery in Toronto, built with Next.js, Node.js and AWS.',428),
('omstars-yoga-app','Omstars','https://apps.apple.com/us/app/omstars-yoga-school/id1514488600','Yoga and meditation app built with React Native, with subscriptions and single purchases.',428),
('secco-vieconnect','SECCO, for VieConnect','','Daily routines, alerts and vital signs from worn sensors, for nurses in French nursing homes.',428),
('dropshop-gumball-3000','Dropshop for Gumball 3000','','White-label NFT marketplace for MLSE, used by Gumball 3000 for its May 2022 launch.',428),
('find-phone-country','Find Phone Country','https://play.google.com/store/apps/details?id=com.theofilos.chamalis.findphonecountry','My free, ad-free Android app that tells you where a number is from.',428)]
def work(w):
    f,n,u,t,h=w; a=f'<a href="{u}">{n}</a>' if u else n
    return f'<li><img src="img/{f}-400.webp" srcset="img/{f}-400.webp 400w,img/{f}-760.webp 760w" sizes="(max-width:460px) 92vw,(max-width:1000px) 45vw,(max-width:1440px) 282px,16vw" width="760" height="{h}" loading="lazy" alt="Screenshot of {n}"><h3>{a}</h3><p>{t}</p></li>'
G='https://github.com/Theofilos-Chamalis/'
S=[('mongodb-slim','mongodb-slim','A drop-in MongoDB image, less than half the size of the official one. Pulled more than 8,900 times from Docker Hub.'),
('jvm-upgrade','jvm-upgrade','Finds and applies library upgrades in Java, Kotlin and Android projects, with changelogs. Run npx jvm-upgrade.'),
('intel-ipu7-webcam-linux-bridge-fix','Intel IPU webcam bridge','Makes the webcams in recent Intel laptops work in Zoom, Teams and Discord on Linux.'),
('Find-Phone-Country','Find Phone Country','The source of my Android app that looks up the country and carrier of a number.'),
('EVO-PTT','EVO PTT for Android','The early open-source version of the app that became EVO PTT.')]
K=[('Languages','TypeScript, JavaScript, Python, Java, SQL, Bash'),('Frontend','React, Next.js, Vue, Tailwind CSS'),('Mobile','React Native, Ionic React, Android'),('Backend','Node.js, NestJS, FastAPI, GraphQL, REST'),('Databases','PostgreSQL, MongoDB, MySQL, DynamoDB, InfluxDB'),('Cloud','AWS, Google Cloud, Docker, Kubernetes, Terraform, ArgoCD, Helm'),('AI','LangGraph, LangChain, OpenAI, Anthropic, Gemini'),('Design','Figma, Photoshop, Illustrator')]
# hero drawing: voice waveform that becomes a network of products
bars=''
for i in range(44):
    x=6+i*14; e=.25+.75*math.sin(math.pi*min(1,(i+3)/46))**1.2; h=max(8,210*e*abs(math.sin(i*.83)*.6+math.sin(i*.37+1)*.4))
    if i>38: h*= (44-i)/6
    h=max(8,h); bars+=f'<rect class="b" x="{x}" y="{150-h/2:.0f}" width="7" height="{h:.0f}" rx="3.5" style="animation-delay:-{(i*37%24)/10}s"/>'
N=[(670,150,22,'EVO PTT'),(780,78,11,'SECCO'),(795,226,11,'Omstars'),(895,140,13,'EF'),(985,66,13,'Maggie'),(1005,226,15,'Donna'),(1095,130,19,'Nova'),(1175,222,14,'Aurora')]
E=[(0,1),(0,2),(0,3),(1,3),(2,3),(1,4),(3,4),(3,5),(2,5),(4,6),(5,6),(6,7),(5,7)]
wave='<svg class="wave" font-size="17" viewBox="0 0 1280 300" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A voice waveform turns into a network of products: EVO PTT, SECCO, Omstars, EF, Maggie, Donna, Nova and Aurora">'+bars+'<path d="M620 150H670'+''.join(f'M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}' for a,b in E)+'" stroke="#4a55c4" stroke-width="3" fill="none"/>'
for i,(x,y,r,l) in enumerate(N): wave+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#d92b27" if i==0 else "#14163a"}" stroke="{"#fff" if i==0 else "#8f9aff"}" stroke-width="4"/><text x="{x}" y="{y+r+24}">{l}</text>'
wave+='</svg>'
shot='<div class="shot"><img src="img/evo-ptt-dispatch-console-1012.webp" srcset="img/evo-ptt-dispatch-console-560.webp 560w,img/evo-ptt-dispatch-console-1012.webp 1012w" sizes="(max-width:720px) 85vw,(max-width:1440px) 520px,30vw" width="1012" height="689" LAZY alt="EVO PTT web dispatch console with live team, SOS alerts and event history"><img class="ph" src="img/evo-ptt-android-app-300.webp" width="300" height="541" LAZY alt="EVO PTT Android push-to-talk app while a user is talking"></div>'
foot='<footer><div class="in"><span>© 2026 Theofilos Chamalis</span><span><a href="evo-ptt.html">How I built EVO PTT</a><a href="https://evoptt.com/">EVO PTT push-to-talk</a><a href="https://evolvium.evoptt.com/">Evolvium Solutions</a></span></div></footer>'
org={"@type":"Organization","@id":"https://evolvium.evoptt.com/#organization","name":"Evolvium Solutions","legalName":"Evolvium Solutions Ltd","url":"https://evolvium.evoptt.com/","founder":{"@id":R+"#person"}}
me={"@type":"Person","@id":R+"#person","name":"Theofilos Chamalis","givenName":"Theofilos","familyName":"Chamalis","url":R,"image":R+"img/theofilos-chamalis.webp","jobTitle":"Senior Full Stack AI Developer","description":"Senior full stack AI developer at Newcode and founder of EVO PTT, a push-to-talk app for business teams.","email":"mailto:theofxam@gmail.com","telephone":"+306987689966","address":{"@type":"PostalAddress","addressLocality":"Thessaloniki","addressCountry":"GR"},"worksFor":[{"@type":"Organization","name":"Newcode","url":"https://newcode.ai/"},{"@id":"https://evolvium.evoptt.com/#organization"}],"alumniOf":{"@type":"CollegeOrUniversity","name":"University of Ioannina","url":"https://www.uoi.gr/"},"knowsLanguage":["el","en"],"knowsAbout":["AI agents","LangGraph","FastAPI","Push-to-talk over cellular","Real-time voice","TypeScript","React","Next.js","Node.js","NestJS","React Native","Python","Google Cloud","AWS","Kubernetes"],"sameAs":["https://www.linkedin.com/in/theofiloschamalis","https://github.com/Theofilos-Chamalis","https://stackoverflow.com/users/2787828/amadeusx","https://gitlab.com/theofxam","https://portfolio.evoptt.com/"]}
app={"@type":"SoftwareApplication","@id":"https://evoptt.com/#software","name":"EVO PTT","url":"https://evoptt.com/","applicationCategory":"CommunicationApplication","applicationSubCategory":"Push to Talk","operatingSystem":"Android, Web","description":"Push-to-talk app for business teams with GPS tracking, SOS alerts and a live web dispatch console.","author":{"@id":R+"#person"},"publisher":{"@id":"https://evolvium.evoptt.com/#organization"},"sameAs":["https://play.google.com/store/apps/details?id=com.theofilos.chamalis.evoptt","https://github.com/Theofilos-Chamalis/EVO-PTT","https://www.g2.com/products/evo-ptt/reviews"],"offers":{"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":"165","url":"https://evoptt.com/pricing"}}
site={"@type":"WebSite","@id":R+"#website","url":R,"name":"Theofilos Chamalis","inLanguage":"en","publisher":{"@id":R+"#person"}}
ld=lambda g:json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(',',':'))
home=ld([{"@type":"ProfilePage","@id":R+"#page","url":R,"name":"Theofilos Chamalis","isPartOf":{"@id":R+"#website"},"dateModified":"2026-12-16","mainEntity":{"@id":R+"#person"}},site,me,org,app])
P=R+'evo-ptt.html'
evo=ld([{"@type":"Article","@id":P+"#article","headline":"How I built EVO PTT, a push-to-talk app for business teams","url":P,"mainEntityOfPage":P,"image":R+"img/share-evo-ptt.jpg","datePublished":"2026-12-16","dateModified":"2026-12-16","inLanguage":"en","author":{"@id":R+"#person"},"publisher":{"@id":R+"#person"},"about":{"@id":"https://evoptt.com/#software"},"isPartOf":{"@id":R+"#website"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Theofilos Chamalis","item":R},{"@type":"ListItem","position":2,"name":"How I built EVO PTT","item":P}]},site,me,org,app])
lz='loading="lazy"'
V=dict(CSS=css,LD=home,LDEVO=evo,WAVE=wave,FOOT=foot,JOBS=''.join(map(job,J)),OLD=''.join(map(job,O)),WORK=''.join(map(work,W)),OSS=''.join(f'<li><a href="{G}{r}">{n}</a><p>{t}</p></li>' for r,n,t in S),SKILLS=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in K))
for f,l in (('index.html',lz),('evo-ptt.html','')):
    s=rd(f)
    s=s.replace('{{SHOT}}',shot.replace('LAZY',l))
    for k,v in V.items(): s=s.replace('{{'+k+'}}',v)
    assert '{{' not in s; open(f,'w',encoding='utf8').write(s); print(f,len(s.encode()))
