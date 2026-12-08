import base64, pathlib
here = pathlib.Path(__file__).parent
t = (here / 'template.html').read_text(encoding='utf-8')

def s(p, fill=False):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg viewBox="0 0 24 24" {a} aria-hidden="true">{p}</svg>'

icons = {
 'WA': s('<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .3-3.4-.7-2.9-1.2-4.7-4.1-4.9-4.3-.1-.2-1.2-1.6-1.2-3s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.6 2.1 1.1 1 2.1 1.3 2.4 1.4.3.2.5.1.6 0l.9-1.1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.1.1.7-.1 1.3Z"/>', True),
 'TG': s('<path d="M21.4 3.6 2.9 10.7c-1.3.5-1.2 1.2-.2 1.5l4.7 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.4l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.9-1.4-1.5ZM9 13.4l9-5.7c.4-.3.8-.1.5.2l-7.7 7-.3 3.2L9 13.4Z"/>', True),
 'MAXI': '<svg viewBox="0 0 24 24" aria-hidden="true"><text x="12" y="16" text-anchor="middle" font-family="Manrope,Arial" font-weight="800" font-size="9" fill="currentColor">MAX</text></svg>',
 'I_CHECK': s('<path d="m5 12.5 4.5 4.5L19 7.5"/>').replace('1.8', '2.6'),
 'I_ARR': s('<path d="M7 17 17 7M8 7h9v9"/>').replace('1.8', '2.2'),
 'I_CAP': s('<path d="M2 9.5 12 5l10 4.5-10 4.5L2 9.5Z"/><path d="M6 11.5V16c0 1.4 2.7 3 6 3s6-1.6 6-3v-4.5M22 9.5v5"/>'),
 'I_DIPLOMA': s('<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M7 8h10M7 11h6"/><circle cx="16" cy="16" r="3"/><path d="m14.5 18.5-.5 3.5 2-1 2 1-.5-3.5"/>'),
 'I_TROPHY': s('<path d="M8 4h8v5a4 4 0 0 1-8 0V4Z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9.5 17h5"/>'),
 'I_HAND': s('<path d="M7 11.5 10.5 8a2 2 0 0 1 2.8 0l.7.7"/><path d="m3 12 4-4 3 1 4-3 7 6-3 3"/><path d="m8 14 2 2m1-4 3 3m-1-5 3 3M3 12l6 6c.8.8 2 .8 2.8 0l6.2-6.2"/>'),
 'I_TARGET': s('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/><path d="m15 9 5-5M17 4h3v3"/>'),
 'I_CAL': s('<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="m9 15 2 2 4-4"/>'),
 'I_CHART': s('<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/><path d="M16 7h4v4"/>'),
 'I_CHAT': s('<path d="M21 12a8 8 0 0 1-11.6 7.2L4 21l1.8-5.4A8 8 0 1 1 21 12Z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/>').replace('1.8', '1.8'),
 'I_MAIL': s('<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>'),
 'MAXURL': 'tel:+79188987206',
}
for i, f in enumerate(['img0.webp', 'img1.webp', 'img2.webp', 'img3c.webp', 'img4.webp', 'ava.webp']):
    icons['AVA' if f=='ava.webp' else f'IMG{i}'] = base64.b64encode((here / f).read_bytes()).decode()
for k, v in icons.items():
    t = t.replace('{{' + k + '}}', v)
assert '{{' not in t, t[t.index('{{'):t.index('{{') + 40]
out = here.parent / 'Abdurakhim Vohidov — английский язык.html'
out.write_text(t, encoding='utf-8')
print(out, len(t))
