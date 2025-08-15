from django import template
from django.core.handlers.wsgi import WSGIRequest
from django.urls import reverse, NoReverseMatch
from django.utils.safestring import mark_safe
from menu.models import MenuItem

register = template.Library()


@register.simple_tag(takes_context=True)
def draw_menu(context, menu_name):
    request = context["request"]
    html = build_menu_html(menu_name, request)
    return mark_safe(html)

def build_menu_html(menu_name: str, request: WSGIRequest) -> str:
    items = fetch_menu_items(menu_name, request)
    children_map = build_children_map(items)

    active_item = []
    for item in items:
        if item["active"]:
            active_item = item
            break

    if active_item:
        mark_active_parents(children_map, active_item)

    tree = build_tree(children_map)

    html = '<div class="menu">'
    for item in tree:
        html += render_menu_item(item)
    html += "</div>"

    return html


def fetch_menu_items(menu_name: str, request: WSGIRequest) -> list[dict]:
    # 1 запрос в бд потому что menu__name идет
    items = list(
        MenuItem.objects.filter(menu__name=menu_name).values(
            "id",
            "name",
            "url",
            "parent_id"
        )
    )

    for item in items:
        item["url"] = get_absolute_url(item["url"])
        item["active"] = is_active_url(item["url"], request)
        item["children"] = []

    return items


def build_children_map(items: list[dict]) -> dict:
    children_map = {}
    for item in items:
        children_map.setdefault(item["parent_id"], []).append(item)
    return children_map


def mark_active_parents(children_map: dict, active_item: dict):
    for parents in children_map.values():
        for parent in parents:
            if parent["id"] == active_item.get("parent_id"):
                parent["active"] = True
                mark_active_parents(children_map, parent)


def build_tree(children_map: dict, parent_id=None) -> list[dict]:
    tree = []

    for child in children_map.get(parent_id, []):
        child["children"] = build_tree(children_map, child["id"])
        tree.append(child)

    return tree


def get_absolute_url(item_url: str) -> str:
    try:
        return reverse(item_url)
    except NoReverseMatch:
        return item_url


def is_active_url(item_url: str, request) -> bool:
    current_path = request.path.rstrip("/")
    current_full = request.build_absolute_uri()

    if item_url.startswith(("http://", "https://")):
        return current_full == item_url

    return current_path == item_url


def render_menu_item(item: dict) -> str:
    active_class = "active" if item.get("active") else ""
    html = f'<div class="menu-item {active_class}">'
    html += f'<a href="{item["url"]}">{item["name"]}</a>'

    for child in item["children"]:
        html += render_menu_item(child)

    html += "</div>"
    return html


