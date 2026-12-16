// Plain, single-column CV. No tables, columns, icons or colour, so people and applicant tracking systems read it the same way.
#set document(title: "Theofilos Chamalis - Senior Full Stack AI Developer - CV", author: "Theofilos Chamalis", keywords: ("Senior Full Stack AI Developer", "Python", "FastAPI", "LangGraph", "TypeScript", "React", "Next.js", "Node.js", "AWS", "Google Cloud", "Kubernetes", "Team Lead"))
#set page(paper: "a4", margin: (x: 46pt, y: 40pt))
#set text(font: "Arial", size: 9.8pt, lang: "en", fill: black, hyphenate: false, ligatures: false)
#set par(leading: 0.62em, spacing: 0.8em)
#set list(indent: 0pt, body-indent: 6pt, spacing: 0.66em, marker: [•])
#show heading.where(level: 1): it => block(below: 9pt, text(22pt, weight: "bold", it.body))
#show heading.where(level: 2): it => block(above: 16pt, below: 8pt, sticky: true, width: 100%, stroke: (bottom: 0.7pt + black), inset: (bottom: 4pt), text(12pt, weight: "bold", it.body))
#show heading.where(level: 3): it => block(above: 12pt, below: 5pt, sticky: true, text(10.2pt, weight: "bold", it.body))
#let job(role, org, when, url: none) = {
  // Dates sit next to the employer. Right-aligned dates get separated from the job by some parsers.
  heading(level: 3, role)
  block(above: 0pt, below: 7pt, sticky: true)[#if url == none { org } else { link(url, org) } | #when]
}

= Theofilos Chamalis
#text(12pt, weight: "bold")[Senior Full Stack AI Developer | Team Lead]

Thessaloniki, Greece | #link("tel:+306987689966")[+30 698 768 9966] | #link("mailto:theofxam@gmail.com")[theofxam\@gmail.com] \
#link("https://www.linkedin.com/in/theofiloschamalis")[linkedin.com/in/theofiloschamalis] | #link("https://github.com/Theofilos-Chamalis")[github.com/Theofilos-Chamalis] | #link("https://portfolio.evoptt.com/")[portfolio.evoptt.com]

== Professional Summary
Senior Full Stack AI Developer and software engineer with more than 10 years of experience building web, mobile and AI products, from first commit to production. Builds AI agents and large language model (LLM) features with Python, FastAPI, LangGraph, TypeScript, React and Next.js, on AWS and Google Cloud. Has led teams of 3 and 8 developers, delivered web applications used by more than 500,000 people, and founded EVO PTT, a profitable B2B SaaS product used by more than 150 companies.

== Technical Skills
*AI and LLM:* AI agents, agentic workflows, LLM integrations, LangGraph, LangChain, OpenAI API, Anthropic Claude, Google Gemini

*Languages:* Python, TypeScript, JavaScript, Java, SQL, Bash, HTML, CSS

*Backend:* FastAPI, Node.js, NestJS, REST APIs, GraphQL, microservices, event-driven architecture

*Frontend and mobile:* React, Next.js, Vue.js, Tailwind CSS, Redux, React Native, Android

*Databases:* PostgreSQL, MongoDB, MySQL, DynamoDB, InfluxDB

*Cloud and DevOps:* Amazon Web Services (AWS), Google Cloud Platform (GCP), Kubernetes, Docker, Terraform, ArgoCD, Helm, CI/CD, GitHub Actions, GitLab, Sentry, OpenTelemetry

== Professional Experience
#job([Senior Full Stack AI Developer], [Newcode, Oslo, Norway (Remote)], [10/2026 – Present], url: "https://newcode.ai/")
- Built Scheduled end to end: AI agents that run workflows or prompts on a timetable, with a choice of model per run, email delivery, notifications and run history.
- Designed background execution for long AI runs with safe retries, locking and partial-failure handling, so one failed document never stops the rest.
- Built integrations that file AI results directly into law firms' document management systems.
- Shipped the Scheduled worker to staging, production and customer environments on Kubernetes with ArgoCD and Helm.
- Develop features across Nova, the AI platform lawyers use to analyse, compare and chat with documents, and Aurora, its visual AI workflow builder.
- Technologies: Python, FastAPI, LangGraph, LangChain, PostgreSQL, TypeScript, React, Next.js, Kubernetes.

#job([Founder and CTO], [Evolvium Solutions Ltd. (EVO PTT), Sofia, Bulgaria (Remote)], [10/2016 – Present], url: "https://evoptt.com/")
- Bootstrapped EVO PTT, a push-to-talk platform with a live web dispatch console, from the first line of code to a profitable B2B SaaS product in daily field use since 2017.
- Grew it to more than 150 companies and 12,000 field users. Clients include TITAN Group, Jio Mobile and the Department of Security in Thailand.
- Designed a private, containerised voice server per company, with encrypted real-time voice that works from 2G to 5G on Android phones and rugged radios.
- Moved daily operations to a team in 2023, and still lead the architecture and keep building the platform.
- Technologies: Node.js, TypeScript, Vue.js, Next.js, MongoDB, Docker, Android.

#job([Team Lead, Senior Full Stack Developer], [Vee (AI for Good), New York, USA (Remote)], [09/2024 – 09/2026], url: "https://vee.com/")
- Promoted to Team Lead after four months to lead development of Donna, an AI agent for nonprofits, managing and mentoring 3 developers.
- Designed Donna's core architecture: event-driven microservices and a Next.js frontend built into the main platform.
- Built and extended Maggie, the AI agent that writes and manages social media for nonprofits.
- Built scalable infrastructure on Google Cloud, Google Kubernetes Engine (GKE), with ArgoCD and Terraform.
- Technologies: TypeScript, Next.js, React, Node.js, NestJS, GraphQL, Google Cloud, Kubernetes.

#job([Senior Full Stack Developer], [EF Education First, Zurich, Switzerland (Remote)], [04/2023 – 09/2024], url: "https://www.ef.com/")
- Built web applications used by more than 500,000 people worldwide.
- Launched the rebranded multi-market Destination Pages, cutting load times by 32%, making page builds 4 times faster and reducing mean API latency by 0.5 seconds.
- Integrated the Storyblok CMS so marketing teams can compose pages from reusable components.
- Designed and maintained backend services and cloud infrastructure, with teams across the US, UK and India.
- Technologies: TypeScript, React, Next.js, Tailwind CSS, Node.js, Nx, AWS, Terraform, CI/CD.

#job([Senior Full Stack Developer], [Crowdlinker, Toronto, Canada (Remote)], [06/2021 – 04/2023])
- Built web and mobile products for enterprise clients: user engagement up 20% for MLSE, restaurant orders up 16% for Yumba and user retention up 25% for Omstars.
- Delivered React Native apps with the same features on iOS and Android, and the microservices behind them.
- Technologies: TypeScript, React, Next.js, React Native, Node.js, AWS Serverless.

#job([Founding Full Stack Engineer, Team Lead], [VieConnect SAS, Toulouse, France (Hybrid)], [04/2017 – 06/2021])
- Led end-to-end development of SECCO, a connected care platform used in more than 80 nursing homes in France: web app, mobile app, event-driven backend and a metrics collector on Raspberry Pi.
- Promoted to Team Lead in 06/2018. Hired and managed 8 developers as the company scaled.
- Ran DevOps and IT, and supported hardware deployment and monitoring on site.
- Technologies: React, React Native, Node.js, AWS Lambda, Raspberry Pi.

#job([Android and Web Developer], [Terracom Informatics, Ioannina, Greece], [11/2014 – 03/2015])
- Built QR-PTT, a push-to-talk Android app for guards and lone workers.

== Education
#job([Master's Degree in Computer Science and Engineering], [University of Ioannina, Greece], [03/2013 – 09/2015])
Major: Software Engineering. Grade: 9.36 / 10.
#job([Bachelor's Degree in Mathematics], [University of Ioannina, Greece], [10/2008 – 09/2012])
Major: Computer Science and Algorithms. Grade in major: 7.32 / 10.

== Certifications
- AWS Certified Cloud Practitioner, Amazon Web Services (06/2022, valid until 06/2025)
- NestJS: The Complete Developer's Guide, Udemy (01/2022)
- Arc Certified Remote Developer, Arc.dev (02/2021)

== Open Source Projects
- #link("https://github.com/Theofilos-Chamalis/mongodb-slim")[mongodb-slim]: a drop-in MongoDB Docker image, less than half the size of the official one, with more than 8,900 pulls.
- #link("https://github.com/Theofilos-Chamalis/jvm-upgrade")[jvm-upgrade]: finds and applies library upgrades in Java, Kotlin and Android projects.

== Languages
English (C2, fluent), Greek (native)
