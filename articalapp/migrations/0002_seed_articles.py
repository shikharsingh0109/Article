from django.conf import settings
from django.db import migrations


def seed_articles(apps, schema_editor):
    User = apps.get_model("auth", "User")
    Category = apps.get_model("articalapp", "Category")
    Article = apps.get_model("articalapp", "Article")

    author, _ = User.objects.get_or_create(
        username="article_editor",
        defaults={
            "first_name": "Article",
            "last_name": "Editor",
            "is_staff": True,
        },
    )

    categories = {
        "Technology": "technology",
        "Design": "design",
        "Business": "business",
        "Lifestyle": "lifestyle",
        "Science": "science",
    }
    category_objects = {}
    for name, slug in categories.items():
        category_objects[name], _ = Category.objects.get_or_create(
            slug=slug,
            defaults={"name": name},
        )

    articles = [
        ("The Future of Artificial Intelligence", "future-of-artificial-intelligence", "Technology", "How AI is changing the way we work", "Artificial intelligence is moving from an experimental tool into everyday infrastructure. Teams are using it to automate repetitive tasks, improve decisions, and unlock new ways of serving customers.\n\nThe most successful organizations will combine powerful models with human judgment. Responsible adoption means protecting privacy, testing for bias, and keeping people informed about how automated systems are used."),
        ("Building Interfaces That Feel Effortless", "building-effortless-interfaces", "Design", "Simple principles for creating memorable digital experiences", "Great interfaces remove uncertainty. They guide attention, explain choices, and make the next action feel obvious.\n\nStart with clear language and a strong visual hierarchy. Test with real users, pay attention to friction, and refine every interaction until the product feels natural rather than impressive."),
        ("A Practical Guide to Remote Team Leadership", "practical-guide-to-remote-team-leadership", "Business", "Create focus, trust, and momentum across distributed teams", "Remote leadership depends on clarity. Define outcomes, document decisions, and create predictable opportunities for collaboration.\n\nStrong distributed teams communicate with purpose rather than constant meetings. Shared context and thoughtful asynchronous updates give everyone the space to do meaningful work."),
        ("Designing a Better Morning Routine", "designing-a-better-morning-routine", "Lifestyle", "Small habits that bring consistency to busy days", "A useful morning routine does not need to be elaborate. The strongest routines connect a few simple actions to a clear intention.\n\nChoose one healthy habit, protect a block of quiet time, and prepare your environment the night before. Consistency matters more than optimization."),
        ("Why the Ocean Holds Scientific Secrets", "why-the-ocean-holds-scientific-secrets", "Science", "Exploring the ecosystems that shape life on Earth", "The ocean regulates climate, produces much of the oxygen we breathe, and contains ecosystems that remain largely unexplored.\n\nModern research combines satellites, robotic vehicles, and environmental sensors to reveal patterns that were once impossible to observe. These discoveries help scientists understand a changing planet."),
        ("Digital Minimalism for Creative Work", "digital-minimalism-for-creative-work", "Lifestyle", "Protect attention and make space for original thinking", "Creative work requires more than access to tools. It needs uninterrupted attention, enough quiet to think, and a clear boundary around what matters now.\n\nReview the apps and notifications that compete for your attention. Keep tools that help the creative process and remove the rest."),
        ("From Prototype to Product", "from-prototype-to-product", "Technology", "A focused path from early idea to reliable software", "A prototype is a question made visible. It lets a team test assumptions before committing to a complete implementation.\n\nMove toward a product by learning from real behavior, prioritizing reliability, and improving the experience in small iterations. A narrow and working solution is often more valuable than a broad unfinished one."),
    ]

    for title, slug, category_name, excerpt, content in articles:
        Article.objects.update_or_create(
            slug=slug,
            defaults={
                "title": title,
                "author": author,
                "category": category_objects[category_name],
                "excerpt": excerpt,
                "content": content,
                "image_url": "https://images.unsplash.com/photo-1499750310107-5fef28a66643?auto=format&fit=crop&w=1200&q=80",
                "published": True,
            },
        )


def remove_seed_articles(apps, schema_editor):
    Article = apps.get_model("articalapp", "Article")
    Article.objects.filter(
        slug__in=[
            "future-of-artificial-intelligence",
            "building-effortless-interfaces",
            "practical-guide-to-remote-team-leadership",
            "designing-a-better-morning-routine",
            "why-the-ocean-holds-scientific-secrets",
            "digital-minimalism-for-creative-work",
            "from-prototype-to-product",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("articalapp", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_articles, remove_seed_articles),
    ]
