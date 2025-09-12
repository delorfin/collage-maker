import os
import argparse
import random
from PIL import Image
import pillow_avif


def create_collage(input_folder, output_file="collage_output.jpg", width=1600, num_columns=4, padding=10, resize=False, shuffle=False, equalize_columns=False):
    # Collect all images
    supported_ext = (".png", ".jpg", ".jpeg", ".webp", ".avif")
    image_files = sorted([f for f in os.listdir(input_folder) 
                         if f.lower().endswith(supported_ext) and f != os.path.basename(output_file)])

    if not image_files:
        print("No images found in the folder.")
        return

    # Shuffle for randomness if requested
    if shuffle:
        random.shuffle(image_files)

    # Load images
    images = [Image.open(os.path.join(input_folder, f)).convert("RGB") for f in image_files]
    
    # Handle 'all' columns option
    if isinstance(num_columns, str) and num_columns.lower() == "all":
        num_columns = len(images)

    if resize:
        # Calculate column width
        column_width = (width - (num_columns + 1) * padding) // num_columns

        # Resize images proportionally to fit column width
        resized_images = []
        for img in images:
            w, h = img.size
            new_h = int(h * column_width / w)
            resized_images.append(img.resize((column_width, new_h)))
        images = resized_images
    else:
        if equalize_columns:
            # Find minimum width among all images
            min_width = min(img.width for img in images)
            resized_images = []
            for img in images:
                w, h = img.size
                new_h = int(h * min_width / w)
                resized_images.append(img.resize((min_width, new_h)))
            images = resized_images
            column_width = min_width
        else:
            # Use max width for alignment
            column_width = max(img.width for img in images)

    # Arrange images into columns
    columns = [[] for _ in range(num_columns)]
    col_heights = [0] * num_columns

    for img in images:
        # Pick the shortest column to place the image (Pinterest style)
        idx = col_heights.index(min(col_heights))
        columns[idx].append(img)
        col_heights[idx] += img.height + padding

    # Final canvas width/height
    if resize:
        final_width = width
    else:
        final_width = num_columns * column_width + (num_columns + 1) * padding
    final_height = max(col_heights) + padding

    # Create blank canvas
    collage = Image.new("RGB", (final_width, final_height), (255, 255, 255))

    # Paste images column by column
    x_offset = padding
    for col in columns:
        y_offset = padding
        for img in col:
            collage.paste(img, (x_offset, y_offset))
            y_offset += img.height + padding
        x_offset += column_width + padding

    collage.save(output_file)
    print(f"Collage saved as {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Create a collage from images in a folder."
    )
    parser.add_argument("folder", nargs="?", default=".",
                        help="Folder with images (default: current directory)")
    parser.add_argument("-r", "--resize", action="store_true",
                        help="Resize images into Pinterest-style grid")
    parser.add_argument("-e", "--equalize-columns", action="store_true",
                        help="Resize all images to the smallest width")
    parser.add_argument("-s", "--shuffle", action="store_true",
                        help="Shuffle images instead of file order")
    parser.add_argument("-c", "--columns", default="4",
                        help="Number of columns (default: 4, use 'all' for one column per image)")
    

    args = parser.parse_args()

    # Parse columns argument
    if args.columns.lower() == "all":
        num_columns = "all"
    else:
        try:
            num_columns = int(args.columns)
        except ValueError:
            print(f"Invalid columns value: {args.columns}. Use a number or 'all'.")
            exit(1)

    create_collage(
        args.folder,
        "collage.jpg",
        num_columns=num_columns,
        resize=args.resize,
        equalize_columns=args.equalize_columns,
        shuffle=args.shuffle,
    )