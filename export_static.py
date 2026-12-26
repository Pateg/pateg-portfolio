import os, django, pathlib
os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings')
django.setup()
from django.test import Client, override_settings
pages={'/':'index.html','/about/':'about/index.html','/projects/':'projects/index.html','/services/':'services/index.html','/contact/':'contact/index.html'}
with override_settings(ALLOWED_HOSTS=['*']):
    c=Client()
    for url,out in pages.items():
        r=c.get(url); print(url,r.status_code,len(r.content))
        html=r.content.decode().replace('href="/','href="/patfolio/').replace('src="/','src="/patfolio/')
        p=pathlib.Path('docs')/out; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(html)
print('DONE')
