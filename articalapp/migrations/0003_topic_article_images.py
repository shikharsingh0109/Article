from django.db import migrations


ARTICLE_IMAGES = {
    "future-of-artificial-intelligence": "https://images.unsplash.com/photo-1677442136019-21780ecad995?auto=format&fit=crop&w=1600&q=85",
    "building-effortless-interfaces": "https://images.unsplash.com/photo-1559028012-481c04fa702d?auto=format&fit=crop&w=1600&q=85",
    "practical-guide-to-remote-team-leadership": "https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=1600&q=85",
    "designing-a-better-morning-routine": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=1600&q=85",
    "why-the-ocean-holds-scientific-secrets": "https://images.unsplash.com/photo-1518837695005-2083093ee35b?auto=format&fit=crop&w=1600&q=85",
    "digital-minimalism-for-creative-work": "https://images.unsplash.com/photo-1455390582262-044cdead277a?auto=format&fit=crop&w=1600&q=85",
    "from-prototype-to-product": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1600&q=85",
}


def set_topic_images(apps, schema_editor):
    Article = apps.get_model("articalapp", "Article")
    for slug, image_url in ARTICLE_IMAGES.items():
        Article.objects.filter(slug=slug).update(image_url=image_url)


def restore_default_images(apps, schema_editor):
    Article = apps.get_model("articalapp", "Article")
    default_image = (
        "https://images.unsplash.com/photo-1499750310107-5fef28a66643"
        "?auto=format&fit=crop&w=1200&q=80"
    )
    Article.objects.filter(slug__in=ARTICLE_IMAGES).update(image_url=default_image)


class Migration(migrations.Migration):
    dependencies = [
        ("articalapp", "0002_seed_articles"),
    ]

    operations = [
        migrations.RunPython(set_topic_images, restore_default_images),
    ]
