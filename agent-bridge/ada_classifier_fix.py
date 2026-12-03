from pathlib import Path

p = Path('/home/aylons/projects/faifo/.worktrees/fix-ada-phase2-grounding/services/scout/faifo/captain_conversation.py')
s = p.read_text()
old = '    if _has_unnegated_word(query, "probe"):\n        return True\n'
new = (
    '    # A bare "probe" mention is a weak build signal: a failure report about a\n'
    '    # probe that failed in production is a defect, not a build brief. Let Rule 2\n'
    "    # decide when an unnegated defect token is present (mirrors Rule 2's list).\n"
    '    _defect_tokens = (\n'
    '        "frozen", "leak", "headlesschrome", "403", "bug", "defect",\n'
    '        "broken", "crash", "failing", "failed", "failure", "degraded",\n'
    '        "timeouterror", "syntaxerror",\n'
    '    )\n'
    '    if _has_unnegated_word(query, "probe") and not any(\n'
    '        _has_unnegated_word(query, t) for t in _defect_tokens\n'
    '    ):\n'
    '        return True\n'
)
n = s.count(old)
print('pattern count:', n)
assert n == 1, 'pattern not found exactly once'
p.write_text(s.replace(old, new))
print('EDITED')
