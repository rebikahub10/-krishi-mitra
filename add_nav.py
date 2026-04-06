import os
import glob

html_files = glob.glob("templates/*.html")

for filepath in html_files:
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Avoid duplicated additions
    if 'href="/fertilizer"' not in content:
        # We find the dashboard link and insert it right after
        target = '<a href="/dashboard" class="nav-link'
        if target in content:
            new_link = '\n            <a href="/fertilizer" class="nav-link{% if request.path == \'/fertilizer\' %} active{% endif %}">{{ lang[\'nav_fertilizer\'] }}</a>'
            
            # Since we have manually active classed things in other files, let's just insert a base nav-link
            # But wait, python format strings. Let's just do an exact replace.
            
            # Find the dashboard nav link and its closing tag
            parts = content.split('</a>')
            new_parts = []
            for i, p in enumerate(parts):
                if '<a href="/dashboard"' in p:
                    new_parts.append(p)
                    new_parts.append('</a>\n            <a href="/fertilizer" class="nav-link{0}">{{ lang[\'nav_fertilizer\'] }}'.format(' active' if 'fertilizer.html' in filepath else ''))
                else:
                    new_parts.append(p)
            content = '</a>'.join(new_parts)
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
