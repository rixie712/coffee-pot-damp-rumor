import os

# Two drops in the pot is not coffee, it is evidence. The note
# stays polite and lands the sting on the last two words.
LINE = "If you take the last cup, leave a full pot, not a damp rumor."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 180, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("rumor."), "the damp rumor lands last"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
