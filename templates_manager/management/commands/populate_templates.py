from django.core.management.base import BaseCommand
from templates_manager.models import ResumeTemplate, TemplatePlaceholder


class Command(BaseCommand):
    help = 'Populate database with sample LaTeX resume templates'

    def handle(self, *args, **options):
        # Sample templates data
        templates_data = [
            {
                "name": "Modern Professional",
                "description": "A clean, modern professional resume template with clear sections and good spacing.",
                "category": "modern",
                "latex_code": r"""
\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.5in]{geometry}
\usepackage{enumitem}
\usepackage{fontawesome}
\usepackage{xcolor}
\usepackage{hyperref}

\hypersetup{
    colorlinks=true,
    linkcolor=blue,
    filecolor=magenta,      
    urlcolor=blue,
}

\pagestyle{empty}
\setlength{\parindent}{0pt}

% Custom colors
\definecolor{primary}{RGB}{0,123,255}
\definecolor{secondary}{RGB}{108,117,125}

% Header
\newcommand{\header}[2]{
    \begin{center}
        {\Large \textbf{#1}} \\[0.3em]
        {\color{secondary} #2}
    \end{center}
    \vspace{0.5em}
}

% Section
\newcommand{\sectiontitle}[1]{
    \vspace{0.5em}
    {\color{primary} \textbf{\large #1}} \\[0.2em]
    \rule{\textwidth}{0.5pt} \\[0.3em]
}

% Experience/Education item
\newcommand{\item}[4]{
    \textbf{#1} \hfill {\color{secondary} #2} \\
    \textit{#3} \hfill {\color{secondary} #4} \\
    \vspace{0.2em}
}

\begin{document}

% Header
\header{{{full_name}}}{{email} $\cdot$ {phone} $\cdot$ {location}}

% Contact Links
\begin{center}
    \if{linkedin}
        \href{{{linkedin}}}{\faLinkedin\ LinkedIn} $\cdot$
    \fi
    \if{github}
        \href{{{github}}}{\faGithub\ GitHub}
    \fi
    \if{website}
        $\cdot$ \href{{{website}}}{\faGlobe\ Website}
    \fi
\end{center}

% Summary
\sectiontitle{Professional Summary}
{summary}

% Experience
\sectiontitle{Professional Experience}
\foreach{exp}{experience}{
    \item{exp.company}{exp.start_date - exp.end_date}{exp.title}{exp.location}
    \begin{itemize}[leftmargin=1em]
        \foreach{bullet}{exp.bullets}{
            \item bullet
        }
    \end{itemize}
    \vspace{0.3em}
}

% Education
\sectiontitle{Education}
\foreach{edu}{education}{
    \item{edu.institution}{edu.graduation_date}{edu.degree}{edu.gpa}
    \if{edu.major}
        \textit{edu.major}
    \fi
    \vspace{0.3em}
}

% Skills
\sectiontitle{Technical Skills}
\foreach{skill_group}{skills}{
    \textbf{skill_group.category}: skill_group.skills \\
}

% Projects
\sectiontitle{Projects}
\foreach{project}{projects}{
    \textbf{project.name} \hfill \href{project.url}{project.url}
    \if{project.description}
        \\ project.description
    \fi
    \if{project.technologies}
        \\ \textit{Technologies:} project.technologies
    \fi
    \vspace{0.3em}
}

% Certifications
\if{certifications}
    \sectiontitle{Certifications}
    \foreach{cert}{certifications}{
        \textbf{cert.name} \hfill cert.issuer $\cdot$ cert.date \\
        \if{cert.description}
            cert.description \\
        \fi
        \vspace{0.2em}
    }
\fi

% Achievements
\if{achievements}
    \sectiontitle{Achievements}
    \begin{itemize}[leftmargin=1em]
        \foreach{achievement}{achievements}{
            \item achievement
        }
    \end{itemize}
\fi

% Languages
\if{languages}
    \sectiontitle{Languages}
    \foreach{lang}{languages}{
        \textbf{lang.language}: lang.proficiency \\
    }
\fi

% Interests
\if{interests}
    \sectiontitle{Interests}
    interests
\fi

\end{document}
""",
                "placeholders": [
                    {"name": "{{full_name}}", "description": "Full name of the person", "field_type": "text", "is_required": True},
                    {"name": "{{email}}", "description": "Email address", "field_type": "email", "is_required": True},
                    {"name": "{{phone}}", "description": "Phone number", "field_type": "text", "is_required": False},
                    {"name": "{{location}}", "description": "City, State/Country", "field_type": "text", "is_required": False},
                    {"name": "{{linkedin}}", "description": "LinkedIn profile URL", "field_type": "url", "is_required": False},
                    {"name": "{{github}}", "description": "GitHub profile URL", "field_type": "url", "is_required": False},
                    {"name": "{{website}}", "description": "Personal website URL", "field_type": "url", "is_required": False},
                    {"name": "{{summary}}", "description": "Professional summary", "field_type": "text", "is_required": False},
                ]
            },
            {
                "name": "Classic Academic",
                "description": "A traditional academic resume template suitable for research and academic positions.",
                "category": "classic",
                "latex_code": r"""
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=1in]{geometry}
\usepackage{enumitem}
\usepackage{times}
\usepackage{hyperref}

\hypersetup{
    colorlinks=true,
    linkcolor=black,
    urlcolor=blue,
}

\pagestyle{empty}
\setlength{\parindent}{0pt}

% Header
\newcommand{\header}[2]{
    \begin{center}
        {\Large \textbf{#1}} \\[0.5em]
        {\large #2}
    \end{center}
    \vspace{1em}
}

% Section
\newcommand{\sectiontitle}[1]{
    \vspace{0.8em}
    {\large \textbf{#1}} \\[0.3em]
    \rule{\textwidth}{1pt} \\[0.5em]
}

% Experience/Education item
\newcommand{\item}[4]{
    \textbf{#1} \hfill #2 \\
    \textit{#3} \hfill #4 \\
    \vspace{0.3em}
}

\begin{document}

% Header
\header{{{full_name}}}{{email}}

% Contact Information
\begin{center}
    \if{phone}
        {phone} $\cdot$
    \fi
    \if{location}
        {location} $\cdot$
    \fi
    \if{linkedin}
        \href{{{linkedin}}}{LinkedIn}
    \fi
    \if{github}
        $\cdot$ \href{{{github}}}{GitHub}
    \fi
    \if{website}
        $\cdot$ \href{{{website}}}{Website}
    \fi
\end{center}

% Summary
\if{summary}
    \sectiontitle{Summary}
    {summary}
\fi

% Education
\sectiontitle{Education}
\foreach{edu}{education}{
    \item{edu.institution}{edu.graduation_date}{edu.degree}{edu.gpa}
    \if{edu.major}
        \textit{edu.major}
    \fi
    \vspace{0.3em}
}

% Experience
\sectiontitle{Experience}
\foreach{exp}{experience}{
    \item{exp.company}{exp.start_date - exp.end_date}{exp.title}{exp.location}
    \begin{itemize}[leftmargin=1em]
        \foreach{bullet}{exp.bullets}{
            \item bullet
        }
    \end{itemize}
    \vspace{0.3em}
}

% Research/Projects
\sectiontitle{Research \& Projects}
\foreach{project}{projects}{
    \textbf{project.name} \hfill \if{project.url}\href{project.url}{project.url}\fi
    \if{project.description}
        \\ project.description
    \fi
    \if{project.technologies}
        \\ \textit{Technologies:} project.technologies
    \fi
    \vspace{0.3em}
}

% Skills
\sectiontitle{Technical Skills}
\foreach{skill_group}{skills}{
    \textbf{skill_group.category}: skill_group.skills \\
}

% Awards and Honors
\if{achievements}
    \sectiontitle{Awards \& Honors}
    \foreach{achievement}{achievements}{
        \textbf{achievement.title} \hfill achievement.date \\
        achievement.description \\
        \vspace{0.2em}
    }
\fi

% Certifications
\if{certifications}
    \sectiontitle{Certifications}
    \foreach{cert}{certifications}{
        \textbf{cert.name} \hfill cert.issuer $\cdot$ cert.date \\
        \if{cert.description}
            cert.description \\
        \fi
        \vspace{0.2em}
    }
\fi

% Languages
\if{languages}
    \sectiontitle{Languages}
    \foreach{lang}{languages}{
        \textbf{lang.language}: lang.proficiency \\
    }
\fi

\end{document}
""",
                "placeholders": [
                    {"name": "{{full_name}}", "description": "Full name of the person", "field_type": "text", "is_required": True},
                    {"name": "{{email}}", "description": "Email address", "field_type": "email", "is_required": True},
                    {"name": "{{phone}}", "description": "Phone number", "field_type": "text", "is_required": False},
                    {"name": "{{location}}", "description": "City, State/Country", "field_type": "text", "is_required": False},
                    {"name": "{{linkedin}}", "description": "LinkedIn profile URL", "field_type": "url", "is_required": False},
                    {"name": "{{github}}", "description": "GitHub profile URL", "field_type": "url", "is_required": False},
                    {"name": "{{website}}", "description": "Personal website URL", "field_type": "url", "is_required": False},
                    {"name": "{{summary}}", "description": "Professional summary", "field_type": "text", "is_required": False},
                ]
            }
        ]

        # Check if templates already exist
        existing_templates = ResumeTemplate.objects.filter(name__in=[t['name'] for t in templates_data])
        if existing_templates.exists():
            self.stdout.write(
                self.style.WARNING('Some templates already exist. Skipping...')
            )
            return

        # Create templates
        for template_data in templates_data:
            # Create template
            template = ResumeTemplate.objects.create(
                name=template_data['name'],
                description=template_data['description'],
                category=template_data['category'],
                latex_code=template_data['latex_code'],
                is_active=True
            )
            
            # Create placeholders
            for placeholder_data in template_data['placeholders']:
                TemplatePlaceholder.objects.create(
                    template=template,
                    name=placeholder_data['name'],
                    description=placeholder_data['description'],
                    field_type=placeholder_data['field_type'],
                    is_required=placeholder_data['is_required']
                )
            
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created template: {template.name}')
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with sample templates')
        ) 