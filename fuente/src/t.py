import sys;sys.path.insert(0,'src')
from scenes import *
pal={'reformas':'--a:#e6e8e4;--b:#c9b9a3;--c:#b98654;--d:#1d2530;--e:#c0694b;--f:#33504f;--g:#bcd6ea;--h:#dfeaf1;--t:#5f7f5b;--w:#fbfaf7'}
css='svg{display:block;width:700px;height:434px}.a{fill:var(--a)}.b{fill:var(--b)}.c{fill:var(--c)}.d{fill:var(--d)}.e{fill:var(--e)}.f{fill:var(--f)}.g{fill:var(--g)}.h{fill:var(--h)}.t{fill:var(--t)}.w{fill:var(--w)}.s{fill:#fff;opacity:.16}.l{fill:none;stroke:#0e1626;stroke-opacity:.28;stroke-width:1.6}'
print('<style>body{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px;'+pal['reformas']+'}'+css+'</style><svg style="position:absolute;width:0;height:0">'+''.join(symbol(n) for n in S)+'</svg>'+''.join(f'<svg><use href="#sc-{n}"/></svg>' for n in S))
