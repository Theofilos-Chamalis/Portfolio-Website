#set document(title: "Theofilos Chamalis - Senior Full Stack AI Developer - CV", author: "Theofilos Chamalis", keywords: ("AI agents", "LangGraph", "Python", "TypeScript", "Node.js", "Next.js", "Kubernetes", "EVO PTT"))
#set page(paper: "a4", margin: (x: 34pt, top: 34pt, bottom: 30pt))
#set text(font: "Source Sans 3", size: 10.9pt, lang: "en")
#set par(leading: 0.56em, spacing: 0.7em)
#set list(indent: 2pt, body-indent: 6pt, spacing: 0.62em)
#show heading.where(level: 2): it => block(above: 18pt, below: 10pt, sticky: true)[#text(14pt, weight: "bold", it.body)#v(-7pt)#line(length: 100%, stroke: 0.8pt)]
#show heading.where(level: 3): it => block(above: 14pt, below: 7pt, sticky: true, text(11pt, weight: "regular", it.body))
#let job(role, org, when, url: none) = heading(level: 3, grid(columns: (1fr, auto), gutter: 8pt, [*#role*, #if url == none { org } else { link(url, underline(offset: 2pt, stroke: 0.5pt, org)) }], when))
#block(fill: black, width: 100%, inset: (bottom: 20pt), outset: (x: 34pt, top: 34pt), above: 0pt, below: 0pt)[
  #move(dx: 0pt)[
  #set text(fill: white)
  #show heading.where(level: 1): it => text(21pt, weight: "bold", it.body)
  = Theofilos Chamalis
  #v(-3pt)
  #text(14.5pt)[Senior Full Stack AI Developer | Founder & CTO of EVO PTT]
  #v(5pt)
  #set text(10.4pt)
  #grid(columns: (1fr, 1fr), row-gutter: 8pt,
    link("mailto:theofxam@gmail.com")[theofxam\@gmail.com], link("tel:+306987689966")[+30 698 768 9966],
    [Thessaloniki, Greece], link("https://www.linkedin.com/in/theofiloschamalis")[linkedin.com/in/theofiloschamalis],
    link("https://www.cs.uoi.gr/~thchama/")[www.cs.uoi.gr/\~thchama], link("https://github.com/Theofilos-Chamalis")[github.com/Theofilos-Chamalis])
  ]]
== Profile
Senior Full Stack AI Developer with more than 10 years of building and scaling web, mobile and AI products, from first commit to production, for startups and global enterprises. Builds agentic AI for legal teams at Newcode, and is the founder of EVO PTT, a push-to-talk platform used by 150+ companies and 12,000+ field users. Has led teams of 3 and 8 developers.

== Skills
#set par(spacing: 0.75em)
*AI:* LangGraph, LangChain, OpenAI, Anthropic, Gemini, AI agents, LLM integrations

*Languages:* TypeScript, JavaScript, Python, Java, SQL, Bash, HTML/CSS

*Backend:* Node.js, NestJS, FastAPI, GraphQL, REST APIs, event-driven microservices

*Frontend and mobile:* React, Next.js, Vue.js, Tailwind CSS, Redux, React Native, Android

*Databases:* PostgreSQL, MongoDB, MySQL, DynamoDB, InfluxDB

*Cloud and DevOps:* AWS, Google Cloud, Kubernetes, Docker, Terraform, ArgoCD, Helm, CI/CD, Sentry, OpenTelemetry

== Professional Experience
#job([Senior Full Stack AI Developer], [Newcode], [10/2026 – Present | Oslo, Remote], url: "https://newcode.ai/")
- Work across Nova, the AI platform lawyers use to analyse, compare and chat with their documents, and Aurora, the visual AI workflow builder that powers its automations.
- Built Scheduled end to end: AI agents that run workflows or prompts on a schedule, with per-run model choice, email delivery, notifications and a run history.
- Designed reliable background execution for long AI runs, with safe retries, locking and partial-failure handling.
- Built integrations that file AI outputs into law firms' document management systems.
- Shipped the worker to staging, production and customer environments on Kubernetes with ArgoCD and Helm.
- Stack: Python, FastAPI, LangGraph, LangChain, PostgreSQL, Next.js, React, TypeScript.

#job([Founder & CTO], [Evolvium Solutions Ltd. (EVO PTT)], [10/2016 – Present | Sofia, Remote], url: "https://evoptt.com/")
- Bootstrapped the company and built EVO PTT, a push-to-talk platform with a live web dispatch console, from the first line of code into a profitable SaaS product.
- Grew it to 150+ companies on private servers and 12,000+ field users, in daily use since 2017. Clients include TITAN Group, Jio Mobile and the Department of Security (Thailand).
- Designed a private, containerised voice server for each company, with encrypted voice that works from 2G to 5G on Android phones and PoC radios.
- Since 2023 a team runs daily operations, while I lead the architecture and keep building the platform.
- Stack: Node.js, TypeScript, Vue.js, Next.js, MongoDB, Docker, Android.

#job([Team Lead | Senior Full Stack Developer], [Vee - AI For Good], [09/2024 – 09/2026 | New York, Remote], url: "https://vee.com/")
- Promoted to Team Lead (Jan 2025) to lead development of the Donna AI agent, managing and mentoring 3 developers while designing its core architecture.
- Architected the product infrastructure and end-to-end flows, with event-driven microservices and a Next.js frontend integrated into the core platform.
- Engineered scalable infrastructure on Google Cloud (GKE) with ArgoCD and Terraform.
- Built and extended the Maggie AI agent with Next.js, React, Node.js, NestJS and GraphQL.

#job([Senior Full Stack Developer], [EF Education First], [04/2023 – 09/2024 | Zurich, Remote], url: "https://www.ef.com/")
- Developed web applications used globally by more than 500,000 users, with Next.js, React, TypeScript and Tailwind CSS.
- Launched the rebranded multi-market Destination Pages, improving load times by 32%, making page builds 4x faster and cutting mean API latency by 0.5 seconds.
- Architected and maintained backend systems and cloud infrastructure with Node.js, Nx monorepos, AWS and Terraform.
- Integrated the Storyblok CMS so marketing teams can compose pages from reusable components.
- Worked with distributed teams across the US, UK and India.

#job([Senior Full Stack Developer], [Crowdlinker], [06/2021 – 04/2023 | Toronto, Remote])
- Engineered web and mobile applications for enterprise clients including MLSE (user engagement +20%), Yumba (restaurant orders +16%) and Omstars (user retention +25%).
- Built high-performance frontends with Next.js, React and TypeScript, and backend microservices with Node.js and AWS serverless.
- Developed cross-platform mobile apps with React Native, keeping feature parity across iOS and Android.

#job([Founding Full Stack Engineer | Team Lead], [VieConnect SAS], [04/2017 – 06/2021 | Toulouse, Hybrid])
- Led end-to-end development of the SECCO platform: a React web app, a React Native mobile app, an event-driven AWS Lambda backend and a Node.js metrics collector for Raspberry Pi devices.
- Promoted to Team Lead (Jun 2018); hired and managed a team of 8 developers as the company scaled up.
- Directed IT administration and DevOps, and supported hardware deployment and monitoring in 80+ nursing homes in France.

== Education
#job([Master's Degree in Computer Science and Engineering], [University of Ioannina], [03/2013 – 09/2015 | Ioannina, Greece])
Major: Software Engineering | Grade: 9.36 / 10
#job([Bachelor's Degree in Mathematics], [University of Ioannina], [10/2008 – 09/2012 | Ioannina, Greece])
Major: Computer Science and Algorithms | Grade in major: 7.32 / 10

== Open Source
#link("https://github.com/Theofilos-Chamalis/mongodb-slim")[*mongodb-slim*], a drop-in MongoDB image less than half the size of the official one. #link("https://github.com/Theofilos-Chamalis/jvm-upgrade")[*jvm-upgrade*], a tool that finds and applies library upgrades in Java, Kotlin and Android projects.

== Languages and Certificates
*Languages:* Greek (native), English (C2)

*Certificates:* AWS Certified Cloud Practitioner (June 2022, valid until June 2025) | NestJS: The Complete Developer's Guide, Udemy (January 2022) | Arc Certified Remote Developer, Arc.dev (February 2021)
