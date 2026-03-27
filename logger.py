import time
import uuid

async def log_requests(request, call_next):

    request_id = str(uuid.uuid4())
    start = time.time()

    response = await call_next(request)

    duration = time.time() - start

    with open("app/logs/api_logs.txt", "a") as f:
        f.write(
            f"{request_id} | {request.url.path} | {duration}\n"
        )

    return response