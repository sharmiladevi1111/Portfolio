from django.core.management.base import BaseCommand
from core.models import Profile, SkillCategory, Skill, Project, Experience, Education


class Command(BaseCommand):
    help = "Seed the database with Sharmila Devi S's portfolio content."

    def handle(self, *args, **options):
        profile, _ = Profile.objects.update_or_create(
            id=1,
            defaults=dict(
                full_name="Sharmila Devi S",
                title="Python Full Stack Developer",
                tagline="Building clean, functional web applications with Django & React.",
                bio=(
                    "I am an MCA graduate (2015) who recently completed a Python Full Stack "
                    "Development course (HTML, CSS, JavaScript, React, MySQL, Python, Django) with "
                    "a 2-month hands-on internship. After a career break focused on family, I have "
                    "returned with renewed energy, having built 6 full-stack and front-end projects "
                    "\u2014 including UrbanNest, a Grocery website, Payslip management, a Food "
                    "Delivery app, a Parlour Booking system, and an Event Management platform \u2014 "
                    "using tools like React, Django, Bootstrap, Tailwind CSS, and SQL databases, all "
                    "deployed live on Vercel and Render. I bring strong problem-solving skills, "
                    "adaptability, and a passion for building clean, functional web applications, and "
                    "I'm actively seeking a Web Developer role to grow and contribute to a dynamic team."
                ),
                short_bio=(
                    "MCA graduate (2015) and Python Full Stack Developer with hands-on experience "
                    "building 6 deployed web projects using HTML, CSS, JavaScript, React, Django, and "
                    "SQL. Passionate about creating functional, user-friendly applications and eager "
                    "to contribute as a Web Developer."
                ),
                email="Sharmiladevimca15@gmail.com",
                phone="8825656908",
                location="Dharmapuri, Tamil Nadu, India",
                github_url="https://github.com/sharmiladevi1111",
                linkedin_url="",
                years_experience_note="2+ years combined industry experience \u00b7 6 deployed projects",
            ),
        )

        # ---- Skills ----
        SkillCategory.objects.all().delete()
        categories = {
            "Languages": [("Python", 80), ("JavaScript", 75), ("SQL", 75)],
            "Frontend": [("HTML5", 90), ("CSS3", 88), ("Bootstrap", 85), ("Tailwind CSS", 78), ("React", 75)],
            "Backend": [("Django", 82), ("Django REST basics", 65)],
            "Databases & Tools": [("MySQL", 78), ("SQLite", 80), ("PostgreSQL", 65), ("Git & GitHub", 78), ("Vercel", 70), ("Render", 72)],
        }
        for order, (cat_name, skills) in enumerate(categories.items()):
            cat = SkillCategory.objects.create(name=cat_name, order=order)
            for s_order, (skill_name, prof) in enumerate(skills):
                Skill.objects.create(category=cat, name=skill_name, proficiency=prof, order=s_order)

        # ---- Projects ----
        Project.objects.all().delete()
        projects = [
            dict(
                title="UrbanNest",
                slug="urbannest",
                tagline="A real estate / property listing website built from a custom Figma design.",
                description=(
                    "UrbanNest is a real estate and property listing website built with HTML, CSS "
                    "and JavaScript, translating a custom Figma design into a fully responsive, "
                    "pixel-accurate front end. It focuses on clean property cards, clear listing "
                    "detail pages and an intuitive browsing experience for prospective buyers and "
                    "renters."
                ),
                tech_stack="HTML5, CSS3, JavaScript, Figma",
                github_url="https://github.com/sharmiladevi1111/UrbanNest.git",
                live_url="",
                cover_emoji="\U0001F3E1",
            ),
            dict(
                title="Grocery Website",
                slug="grocery-website",
                tagline="A responsive front-end grocery shopping experience.",
                description=(
                    "A responsive front-end grocery shopping website built with HTML, CSS, "
                    "JavaScript, Bootstrap and Tailwind CSS. Includes product browsing, category "
                    "filters and a cart-style shopping flow, styled with a mobile-first, "
                    "utility-driven layout."
                ),
                tech_stack="HTML5, CSS3, JavaScript, Bootstrap, Tailwind CSS",
                github_url="https://github.com/sharmiladevi1111/Groco-Website.git",
                live_url="https://groco-website-react.vercel.app/",
                cover_emoji="\U0001F6D2",
            ),
            dict(
                title="Payslip Management System",
                slug="payslip-management-system",
                tagline="A React-based payslip generation app with a clean, dynamic UI.",
                description=(
                    "A React-based payslip generation website built from a Figma design, featuring "
                    "clean UI and dynamic components for generating and viewing employee payslips "
                    "with a component-driven architecture."
                ),
                tech_stack="React, JavaScript, CSS3, Figma",
                github_url="https://github.com/sharmiladevi1111/Payslip-website.git",
                live_url="https://payslip-website.vercel.app/",
                cover_emoji="\U0001F4B0",
            ),
            dict(
                title="Food Delivery App",
                slug="food-delivery-app",
                tagline="A food ordering web app following a Figma design.",
                description=(
                    "A food ordering web application built with HTML, CSS and JavaScript, following "
                    "a Figma design. Covers menu browsing, item selection and an order review flow "
                    "with a mobile-friendly layout."
                ),
                tech_stack="HTML5, CSS3, JavaScript, Figma",
                github_url="https://github.com/sharmiladevi1111/food-delivery-app.git",
                live_url="https://food-delivery-app-69vf.vercel.app/",
                cover_emoji="\U0001F355",
            ),
            dict(
                title="Parlour Booking Website",
                slug="parlour-booking-website",
                tagline="A full-stack salon appointment booking system.",
                description=(
                    "A full-stack salon appointment booking system built with Python, Django, "
                    "Bootstrap and SQLite/PostgreSQL. Handles service selection, appointment "
                    "scheduling and booking management with a Django backend powering dynamic pages."
                ),
                tech_stack="Python, Django, Bootstrap, SQLite, PostgreSQL",
                github_url="https://github.com/sharmiladevi1111/Parlour_website.git",
                live_url="https://parlour-website-y2fm.onrender.com/",
                cover_emoji="\U0001F487",
            ),
            dict(
                title="Event Management Website",
                slug="event-management-website",
                tagline="A full-stack event planning and management platform.",
                description=(
                    "A full-stack event planning and management platform built with Python, Django, "
                    "Bootstrap and SQLite/PostgreSQL, supporting event creation, listings and "
                    "management through a dynamic, database-driven backend."
                ),
                tech_stack="Python, Django, Bootstrap, SQLite, PostgreSQL",
                github_url="https://github.com/sharmiladevi1111/Event_Management_website.git",
                live_url="https://make-events.onrender.com/",
                cover_emoji="\U0001F389",
            ),
        ]
        for order, p in enumerate(projects):
            Project.objects.create(order=order, is_featured=(order < 3), **p)

        # ---- Experience ----
        Experience.objects.all().delete()
        experiences = [
            dict(
                role="E-learning Developer",
                company="Learnnovators India Pvt Ltd",
                start_date="2015", end_date="2015 (3 months)",
                description="Created and designed e-learning web pages using templates as per client requirements.",
            ),
            dict(
                role="Software Engineer",
                company="Sastra Technologies Pvt Ltd",
                start_date="2014", end_date="2015 (1 yr 3 mo)",
                description="Created and maintained websites (Drupal, Linux) and made changes as per client requirements.",
            ),
            dict(
                role="Data Entry Operator",
                company="Sadhguru Infotech Pvt Ltd",
                start_date="Jun 2014", end_date="Jun 2015 (1 yr)",
                description="Handled data entry operations using HTML, CSS and MySQL on Windows.",
            ),
        ]
        for order, e in enumerate(experiences):
            Experience.objects.create(order=order, **e)

        # ---- Education ----
        Education.objects.all().delete()
        educations = [
            dict(degree="MCA (Master of Computer Applications)", institution="Anna University, Chennai", year="2015", percentage="75.00%"),
            dict(degree="B.Sc. Computer Science", institution="Periyar University, Salem", year="2013", percentage="68.00%"),
            dict(degree="HSC", institution="State Board", year="2010", percentage="52.00%"),
            dict(degree="SSLC", institution="State Board", year="2008", percentage="62.00%"),
        ]
        for order, ed in enumerate(educations):
            Education.objects.create(order=order, **ed)

        self.stdout.write(self.style.SUCCESS("Portfolio data seeded successfully."))
