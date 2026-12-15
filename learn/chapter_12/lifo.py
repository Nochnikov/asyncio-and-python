import asyncio
from asyncio import Queue, LifoQueue
from dataclasses import dataclass, field


@dataclass(order=True)
class WorkItem:
    priority: int
    order: int
    data: str = field(compare=False)


async def worker(queue: Queue):
    while not queue.empty():
        # get an item from the queue, or "pop" it, from the stack.
        work_item: WorkItem = await queue.get()
        print(f'Processing work item {work_item.order}')
        queue.task_done()

async def main():
    lifo_queue = LifoQueue()

    work_items = [
        WorkItem(3, 1, 'Lowest priority first'),
        WorkItem(3, 2, 'Lowest priority second'),
        WorkItem(3, 3, 'Lowest priority third'),
        WorkItem(2, 4, 'Medium priority'),
        WorkItem(1, 5, 'High priority')
    ]

    worker_tasks = asyncio.create_task(worker(lifo_queue))

    for work in work_items:
        # Put an item into the queue, or "push" it, onto the stack.
        lifo_queue.put_nowait(work)

    await asyncio.gather(lifo_queue.join(), worker_tasks)

asyncio.run(main())