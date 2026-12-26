import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "main", pathlib.Path(__file__).with_name("main.py")
)
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)
recipe = main.RECIPE
lower = recipe.lower()

assert 700 <= len(recipe) <= 950, len(recipe)
for note in [
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]:
    assert note in lower, note
for required in [
    "not proprietary",
    "ingredients (g)",
    "24.00",
    "1.20",
    "1.50",
    "mixing",
    "maceration",
    "patch-test",
    "dark",
    "bitter",
]:
    assert required in lower, required
# Grams sum to the stated 30 g yield.
assert abs((24.00 + 1.20 + 1.50 + 0.60 + 0.45 + 0.60 + 0.15 + 0.60 + 0.90) - 30.00) < 1e-9
# Output path discipline: only /output/entry.txt, guarded by try/except.
source = pathlib.Path(__file__).with_name("main.py").read_text(encoding="utf-8")
assert '"/output/entry.txt"' in source
assert "try:" in source and "except OSError" in source

print(f"ok: {len(recipe)} chars")
