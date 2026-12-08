import asyncio
from asyncio import Condition


async def do_work(condition: Condition):
    while True:
        print('do_work: Waiting for condition lock...')

        # Wait to acquire the condition lock; once acquired, release the lock.
        async with condition:
            print('do_work: Acquired lock, releasing and waiting for condition...')
            # Wait for the event to fire; once it does, reacquire the condition lock
            await condition.wait()
            print('do_work: Condition event fired, re-acquiring lock and doing work...')
            await asyncio.sleep(1)
        # Once we exit async with block, release the condition lock.
        print('do_work: Work finished, lock released.')

async def fire_event(condition: Condition):
    while True:
        await asyncio.sleep(5)
        print('fire_event: About to notify, acquiring condition lock...')

        async with condition:
            print('fire_event: Lock acquired, notifying all workers.')
            # Notify all tasks that the event has happened.
            condition.notify_all()
        print('fire_event: Notification finished, releasing lock.')

async def main():
    condition = Condition()

    asyncio.create_task(fire_event(condition))
    await asyncio.gather(do_work(condition), do_work(condition))

asyncio.run(main())
