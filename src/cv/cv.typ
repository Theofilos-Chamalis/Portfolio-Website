#let ink = rgb("#14163a")
#let acc = rgb("#3f49b5")
#let mut = rgb("#50557a")
#set document(title: "Theofilos Chamalis - Senior Full Stack AI Developer - CV", author: "Theofilos Chamalis", keywords: ("AI agents", "LangGraph", "Python", "FastAPI", "TypeScript", "Node.js", "Next.js", "React", "Kubernetes", "Team Lead", "EVO PTT"))
#set page(paper: "a4", margin: (x: 38pt, top: 34pt, bottom: 32pt), footer-descent: 10pt, footer: context if counter(page).get().first() > 1 [#set text(8.5pt, fill: mut); Theofilos Chamalis #h(1fr) theofxam\@gmail.com #h(1fr) Page 2 of 2])
#set text(font: "Source Sans 3", size: 11.3pt, lang: "en", fill: rgb("#1d1f3d"), hyphenate: false)
#set par(leading: 0.62em, spacing: 0.85em)
#set list(indent: 0pt, body-indent: 6pt, spacing: 0.78em, marker: text(fill: acc)[•])
#show heading.where(level: 2): it => block(above: 19pt, below: 10pt, sticky: true, width: 100%, stroke: (bottom: 1pt + acc), inset: (bottom: 4pt), text(14.5pt, weight: "bold", fill: acc, it.body))
#show heading.where(level: 3): it => block(above: 17pt, below: 9pt, sticky: true, text(11.8pt, weight: "regular", it.body))
#let job(role, org, when, where, url: none) = heading(level: 3, grid(columns: (1fr, auto), gutter: 8pt,
  [*#role*, #if url == none { org } else { link(url, text(fill: acc, org)) }#text(fill: mut)[ · #where]], text(weight: "bold", fill: mut, size: 10.6pt, when)))
#let stack(b) = block(above: 9pt, below: 0pt, text(10.4pt, fill: mut)[*Stack:* #b])
#let fig(n, t) = [#text(22pt, weight: "bold", fill: acc, n) \ #text(10pt, fill: mut, t)]

#block(fill: ink, width: 100%, inset: (bottom: 16pt), outset: (x: 38pt, top: 34pt), above: 0pt, below: 0pt)[
  #set text(fill: white)
  #show heading.where(level: 1): it => text(25pt, weight: "bold", it.body)
  = Theofilos Chamalis
  #v(-5pt)
  #text(13.5pt)[Senior Full Stack AI Developer, Team Lead and Founder of EVO PTT]
  #v(4pt)
  #set text(10pt)
  #grid(columns: (auto, auto, 1fr), column-gutter: 28pt, row-gutter: 7pt,
    link("mailto:theofxam@gmail.com")[theofxam\@gmail.com], link("https://www.linkedin.com/in/theofiloschamalis")[linkedin.com/in/theofiloschamalis], [Thessaloniki, Greece (remote)],
    link("tel:+306987689966")[+30 698 768 9966], link("https://github.com/Theofilos-Chamalis")[github.com/Theofilos-Chamalis], link("https://portfolio.evoptt.com/")[portfolio.evoptt.com])
]
#v(14pt)
#text(12pt)[I build AI and real-time products and take them from first commit to production. At Newcode I build AI agents for lawyers. Before that I led the team behind an AI agent for nonprofits, and I founded EVO PTT, a profitable push-to-talk product. Ten years with product teams in Norway, the US, Canada, Switzerland and France.]
#v(8pt)
#grid(columns: (1fr, 1fr, 1fr, 1fr), gutter: 12pt,
  fig[500,000+][users of the web apps I worked on at EF], fig[150+][companies on EVO PTT, the product I founded], fig[32%][faster page loads on EF Destination Pages], fig[8][developers hired and managed at VieConnect])

== Skills
#set text(10.9pt)
#grid(columns: (90pt, 1fr), row-gutter: 8pt,
  [*AI*], [LangGraph, LangChain, OpenAI, Anthropic, Gemini, AI agents, LLM integrations],
  [*Backend*], [Python, FastAPI, Node.js, NestJS, TypeScript, GraphQL, REST APIs, microservices],
  [*Frontend, mobile*], [React, Next.js, Vue.js, JavaScript, Tailwind CSS, Redux, React Native, Android, Java],
  [*Cloud, DevOps*], [AWS, Google Cloud, Kubernetes, Docker, Terraform, ArgoCD, Helm, CI/CD, Sentry, OpenTelemetry],
  [*Databases*], [PostgreSQL, MongoDB, MySQL, DynamoDB, InfluxDB, SQL])

#set text(11.3pt)
== Experience
#job([Senior Full Stack AI Developer], [Newcode], [Oct 2026 – Present], [Oslo, remote], url: "https://newcode.ai/")
- Built *Scheduled* end to end: AI agents that run workflows or prompts on a timetable, with a choice of model per run, email delivery, notifications and run history.
- Designed background execution for long AI runs with *safe retries, locking and partial-failure handling*, so one failed document never stops the rest.
- Built integrations that file AI results directly into law firms' document management systems.
- Shipped the Scheduled worker to staging, production and customer environments on Kubernetes.
- Work across *Nova*, the platform lawyers use to analyse, compare and chat with documents, and *Aurora*, its visual AI workflow builder.
#stack[Python, FastAPI, LangGraph, LangChain, PostgreSQL, Next.js, React, TypeScript, Kubernetes, ArgoCD, Helm]

#job([Founder & CTO], [Evolvium Solutions (EVO PTT)], [Oct 2016 – Present], [Sofia, remote], url: "https://evoptt.com/")
- Bootstrapped EVO PTT, a push-to-talk platform with a live web dispatch console, from the first line of code to a *profitable product* in daily field use since 2017.
- Grew it to *150+ companies* and *12,000+ field users*. Clients include TITAN Group, Jio Mobile and the Department of Security in Thailand.
- Designed a private, containerised voice server per company, with encrypted voice that works from 2G to 5G on Android phones and rugged radios.
- Moved daily operations to a team in 2023, and still lead the architecture and keep building the platform.
#stack[Node.js, TypeScript, Vue.js, Next.js, MongoDB, Docker, Android]

#pagebreak()
#job([Team Lead, Senior Full Stack Developer], [Vee, AI for Good], [Sep 2024 – Sep 2026], [New York, remote], url: "https://vee.com/")
- *Promoted to Team Lead after four months* to lead development of Donna, an AI agent for nonprofits, managing and mentoring 3 developers.
- Designed Donna's core architecture: event-driven microservices and a Next.js frontend built into the main platform.
- Built and extended Maggie, the AI agent that writes and manages social media for nonprofits.
- Set up scalable infrastructure on Google Cloud (GKE) with ArgoCD and Terraform.
#stack[Next.js, React, Node.js, NestJS, GraphQL, Google Cloud, Kubernetes, ArgoCD, Terraform]

#job([Senior Full Stack Developer], [EF Education First], [Apr 2023 – Sep 2024], [Zurich, remote], url: "https://www.ef.com/")
- Built web applications used by more than *500,000 people* worldwide.
- Launched the rebranded multi-market Destination Pages: *32% faster loads*, *4x faster page builds* and *0.5 seconds less* mean API latency.
- Integrated the Storyblok CMS so marketing teams can compose pages from reusable components.
- Designed and maintained backend services and cloud infrastructure, with teams across the US, UK and India.
#stack[Next.js, React, TypeScript, Tailwind CSS, Node.js, Nx, AWS, Terraform, Storyblok]

#job([Senior Full Stack Developer], [Crowdlinker], [Jun 2021 – Apr 2023], [Toronto, remote])
- Built web and mobile products for enterprise clients: MLSE (*engagement +20%*), Yumba (*restaurant orders +16%*) and Omstars (*user retention +25%*).
- Delivered React Native apps with the same features on iOS and Android, and the microservices behind them.
#stack[Next.js, React, React Native, TypeScript, Node.js, AWS Serverless]

#job([Founding Full Stack Engineer, Team Lead], [VieConnect], [Apr 2017 – Jun 2021], [Toulouse, hybrid])
- Led end-to-end development of SECCO, a connected care platform used in *80+ nursing homes* in France: web app, mobile app, event-driven backend and a metrics collector on Raspberry Pi.
- Promoted to Team Lead in June 2018. *Hired and managed 8 developers* as the company scaled.
- Ran DevOps and IT, and supported hardware deployment and monitoring on site.
#stack[React, React Native, Node.js, AWS Lambda, Raspberry Pi]

#job([Android and Web Developer], [Terracom Informatics], [Nov 2014 – Mar 2015], [Ioannina, Greece])
- Built QR-PTT, a push-to-talk Android app for guards and lone workers.

== Education
#job([M.Sc. Computer Science and Engineering], [University of Ioannina], [2013 – 2015], [grade 9.36 / 10])
Major in Software Engineering. Thesis in data mining. Graduate teaching assistant for two courses.
#job([B.Sc. Mathematics], [University of Ioannina], [2008 – 2012], [grade in major 7.32 / 10])
Major in Computer Science and Algorithms.

== Open Source
- #link("https://github.com/Theofilos-Chamalis/mongodb-slim")[*mongodb-slim*]: a drop-in MongoDB image, less than half the size of the official one, with *8,900+ pulls* on Docker Hub.
- #link("https://github.com/Theofilos-Chamalis/jvm-upgrade")[*jvm-upgrade*]: finds and applies library upgrades in Java, Kotlin and Android projects.

== Languages and Certificates
*Languages:* Greek (native), English (C2, University of Michigan Proficiency)

*Certificates:* AWS Certified Cloud Practitioner (2022 – 2025), NestJS: The Complete Developer's Guide (Udemy, 2022), Arc Certified Remote Developer (2021)
