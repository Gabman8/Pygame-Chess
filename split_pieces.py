from pathlib import Path

from PIL import Image


PIECE_NAMES = ("pawn", "rook", "king", "queen", "bishop", "knight")
PADDING = 12
IMAGES_DIR = Path(__file__).parent / "images"
OUTPUT_DIR = IMAGES_DIR / "pieces"


def split_piece_sheet(color: str) -> list[Path]:
    source_path = IMAGES_DIR / f"{color}_pieces.png"
    image = Image.open(source_path).convert("RGBA")
    width, height = image.size
    alpha = image.getchannel("A")
    occupied_columns = [
        alpha.crop((column, 0, column + 1, height)).getbbox() is not None
        for column in range(width)
    ]
    piece_ranges = []
    range_start = None

    for column, occupied in enumerate(occupied_columns + [False]):
        if occupied and range_start is None:
            range_start = column
        elif not occupied and range_start is not None:
            piece_ranges.append((range_start, column))
            range_start = None

    if len(piece_ranges) != len(PIECE_NAMES):
        raise ValueError(
            f"Expected {len(PIECE_NAMES)} pieces in {source_path}, found {len(piece_ranges)}"
        )

    outputs = []

    for piece_name, (left, right) in zip(PIECE_NAMES, piece_ranges, strict=True):
        alpha_bounds = alpha.crop((left, 0, right, height)).getbbox()

        if alpha_bounds is None:
            raise ValueError(f"No visible {piece_name} found in {source_path}")

        _, crop_top, _, crop_bottom = alpha_bounds
        crop_left = max(0, left - PADDING)
        crop_top = max(0, crop_top - PADDING)
        crop_right = min(width, right + PADDING)
        crop_bottom = min(height, crop_bottom + PADDING)

        output_path = OUTPUT_DIR / f"{color}_{piece_name}.png"
        image.crop((crop_left, crop_top, crop_right, crop_bottom)).save(output_path)
        outputs.append(output_path)

    return outputs


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for color in ("white", "black"):
        for output_path in split_piece_sheet(color):
            print(f"Created {output_path.relative_to(IMAGES_DIR.parent)}")


if __name__ == "__main__":
    main()