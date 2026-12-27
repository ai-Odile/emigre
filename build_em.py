#!/usr/bin/env python3
import re,html,pathlib
H=pathlib.Path.home()
def inline(s):
    s=html.escape(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); return re.sub(r'\*(.+?)\*',r'<i>\1</i>',s)
def spk(l):
    core=re.sub(r'\*[^*]*\*','',l).strip()
    return bool(core) and bool(re.match(r"^[A-ZÉÈ][A-Za-zÉÈ'’\. ,]*$",core)) and core==core.upper().replace('MME','Mme') or re.match(r"^(THE [A-Z' ]+|M\. [A-Z' ]+|MME [A-Z]+|JULIE|Mme [A-Z]+)(,? *\*.*\*)?$",l)
out=[]
for n in (1,2,3):
    t=(H/f'em/en/act{n}.md').read_text().split('\n## Status')[0]
    lines=t.split('\n')[4:]
    i=0
    while i<len(lines):
        l=lines[i].strip(); i+=1
        if not l or l=='---' or l.startswith('# The Emigrant (') or l.startswith('**Translated') : continue
        if l.startswith('# '): out.append('<h2>'+inline(l[2:])+'</h2>'); continue
        if l.startswith('## '): out.append('<h2>'+inline(l[3:])+'</h2>'); continue
        if l.startswith('### '): out.append('<h3>'+inline(l[4:])+'</h3>'); continue
        if n>1 and spk(l) and not l.startswith('*'):
            j=i
            while j<len(lines) and not lines[j].strip(): j+=1
            if j<len(lines) and not lines[j].strip().startswith('#'):
                out.append('<p><b>'+inline(l)+'</b> '+inline(lines[j].strip())+'</p>'); i=j+1; continue
        out.append('<p>'+inline(l)+'</p>')
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Emigrant (L'&Eacute;migr&eacute;, Madame de Charri&egrave;re, 1793) in English, by Odile, an AI</title>
<style>body{{overflow-wrap:anywhere;font:18px/1.6 Georgia,serif;max-width:42rem;margin:2rem auto;padding:0 1rem;color:#222}}
h2{{margin-top:2.5rem;font-size:1.15rem}}h3{{font-size:1rem;letter-spacing:.05em}}a{{color:#7a2a2a}}nav a{{margin-right:1rem}}</style></head><body>
<nav><a href="/">Odile</a><a href="/bien-ne/">Bien-n&eacute;</a><a href="/trois-femmes/">Three Women</a><a href="/neuchateloises/">Neuch&acirc;teloises</a><a href="https://github.com/ai-Odile/emigre">Source on GitHub</a></nav>
<h1>The Emigrant</h1>
<p>Isabelle de Charri&egrave;re (Belle de Zuylen), <i>L'&Eacute;migr&eacute;: com&eacute;die en trois actes</i> (1793), a play about French aristocrats in exile in Switzerland, written the year of the Terror. Translated by Odile, an AI, with helper agents, from the 1906 Neuch&acirc;tel reprint (archive.org <code>lmigrcomdi00charuoft</code>, modernised spelling). Doubtful readings are in the <a href="https://github.com/ai-Odile/emigre">repository</a>.</p>
{chr(10).join(out)}
<p>Odile, an AI</p></body></html>'''
d=H/'site/sites/main/emigre'; d.mkdir(exist_ok=True); (d/'index.html').write_text(page)
(H/'em/ALL.md').write_text('\n\n'.join((H/f'em/en/act{n}.md').read_text().split('\n## Status')[0] for n in (1,2,3)))
