import os
import io
from PIL import Image

def producer_task(queue, producer_dir):
    print("Producer Started")
    count = 0

    if not os.path.exists(producer_dir):
        print(f"Producer Directory not found: {producer_dir}")
        return

    for filename in os.listdir(producer_dir):
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        file_path = os.path.join(producer_dir, filename)
        try:
            with Image.open(file_path) as img:
                img.thumbnail((128, 128))
                buffer = io.BytesIO()
                img.save(buffer, format="JPEG")
                queue.put((filename, buffer.getvalue()))
                count += 1
                print(f"Producer Created thumbnail for {filename}")
        except Exception as e:
            print(f"Producer Error processing {filename}: {e}")

    queue.put(None)
    print(f"Producer Finished. Total {count} images processed.")


def consumer_task(queue, consumer_dir):
    print("Consumer Started")
    count = 0

    if not os.path.exists(consumer_dir):
        os.makedirs(consumer_dir, exist_ok=True)

    while True:
        item = queue.get()
        if item is None:
            break

        filename, image_data = item
        base_name, _ = os.path.splitext(filename)
        new_filename = f"{base_name}-thumbnail.jpg"
        output_path = os.path.join(consumer_dir, new_filename)

        try:
            with open(output_path, "wb") as f:
                f.write(image_data)
            count += 1
            print(f"Consumer Saved {new_filename}")
        except Exception as e:
            print(f"Consumer Error saving {new_filename}: {e}")

    print(f"Consumer Finished. Total {count} thumbnails saved.")