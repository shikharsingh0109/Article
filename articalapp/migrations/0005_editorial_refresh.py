from django.db import migrations


EDITORIAL_CONTENT = {
    "future-of-artificial-intelligence": (
        "The useful question about artificial intelligence is no longer whether it can generate impressive output. "
        "It is whether teams can use it responsibly to improve real decisions, useful workflows, and customer experiences.",
        "In practice, the strongest implementations start with a narrow problem: summarizing support conversations, "
        "drafting the first pass of internal documentation, or helping analysts search large collections of evidence. "
        "These tasks have clear inputs and measurable outcomes. They also give organizations an opportunity to learn "
        "where human judgment remains essential.",
        "Governance should begin before a model reaches production. Define which information it may access, document "
        "where its answers can be used, and make exceptions visible to employees and customers. Teams should test "
        "performance against realistic edge cases and monitor the system after launch, rather than relying on one-time "
        "quality checks.",
        "The organizations that benefit most will treat AI as a capability to be managed, not a feature to be advertised. "
        "They will train people, preserve accountability, and keep a human in the loop for consequential choices.",
    ),
    "building-effortless-interfaces": (
        "An effortless interface is not one that contains the fewest elements. It is one that makes the right next action "
        "easy to understand and gives people enough context to act with confidence.",
        "Visual hierarchy carries much of the work. A strong heading should identify the purpose of a page, while labels, "
        "spacing, and emphasis should show which information is primary. When everything receives the same treatment, "
        "people spend time determining what matters instead of completing the task.",
        "Good product language is equally important. Buttons should describe an outcome, form labels should avoid jargon, "
        "and errors should explain how to recover. Progressive disclosure can keep advanced settings available without "
        "making the core experience feel crowded.",
        "The final test is behavioral, not aesthetic. Watch people use the product without guiding every step. The points "
        "where they hesitate, search, or backtrack reveal the real work still to be done.",
    ),
    "practical-guide-to-remote-team-leadership": (
        "Distributed work does not fail because people lack tools. It fails when teams are unclear about priorities, "
        "ownership, or how decisions are made.",
        "A strong remote team starts with written context. Set measurable goals, state the owner for each outcome, and "
        "document decisions where the full team can find them. This reduces the need for status meetings and helps people "
        "make useful choices across time zones.",
        "Communication should be intentional. Use synchronous meetings for disagreement, feedback, or time-sensitive "
        "coordination. Use asynchronous updates for progress, risks, and questions that do not require everyone in the "
        "same room at the same moment.",
        "Managers should evaluate outcomes rather than online presence. Create reliable feedback loops, recognize "
        "contributions in public, and check in privately when energy or clarity appears to be slipping.",
    ),
    "designing-a-better-morning-routine": (
        "A productive morning is less about a perfect routine than a repeatable sequence that makes the rest of the day "
        "easier to enter.",
        "Begin by identifying the first task that deserves attention. If that task depends on another person or a specific "
        "piece of equipment, prepare it the evening before. A short list of no more than three priorities is often enough.",
        "Protect a small period of uninterrupted time before opening messages. Even twenty-five minutes spent on the most "
        "important task can create a sense of momentum. Water, movement, and a regular meal may then serve as foundations "
        "rather than burdensome additions.",
        "The routine should also be flexible. Travel, family responsibilities, and changing schedules will interrupt ideal "
        "plans. A minimum version of the routine—one priority and ten focused minutes—keeps the habit resilient.",
    ),
    "why-the-ocean-holds-scientific-secrets": (
        "The ocean covers more than seventy percent of Earth's surface, yet much of its biological and physical complexity "
        "remains difficult to observe.",
        "Scientists now combine satellite measurements, autonomous vehicles, and long-duration sensors to track temperature "
        "change, currents, and marine ecosystems. These systems can remain in the field longer than a crewed expedition "
        "and can reach environments that are too deep or remote for routine human access.",
        "The resulting information has practical value. Better observations improve weather forecasts, fisheries management, "
        "shipping routes, and planning for coastal hazards. They also create a longer record for distinguishing natural "
        "variation from long-term change.",
        "Understanding the ocean requires collaboration across disciplines. Oceanographers, engineers, local communities, "
        "and data specialists each contribute information that can reveal a more complete picture of a changing planet.",
    ),
    "digital-minimalism-for-creative-work": (
        "Creative attention is a limited resource. Every open tab, notification, and unfinished communication makes a claim "
        "on it, even when the interruption feels minor.",
        "Digital minimalism starts by separating tools from entertainment. Keep the software required for the creative process "
        "within easy reach, then add friction to feeds and services that compete for attention. A separate browser profile or "
        "a scheduled check-in can be more effective than another reminder to exercise discipline.",
        "It also means preserving room for unfinished thought. Leave gaps in the day for reading, sketching, walking, or "
        "reviewing work without immediately converting it into a new task.",
        "The goal is not to abandon technology. It is to make sure that every useful tool earns its place in the process.",
    ),
    "from-prototype-to-product": (
        "A prototype should answer a question, not reproduce an imaginary finished product. Its value comes from what a team "
        "learns before implementation costs become difficult to reverse.",
        "Start with the riskiest assumption. If users may not understand a workflow, test that workflow before refining visual "
        "details. If a technical integration may not be dependable, validate it before designing a broad experience around it.",
        "Move from prototype to product through short, observable releases. Publish to a small group, measure the intended "
        "outcome, and record unexpected behavior. Reliability, accessibility, data quality, and support become central once "
        "real people depend on the result.",
        "A narrow product that works consistently is more valuable than a broad launch full of unresolved edges.",
    ),
}


def refresh_editorial_content(apps, schema_editor):
    Article = apps.get_model("articalapp", "Article")
    for slug, paragraphs in EDITORIAL_CONTENT.items():
        Article.objects.filter(slug=slug).update(
            excerpt={
                "future-of-artificial-intelligence": "How organizations can adopt AI with clear limits, measurable outcomes, and human accountability.",
                "building-effortless-interfaces": "A practical framework for hierarchy, language, testing, and the details that reduce user effort.",
                "practical-guide-to-remote-team-leadership": "Build clarity, trust, and reliable momentum across distributed teams.",
                "designing-a-better-morning-routine": "A repeatable approach to focus, priorities, and a morning that adapts to real life.",
                "why-the-ocean-holds-scientific-secrets": "How new ocean observations are changing climate science and our understanding of marine ecosystems.",
                "digital-minimalism-for-creative-work": "A realistic way to protect attention and make space for original thinking.",
                "from-prototype-to-product": "A focused path from a useful experiment to reliable software people can depend on.",
            }.get(slug, ""),
            content="\n\n".join(paragraphs),
        )


def restore_editorial_content(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [
        ("articalapp", "0004_article_image"),
    ]

    operations = [
        migrations.RunPython(refresh_editorial_content, restore_editorial_content),
    ]
