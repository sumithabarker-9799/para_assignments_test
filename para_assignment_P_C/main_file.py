from multiprocessing import Process, Queue
import os
import time
from producer_consumer_file import producer_task, consumer_task

def main():
    producer_dir = r"C:\Users\Sumith\Documents\paralaxiom_assignment\storage_process\producer_data"
    consumer_dir = r"C:\Users\Sumith\Documents\paralaxiom_assignment\storage_process\consumer_data"

    os.makedirs(consumer_dir, exist_ok=True)

    queue = Queue()

    producer = Process(target=producer_task, args=(queue, producer_dir))
    consumer = Process(target=consumer_task, args=(queue, consumer_dir))

    start_time = time.time()

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()

    duration = time.time() - start_time
    print(f"\n✅ Thumbnail generation completed in {duration:.2f} seconds.")

if __name__ == "__main__":
    main()