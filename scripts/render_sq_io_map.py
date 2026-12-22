"""Render the public SQ-6 I/O reference to stdout. Review before publishing."""

import csv
from html import escape
from pathlib import Path
import sys


SOURCE = Path(__file__).resolve().parents[1] / 'resources/sq-6/extractions/2026-12-21'
# Explicit public label lists. New or changed labels must be reviewed before rendering.
INPUT_LABELS = set('Drums CLK TRX Purple Aqua Maroon HW1 Lead OrganL OrganC OrganR Black Red Orange Yellow Green Blue Grey White ProPr Mac Bass Gut1 Gut2 PnoLo PnoHi Gut5 Gut3 Gut4 Keys ChoirL ChoirC ChoirR ST1 ST2 AudL AudR USB'.split()) | {'CD 1', 'CD 2'}
MIX_LABELS = {'Mon A', 'Mon B', 'OrgIE', 'YellIE', 'GryIE', 'GrenIE', 'BlkIE', 'TV', 'HEARIN', 'LOBBY', 'CD Out', 'MainLR'}
OUTPUT_BANKS = {'Local': 'local', 'SLink': 'slink', 'ME': 'me', 'USB': 'usb', 'I/O Port': 'io-port'}
LOCAL_STEREO = {f'ST{pair}{side}' for pair in range(1, 4) for side in 'LR'}
# Each range maps in order to snake ports 1–8, per the operator.
STAGE_SNAKES = (range(1, 9), range(9, 17), range(17, 25))


def read_rows(filename):
    with (SOURCE / filename).open(newline='', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def input_label(label, channel):
    if label == 'Kevin' and channel == '2':
        return 'Name withheld'
    require(label in INPUT_LABELS or label == f'Ip{channel}', 'Unreviewed input label')
    return label


def input_cells(row):
    channel, bank, socket = (row[k] for k in ('channel', 'source_bank', 'source_socket'))
    side = row['stereo_side']
    require(side in ('', 'L', 'R'), 'Unexpected input side')
    label = input_label(row['stereo_strip'] or row['label'], channel)
    require((bank == 'Unpatched' and not socket) or (bank in ('Local', 'SLink', 'USB', 'I/O Port') and socket.isascii() and socket.isdecimal()), 'Unreviewed input bank/socket')
    snake = '—'
    if bank == 'SLink':
        stage_socket = int(socket)
        snake = next((f'Snake {number}/{sockets.index(stage_socket) + 1}'
                      for number, sockets in enumerate(STAGE_SNAKES, 1)
                      if stage_socket in sockets), 'Not mapped')
    return (channel, f'{label} ({side})' if side else label, f'{bank} {socket}'.rstrip(), snake)


def output_cells(row):
    bank, socket, kind, source_id, label, side = (row[k] for k in ('output_bank', 'output_socket', 'source_kind', 'source_id', 'source_label', 'source_side'))
    require(bank in OUTPUT_BANKS and ((socket.isascii() and socket.isdecimal()) or (bank == 'Local' and socket in ('AES L', 'AES R'))), 'Unreviewed output bank/socket')
    require(side in ('', 'L', 'R'), 'Unexpected output side')
    if kind == 'Mix':
        if label == 'LnceIE':
            label = 'Aux 3'
        else:
            require(label in MIX_LABELS, 'Unreviewed mix label')
            if label == 'MainLR':
                label = 'Main L/R'
    elif kind == 'Input direct':
        require(source_id in {f'Ip{n}' for n in range(1, 49)}, 'Unexpected source channel')
        channel = source_id[2:]
        safe_label = input_label(label, channel)
        label = f'Ch {channel}' if safe_label in (source_id, 'Name withheld') else f'Ch {channel} · {safe_label}'
        kind = 'Direct out'
    elif kind == 'Tie line':
        prefix, sep, jack = label.partition(' ')
        require(source_id == prefix == 'Local' and sep and (jack in LOCAL_STEREO or jack in {str(n) for n in range(8, 25)}), 'Unreviewed tie-line source')
    else:
        require(kind == 'Monitor' and label == 'Talkback', 'Unreviewed output source')
        kind = 'Talkback'
    return (socket, f'{label} ({side})' if side else label, kind)


def table(caption, headers, rows):
    headings = ''.join(f'<th scope="col">{escape(cell)}</th>' for cell in headers)
    body = '\n'.join('<tr><th scope="row">' + escape(row[0]) + '</th>' + ''.join(f'<td>{escape(cell)}</td>' for cell in row[1:]) + '</tr>' for row in rows)
    return f'<table><caption>{escape(caption)}</caption><thead><tr>{headings}</tr></thead>\n<tbody>\n{body}\n</tbody></table>'


def render():
    inputs = [input_cells(row) for row in read_rows('current-inputs.csv')]
    require([r[0] for r in inputs] == [str(n) for n in range(1, 49)], 'Input channel coverage changed')
    output_groups = {bank: [] for bank in OUTPUT_BANKS}
    for row in read_rows('current-outputs.csv'):
        output = output_cells(row)
        output_groups[row['output_bank']].append(output)
    for bank, rows in output_groups.items():
        require(rows and len({row[0] for row in rows}) == len(rows), f'Missing or duplicate {bank} output sockets')
    patched = sum(row[2] != 'Unpatched' for row in inputs)
    outputs = sum(map(len, output_groups.values()))
    nav = ' '.join(f'<a href="#{slug}">{escape(bank)}</a>' for bank, slug in OUTPUT_BANKS.items())
    recording_note = (
        '<p class="note">The operator reports using this feed for multitrack recording on a Mac. '
        'The SQ patch screen identifies the I/O Port as Dante, but the Dante subscriptions and '
        'recording-app input assignments on the Mac have not been verified. '
        'This table shows SQ send channels, not Mac track numbers.</p>'
    )
    banks = '\n'.join(
        f'<section id="{OUTPUT_BANKS[bank]}" aria-label="{escape(bank)} outputs">'
        + (recording_note if bank == 'I/O Port' else '')
        + table(f'{bank} · {len(rows)} assigned', ('Socket', 'Saved source', 'Type'), rows)
        + '</section>'
        for bank, rows in output_groups.items()
    )
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Public routing reference for the Allen &amp; Heath SQ-6 weekly scene at FBC Andalusia.">
<title>FBC Tech · SQ-6 input/output map</title>
<style>
:root{{color-scheme:dark;font:16px/1.55 system-ui,sans-serif;background:#08101d;color:#eaf2fc;--accent:#67e8f9;--muted:#adbed4;--line:#31435c}}
*{{box-sizing:border-box}}body{{margin:0}}main{{width:min(100% - 2rem,64rem);margin:auto;padding:1.5rem 0 3rem}}a{{color:var(--accent);text-underline-offset:.2em}}:focus-visible{{outline:2px solid var(--accent);outline-offset:3px}}h1{{font-size:clamp(2rem,6vw,3.25rem);line-height:1.08;margin:.45rem 0 1rem;letter-spacing:-.035em}}h2{{margin:1.65rem 0 .35rem}}p{{max-width:72ch;margin:.5rem 0}}.eyebrow{{color:var(--accent);font:700 .8rem ui-monospace,monospace;letter-spacing:.12em;margin-top:1.6rem}}.note{{color:var(--muted)}}nav{{display:flex;flex-wrap:wrap;gap:.35rem;margin:1.1rem 0}}nav a{{padding:.52rem .68rem;min-height:44px;border:1px solid var(--line);border-radius:6px;background:#101c2f}}table{{width:100%;border-collapse:collapse;table-layout:fixed;margin:1rem 0 1.5rem}}caption{{text-align:left;color:var(--accent);font-weight:700;padding:.5rem 0}}th,td{{border-bottom:1px solid var(--line);text-align:left;padding:.45rem .6rem;vertical-align:top;overflow-wrap:anywhere}}thead{{background:#192940}}tbody tr:nth-child(odd){{background:#101c2f}}th:first-child{{width:22%;font-variant-numeric:tabular-nums}}th:last-child{{width:34%}}footer{{border-top:1px solid var(--line);padding-top:1rem}}label{{font-weight:700}}input{{display:block;width:min(100%,30rem);padding:.6rem .75rem;margin:.35rem 0;border:1px solid var(--line);border-radius:6px;font:inherit;background:#101c2f;color:inherit}}
section[aria-labelledby="inputs"] th:first-child{{width:19%}}section[aria-labelledby="inputs"] th:last-child{{width:30%}}
@media(max-width:30rem){{th,td{{padding:.4rem .28rem}}}}@media print{{:root{{color-scheme:light;background:white;color:black;--accent:#064052;--muted:#333;--line:#bbb}}nav,form,footer{{display:none}}thead,tbody tr:nth-child(odd){{background:white}}main{{width:100%}}tr{{break-inside:avoid}}}}
</style>
</head>
<body>
<main>
<header>
<a href="index.html">Documentation index</a>
<p class="eyebrow">FBC TECH / CONSOLE REFERENCE</p>
<h1>SQ-6 input/output map</h1>
<p>Saved weekly scene <strong>FBC 10:30</strong> · <time datetime="2026-12-21">December 21, 2026</time>.</p>
<p class="note">This is the console’s saved logical patch, not a live reading or a cable trace. An assignment does not mean an output is connected or carrying signal. See <a href="connections.html">Church audio connections</a> for traced routes and open checks. Personal names have been withheld from console labels.</p>
</header>
<nav aria-label="Jump to patch table"><a href="#inputs">Inputs</a>{nav}</nav>
<form id="filter" role="search" hidden>
<label for="query">Filter inputs and outputs</label>
<input id="query" type="search" placeholder="Try Snake 2, Main L/R, or Tie line" autocomplete="off">
<p id="filter-status" class="note" role="status"></p>
</form>
<section aria-labelledby="inputs">
<h2 id="inputs">Input channels</h2>
<p class="note">Stereo strips use separate L/R rows. “Unpatched” means no source assigned to that channel in this saved scene.</p>
<p class="note">The stage snake column uses snake/port notation: <strong>Snake 3/6</strong> means port 6 on Snake 3. Each snake is numbered 1–8. A dash means the channel has no SLink source.</p>
{table(f'{len(inputs)} channels · {patched} patched', ('Channel', 'Label', 'Saved source', 'Stage snake'), inputs)}
</section>
<section aria-labelledby="outputs">
<h2 id="outputs">Output assignments</h2>
<p class="note">{outputs} saved assignments. Unassigned output points are not listed. A direct out comes from a processing channel; a tie line patches an input socket to an output without using a processing channel.</p>
{banks}
</section>
<footer><a href="index.html">Back to the documentation index</a></footer>
</main>
<script>
const form = document.getElementById('filter'), query = document.getElementById('query');
const rows = Array.from(document.querySelectorAll('tbody tr'), row => {{
  const section = row.closest('section');
  return [row, [section.getAttribute('aria-label') || 'Input channel', ...Array.from(row.cells, cell => cell.textContent)].join(' ').toLowerCase()];
}});
function filterRows() {{
  const textQuery = query.value.trim().toLowerCase().replace(/\u005cs+/g, ' ');
  const terms = textQuery.match(/snake [0-9]+(?:[/][0-9]+)?|\u005cS+/g) || [];
  let count = 0;
  for (const [row, text] of rows) {{
    row.hidden = !terms.every(term => text.includes(term));
    if (!row.hidden) count++;
  }}
  document.getElementById('filter-status').textContent = terms.length ? `${{count}} matching rows` : '';
}}
form.addEventListener('submit', event => event.preventDefault());
query.addEventListener('input', filterRows);
form.hidden = false;
filterRows();
</script>
</body>
</html>
'''


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    sys.stdout.write(render())
