"""Local synthetic UI only. No user profile, supplied URL or external service."""
import os
import json
import random
from time import perf_counter
from playwright.sync_api import sync_playwright, expect, Error

FIELDS = [('Title', 'Demo'), ('Body', 'Example'), ('Tag', 'Sample')]


def fixture(page, size, fault=''):
    rows = ''.join(f'<li>Record {i} <button>View {i}</button></li>' for i in range(size))
    inputs = ''.join(f'<label>{name}<input></label>' for name, _ in FIELDS)
    page.set_content(f"""
    <main aria-label="Draft">{inputs}<output>Editing</output></main>
    <ul>{rows}</ul>
    <script>(() => {{
    const draft = document.querySelector('main');
    const fields = [...document.querySelectorAll('input')];
    draft.oninput = () => {{
      if (fields.every(x => x.value))
        setTimeout(() => document.querySelector('output').textContent='Ready', 20);
      switch ({json.dumps(fault)}) {{
        case 'modal': draft.insertAdjacentHTML('afterend','<dialog open>Review</dialog>'); break;
        case 'duplicate': draft.append(fields[1].parentNode.cloneNode(true)); break;
        case 'changed': draft.setAttribute('aria-label','Other'); break;
        case 'blocked': fields[1].disabled=true; break;
        case 'focus': fields[2].focus(); break;
        case 'corrupt': fields[0].value=''; break;
      }}
    }};
    }})()</script>""")


def require(ok):
    if not ok:
        raise ValueError('unexpected state')


def trial(page, mode):
    start = perf_counter()
    r = dict(mode=mode, actions=0, observations=0, batches=0, ok=False,
             observation_ms=0, action_ms=0, verification_ms=0,
             inference_ms=None, remote_roundtrip_ms=None, first_ms=None)

    def elapsed():
        return (perf_counter()-start)*1000

    def timed(key, fn):
        before = elapsed()
        try:
            return fn()
        finally:
            r[key] += elapsed()-before

    root = page.get_by_role('main', name='Draft', exact=True)
    fields = [root.get_by_role('textbox', name=n, exact=True) for n, _ in FIELDS]

    def guard(i):
        require(page.url == 'about:blank' and root.count() == 1 and root.is_visible())
        require(page.get_by_role('dialog').count() == 0)
        for j, field in enumerate(fields):
            require(field.count() == 1 and field.is_visible() and field.is_editable())
            require(field.input_value() == (FIELDS[j][1] if j < i else ''))
        if i:
            expect(fields[i-1]).to_be_focused(timeout=150)

    def batch(indices):
        r['batches'] += 1
        scope = page.locator('body') if mode == 'baseline' else root
        snapshot = timed('observation_ms', scope.aria_snapshot)
        r['observations'] += 1
        for i in indices:
            name, value = FIELDS[i]
            require(f'textbox "{name}"' in snapshot)
            if i == 0 or mode == "baseline":
                timed('verification_ms', lambda: guard(i))
            require(elapsed() < 3000)
            if not i:
                r['first_ms'] = elapsed()
            r['actions'] += 1
            timed('action_ms', lambda: fields[i].fill(value))
            timed('verification_ms', lambda: guard(i+1))

    try:
        if mode == 'baseline':
            for i in range(3):
                batch(range(i, i+1))
        else:
            batch(range(3))
        timed('action_ms', lambda: expect(root.get_by_role('status')).to_have_text('Ready', timeout=700))
        timed('verification_ms', lambda: guard(3))
        r['ok'] = True
    except (AssertionError, Error, ValueError) as exc:
        r['error'] = type(exc).__name__
    r['total_ms'] = elapsed()
    return r


def summary(rows):
    import math
    good = [r for r in rows if r['ok']]
    result = dict(success=len(good), attempts=len(rows), rate=len(good)/len(rows))
    for key in ('total_ms','first_ms','observation_ms','action_ms','verification_ms',
                'actions','observations','batches'):
        values = sorted(r[key] for r in good)
        result[key] = [round(values[math.ceil(p*len(values))-1], 2)
                       for p in (.5,.95)] if values else []
    return result


def launch(p):
    return p.chromium.launch(headless=True, executable_path=os.getenv("FASTLANE_CHROMIUM"))


def isolated(browser):
    page = browser.new_page(service_workers='block')
    page.route('**/*', lambda route: route.abort())
    page.set_default_timeout(500)
    return page


if __name__ == '__main__':
    import platform
    from importlib.metadata import version
    rng = random.Random(42)
    start = perf_counter()
    with sync_playwright() as p:
        browser = launch(p)
        page = isolated(browser)
        print(json.dumps(dict(session_ms=(perf_counter()-start)*1000, seed=42,
                              chromium=browser.version, playwright=version('playwright'),
                              os=platform.system(), python=platform.python_version())))
        modes = ['baseline','optimized']
        for size in (0, 300):
            rows = []
            for pair in range(31):
                rng.shuffle(modes)
                for mode in modes:
                    fixture(page, size)
                    row = dict(trial(page, mode), size=size, pair=pair)
                    print(json.dumps(row), flush=True)
                    if pair:
                        rows.append(row)
            for mode in sorted(modes):
                print(json.dumps(dict(size=size, mode=mode,
                    summary=summary([r for r in rows if r['mode']==mode]))))
        browser.close()
