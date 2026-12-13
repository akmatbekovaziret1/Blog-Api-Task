from celery import shared_task
from celery.utils.log import get_task_logger


logger = get_task_logger(__name__)


@shared_task
def periodic_log_task():
    logger.info("Blog API periodic task executed successfully.")