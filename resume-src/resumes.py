"""Résumé content. build.py turns each entry in RESUMES into assets/<file>.pdf."""

CURRENT_TITLE = 'Team Lead | Senior Software Engineer | Forward Deployed Engineer (FDE)'

COMMON = {
    'name': 'HAKEEM P A',
    'headline': CURRENT_TITLE,
    'location': 'Kodungallur, Kerala, India',
    'phone': '+91 9567888835',
    'email': 'hakeempazhu@gmail.com',
    'links': ['linkedin.com/in/hakeempa', 'github.com/hakeempazhu', 'hakeempa.github.io'],
    'education': [
        'Master of Computer Applications (MCA) - Government Engineering College, Thrissur, Kerala | 2014 - 2017 | Score: 72.3%',
        'Bachelor of Computer Applications (BCA) - M.E.S. College Marampally, Aluva, Kerala | 2011 - 2014 | Score: 66.2%',
    ],
    'certifications': [
        'Salesforce Certified Associate - Salesforce, Inc. | Feb 2025 | Credential ID: 5780404',
        'Fundamentals of Digital Marketing - Google | Feb 2019 | Credential ID: DF6 BAQ PE3',
    ],
    'awards': [
        'Service Award 2024 and Central Committee Member - Vofox Solutions Pvt. Ltd.',
        'Best Academic Project Award - Master of Computer Applications, 2017',
        "Coordinator, Dyuthi '14 National Techfest; led college IT fests Perl '12 and Inferno '13",
    ],
    'languages': 'English, Malayalam (Full Professional) | Hindi, Arabic, Tamil (Limited Working)',
}

LEAD_BULLET = ('Lead a development team and work as a Forward Deployed Engineer, close to client and business '
               'stakeholders, so what the team ships answers real user needs and lands well in production.')

EARLIER_ROLES = {
    'php': {'title': 'PHP Developer', 'dates': 'Sep 2018 - Apr 2019', 'org': 'Reubro International, Kochi, Kerala'},
    'axmor': {'title': 'Web Developer and Trainer', 'dates': 'Sep 2017 - Aug 2018', 'org': 'Axmor Technologies Pvt. Ltd., Kochi, Kerala'},
    'kila': {'title': 'Internship Programmer', 'dates': 'Aug 2017 - Dec 2017', 'org': 'Kerala Institute of Local Administration (KILA), Thrissur, Kerala'},
}


def role(key, bullets=None):
    r = dict(EARLIER_ROLES[key])
    if bullets:
        r['bullets'] = bullets
    return r


VOFOX = {'title': CURRENT_TITLE, 'dates': 'May 2019 - Present', 'org': 'Vofox Solutions Pvt. Ltd., Kochi, Kerala'}

HRMS = {
    'name': 'AI-Enabled HR Platform (HRMS)',
    'meta': 'Business Analyst and AI Engineer | Generative AI, LLM, Azure OpenAI, Prompt Engineering',
    'bullets': [
        'Built AI resume parsing that extracts candidate details from uploaded resumes into structured fields, removing manual data entry for HR.',
        'Built a voice assistant that lets employees and HR admins navigate the portal and complete tasks by speaking.',
        'Built "Fill with AI" form-filling that drafts entries from user input, with human review before submission.',
        'Redesigned HR workflows for asset inventory, training, employee notes, exit and grievance handling; merged Training Management into Organisational Sessions to remove a duplicate workflow.',
        "Designed the grievance workflow to export in the company's Incident Report and Investigation Tracker format, matching the audited control record.",
    ],
}

HRMS_SHORT = dict(HRMS, meta='Business Analyst and AI Engineer | Generative AI, LLM, Azure OpenAI, Node.js, REST APIs',
                  bullets=HRMS['bullets'][:3])

SDLC = {
    'name': 'AI-Powered SDLC Automation Platform',
    'meta': 'AI Agents | Multi-LLM Integration, GitHub, Jira, Human-in-the-Loop Approvals',
    'bullets': [
        'Built a platform that streamlines the software development lifecycle through intelligent agents, orchestrating requirement analysis, implementation planning, code development, codebase impact analysis, automated QA testing, review and deployment workflows.',
        'Integrated multiple LLMs with GitHub and Jira, and added human-in-the-loop approvals, helping development teams improve productivity, software quality and delivery efficiency.',
    ],
}

STANDBY = {
    'name': 'StandbyTraveller - Serverless QA Environment',
    'meta': 'AWS Lambda, API Gateway, S3, CloudFront',
    'bullets': ['Set up a QA environment with an S3-hosted UI, Lambda and API Gateway backend and CloudFront distribution, including Lambda connectivity to an on-premise database.'],
}

RESUMES = [
    {
        'file': 'Hakeem_PA_AI_ML_Engineer_Resume',
        'focus': 'AI/ML Engineering | Generative AI and LLM Workflows | AI-Driven and Full-Stack Development',
        'location': 'Kodungallur, Kerala, India (open to Trivandrum)',
        'summary': ('Team Lead, Senior Software Engineer and Forward Deployed Engineer at Vofox Solutions with 9+ years of '
                    'experience delivering AI-enabled workflows and full-stack solutions. '
                    'Builds intelligent workflows with generative AI and LLMs, including AI resume parsing, a voice assistant '
                    'and AI form-filling with human-in-the-loop review in an HRMS platform. Leads current-state discovery and '
                    'requirement-gathering sessions with process owners, maps current-state and future-state workflows, and '
                    'translates them into functional and technical requirements, prototypes and implementation tasks. '
                    'Hands-on with Azure OpenAI, prompt engineering, Node.js, NestJS and AWS serverless; works AI-driven with '
                    'Claude Code and Augment Code, and leads an Agile development team.'),
        'skills': [
            ('Applied AI / ML', 'Generative AI, Large Language Models (LLM), Azure OpenAI, Prompt Engineering, Python (Basic), Intelligent Workflows, AI Resume Parsing, Voice Assistant, AI Form-Filling, Human-in-the-Loop Review'),
            ('AI-Driven Development', 'Claude Code, Augment Code, AI-assisted development, debugging and refactoring'),
            ('Process Transformation', 'Workflow Discovery, Current-State and Future-State Process Mapping, Workflow Redesign, Process Simplification, Requirement Gathering, Stakeholder Workshops, Exceptions and Escalation Paths, Process Controls'),
            ('Business Analysis', 'Functional and Technical Requirements, User Stories, Acceptance Criteria, Requirement Breakdown, UI Prototyping, Workflow Diagrams, Backlog Refinement'),
            ('Full-Stack Development', 'Angular, React, TypeScript, JavaScript, NestJS, Node.js, Express.js, PHP, REST APIs, JSON, SQL, MySQL, PostgreSQL'),
            ('Cloud and Delivery', 'AWS Lambda, API Gateway, S3, CloudFront, Docker, Git, GitLab, Azure DevOps, Jira, Agile, Scrum'),
            ('Leadership', 'Team Leadership, Forward Deployed Engineering, Stakeholder Management, Mentoring and Training'),
        ],
        'experience': [
            dict(VOFOX, bullets=[
                LEAD_BULLET,
                'Lead requirement-gathering sessions and current-state discovery with process owners to define business outcomes, scope, users and process boundaries.',
                'Create current-state and future-state workflow diagrams, identifying handoffs, duplicate activity, rework and inconsistent rules before any build starts.',
                'Translate redesigned workflows into functional and technical requirements, user stories, acceptance criteria and implementation tasks.',
                'Design and build AI-enabled HR workflows: AI resume parsing, a voice assistant and "Fill with AI" form-filling with human-in-the-loop review.',
                'Apply generative AI, LLMs, Azure OpenAI and prompt engineering in delivery; work AI-driven with Claude Code and Augment Code for development, debugging and refactoring.',
                'Deliver API integrations with REST, JSON, Node.js/Express.js and NestJS; deploy serverless environments on AWS Lambda, API Gateway, S3 and CloudFront.',
                'Build Angular, React and TypeScript applications for international healthcare, clinical education and SaaS clients, with reusable components in Storybook.',
            ]),
            role('php', ['Built PHP and MySQL web applications (CodeIgniter) and customised CMS and e-commerce workflows on WordPress, Magento and OpenCart.']),
            role('axmor', ['Developed responsive web applications and trained developers in HTML, CSS, JavaScript, PHP and MySQL, building facilitation and communication skills.']),
            role('kila'),
        ],
        'projects': [
            HRMS,
            SDLC,
            STANDBY,
            {'name': 'Harris Health Arc - Connected Health Record Platform', 'site': 'harrisarc.health',
             'meta': 'Angular, TypeScript, Node.js, Docker, Augment Code',
             'bullets': ['Built features for a clinician-designed health record platform that reduces complexity in clinical decisions, using AI-assisted development.']},
            {'name': 'SAMM Safety - SaaS for Memorial Safety and Maintenance', 'site': 'sammsafety.co.uk',
             'meta': 'Angular, Kendo UI, C#, SQL',
             'bullets': ['Delivered inspection and maintenance management interfaces for a UK SaaS platform.']},
            {'name': 'Medtrics - Clinical Education Platform', 'site': 'medtricslab.com',
             'meta': 'Vue.js, Python/Django, PostgreSQL',
             'bullets': ['Built the front end of a platform that helps medical residency programs manage training.']},
        ],
    },
    {
        'file': 'Hakeem_PA_Senior_Frontend_Engineer_Resume',
        'focus': 'Frontend Architecture | Angular, React, TypeScript, RxJS | AI-Driven Development | 9+ Years',
        'skills_title': 'Technical Skills',
        'summary': ('Team Lead, Senior Software Engineer and Forward Deployed Engineer with 9+ years of experience building '
                    'responsive, scalable single-page applications (SPAs) with Angular, React, TypeScript, JavaScript and RxJS. '
                    'Delivered enterprise and SaaS web applications for international clients in healthcare, clinical education, '
                    'memorial safety management and e-commerce, using PrimeNG, Kendo UI, NGXS state management and REST API '
                    'integration, with NestJS and Node.js services behind them. Works AI-driven with Claude Code and Augment Code '
                    'and builds generative AI features with Azure OpenAI and prompt engineering. Leads a development team and '
                    'brings clear communication from a web development trainer background to cross-functional Agile/Scrum teams.'),
        'skills': [
            ('Frontend', 'Angular, React, TypeScript, JavaScript (ES6+), RxJS, NGXS, HTML5, CSS3, SCSS, Bootstrap 5, PrimeNG, Kendo UI, Storybook, Vue.js, jQuery, AJAX'),
            ('Architecture and Practices', 'Single-Page Applications (SPA), Component-Based Architecture, Reusable UI Components, State Management, Responsive Web Design, REST API Integration, Agile/Scrum, Debugging, Code Refactoring'),
            ('AI-Driven Development', 'Claude Code, Augment Code, Azure OpenAI, Prompt Engineering, Generative AI features (resume parsing, voice assistant, AI form-filling)'),
            ('Backend and Platforms', 'NestJS, Node.js, Express.js, PHP, Python (Basic), CodeIgniter, C#, .NET Core, Magento, WordPress, OpenCart, Salesforce'),
            ('Databases and Tools', 'MySQL, PostgreSQL, SQL, Git, Azure DevOps, Docker, Jira, SVN, Linux (Ubuntu)'),
            ('Leadership', 'Team Leadership, Forward Deployed Engineering, Stakeholder Management, Mentoring and Training'),
            ('Domain', 'Healthcare IT, FHIR, Clinical Education, E-commerce, SaaS, SEO'),
        ],
        'experience': [
            dict(VOFOX, bullets=[
                LEAD_BULLET,
                'Build and maintain responsive single-page applications for international clients using Angular, React, TypeScript, JavaScript, RxJS, HTML5 and SCSS.',
                'Develop reusable UI components with PrimeNG, Kendo UI and Bootstrap 5, documented in Storybook, to keep interfaces consistent and maintainable.',
                'Manage application state with NGXS and reactive data streams with RxJS; integrate front ends with REST APIs and NestJS and Node.js/Express.js services.',
                'Work AI-driven with Claude Code and Augment Code, and build generative AI features with Azure OpenAI and prompt engineering, to accelerate delivery, debugging and refactoring.',
                'Collaborate in cross-functional Agile/Scrum teams using Jira, Azure DevOps, Git and Docker, troubleshooting issues from development through release.',
            ]),
            role('php', ['Developed and maintained PHP and MySQL web applications with CodeIgniter and Smarty, including their HTML5, CSS3 and jQuery front ends.',
                         'Built and customized CMS and e-commerce sites on WordPress, Magento and OpenCart, using JavaScript and AJAX for dynamic pages.']),
            role('axmor', ['Developed responsive websites and web applications using HTML5, CSS3, Bootstrap, JavaScript, jQuery and PHP.',
                           'Trained and mentored trainees in web development fundamentals, including HTML, CSS, JavaScript, PHP and MySQL.']),
            role('kila'),
        ],
        'projects': [
            {'name': 'Harris Health Arc Platform | Connected health record (CHR) platform', 'site': 'harrisarc.health',
             'meta': 'Role: Software Engineer | Tech: Angular, TypeScript, PrimeNG, Node.js, Express.js, Docker, Augment Code',
             'bullets': ['Developed Angular and PrimeNG front-end features for a next-generation connected health record platform designed with clinicians to reduce complexity and support confident clinical decisions.',
                         'Worked alongside Node.js/Express.js services in Docker-based environments, using Augment Code for AI-assisted development.']},
            HRMS_SHORT,
            {'name': 'SAMM Safety | SaaS for memorial safety and maintenance', 'site': 'sammsafety.co.uk',
             'meta': 'Role: Developer | Tech: Angular, TypeScript, SCSS, Bootstrap 5, Kendo UI, C#, SQL',
             'bullets': ['Developed Angular and Kendo UI interfaces, styled with SCSS and Bootstrap 5, for a SaaS platform that helps stakeholders manage the safety and maintenance of memorials (C# backend, SQL database).']},
            {'name': 'Medtrics | Clinical education web app', 'site': 'medtricslab.com',
             'meta': 'Role: Senior Frontend Developer | Tech: Vue.js, HTML5, SCSS, Python/Django, PostgreSQL',
             'bullets': ['Built the Vue.js, HTML5 and SCSS front end of a unified clinical education platform that helps medical residency programs manage training, working against a Python/Django and PostgreSQL backend.']},
            {'name': 'DShop | Australian e-commerce store', 'site': 'dshop.com.au',
             'meta': 'Role: Developer | Tech: Magento, PHP, MySQL, HTML5, CSS, JavaScript',
             'bullets': ['Developed and customized a Magento online store for miscellaneous products, building storefront pages with HTML5, CSS and JavaScript on PHP and MySQL.']},
        ],
    },
    {
        'file': 'Hakeem_PA_Full_Stack_Engineer_Resume',
        'focus': 'AI-Driven and Full-Stack Development | Angular, React, TypeScript, NestJS, PHP | 9+ Years',
        'skills_title': 'Technical Skills',
        'summary': ('Team Lead, Senior Software Engineer and Forward Deployed Engineer with 9+ years of AI-driven, full-stack web '
                    'development: Angular, React, TypeScript and RxJS on the front end; NestJS, Node.js, Express.js and PHP '
                    '(CodeIgniter) on the back end, with working knowledge of C#/.NET Core; MySQL, PostgreSQL and SQL databases; '
                    'Docker and AWS serverless. Delivered enterprise and SaaS applications end to end for international clients '
                    'in healthcare, clinical education, memorial safety and e-commerce. '
                    'Works AI-driven with Claude Code and Augment Code, and builds generative AI features with Azure OpenAI and '
                    'prompt engineering, and leads an Agile/Scrum development team.'),
        'skills': [
            ('Frontend', 'Angular, React, TypeScript, JavaScript (ES6+), RxJS, NGXS, HTML5, CSS3, SCSS, Bootstrap 5, PrimeNG, Kendo UI, Storybook, Vue.js, jQuery, AJAX'),
            ('Backend and APIs', 'NestJS, Node.js, Express.js, REST APIs, PHP, CodeIgniter, Smarty, Python (Basic), C#, .NET Core'),
            ('Databases, Cloud and DevOps', 'MySQL, PostgreSQL, SQL, AWS Lambda, API Gateway, S3, CloudFront, Docker, Git, Azure DevOps, SVN, Linux (Ubuntu), Jira'),
            ('AI-Driven Development', 'Claude Code, Augment Code, Azure OpenAI, Prompt Engineering, Generative AI features (resume parsing, voice assistant, AI form-filling)'),
            ('Platforms and CMS', 'Magento, WordPress, OpenCart, Salesforce'),
            ('Leadership and Practices', 'Team Leadership, Forward Deployed Engineering, Full-Stack Development, Single-Page Applications, Component-Based Architecture, State Management, Agile/Scrum, Debugging, Code Refactoring'),
            ('Domain', 'Healthcare IT, FHIR, Clinical Education, E-commerce, SaaS, SEO'),
        ],
        'experience': [
            dict(VOFOX, bullets=[
                LEAD_BULLET,
                'Develop full-stack features for international client applications, pairing Angular, React, TypeScript and RxJS front ends with NestJS, Node.js and Express.js services.',
                'Integrate front ends with REST APIs and backend services, including C# and SQL-backed systems; manage client-side state with NGXS.',
                'Build reusable UI components with PrimeNG, Kendo UI and Bootstrap 5, documented in Storybook.',
                'Work AI-driven with Claude Code and Augment Code, and build generative AI features with Azure OpenAI and prompt engineering, to accelerate delivery, debugging and refactoring.',
                'Deploy serverless environments on AWS Lambda, API Gateway, S3 and CloudFront, and troubleshoot across the UI, APIs and data layer in Docker-based environments.',
            ]),
            role('php', ['Built and maintained PHP and MySQL web applications end to end with CodeIgniter and Smarty, from database queries and server-side logic to HTML5, CSS3 and jQuery front ends.',
                         'Developed and customized CMS and e-commerce sites on WordPress, Magento and OpenCart, using AJAX for dynamic, data-driven pages.']),
            role('axmor', ['Developed websites and web applications with PHP, MySQL, HTML5, CSS3, Bootstrap, JavaScript and jQuery.',
                           'Trained and mentored trainees in web development fundamentals, including HTML, CSS, JavaScript, PHP and MySQL.']),
            role('kila'),
        ],
        'projects': [
            {'name': 'Harris Health Arc Platform | Connected health record (CHR) platform', 'site': 'harrisarc.health',
             'meta': 'Role: Software Engineer | Tech: Angular, TypeScript, PrimeNG, Node.js, Express.js, Docker, Augment Code',
             'bullets': ['Developed features for a next-generation connected health record platform designed with clinicians, working across the Angular/PrimeNG front end and Node.js/Express.js services.',
                         'Used Docker-based environments and Augment Code for AI-assisted development to speed up delivery and debugging.']},
            HRMS_SHORT,
            STANDBY,
            {'name': 'SAMM Safety | SaaS for memorial safety and maintenance', 'site': 'sammsafety.co.uk',
             'meta': 'Role: Developer | Tech: Angular, TypeScript, SCSS, Bootstrap 5, Kendo UI, C#, SQL',
             'bullets': ['Developed features across an Angular, TypeScript and Kendo UI front end and a C# backend with a SQL database for a SaaS platform that helps stakeholders manage the safety and maintenance of memorials.']},
            {'name': 'Medtrics | Clinical education web app', 'site': 'medtricslab.com',
             'meta': 'Role: Senior Frontend Developer | Tech: Vue.js, HTML5, SCSS, Python/Django, PostgreSQL',
             'bullets': ['Built the Vue.js, HTML5 and SCSS front end of a unified clinical education platform for medical residency programs, integrated with a Python/Django backend and PostgreSQL database.']},
            {'name': 'DShop | Australian e-commerce store', 'site': 'dshop.com.au',
             'meta': 'Role: Developer | Tech: Magento, PHP, MySQL, HTML5, CSS, JavaScript',
             'bullets': ['Developed and customized a Magento online store for miscellaneous products, working across PHP and MySQL on the back end and HTML5, CSS and JavaScript on the storefront.']},
        ],
    },
]
