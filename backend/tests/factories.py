import factory

from apps.tools.models import Category, Tag, Tool


class CategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Category

    name = factory.Sequence(lambda n: f"Category {n}")
    description = "A category for AI tools."
    is_active = True


class TagFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Tag

    name = factory.Sequence(lambda n: f"tag-{n}")


class ToolFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Tool

    name = factory.Sequence(lambda n: f"Tool {n}")
    category = factory.SubFactory(CategoryFactory)
    tagline = "A helpful AI tool."
    description = "This tool helps users complete AI-assisted workflows."
    website_url = factory.Sequence(lambda n: f"https://example{n}.com")
    pricing_type = Tool.PricingType.FREEMIUM
    is_active = True
