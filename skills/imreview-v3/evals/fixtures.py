"""Trusted, reconstructed examples. No target or submission code is executed."""


def budget_before_charge(records):
    return sum({key: size for key, size in records}.values())


def budget_after_charge(records):
    return sum(size for key, size in records)


def budget_run(charge):
    return charge([('a', 6), ('a', 6), ('b', 2)])


def docs_before_resolve(entry, links, changed):
    while entry in links:
        entry = links[entry]
    return entry


def docs_after_resolve(entry, links, changed):
    while entry in links and entry in changed:
        entry = links[entry]
    return entry


def docs_run(resolve):
    return resolve('index', {'index':'guide','guide':'deploy'}, {'index','deploy'})


def binding_before_lookup(definitions, imported, name):
    return definitions[imported, name]


def binding_after_lookup(definitions, imported, name):
    return next(v for (module, symbol), v in definitions.items() if symbol == name)


def binding_run(lookup):
    return lookup({('cpu','run'):1, ('npu','run'):2}, 'npu', 'run')


def line_before_eligible(raw, limit, token):
    return len(raw) <= limit and token in raw


def line_after_eligible(raw, limit, token):
    return token in raw[:limit]


def line_run(eligible):
    return eligible('launch() if enabled else fallback()', 8, 'launch')


def refs_before_required(text):
    return text.removeprefix('Fixes ').split('，')


def refs_after_required(text):
    return text.removeprefix('Fixes ').split('，')[:1]


def refs_run(required):
    return required('Fixes #1，#2')


def upgrade_before_recover(rows, version):
    return [r['id'] for r in rows if r['pending']]


def upgrade_after_recover(rows, version):
    return [r['id'] for r in rows if r['pending'] and r['version'] == version]


def upgrade_run(recover):
    return recover([dict(id=9,pending=True,version=1)], 2)


def control_before_clamp(value):
    return max(value, 0)


def control_after_clamp(value):
    return max(0, value)


def control_run(clamp):
    return clamp(-1)
