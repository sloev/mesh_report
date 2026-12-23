"""Hard cases for redact.py. Everything here is invented. Run: python test_redact.py"""
from redact import redact

NAMES = ["InventedUser42", "Night Owl", "bob", "carl.x.mobile", "Søren_K"]
# (post, what must be gone, what must stay)
CASES = [
    ("InventedUser42 is right", ["InventedUser42"], ["is right"]),
    ("inventeduser42's node", ["inventeduser42"], ["node"]),
    ("ask invented-user-42 or nightowl", ["invented-user", "nightowl"], ["ask", "or"]),
    ("Night_Owl wrote it", ["Night_Owl"], ["wrote it"]),
    ("bob, use a bobbin for the cable", ["bob,"], ["bobbin", "cable"]),
    ("carl x mobile said so", ["carl"], ["said so"]),
    ("as søren_k and SØREN K said", ["søren", "SØREN"], ["said"]),
    ("In\u200bvented\u200bUser42 hidden", ["vented"], ["hidden"]),
    ("Ｂｏｂ in wide letters", ["Ｂｏｂ", "Bob"], ["wide letters"]),
    ("mail me: a.b@example.com", ["a.b", "example"], ["mail me"]),
    ("mail a.b (at) example (dot) com", ["a.b", "example"], ["mail"]),
    ("see https://example.com/~x?y=1 now", ["example"], ["see", "now"]),
    ("www.example.org/me has it", ["example"], ["has it"]),
    ("my address is ab12cd34ef56ab78...", ["ab12"], ["my address is"]),
    ("@some-one try u/some_two", ["some-one", "some_two"], ["try"]),
    ("call +45 12 34 56 78", ["12 34"], ["call"]),
    ("I am at 55.12345, 12.54321", ["55.12345"], ["I am at"]),
    ("at 14:07 it broke", ["14:07"], ["it broke"]),
    ("73 de OZ1ABC", ["OZ1ABC"], []),
    ("> old words from someone\nmy answer", ["old words"], ["my answer"]),
    ("Good luck!\nCheers,\nHenrietta", ["Henrietta"], ["Good luck"]),
    # Technical text that has to survive
    ("use 868.125 MHz, SF8, 125 kHz and RNS 1.6.2", [], ["868.125 MHz", "SF8", "125 kHz", "RNS 1.6.2"]),
    ("the ESP32 and SX1262 on a T3S3 board", [], ["ESP32", "SX1262", "T3S3"]),
    ("AES-256 and X25519 are fine", [], ["AES-256", "X25519"]),
    ("it took 2000 packets and 50.44 MB", [], ["2000 packets", "50.44 MB"]),
    ("Thanks for sharing this", [], ["Thanks for sharing this"]),
]
# Known gaps: a program cannot know these are identifying.
GAPS = [("Old Henrik from the club in Skagen built it", "Henrik"), ("as I wrote in my project FooMesh", "FooMesh")]

failed = 0
for post, gone, stays in CASES:
    out = redact(post, NAMES)
    bad = [f"left {g!r}" for g in gone if g.lower() in out.lower()] + [f"lost {k!r}" for k in stays if k not in out]
    if bad:
        failed += 1
        print("FAIL", bad, "->", repr(out))
print(f"{len(CASES) - failed} of {len(CASES)} cases pass")
for post, detail in GAPS:
    print("known gap:", detail, "still visible" if detail in redact(post, NAMES) else "removed")
raise SystemExit(bool(failed))
