export const profile = {
  name: 'Esteban Giraldo',
  email: 'giraldomontenegro2304@gmail.com',
  linkedin: 'https://www.linkedin.com/in/esteban-giraldo-frm-6411ba372/',
  github: 'https://github.com/estebanfrm',
  whatsapp: 'https://wa.me/573126822833',
  cv: {
    en: '/cv-esteban.pdf',
    es: '/cv-esteban-es.pdf',
  },
}

export const defaultLocale = 'en'

export const studio = {
  name: 'Doble Toma',
  url: 'https://doble-toma.vercel.app',
}

export const localeOptions = [
  { code: 'en', short: 'EN', name: 'English' },
  { code: 'es', short: 'ES', name: 'Español' },
]

export const content = {
  en: {
    meta: {
      title: 'Esteban Giraldo | AI Developer',
    },
    ui: {
      mainNav: 'Main navigation',
      languageSwitch: 'Language',
      openPhoto: 'Enlarge photo of Esteban Giraldo',
      photo: 'Photo of Esteban Giraldo',
      closePhoto: 'Close photo',
      openMenu: 'Open menu',
      closeMenu: 'Close menu',
      nav: [
        { label: 'Home', href: '#inicio' },
        { label: 'About', href: '#sobre-mi' },
        { label: 'Skills', href: '#skills' },
        { label: 'Projects', href: '#proyectos' },
        { label: 'Contact', href: '#contacto' },
      ],
      heroActions: 'Main actions',
      heroSummary: 'Professional summary',
      viewProjects: 'View projects',
      downloadCv: 'Download CV',
      contact: 'Contact',
      filterSkills: 'Filter skills',
      allSkills: 'All',
      filterProjects: 'Filter projects',
      allProjects: 'All',
      comingSoon: 'Coming soon',
      demo: 'Demo',
      contactLinks: {
        linkedin: 'Professional profile',
        github: 'Repositories',
        whatsapp: 'Direct message',
      },
    },
    profile: {
      title: 'Systems Engineering Student | AI Developer',
      roleFocus: 'Junior Full Stack Developer',
      tagline:
        'I build clean, functional web solutions driven by continuous learning, with a strong focus on applied AI.',
    },
    studio: {
      heroLink: 'Doble Toma · AI video portfolio',
      eyebrow: 'Creative project',
      tagline: 'AI advertising videos for small businesses',
      description:
        'A project I build with a friend. Together, we turn ideas into advertising videos using AI. Explore our work and get in touch to create a video for your business.',
      action: 'View video portfolio',
    },
    sections: {
      about: {
        eyebrow: 'About me',
        title: 'A growing professional profile',
        text: 'Systems Engineering student who combines a solid academic foundation, technical curiosity and discipline to build real, well-documented software with modern and AI-assisted tools.',
      },
      skills: {
        eyebrow: 'Skills',
        title: 'Technologies and tools',
        text: 'Academic and hands-on stack focused on web development, APIs, data, development tools and artificial intelligence.',
      },
      projects: {
        eyebrow: 'Projects',
        title: 'Featured projects',
        text: 'A selection of real projects with an academic and professional focus, showcasing fullstack work, documentation, deployment and modern interfaces.',
      },
      experience: {
        eyebrow: 'Experience',
        title: 'Audit experience',
        text: 'Experience that adds value to development teams: auditing, attention to detail, AI-driven process automation, communication and responsible data handling.',
      },
      education: {
        eyebrow: 'Education',
        title: 'Academic background',
        text: 'Engineering degree in progress and advanced English certified at B2 level, supporting my profile as an AI developer.',
      },
      contact: {
        eyebrow: 'Contact',
        title: 'Available for projects',
        text: 'Open to collaborating on web development, AI, internships and technology projects where I can contribute clear solutions, commitment and continuous learning.',
      },
    },
    about: {
      intro:
        "I'm a Systems Engineering student, currently in my 7th semester (2026). I have built academic projects covering frontend, backend, databases and modern development tools.",
      details:
        'I enjoy creating clear, maintainable and useful software. I work daily with AI development tools such as Claude Code, Codex and local LLMs, and I orchestrate AI agents with Orca. I use them responsibly to build, document and improve digital products, while strengthening my skills in web development, backend, databases and Docker.',
      highlights: [
        'Constant learning and a growth mindset',
        'Solid foundations in web development and APIs',
        'AI-assisted development with Claude Code, Codex and local LLMs, orchestrating AI agents with Orca',
        'Professional audit experience with AI-assisted workflows',
      ],
    },
    skills: [
      {
        category: 'Frontend',
        items: ['HTML', 'CSS', 'JavaScript', 'Vue', 'React', 'Vite', 'Tailwind CSS'],
      },
      {
        category: 'Backend',
        items: [
          'Python',
          'Node.js',
          'Express',
          'FastAPI',
          'Django',
          'Django REST Framework',
        ],
      },
      {
        category: 'Databases',
        items: ['MySQL', 'PostgreSQL'],
      },
      {
        category: 'Tools',
        items: ['Docker', 'Git', 'GitHub'],
      },
      {
        category: 'AI development',
        items: [
          'Claude Code',
          'Codex',
          'Orca',
          'Local LLMs',
          'Prompt engineering',
          'AI skills & workflows',
        ],
      },
      {
        category: 'AI & multimedia',
        items: ['ComfyUI', 'Higgsfield'],
      },
    ],
    projects: [
      {
        name: 'Thesis Project Tracking · SGPG',
        description:
          'Web application for managing thesis projects from proposal to defense. Students submit PDFs, supervisors review milestones, and examiners record evaluations. The application enforces role-based access and tracks deadlines and progress history. The live demo uses sample projects and managed PostgreSQL.',
        technologies: [
          'Java 21',
          'Spring Boot',
          'Angular',
          'PostgreSQL',
          'JHipster',
          'Docker',
          'Vercel',
        ],
        github: 'https://github.com/estebanfrm/seguimiento-proyectos-grado',
        demo: 'https://sgpg-vercel.vercel.app',
        demoLabel: 'Live demo',
        status: 'Fullstack',
        featured: true,
      },
      {
        name: 'Registro diario de traslados · RVP',
        description:
          'Systems Engineering degree project for RVP Rescate Vida Propósito S.A.S. Mobile PWA for recording and reviewing ambulance transfers, with a PostgreSQL relational database, role-based access, data validation and offline synchronization. Includes database migrations and automated tests. Project in development.',
        technologies: [
          'PostgreSQL',
          'FastAPI',
          'Vue 3',
          'TypeScript',
          'SQLAlchemy',
          'Alembic',
          'Docker',
        ],
        github: 'https://github.com/estebanfrm/rvp-registro-traslados',
        demo: '',
        demoLabel: 'In development',
        status: 'Degree project',
        featured: true,
      },
      {
        name: 'Heladería Bot',
        description:
          'Ice cream ordering chatbot with WhatsApp Cloud API and web chat sharing the same conversation engine. AI interprets messages; the backend validates flavors, sauces and toppings and calculates totals. Includes a shopping cart, delivery details and inactivity timeouts. Project in development.',
        technologies: [
          'Vue 3',
          'TypeScript',
          'FastAPI',
          'PostgreSQL',
          'Docker',
          'WhatsApp Cloud API',
          'AI',
        ],
        github: 'https://github.com/estebanfrm/heladeria-bot',
        demo: '',
        demoLabel: 'Demo coming soon',
        status: 'Fullstack',
        featured: true,
      },
      {
        name: 'API Pulse',
        description:
          'Open-source HTTP API testing dashboard that shows responses, latency and a persistent history. Its public demo runs synthetic GET, POST, PUT and DELETE scenarios with rate limits, and a CI quality workflow runs tests, linting and dependency audits.',
        technologies: [
          'Vue',
          'Vite',
          'FastAPI',
          'PostgreSQL',
          'SQLAlchemy',
          'Docker',
          'GitHub Actions',
        ],
        github: 'https://github.com/estebanfrm/Api-Pulse',
        demo: 'https://api-pulse-web.onrender.com',
        demoLabel: 'Live demo',
        status: 'Fullstack',
        featured: true,
      },
      {
        name: 'Agrotech Campo-Ciudad',
        description:
          'B2B marketplace that connects rural producers with urban buyers such as restaurants, hotels and stores. Role-based flows for producers, buyers and administrators: product catalog with search and filters, order management and an admin panel, on a token-authenticated REST API. Backend deployed on Render and frontend on Vercel.',
        technologies: [
          'Django',
          'Django REST Framework',
          'React',
          'Vite',
          'Tailwind CSS',
          'PostgreSQL',
        ],
        github: 'https://github.com/estebanfrm/agrotech-campo-ciudad',
        demo: 'https://agrotech-campo-ciudad.vercel.app',
        demoLabel: 'Live demo',
        status: 'Fullstack',
        featured: true,
      },
    ],
    experience: [
      {
        role: 'AI-Assisted Auditor',
        company: 'Billing and documentation audits',
        period: '2026 – Present',
        description:
          'I audit billing, documentation and supporting records with an AI-assisted workflow I designed using custom AI skills. It automates repetitive steps such as organizing files, extracting data and verifying records, so I can focus on cross-checking sources and reporting inconsistencies before submission.',
        achievements: [
          'AI-assisted audit workflow built with custom AI skills',
          'Automated file organization, data extraction and record verification',
          'Clear findings reports before submission',
        ],
      },
    ],
    education: [
      {
        title: 'Systems Engineering',
        institution: 'University',
        period: '7th semester in 2026',
        description:
          'Academic training in programming, web development, databases, software architecture and engineering fundamentals.',
        linkLabel: 'University',
        linkUrl: 'https://unicatolica.edu.co',
      },
      {
        title: 'Advanced English',
        institution: 'Oxford B2 certificate',
        period: 'B2 level · Certified',
        description:
          'Advanced English communication for academic and professional contexts, certified at B2 level by Oxford.',
        linkLabel: 'Institute',
        linkUrl: 'https://learnenglish.edu.co/web2/',
      },
    ],
    stats: [
      { value: '7th', label: 'semester' },
      { value: '10+', label: 'technologies' },
      { value: 'B2', label: 'English · Oxford' },
      { value: 'AI', label: 'current focus' },
    ],
  },
  es: {
    meta: {
      title: 'Esteban Giraldo | Desarrollador de IA',
    },
    ui: {
      mainNav: 'Navegación principal',
      languageSwitch: 'Idioma',
      openPhoto: 'Ampliar foto de Esteban Giraldo',
      photo: 'Foto de Esteban Giraldo',
      closePhoto: 'Cerrar foto',
      openMenu: 'Abrir menú',
      closeMenu: 'Cerrar menú',
      nav: [
        { label: 'Inicio', href: '#inicio' },
        { label: 'Sobre mí', href: '#sobre-mi' },
        { label: 'Skills', href: '#skills' },
        { label: 'Proyectos', href: '#proyectos' },
        { label: 'Contacto', href: '#contacto' },
      ],
      heroActions: 'Acciones principales',
      heroSummary: 'Resumen profesional',
      viewProjects: 'Ver proyectos',
      downloadCv: 'Descargar CV',
      contact: 'Contacto',
      filterSkills: 'Filtrar habilidades',
      allSkills: 'Todas',
      filterProjects: 'Filtrar proyectos',
      allProjects: 'Todos',
      comingSoon: 'Próximamente',
      demo: 'Demo',
      contactLinks: {
        linkedin: 'Perfil profesional',
        github: 'Repositorios',
        whatsapp: 'Mensaje directo',
      },
    },
    profile: {
      title: 'Estudiante de Ingeniería de Sistemas | Desarrollador de IA',
      roleFocus: 'Desarrollador Full Stack Junior',
      tagline:
        'Construyo soluciones web limpias, funcionales y orientadas al aprendizaje continuo, con interés especial en IA aplicada.',
    },
    studio: {
      heroLink: 'Doble Toma · Portafolio de videos con IA',
      eyebrow: 'Proyecto creativo',
      tagline: 'Videos publicitarios con IA para pequeñas empresas',
      description:
        'Un proyecto que desarrollo junto a un amigo. Juntos, transformamos ideas en videos publicitarios con IA. Conoce nuestras creaciones y contáctanos para crear un video para tu negocio.',
      action: 'Ver portafolio de videos',
    },
    sections: {
      about: {
        eyebrow: 'Sobre mí',
        title: 'Perfil profesional en crecimiento',
        text: 'Estudiante de Ingeniería de Sistemas que combina una base académica sólida, curiosidad técnica y disciplina para construir software real y bien documentado con herramientas modernas y asistidas por IA.',
      },
      skills: {
        eyebrow: 'Skills',
        title: 'Tecnologías y herramientas',
        text: 'Stack académico y práctico enfocado en desarrollo web, APIs, datos, herramientas de trabajo e inteligencia artificial.',
      },
      projects: {
        eyebrow: 'Proyectos',
        title: 'Proyectos destacados',
        text: 'Selección de proyectos reales con enfoque académico y profesional, mostrando trabajo fullstack, documentación, despliegue y construcción de interfaces modernas.',
      },
      experience: {
        eyebrow: 'Experiencia',
        title: 'Experiencia en auditoría',
        text: 'Experiencia útil para equipos de desarrollo: auditoría, atención al detalle, automatización de procesos con IA, comunicación y manejo responsable de información.',
      },
      education: {
        eyebrow: 'Educación',
        title: 'Formación académica',
        text: 'Formación de ingeniería en curso e inglés avanzado certificado en nivel B2, que fortalecen mi perfil como desarrollador de IA.',
      },
      contact: {
        eyebrow: 'Contacto',
        title: 'Disponible para proyectos',
        text: 'Abierto a colaborar en desarrollo web, IA, prácticas profesionales y proyectos tecnológicos donde pueda aportar soluciones claras, compromiso y aprendizaje continuo.',
      },
    },
    about: {
      intro:
        'Soy estudiante de Ingeniería de Sistemas, actualmente cursando 7.º semestre en 2026. He desarrollado proyectos académicos con frontend, backend, bases de datos y herramientas modernas de desarrollo.',
      details:
        'Me interesa crear software claro, mantenible y útil. Trabajo a diario con herramientas de desarrollo con IA como Claude Code, Codex y LLM locales, y orquesto agentes de IA mediante Orca. Las uso de forma responsable para construir, documentar y mejorar productos digitales, mientras fortalezco mis habilidades en desarrollo web, backend, bases de datos y Docker.',
      highlights: [
        'Aprendizaje constante y mentalidad de mejora',
        'Bases sólidas en desarrollo web y APIs',
        'Desarrollo asistido por IA con Claude Code, Codex y LLM locales, orquestando agentes de IA mediante Orca',
        'Experiencia profesional en auditoría con flujos asistidos por IA',
      ],
    },
    skills: [
      {
        category: 'Frontend',
        items: ['HTML', 'CSS', 'JavaScript', 'Vue', 'React', 'Vite', 'Tailwind CSS'],
      },
      {
        category: 'Backend',
        items: [
          'Python',
          'Node.js',
          'Express',
          'FastAPI',
          'Django',
          'Django REST Framework',
        ],
      },
      {
        category: 'Bases de datos',
        items: ['MySQL', 'PostgreSQL'],
      },
      {
        category: 'Herramientas',
        items: ['Docker', 'Git', 'GitHub'],
      },
      {
        category: 'Desarrollo con IA',
        items: [
          'Claude Code',
          'Codex',
          'Orca',
          'LLM locales',
          'Prompts IA',
          'Skills y flujos de IA',
        ],
      },
      {
        category: 'IA y multimedia',
        items: ['ComfyUI', 'Higgsfield'],
      },
    ],
    projects: [
      {
        name: 'Seguimiento de proyectos de grado · SGPG',
        description:
          'Aplicación web para gestionar proyectos de grado desde la propuesta hasta la sustentación. Los estudiantes entregan PDF, los tutores revisan los avances y los jurados registran evaluaciones. El sistema controla el acceso por roles, los plazos y el historial de avance. La demo usa proyectos ficticios y PostgreSQL administrado.',
        technologies: [
          'Java 21',
          'Spring Boot',
          'Angular',
          'PostgreSQL',
          'JHipster',
          'Docker',
          'Vercel',
        ],
        github: 'https://github.com/estebanfrm/seguimiento-proyectos-grado',
        demo: 'https://sgpg-vercel.vercel.app',
        demoLabel: 'Demo en vivo',
        status: 'Fullstack',
        featured: true,
      },
      {
        name: 'Registro diario de traslados · RVP',
        description:
          'Proyecto de grado de Ingeniería de Sistemas para RVP Rescate Vida Propósito S.A.S. Aplicación web instalable para registrar y consultar traslados en ambulancia, con una base de datos relacional en PostgreSQL, acceso por roles, validación de datos y sincronización sin conexión. Incluye migraciones de base de datos y pruebas automatizadas. Proyecto en desarrollo.',
        technologies: [
          'PostgreSQL',
          'FastAPI',
          'Vue 3',
          'TypeScript',
          'SQLAlchemy',
          'Alembic',
          'Docker',
        ],
        github: 'https://github.com/estebanfrm/rvp-registro-traslados',
        demo: '',
        demoLabel: 'En desarrollo',
        status: 'Proyecto de grado',
        featured: true,
      },
      {
        name: 'Heladería Bot',
        description:
          'Chatbot de pedidos para una heladería, con WhatsApp Cloud API y chat web sobre el mismo motor de conversación. La IA interpreta los mensajes; el backend valida sabores, salsas y toppings y calcula los totales. Incluye carrito, datos de entrega y cierre por inactividad. Proyecto en desarrollo.',
        technologies: [
          'Vue 3',
          'TypeScript',
          'FastAPI',
          'PostgreSQL',
          'Docker',
          'WhatsApp Cloud API',
          'IA',
        ],
        github: 'https://github.com/estebanfrm/heladeria-bot',
        demo: '',
        demoLabel: 'Demo próximamente',
        status: 'Fullstack',
        featured: true,
      },
      {
        name: 'API Pulse',
        description:
          'Panel open source para probar APIs HTTP que muestra respuestas, latencia e historial persistente. Su demo pública ejecuta escenarios sintéticos GET, POST, PUT y DELETE con límites de uso, y un workflow de calidad en CI corre pruebas, lint y auditoría de dependencias.',
        technologies: [
          'Vue',
          'Vite',
          'FastAPI',
          'PostgreSQL',
          'SQLAlchemy',
          'Docker',
          'GitHub Actions',
        ],
        github: 'https://github.com/estebanfrm/Api-Pulse',
        demo: 'https://api-pulse-web.onrender.com',
        demoLabel: 'Demo en vivo',
        status: 'Fullstack',
        featured: true,
      },
      {
        name: 'Agrotech Campo-Ciudad',
        description:
          'Marketplace B2B que conecta productores rurales con compradores urbanos como restaurantes, hoteles y tiendas. Flujos por rol para productores, compradores y administradores: catálogo con búsqueda y filtros, gestión de pedidos y panel de administración, sobre una API REST con autenticación por token. Backend desplegado en Render y frontend en Vercel.',
        technologies: [
          'Django',
          'Django REST Framework',
          'React',
          'Vite',
          'Tailwind CSS',
          'PostgreSQL',
        ],
        github: 'https://github.com/estebanfrm/agrotech-campo-ciudad',
        demo: 'https://agrotech-campo-ciudad.vercel.app',
        demoLabel: 'Demo en vivo',
        status: 'Fullstack',
        featured: true,
      },
    ],
    experience: [
      {
        role: 'Auditor con IA',
        company: 'Auditoría de facturación y documentación',
        period: '2026 – Actualidad',
        description:
          'Audito facturación, documentación y soportes con un flujo de trabajo asistido por IA que diseñé con skills personalizadas. Automatiza pasos repetitivos como organizar archivos, extraer datos y verificar registros, para enfocarme en cruzar fuentes y reportar inconsistencias antes de radicar.',
        achievements: [
          'Flujo de auditoría asistido por IA con skills personalizadas',
          'Organización de archivos, extracción de datos y verificación de registros automatizadas',
          'Reportes claros de hallazgos antes de radicar',
        ],
      },
    ],
    education: [
      {
        title: 'Ingeniería de Sistemas',
        institution: 'Universidad',
        period: '7.º semestre en 2026',
        description:
          'Formación académica en programación, desarrollo web, bases de datos, arquitectura de software y fundamentos de ingeniería.',
        linkLabel: 'Universidad',
        linkUrl: 'https://unicatolica.edu.co',
      },
      {
        title: 'Inglés avanzado',
        institution: 'Certificado Oxford B2',
        period: 'Nivel B2 · Certificado',
        description:
          'Comunicación avanzada en inglés para contextos académicos y profesionales, certificada en nivel B2 por Oxford.',
        linkLabel: 'Instituto',
        linkUrl: 'https://learnenglish.edu.co/web2/',
      },
    ],
    stats: [
      { value: '7.º', label: 'semestre' },
      { value: '10+', label: 'tecnologías' },
      { value: 'B2', label: 'inglés · Oxford' },
      { value: 'IA', label: 'enfoque actual' },
    ],
  },
}
