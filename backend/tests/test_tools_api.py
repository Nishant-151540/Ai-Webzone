import pytest
from rest_framework.test import APIClient

from tests.factories import CategoryFactory, TagFactory, ToolFactory


pytestmark = pytest.mark.django_db


@pytest.fixture
def client():
    return APIClient()


def test_category_list_returns_only_active_categories(client):
    active = CategoryFactory(name="Writing", is_active=True)
    CategoryFactory(name="Hidden", is_active=False)

    response = client.get("/api/categories/")

    assert response.status_code == 200
    assert [item["slug"] for item in response.data] == [active.slug]


def test_tool_list_returns_only_active_tools(client):
    visible = ToolFactory(name="Visible Tool", is_active=True)
    ToolFactory(name="Hidden Tool", is_active=False)

    response = client.get("/api/tools/")

    assert response.status_code == 200
    names = [item["name"] for item in response.data["results"]]
    assert visible.name in names
    assert "Hidden Tool" not in names


def test_tool_detail_works_by_slug(client):
    tool = ToolFactory(name="ChatGPT")

    response = client.get(f"/api/tools/{tool.slug}/")

    assert response.status_code == 200
    assert response.data["name"] == "ChatGPT"
    assert "description" in response.data


def test_search_finds_tools_by_text(client):
    ToolFactory(name="Podcast Transcriber", tagline="Turn audio into notes")
    ToolFactory(name="Image Maker", tagline="Generate art")

    response = client.get("/api/tools/", {"search": "podcast"})

    assert response.status_code == 200
    assert [item["name"] for item in response.data["results"]] == ["Podcast Transcriber"]


def test_category_filter_works(client):
    writing = CategoryFactory(name="Writing")
    image = CategoryFactory(name="Image")
    expected = ToolFactory(name="Copy Tool", category=writing)
    ToolFactory(name="Image Tool", category=image)

    response = client.get("/api/tools/", {"category": writing.slug})

    assert response.status_code == 200
    assert [item["name"] for item in response.data["results"]] == [expected.name]


def test_pricing_filter_works(client):
    ToolFactory(name="Free Tool", pricing_type="free")
    ToolFactory(name="Paid Tool", pricing_type="paid")

    response = client.get("/api/tools/", {"pricing_type": "free"})

    assert response.status_code == 200
    assert [item["name"] for item in response.data["results"]] == ["Free Tool"]


def test_tag_filter_works(client):
    automation = TagFactory(name="automation")
    expected = ToolFactory(name="Workflow Tool")
    expected.tags.add(automation)
    ToolFactory(name="Other Tool")

    response = client.get("/api/tools/", {"tag": automation.slug})

    assert response.status_code == 200
    assert [item["name"] for item in response.data["results"]] == [expected.name]


def test_featured_filter_works(client):
    ToolFactory(name="Featured Tool", is_featured=True)
    ToolFactory(name="Normal Tool", is_featured=False)

    response = client.get("/api/tools/", {"is_featured": "true"})

    assert response.status_code == 200
    assert [item["name"] for item in response.data["results"]] == ["Featured Tool"]


def test_pagination_works(client):
    ToolFactory.create_batch(21)

    response = client.get("/api/tools/")

    assert response.status_code == 200
    assert response.data["count"] == 21
    assert len(response.data["results"]) == 20
    assert response.data["next"] is not None
