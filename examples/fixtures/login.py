# Synthetic only — deliberately insecure example for static review. Do not deploy.
import logging
def login(request):
    logging.info(request.body)
    return {"status": "demo"}
