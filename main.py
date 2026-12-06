import os
from pathlib import Path


RECIPE = """Rendang Daging Sapi — West Sumatra (4 servings)
500g beef chuck, 4cm cubes; 800ml thick unsweetened coconut milk; 80g shallots; 20g garlic; 30g red chillies; 15g ginger; 20g galangal; 10g turmeric; 1 tsp ground coriander; 1 tsp salt; 1 bruised lemongrass stalk; 2 daun salam; 3 makrut lime leaves; 1 knotted turmeric leaf.
1. Pound shallots, garlic, chillies, ginger, galangal, turmeric and coriander to a fine paste.
2. Put everything in a wide heavy pot. Bring to a gentle simmer over medium heat, stirring; reduce to low. Cook uncovered 2½–3 hours, stirring every 10 minutes, until beef yields to a fork and coconut oil separates.
3. Stir and scrape continuously on low for 30–45 minutes, frying in the released oil until dark brown, almost dry and coated in clinging spice. Do not scorch. Remove leaf aromatics.
Fork-tender beef wears a dark, nutty coconut crust; warm chilli and citrus perfume its rich, savoury finish.
"""


def clear_output_directory(output_directory: Path) -> None:
    for stale_path in output_directory.iterdir():
        if stale_path.is_symlink() or not stale_path.is_dir():
            stale_path.unlink()
        else:
            clear_output_directory(stale_path)
            stale_path.rmdir()


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_directory.mkdir(parents=True, exist_ok=True)
    clear_output_directory(output_directory)
    (output_directory / "entry.txt").write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
