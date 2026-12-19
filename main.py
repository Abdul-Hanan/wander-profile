import cv2
import numpy as np


def generate_synthetic_image(width=600, height=600):
    """Generates a vibrant, smooth multi-color test image."""
    img = np.zeros((height, width, 3), dtype=np.uint8)
    for y in range(height):
        for x in range(width):
            r = int(127.5 * (1 + np.sin(x / 50.0 + y / 50.0)))
            g = int(127.5 * (1 + np.cos(x / 40.0 - y / 30.0)))
            b = int(127.5 * (1 + np.sin((x + y) / 70.0)))
            img[y, x] = [b, g, r]
    return img


def random_walk_path(start_x, start_y, num_steps, width, height):
    """Generates a random walk sequence of coordinates starting from (start_x, start_y)."""
    # 4-directional moves: Up, Down, Left, Right
    moves = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    path_x = [start_x]
    path_y = [start_y]

    curr_x, curr_y = start_x, start_y

    for _ in range(num_steps - 1):
        # Pick a random movement direction
        dx, dy = moves[np.random.randint(0, len(moves))]
        curr_x = np.clip(curr_x + dx, 0, width - 1)
        curr_y = np.clip(curr_y + dy, 0, height - 1)

        path_x.append(curr_x)
        path_y.append(curr_y)

    return np.array(path_x), np.array(path_y)


def main():
    print("Initializing Wander Profile generator...")

    # 1. Load or generate static color image
    img_width, img_height = 800, 800
    source_img = generate_synthetic_image(img_width, img_height)

    # Save the input image for reference
    cv2.imwrite("input_image.png", source_img)
    print("Saved input_image.png")

    # 2. Extract pixels along a random walk path starting from the center
    center_x = img_width // 2
    center_y = img_height // 2
    num_steps = 1000

    px, py = random_walk_path(center_x, center_y, num_steps, img_width, img_height)

    # Extract the BGR pixel values at each walk coordinate
    path_pixels = source_img[py, px]  # Shape: (num_steps, 3)

    # 3. Create the continuous gradient profile image
    # Stretch horizontally to fill a nice output display width (e.g., 1000 pixels wide)
    output_width = 1000
    output_height = 200

    # Reshape extracted pixels to shape (1, num_steps, 3) for cv2 resizing
    path_strip = path_pixels.reshape(1, num_steps, 3)

    # Stretch horizontally using nearest neighbor or linear interpolation to keep colors crisp
    gradient_profile = cv2.resize(
        path_strip, (output_width, output_height), interpolation=cv2.INTER_NEAREST
    )

    # Optional: Draw the walk path onto a copy of the source image to visualize the journey
    visualization = source_img.copy()
    pts = np.array(list(zip(px, py)), dtype=np.int32)
    cv2.polylines(visualization, [pts], isClosed=False, color=(255, 255, 255), thickness=2)
    # Mark the start center
    cv2.circle(visualization, (center_x, center_y), 8, (0, 0, 255), -1)

    cv2.imwrite("walk_visualization.png", visualization)
    print("Saved walk_visualization.png")

    # 4. Save the final stretched color gradient profile
    output_filename = "gradient_profile.png"
    cv2.imwrite(output_filename, gradient_profile)
    print(f"Saved continuous random walk color gradient profile to {output_filename}")
    print("Done!")


if __name__ == "__main__":
    main()