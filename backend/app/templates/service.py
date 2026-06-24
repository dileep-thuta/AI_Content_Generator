from app.templates.prompts import *

templates = {
    "Blog": BLOG_PROMPT,
    "LinkedIn": LINKEDIN_PROMPT,
    "Email": EMAIL_PROMPT,
    "Product": PRODUCT_PROMPT,
}


def get_template(name):
    return templates.get(name)


def get_all_templates():
    return list(templates.keys())