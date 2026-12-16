"""Schema.org data that tells search engines who Theofilos is and what EVO PTT is."""
import json

SITE = "https://www.cs.uoi.gr/~thchama/"
ARTICLE = SITE + "evo-ptt.html"
UPDATED = "2026-12-16"

PERSON_ID = {"@id": SITE + "#person"}
WEBSITE_ID = {"@id": SITE + "#website"}
COMPANY_ID = {"@id": "https://evolvium.evoptt.com/#organization"}
APP_ID = {"@id": "https://evoptt.com/#software"}

PERSON = {
    "@type": "Person",
    **PERSON_ID,
    "name": "Theofilos Chamalis",
    "givenName": "Theofilos",
    "familyName": "Chamalis",
    "url": SITE,
    "image": SITE + "img/theofilos-chamalis.webp",
    "jobTitle": "Senior Full Stack AI Developer",
    "description": "Senior full stack AI developer at Newcode and founder of EVO PTT, "
    "a push-to-talk app for business teams.",
    "email": "mailto:theofxam@gmail.com",
    "telephone": "+306987689966",
    "address": {"@type": "PostalAddress", "addressLocality": "Thessaloniki", "addressCountry": "GR"},
    "worksFor": [{"@type": "Organization", "name": "Newcode", "url": "https://newcode.ai/"}, COMPANY_ID],
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Ioannina", "url": "https://www.uoi.gr/"},
    "knowsLanguage": ["el", "en"],
    "knowsAbout": [
        "AI agents", "LangGraph", "FastAPI", "Push-to-talk over cellular", "Real-time voice",
        "TypeScript", "React", "Next.js", "Node.js", "NestJS", "React Native", "Python",
        "Google Cloud", "AWS", "Kubernetes",
    ],
    "sameAs": [
        "https://www.linkedin.com/in/theofiloschamalis",
        "https://github.com/Theofilos-Chamalis",
        "https://stackoverflow.com/users/2787828/amadeusx",
        "https://gitlab.com/theofxam",
        "https://portfolio.evoptt.com/",
    ],
}

COMPANY = {
    "@type": "Organization",
    **COMPANY_ID,
    "name": "Evolvium Solutions",
    "legalName": "Evolvium Solutions Ltd",
    "url": "https://evolvium.evoptt.com/",
    "founder": PERSON_ID,
}

APP = {
    "@type": "SoftwareApplication",
    **APP_ID,
    "name": "EVO PTT",
    "url": "https://evoptt.com/",
    "applicationCategory": "CommunicationApplication",
    "applicationSubCategory": "Push to Talk",
    "operatingSystem": "Android, Web",
    "description": "Push-to-talk app for business teams with GPS tracking, SOS alerts and a live web dispatch console.",
    "author": PERSON_ID,
    "publisher": COMPANY_ID,
    "sameAs": [
        "https://play.google.com/store/apps/details?id=com.theofilos.chamalis.evoptt",
        "https://github.com/Theofilos-Chamalis/EVO-PTT",
        "https://www.g2.com/products/evo-ptt/reviews",
    ],
    "offers": {
        "@type": "AggregateOffer",
        "priceCurrency": "EUR",
        "lowPrice": "165",
        "url": "https://evoptt.com/pricing",
    },
}

WEBSITE = {
    "@type": "WebSite",
    **WEBSITE_ID,
    "url": SITE,
    "name": "Theofilos Chamalis",
    "inLanguage": "en",
    "publisher": PERSON_ID,
}

PROFILE_PAGE = {
    "@type": "ProfilePage",
    "@id": SITE + "#page",
    "url": SITE,
    "name": "Theofilos Chamalis",
    "isPartOf": WEBSITE_ID,
    "dateModified": UPDATED,
    "mainEntity": PERSON_ID,
}

ARTICLE_PAGE = {
    "@type": "Article",
    "@id": ARTICLE + "#article",
    "headline": "How I built EVO PTT, a push-to-talk app for business teams",
    "url": ARTICLE,
    "mainEntityOfPage": ARTICLE,
    "image": SITE + "img/share-evo-ptt.jpg",
    "datePublished": "2026-12-16",
    "dateModified": UPDATED,
    "inLanguage": "en",
    "author": PERSON_ID,
    "publisher": PERSON_ID,
    "about": APP_ID,
    "isPartOf": WEBSITE_ID,
}

BREADCRUMBS = {
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Theofilos Chamalis", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "How I built EVO PTT", "item": ARTICLE},
    ],
}


def _graph(*items):
    data = {"@context": "https://schema.org", "@graph": items}
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


HOME = _graph(PROFILE_PAGE, WEBSITE, PERSON, COMPANY, APP)
EVO_PTT = _graph(ARTICLE_PAGE, BREADCRUMBS, WEBSITE, PERSON, COMPANY, APP)
