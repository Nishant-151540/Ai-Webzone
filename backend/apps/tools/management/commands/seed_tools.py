from django.core.management.base import BaseCommand

from apps.tools.models import Category, Tag, Tool


SEED_TOOLS = [
    {
        "name": "ChatGPT",
        "category": "Conversational AI",
        "tagline": "AI assistant for writing, coding, and reasoning.",
        "description": "ChatGPT helps users draft content, answer questions, write code, and explore ideas.",
        "website_url": "https://chat.openai.com",
        "pricing_type": "freemium",
        "tags": ["chat", "writing", "coding"],
        "is_featured": True,
    },
    {
        "name": "Claude",
        "category": "Conversational AI",
        "tagline": "AI assistant for analysis, writing, and complex reasoning.",
        "description": "Claude is useful for long-form reasoning, summarization, writing, and analysis workflows.",
        "website_url": "https://claude.ai",
        "pricing_type": "freemium",
        "tags": ["chat", "analysis", "writing"],
        "is_featured": True,
    },
    {
        "name": "Perplexity",
        "category": "Research",
        "tagline": "AI answer engine for research and web discovery.",
        "description": "Perplexity combines search and AI answers to help users research topics quickly.",
        "website_url": "https://www.perplexity.ai",
        "pricing_type": "freemium",
        "tags": ["search", "research", "answers"],
        "is_featured": True,
    },
    {
        "name": "Midjourney",
        "category": "Image Generation",
        "tagline": "Generate high-quality images from text prompts.",
        "description": "Midjourney is a creative image generation tool used by designers, artists, and builders.",
        "website_url": "https://www.midjourney.com",
        "pricing_type": "paid",
        "tags": ["image", "design", "creative"],
        "is_featured": False,
    },
    {
        "name": "GitHub Copilot",
        "category": "Code Assistant",
        "tagline": "AI pair programmer inside your editor.",
        "description": "GitHub Copilot helps developers write, explain, and refactor code faster.",
        "website_url": "https://github.com/features/copilot",
        "pricing_type": "paid",
        "tags": ["coding", "developer", "productivity"],
        "is_featured": True,
    },
]


class Command(BaseCommand):
    help = "Seed starter categories, tags, and tools for the Tools MVP."

    def handle(self, *args, **options):
        created_count = 0
        for item in SEED_TOOLS:
            category, _ = Category.objects.get_or_create(name=item["category"])
            tool, created = Tool.objects.update_or_create(
                name=item["name"],
                defaults={
                    "category": category,
                    "tagline": item["tagline"],
                    "description": item["description"],
                    "website_url": item["website_url"],
                    "pricing_type": item["pricing_type"],
                    "is_featured": item["is_featured"],
                    "is_active": True,
                },
            )
            tags = [Tag.objects.get_or_create(name=tag)[0] for tag in item["tags"]]
            tool.tags.set(tags)
            created_count += int(created)

        self.stdout.write(self.style.SUCCESS(f"Seed complete. Created {created_count} tools."))
