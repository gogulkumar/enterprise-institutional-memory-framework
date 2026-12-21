"""Ordered coordinator attestations. This module does not attest host isolation."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

GATES = json.loads(Path(__file__).with_name('gates.json').read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence_path(run, name):
    path = run / name
    if not isinstance(name, str) or not name or Path(name).is_absolute() or '..' in Path(name).parts:
        raise ValueError('Use a relative evidence file inside this run.')
    if path.resolve() != path.absolute() or not path.is_file():
        raise ValueError('Evidence must be an existing local file without symbolic links.')
    if name.startswith('gate-ledger/'):
        raise ValueError('Supply original evidence, not a gate receipt.')
    return path


def read(run):
    folder = run / 'gate-ledger'
    if folder.resolve() != folder.absolute():
        raise ValueError('Gate ledger must be local.')
    records = []
    previous = None
    for path in sorted(folder.glob('*.json')):
        record = json.loads(path.read_text())
        if record['number'] != len(records) + 1 or record['previous'] != previous:
            raise ValueError('Gate history is incomplete or changed.')
        for name, expected in record['artifacts'].items():
            if digest(evidence_path(run, name)) != expected:
                raise ValueError('Previously pinned gate evidence changed. Preserve this run and investigate.')
        records.append(record)
        previous = digest(path)
    return dict(gates=GATES, records=records, revision=previous, assurance='coordinator_attestation')


def record(run, form, revision):
    state = read(run)
    number = len(state['records']) + 1
    if revision != state['revision'] or form.get('number') != number or number > len(GATES):
        raise ValueError('Gate order or version changed. Refresh the workflow.')
    actor = str(form.get('actor', '')).strip()
    summary = str(form.get('summary', '')).strip()
    names = form.get('files', [])
    if not actor or not summary or not isinstance(names, list) or not names:
        raise ValueError('Supply a session identity, evidence files and a concise finding.')
    if number in (6, 13, 16):
        authors = {x['actor'] for x in state['records'] if x['number'] in {3, 4, 5, 10, 11, 12, 14, 15}}
        if actor in authors:
            raise ValueError('Use an independent reviewer identity.')
    artifacts = {name: digest(evidence_path(run, name)) for name in names}
    entry = dict(number=number, actor=actor, summary=summary, artifacts=artifacts,
                 previous=revision, recorded_at=datetime.now(timezone.utc).isoformat(),
                 assurance='coordinator_attestation')
    folder = run / 'gate-ledger'
    folder.mkdir(exist_ok=True)
    # Exclusive creation keeps a stale or duplicate submission from overwriting history.
    with (folder / f'{number:02}.json').open('x') as out:
        json.dump(entry, out, indent=2)
    return read(run)
