import os,json
BASE="https://ecomaura.github.io/fr-security-management"
NAME="F&R Security Management Pvt. Ltd."
SPRITE='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-wa" viewBox="0 0 24 24"><path d="M12.04 2a9.9 9.9 0 0 0-8.4 15.1L2 22l5-1.6A9.9 9.9 0 1 0 12.04 2Zm5.8 14c-.24.68-1.4 1.3-1.93 1.35-.5.05-1.12.07-1.8-.11a14 14 0 0 1-5.2-3.2c-1.8-1.7-2.9-3.6-3-3.8-.1-.2-.7-1-.7-2s.5-1.4.7-1.65c.2-.2.45-.26.6-.26h.43c.14 0 .33-.05.5.4l.7 1.7c.06.13.1.28 0 .45-.3.5-.6.6-.4.9.4.7 1 1.5 1.8 2.1.8.7 1.5.9 1.8 1.1.2.1.4.1.5-.1l.7-.9c.15-.2.3-.15.5-.1l1.6.8c.2.1.4.15.45.25.05.1.05.55-.2 1.2Z"/></symbol></svg>'''
ICO={'shield':'<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8 7.5 9.5 4.4-1.5 7.5-4.9 7.5-9.5V6L12 3Z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
'user':'<circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-3.8 3.6-5.6 7-5.6s6.2 1.8 7 5.6"/>',
'clock':'<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/>',
'hand':'<path d="M3 12h4l3 3h4a2 2 0 0 0 0-4h-3M7 12 11 8h5l5 4v3l-4 4H9l-2-2"/>'}
def ic(k):return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICO[k]}</svg>'
def wa(msg,label="WhatsApp Us",cls="btn ghost"):return f'<a class="{cls}" data-wa="{msg}" href="#"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.3-.15-1.263-.465-2.403-1.485-.888-.795-1.484-1.77-1.66-2.07-.174-.3-.019-.465.13-.615.136-.135.301-.345.451-.523.146-.181.194-.301.297-.496.1-.21.049-.375-.025-.524-.075-.15-.672-1.62-.922-2.206-.24-.584-.487-.51-.672-.51-.172-.015-.371-.015-.571-.015-.2 0-.523.074-.797.359-.273.3-1.045 1.02-1.045 2.475s1.07 2.865 1.219 3.075c.149.18 2.095 3.195 5.076 4.483.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.696.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>{label}</a>'
HOMEMSG="Hello, I would like to know more about F&R Security Management's security services."
S=[ # slug,name,short,img,pos,intro,requirements,scope,benefits,served,faqs,msg
("corporate-security","Corporate Security","Security support for corporate offices, business parks and office buildings.","lobby-visitor-check.jpg","center",
 "Corporate premises need security that is visible, courteous and consistent. Our personnel manage entry points, visitor flow and building rules so that employees and guests can focus on their work.",
 ["Controlled entry for staff, visitors and vendors","Reception and lobby presence","Parking and basement monitoring","Coordination with facility and admin teams"],
 ["Gate and lobby deployment","Visitor registration and ID checks","Access-control support","Patrol rounds and shift handover records","Incident reporting to your designated contact"],
 ["A professional first impression for visitors","Clear accountability on every shift","Deployment planned around your building layout","One point of coordination for your admin team"],
 ["Corporate and IT offices","Business parks","Multi-tenant office towers","Co-working spaces"],
 [("How are guards deployed to my office?","After understanding your premises and working hours, we propose a deployment plan covering posts, shifts and reporting. You review it before anything starts."),("Can you work with our existing access-control system?","Our personnel can support the entry procedures and systems already in place at your premises. We confirm the details during the assessment.")],
 "Hello, I am interested in corporate security services. Please share more information."),
("residential-security","Residential Security","Security management for societies, gated communities and apartment complexes.","residential-gate.jpg","center",
 "A residential society depends on trust. Residents expect courteous staff at the gate, careful handling of visitors and deliveries, and a calm response when something is not right.",
 ["Main gate and tower entrance control","Visitor and delivery verification","Night patrols and watch","Support for resident committees"],
 ["Gate guard deployment","Visitor and vehicle entry registers","Patrolling of common areas","Parking and boom-barrier support","Reporting to society management"],
 ["Residents feel looked after, not watched","Consistent staff at each post","Clear records the committee can review","Quick coordination with the society office"],
 ["Gated communities","Apartment complexes","Housing societies","Townships"],
 [("Do you work with resident welfare associations?","Yes. We plan deployment with the society committee and report to the person they nominate."),("Can guards manage visitor entries on an app?","Our personnel can follow the visitor-management process your society already uses. Please share it during the enquiry.")],
 "Hello, I would like to discuss security services for our residential society."),
("industrial-security","Industrial Security","Security for factories, manufacturing facilities and industrial premises.","guard-radio.jpg","75% center",
 "Industrial sites run around the clock, with trucks, contractors, materials and shifts moving through the gate. Security here is about control and records as much as presence.",
 ["Vehicle and material movement checks","Contractor and visitor control","Perimeter patrolling","Round-the-clock shift coverage"],
 ["Main gate and weighbridge-area deployment","Vehicle, driver and material registers","Patrol rounds with log books","Shift supervision and handover","Incident reporting"],
 ["Structured gate records that support your audits","Supervised shifts for continuity","Personnel briefed on site rules","Coordination with plant and admin teams"],
 ["Factories","Manufacturing plants","Industrial estates","Workshops and yards"],
 [("Can you cover 24-hour shifts?","Yes. We plan shift rosters so every post is covered, with handover records between shifts."),("Do guards keep vehicle and material records?","Guards can maintain the registers your site requires. We agree the format with you at the start.")],
 "Hello, I am looking for security services for an industrial facility."),
("commercial-security","Commercial Security","Security personnel for commercial buildings, retail spaces and business establishments.","commercial-tower.jpg","75% center",
 "Commercial properties welcome a constant flow of people. Our personnel keep entrances orderly, support tenants and shoppers, and handle the practical side of crowd and parking management.",
 ["Entrance and lobby presence","Tenant and visitor coordination","Parking and traffic support","Opening and closing routines"],
 ["Entry and exit point deployment","Visitor guidance and registers","Parking supervision","Patrols of common areas","Coordination with building management"],
 ["Orderly, welcoming entrances","Support for tenants and customers","Planned coverage for peak hours","Clear reporting to property management"],
 ["Commercial complexes","Shopping and retail spaces","Showrooms","Business establishments"],
 [("Can coverage change for peak hours?","Yes. Deployment can be planned around opening hours, weekends and busy periods."),("Do you serve single-shop premises?","We serve premises of different sizes. Tell us your requirement and we will advise on a suitable setup.")],
 "Hello, I am interested in commercial security services. Please share more information."),
("event-security","Event Security","Security support for corporate events, gatherings and organised functions.","hotel-lobby.jpg","center",
 "Events bring people together for a few hours, and security has to be ready before the first guest arrives. We plan personnel, entry flow and coordination with your organisers.",
 ["Guest entry and registration support","Crowd and queue guidance","Vehicle and parking control","Coordination with event organisers"],
 ["Pre-event site walkthrough","Entry point and guest-list support","Floor and venue presence","Briefing of personnel before the event","On-site coordination until close"],
 ["Smooth, orderly guest arrival","Personnel briefed for your event","One contact for organisers","Flexible numbers for different event sizes"],
 ["Corporate events","Conferences and launches","Private functions","Exhibitions and gatherings"],
 [("How early should we contact you?","As early as possible, so we can walk through the venue and plan numbers. Short-notice requests are reviewed case by case."),("Can you work with the venue's own staff?","Yes. We coordinate with venue management and your organisers.")],
 "Hello, I would like to discuss security for an upcoming event."),
("security-guard-services","Security Guard Services","Professional guards for organisations that need dependable on-site security.","supervisor-desk.jpg","center",
 "Sometimes what you need is simple: reliable, uniformed people at the right posts. We provide guards who are briefed on your premises, supervised on every shift and accountable for the post they hold.",
 ["Static guard posts","Reception and desk support","Night and weekend cover","Replacement cover for absent personnel"],
 ["Guard deployment as per your post list","Supervisor visits and shift checks","Duty registers and handover notes","Replacement arrangements","Regular coordination calls with your contact"],
 ["Uniformed, briefed personnel","Supervision beyond the guard post","Straightforward reporting","Scalable up or down with your needs"],
 ["Offices and institutions","Societies and campuses","Shops and warehouses","Any premises needing on-site guards"],
 [("How many guards do I need?","This depends on entry points, hours and premises size. We recommend a number after understanding your site."),("What if a guard is absent?","We arrange replacement cover and coordinate with your contact so the post is not left empty.")],
 "Hello, I am looking for security guard services. Please share more information.")]
IND=[("Corporate and IT Offices","lobby-visitor-check.jpg","Heavy daily footfall, visitor flow, and a need for discretion.","Trained front-of-house guards manage visitor registration and entry while keeping the lobby calm and professional."),
("Residential Communities","residential-gate.jpg","Resident trust, delivery volume and night-time safety.","Courteous gate staff, verified entries and regular patrols give residents consistent, visible support."),
("Industrial and Manufacturing","guard-radio.jpg","Vehicle movement, contractors and 24-hour operations.","Structured gate records, supervised shifts and perimeter rounds keep movement under control."),
("Warehousing and Logistics",None,"Frequent truck movement, loading schedules and material accountability.","Gate checks, vehicle logs and patrols help maintain a clear record of what enters and leaves."),
("Retail and Commercial","commercial-tower.jpg","Large public footfall, parking pressure and tenant coordination.","Personnel guide visitors, manage entrances and coordinate with property management."),
("Healthcare",None,"Anxious visitors, restricted areas and a need for sensitivity.","Calm, respectful personnel help manage visitor timings and keep sensitive areas accessible only to authorised people."),
("Educational Institutions",None,"Large campuses, student safety and controlled visitor access.","Gate control, visitor verification and campus rounds support a safe learning environment."),
("Hospitality","hotel-lobby.jpg","Guest experience comes first, with security kept discreet.","Well-presented guards provide a reassuring presence at entrances and lobbies without intruding on guests.")]
def sv_href(p,s):return f"{p}services/{s}/"
def head(p,title,desc,path,wamsg):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{BASE}/{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{BASE}/{path}"><meta property="og:image" content="{BASE}/assets/img/entrance-team.jpg">
<link rel="icon" href="{p}assets/img/logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="{p}assets/site.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Organization","name":NAME,"url":BASE,"logo":BASE+"/assets/img/logo.png","description":"Professional security management services."})}</script>
</head><body data-wa="{wamsg}">{SPRITE}<a class="skip" href="#main">Skip to content</a>'''
def header(p,cur):
    dd="".join(f'<li><a href="{sv_href(p,s[0])}">{s[1]}</a></li>' for s in S)
    L=lambda k,h,t:f'<a href="{p}{h}"{" class=on" if cur==k else ""}>{t}</a>'
    return f'''<header class="hd"><div class="wrap"><a class="brand" href="{p}" aria-label="F&R Security Management home"><img src="{p}assets/img/logo.png" alt="F&R Security Management logo"><span>F&amp;R Security Management<small>Pvt. Ltd.</small></span></a>
<button class="burger" aria-expanded="false" aria-controls="nav">Menu</button><nav class="main" id="nav" aria-label="Main">{L('home','','Home')}{L('about','about/','About Us')}
<div class="dd"><button aria-haspopup="true">Services</button><ul><li><a href="{p}services/">All services</a></li>{dd}</ul></div>{L('ind','industries/','Industries')}{L('car','careers/','Careers')}{L('con','contact/','Contact')}
<a class="btn sm" href="{p}contact/">Get a Quote</a></nav></div></header><main id="main">'''
def footer(p):
    sl="".join(f'<li><a href="{sv_href(p,s[0])}">{s[1]}</a></li>' for s in S)
    return f'''</main><footer class="ft"><div class="wrap"><div class="g"><div><img src="{p}assets/img/logo.png" alt="F&R Security Management logo"><p>F&amp;R Security Management Pvt. Ltd. provides dependable security management through professional personnel, structured operations and a disciplined approach to protecting people and property.</p></div>
<div><h3>Quick links</h3><ul><li><a href="{p}">Home</a></li><li><a href="{p}about/">About Us</a></li><li><a href="{p}industries/">Industries</a></li><li><a href="{p}careers/">Careers</a></li><li><a href="{p}contact/">Contact</a></li></ul></div>
<div><h3>Services</h3><ul>{sl}</ul></div>
<div><h3>Contact</h3><ul><li>Phone: <span data-fill="phone">+91 XXXXX XXXXX</span></li><li>WhatsApp: <a data-wa="{HOMEMSG}" href="#">Message us</a></li><li>Email: <span data-fill="email">info@your-domain.com</span></li><li>[Office address to be added]</li></ul></div></div>
<div class="bt"><span>&copy; 2026 F&amp;R Security Management Pvt. Ltd.</span><span><a href="{p}privacy-policy/">Privacy Policy</a> &nbsp;|&nbsp; <a href="{p}terms-and-conditions/">Terms and Conditions</a></span></div></div></footer><script src="{p}assets/site.js"></script></body></html>'''
def cta(h="Looking for a Reliable Security Partner?",t="Let's discuss your security requirements and develop a solution suited to your property and operations.",msg=HOMEMSG,p="",b1="Request a Consultation"):
    return f'<section class="cta"><div class="wrap"><div><h2>{h}</h2><p>{t}</p></div><div class="row"><a class="btn" href="{p}contact/">{b1}</a>{wa(msg)}</div></section>'.replace("</div></section>","</div></div></section>")
def write(path,html):
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True);open(path,"w").write(html)
def page(path,cur,title,desc,body,wamsg=HOMEMSG):
    depth=path.count("/");p="../"*depth
    write(path if path.endswith(".html") else path+"index.html",head(p,title,desc,path,wamsg)+header(p,cur)+body(p)+footer(p))
def lst(a):return '<ul class="lst">'+"".join(f"<li>{x}</li>" for x in a)+"</ul>"
I=lambda p,f,alt,pos="center":f'<img src="{p}assets/img/{f}" alt="{alt}" style="object-position:{pos}" loading="lazy">'
# HOME
def home(p):
    svc=""
    cls=["s1 img","s2","s3 img","s4","s5 img","s6"]
    imgs=[S[0],S[1],S[2],S[3],S[4],S[5]]
    for i,s in enumerate(imgs):
        k=cls[i];img=("img" in k)
        pic=I(p,s[3],s[1]+" personnel",s[4]) if img else ""
        svc+=f'<a class="{k}" href="{sv_href(p,s[0])}">{pic}<div><h3>{s[1]}</h3><p>{s[2]}</p><span class="link">View details</span></div></a>'
    ind="".join(f'<a href="{p}industries/">{n}</a>' for n in ["Corporate Offices","Residential Societies","Industrial Facilities","Warehouses and Logistics","Commercial Complexes","Educational Institutions","Hospitals and Healthcare Facilities","Retail and Hospitality"])
    st="".join(f"<li><h3>{t}</h3></li>" for t in ["Understand your requirements","Assess security needs","Plan deployment","Implement security operations","Maintain coordination and review"])
    return f'''<section class="hero"><div class="tx"><h1>Professional Security. Complete Peace of Mind.</h1><p>Reliable security management solutions designed to protect people, properties, and business operations.</p>
<div class="row"><a class="btn" href="{p}contact/">Request a Security Assessment</a><a class="btn ghost" href="{p}services/">Explore Our Services</a></div>{wa(HOMEMSG,"Chat on WhatsApp","link")}</div>
<div class="ph"><img src="{p}assets/img/entrance-team.jpg" alt="F&R security personnel at the entrance of a commercial building" fetchpriority="high"></div></section>
<div class="cred"><div class="wrap"><div>{ic('shield')}Professional Security Management</div><div>{ic('user')}Trained Security Personnel</div><div>{ic('clock')}Reliable Operations</div><div>{ic('hand')}Client-Focused Service</div></div></div>
<section class="sec"><div class="wrap split"><div class="stack"><h2>Security That Goes Beyond Presence.</h2><p>F&amp;R Security Management Pvt. Ltd. is committed to delivering dependable security management solutions through professional personnel, structured operations, and a disciplined approach to protecting people and property.</p><a class="btn dk" href="{p}about/">Know More About Us</a></div>{I(p,"guard-entrance.jpg","Security guard standing at a corporate building entrance")}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><h2>Security services for every kind of property.</h2><p>From a single gate to a multi-shift site, we plan the deployment around how your premises actually work.</p></div><div class="svc">{svc}</div></div></section>
<section class="sec dark"><div class="wrap why"><div><h2>A Security Partner You Can Depend On.</h2><p style="margin-top:20px">Good security is quiet, consistent and accountable. That is how we approach every post.</p><div style="margin-top:28px">{I(p,"guard-pair.jpg","Two security personnel standing outside an office building","center")}</div></div>
<ol><li><h3>Professional and disciplined personnel</h3><p>Uniformed, briefed and supervised on every shift.</p></li><li><h3>Structured security operations</h3><p>Defined posts, duty registers and handover routines.</p></li><li><h3>Client-specific security planning</h3><p>Deployment built around your premises, not a template.</p></li><li><h3>Focus on safety and accountability</h3><p>Clear reporting lines so you always know who is responsible.</p></li><li><h3>Reliable communication and coordination</h3><p>One point of contact for your team, with regular check-ins.</p></li></ol></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>Industries we serve</h2><a class="link" href="{p}industries/">See how we support each one</a></div><div class="ind">{ind}</div></div></section>
<section class="sec tight" style="padding-top:0"><div class="wrap"><h2 style="margin-bottom:36px">Our approach</h2><ol class="steps" style="padding:0">{st}</ol></div></section>
{cta(p=p)}'''
page("index.html","home","F&R Security Management Pvt. Ltd. | Security Management Company","Professional security management and security guard services for corporate offices, residential societies, industrial and commercial properties.",home)
# ABOUT
def about(p):
    vals="".join(f"<div><h3>{v}</h3></div>" for v in ["Integrity","Discipline","Accountability","Professionalism","Reliability","Respect"])
    return f'''<section class="phero wide"><div class="ph">{I(p,"entrance-team.jpg","Security team at a corporate building entrance","center")}</div><div class="tx"><h1>Committed to Safety. Built on Trust.</h1><p style="margin-top:18px;max-width:46ch;color:#dde2e8">Professional security management with a focus on discipline, reliability, and responsible service.</p></div></section>
<section class="sec"><div class="wrap split r"><div class="stack"><h2>Who we are</h2><p>F&amp;R Security Management Pvt. Ltd. provides security management services built on professionalism and operational discipline. We believe every environment has its own security needs, and that a good deployment starts with understanding the people, property and routines it has to protect.</p><p>Our work covers corporate offices, residential societies, industrial sites, commercial properties and events, with personnel who are briefed, supervised and accountable for their posts.</p></div>{I(p,"guard-clipboard.jpg","Security guard with a clipboard at a residential gate","center 20%")}</div></section>
<section class="mv"><div><h2>Mission</h2><p>To deliver dependable security management solutions through professional personnel, responsible operations, and a commitment to client safety.</p></div><div class="dark" style="background:var(--navy);color:#fff"><h2>Vision</h2><p>To become a trusted security management partner recognized for professionalism, reliability, and service excellence.</p></div></section>
<section class="sec char"><div class="wrap"><h2 style="margin-bottom:40px">Our values</h2><div class="vals">{vals}</div></div></section>
<section class="sec"><div class="wrap split"><div class="stack"><h2>Our commitment</h2><p>To our clients, a security operation that is planned around their premises and reported on clearly. To our personnel, fair expectations, proper briefing and respect for the work they do. To the places we protect, a calm, courteous and alert presence every day.</p><a class="btn dk" href="{p}contact/">Talk to Our Team</a></div>{I(p,"guard-radio.jpg","Security guard coordinating by radio at a site entrance","75% center")}</div></section>
{cta(p=p)}'''
page("about/","about","About Us | F&R Security Management Pvt. Ltd.","Learn about F&R Security Management: our mission, vision, values and commitment to professional, disciplined security services.",about)
# SERVICES
def services(p):
    rows="".join(f'<div class="svrow"><div class="pic">{I(p,s[3],s[1]+" personnel",s[4])}</div><div class="stack"><h2 style="font-size:2rem">{s[1]}</h2><p>{s[2]}</p>{lst(s[7][:3])}<div class="row"><a class="btn dk" href="{sv_href(p,s[0])}">Discuss Your Security Requirements</a>{wa(s[11],"WhatsApp","link")}</div></div></div>' for s in S)
    return f'''<section class="phero flip"><div class="ph">{I(p,"guard-entrance.jpg","Security guard at a building entrance","center")}</div><div class="tx"><h1>Security Solutions for Every Environment.</h1><p>Professional security services tailored to the requirements of commercial, residential, and industrial properties.</p></div></section>
<section class="sec tight"><div class="wrap">{rows}</div></section>{cta(p=p)}'''
page("services/","svc","Security Services | F&R Security Management","Corporate, residential, industrial, commercial, event and security guard services from F&R Security Management Pvt. Ltd.",services)
# SERVICE DETAIL pages: three different compositions
def make_detail(n,s):
    def det(p):
        faq="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in s[10])
        req=f'<div><h2 style="font-size:1.7rem;margin-bottom:18px">Typical security requirements</h2>{lst(s[6])}</div>'
        sc=f'<div><h2 style="font-size:1.7rem;margin-bottom:18px">Scope of service</h2>{lst(s[7])}</div>'
        ben=f'<section class="sec dark"><div class="wrap split"><div><h2>Key benefits</h2></div><div>{lst(s[8])}</div></div></section>'
        srv=f'<section class="sec"><div class="wrap split"><div><h2>Properties and industries served</h2></div><div>{lst(s[9])}</div></div></section>'
        rs=f'<section class="sec"><div class="wrap cols2">{req}{sc}</div></section>'
        btns=f'<div class="row"><a class="btn" href="{p}contact/">Discuss Your Security Requirements</a>{wa(s[11],"WhatsApp Consultation")}</div>'
        faqs=f'<section class="sec" style="padding-top:0"><div class="wrap split"><div><h2>Frequently asked questions</h2></div><div>{faq}</div></div></section>'
        c=cta("Talk to us about "+s[1].lower()+".","Share your property type and requirements and we will respond with a plan.",s[11],p,"Request a Consultation")
        intro=f'<section class="sec"><div class="wrap split r"><div class="stack"><h2>{s[1]}, planned around your premises.</h2><p>{s[5]}</p></div>{I(p,s[3],s[1],s[4])}</div></section>'
        if n%3==0:
            hero=f'<section class="phero"><div class="ph">{I(p,s[3],s[1],s[4])}</div><div class="tx"><h1>{s[1]}</h1><p>{s[2]}</p>{btns}</div></section>'
            return hero+intro.replace(I(p,s[3],s[1],s[4]),"").replace('split r','split')+rs+ben+srv+faqs+c
        if n%3==1:
            hero=f'<section class="phero wide"><div class="ph">{I(p,s[3],s[1],s[4])}</div><div class="tx"><h1>{s[1]}</h1><p style="margin:16px 0 24px;color:#dde2e8">{s[2]}</p>{btns}</div></section>'
            return hero+intro.replace(I(p,s[3],s[1],s[4]),"").replace('split r','split')+ben+rs+srv+faqs+c
        hero=f'<section class="phero flip"><div class="ph">{I(p,s[3],s[1],s[4])}</div><div class="tx"><h1>{s[1]}</h1><p>{s[2]}</p>{btns}</div></section>'
        return hero+f'<section class="sec"><div class="wrap cols2"><div class="stack"><h2>{s[1]}, planned around your premises.</h2><p style="margin-top:16px">{s[5]}</p></div>{lst(s[8])}</div></section>'+srv.replace('class="sec"','class="sec char"')+rs+faqs+c
    return det
for n,s in enumerate(S):
    page(f"services/{s[0]}/","svc",f"{s[1]} | F&R Security Management",s[2]+" Request a security assessment from F&R Security Management.",make_detail(n,s),s[11])
# INDUSTRIES
def industries(p):
    rows=""
    for n,(t,img,ch,how) in enumerate(IND):
        text=f'<div><h3>{t}</h3><p class="h"><strong>The challenge.</strong> {ch}</p><p class="h"><strong>How we support.</strong> {how}</p></div>'
        pic=f'<div class="pic">{I(p,img,t+" security")}</div>' if img else ""
        rows+=f'<div class="indrow{"" if img else " noimg"}" id="{t.split()[0].lower()}">{pic}{text}</div>' if img else f'<div class="indrow noimg" id="{t.split()[0].lower()}"><div><h3>{t}</h3></div><div><p class="h"><strong>The challenge.</strong> {ch}</p><p class="h"><strong>How we support.</strong> {how}</p></div></div>'
    return f'''<section class="phero wide"><div class="ph">{I(p,"hotel-lobby.jpg","Security personnel in a hotel lobby","center 40%")}</div><div class="tx"><h1>Security Expertise Across Diverse Environments.</h1><p style="margin-top:16px;max-width:48ch;color:#dde2e8">Every property has its own rhythm and risks. Here is how we approach eight of them.</p></div></section>
<section class="sec tight"><div class="wrap">{rows}</div></section>{cta(p=p)}'''
page("industries/","ind","Industries We Serve | F&R Security Management","Security services for corporate offices, residential communities, industrial sites, warehouses, retail, healthcare, education and hospitality.",industries)
# CAREERS
def careers(p):
    pos=["Security Guard","Security Supervisor","Security Officer","Control Room / Admin Staff","Other"]
    return f'''<section class="phero"><div class="ph">{I(p,"uniform-portrait.jpg","F&R security guard in uniform","center 20%")}</div><div class="tx"><h1>Build a Career in Professional Security.</h1><p>We look for dependable people for security and administrative roles.</p><a class="btn" href="#apply">Apply Now</a></div></section>
<section class="sec"><div class="wrap cols2"><div><h2>Working with F&amp;R</h2><p style="margin-top:16px">Our work depends on people who show up on time, follow procedure and treat visitors and residents with respect. We deploy personnel across different kinds of sites and supervise every shift.</p><h2 style="font-size:1.6rem;margin:36px 0 14px">What we expect</h2>{lst(["Punctuality and a clean, proper uniform","Alertness and honesty on duty","Courteous behaviour with visitors and colleagues","Following instructions, registers and reporting procedures"])}</div>
<div><h2 style="font-size:1.6rem;margin-bottom:14px">Available positions</h2>{lst(pos[:4])}<h2 style="font-size:1.6rem;margin:36px 0 14px">Basic eligibility</h2>{lst(["Valid identity proof and address proof","Basic communication skills in the local language","Physical fitness suitable for duty shifts","Willingness to work in shifts","Relevant experience is helpful but not always required"])}<p style="margin-top:14px;color:#555c66">Specific requirements are confirmed at the time of recruitment.</p></div></div></section>
<section class="sec dark" id="apply"><div class="wrap split"><div class="stack"><h2>Apply for a position</h2><p>Fill in the form and our team will get in touch. You can also message our recruitment desk on WhatsApp.</p>{wa("Hello, I would like to enquire about job openings at F&R Security Management.","Recruitment on WhatsApp","btn")}</div>
<form data-form method="post" enctype="multipart/form-data" style="color:var(--char)" class="card" ><input type="hidden" name="_subject" value="Careers application"><div class="f hp"><input name="_gotcha" tabindex="-1" autocomplete="off"></div>
<div class="f"><label for="n">Full Name</label><input id="n" name="name" required autocomplete="name"><span class="err"></span></div>
<div class="f"><label for="m">Mobile Number</label><input id="m" name="mobile" type="tel" required autocomplete="tel"><span class="err"></span></div>
<div class="f"><label for="e">Email</label><input id="e" name="email" type="email" required autocomplete="email"><span class="err"></span></div>
<div class="f"><label for="pos">Position Applied For</label><select id="pos" name="position" required><option value="">Select</option>{"".join(f"<option>{x}</option>" for x in pos)}</select><span class="err"></span></div>
<div class="f"><label for="l">Location</label><input id="l" name="location" required><span class="err"></span></div>
<div class="f"><label for="x">Relevant Experience</label><input id="x" name="experience" placeholder="e.g. 2 years as a guard"><span class="err"></span></div>
<div class="f full"><label for="ms">Message</label><textarea id="ms" name="message"></textarea></div>
<div class="f full"><label for="r">Upload Resume</label><input id="r" name="resume" type="file" accept=".pdf,.doc,.docx"></div>
<div class="msg" role="status" tabindex="-1"></div><div class="f full"><button class="btn" type="submit">Submit Application</button></div></form></div></section>'''
page("careers/","car","Careers | F&R Security Management","Apply for security guard, supervisor and administrative positions with F&R Security Management Pvt. Ltd.",careers,"Hello, I would like to enquire about job openings at F&R Security Management.")
# CONTACT
def contact(p):
    svc="".join(f"<option>{s[1]}</option>" for s in S)
    return f'''<section class="phero"><div class="ph">{I(p,"gate-id-check.jpg","Security guard checking visitor ID at a gate","center")}</div><div class="tx"><h1>Let's Discuss Your Security Requirements.</h1><p>Connect with our team to discuss your property, operational requirements, and security needs.</p></div></section>
<section class="sec"><div class="wrap" style="display:grid;grid-template-columns:4fr 7fr;gap:72px"><div><h2 style="font-size:1.8rem">Contact details</h2><dl class="info"><dt>Phone</dt><dd data-fill="phone">+91 XXXXX XXXXX</dd><dt>WhatsApp</dt><dd><a href="#" data-wa="Hello, I would like to discuss my security requirements with your team.">Message our team</a></dd><dt>Email</dt><dd data-fill="email">info@your-domain.com</dd><dt>Office address</dt><dd>[Office address to be added]</dd><dt>Business hours</dt><dd>[Business hours to be added]</dd></dl><div style="margin-top:30px">{wa("Hello, I would like to discuss my security requirements with your team.","Chat on WhatsApp","btn")}</div></div>
<form data-form method="post"><input type="hidden" name="_subject" value="Website inquiry"><div class="f hp"><input name="_gotcha" tabindex="-1" autocomplete="off"></div>
<div class="f"><label for="n">Full Name</label><input id="n" name="name" required autocomplete="name"><span class="err"></span></div>
<div class="f"><label for="c">Company Name</label><input id="c" name="company" autocomplete="organization"><span class="err"></span></div>
<div class="f"><label for="p">Phone Number</label><input id="p" name="phone" type="tel" required autocomplete="tel"><span class="err"></span></div>
<div class="f"><label for="e">Email Address</label><input id="e" name="email" type="email" required autocomplete="email"><span class="err"></span></div>
<div class="f"><label for="pt">Property Type</label><select id="pt" name="property_type" required><option value="">Select</option><option>Corporate office</option><option>Residential society</option><option>Industrial facility</option><option>Warehouse / logistics</option><option>Commercial / retail</option><option>Educational institution</option><option>Healthcare</option><option>Hospitality</option><option>Event</option><option>Other</option></select><span class="err"></span></div>
<div class="f"><label for="l">Location</label><input id="l" name="location" required><span class="err"></span></div>
<div class="f"><label for="sv">Security Service Required</label><select id="sv" name="service" required><option value="">Select</option>{svc}</select><span class="err"></span></div>
<div class="f"><label for="np">Approximate Number of Personnel Required</label><input id="np" name="personnel" type="number" min="1"><span class="err"></span></div>
<div class="f full"><label for="ms">Message</label><textarea id="ms" name="message"></textarea></div>
<div class="msg" role="status" tabindex="-1"></div><div class="f full"><button class="btn dk" type="submit">Submit Inquiry</button></div></form></div>
<div class="wrap" style="margin-top:56px"><div class="map">Google Maps embed will be added here once the office address is confirmed.</div></div></section>'''
page("contact/","con","Contact Us | F&R Security Management","Request a security assessment or quote from F&R Security Management Pvt. Ltd. Call, WhatsApp or send an inquiry.",contact,"Hello, I would like to discuss my security requirements with your team.")
# LEGAL
def legal(title,body):
    return lambda p:f'<section class="sec"><div class="wrap prose"><h1 style="font-size:2.4rem;margin-bottom:24px">{title}</h1>{body}</div></section>'
page("privacy-policy/","",  "Privacy Policy | F&R Security Management","How F&R Security Management handles information submitted through this website.",legal("Privacy Policy",'<p><em>Draft template. Please have this reviewed and completed by the company before publishing.</em></p><h2>Information we collect</h2><p>When you submit an inquiry or job application, we collect the details you provide, such as your name, phone number, email, location and any resume you upload.</p><h2>How we use it</h2><p>We use this information only to respond to your inquiry, process your application and manage our business relationship with you.</p><h2>Sharing and retention</h2><p>[Company to confirm: sharing, retention period and data-protection contact.]</p><h2>Contact</h2><p>Questions about this policy can be sent to <span data-fill="email">info@your-domain.com</span>.</p>'))
page("terms-and-conditions/","","Terms and Conditions | F&R Security Management","Terms of use for the F&R Security Management website.",legal("Terms and Conditions",'<p><em>Draft template. Please have this reviewed and completed by the company before publishing.</em></p><h2>Use of this website</h2><p>The content of this website is provided for general information about the services of F&amp;R Security Management Pvt. Ltd. It does not constitute a contract or an offer.</p><h2>Service terms</h2><p>Security services are provided under a written agreement agreed with each client. Scope, personnel numbers and fees are defined in that agreement.</p><h2>Changes</h2><p>[Company to confirm: governing law, liability and update terms.]</p>'))
# sitemap/robots
urls=["","about/","services/","industries/","careers/","contact/","privacy-policy/","terms-and-conditions/"]+[f"services/{s[0]}/" for s in S]
write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{BASE}/{u}</loc></url>" for u in urls)+"</urlset>")
write("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
write(".nojekyll","")
print(len(urls),"pages")
