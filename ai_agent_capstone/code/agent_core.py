import asyncio
import logging
from agents.classifier_agent import classify_email
from agents.extractor_agent import extract_entities
from agents.assigner_agent import assign_task
from agents.reporter_agent import generate_report
from tools.email_fetcher import fetch_unprocessed_emails
from tools.db import DB

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('agent-core')

DB_CONN = DB('agent_demo.db')

async def process_email(email_record):
    logger.info(f"Processing email id={email_record['id']}")
    # Run classifier & extractor in parallel
    classify_task = asyncio.create_task(asyncio.to_thread(classify_email, email_record['subject'], email_record['body']))
    extract_task = asyncio.create_task(asyncio.to_thread(extract_entities, email_record['body']))

    intent = await classify_task
    entities = await extract_task

    # persist results
    DB_CONN.update_email_intent(email_record['id'], intent)
    for e in entities:
        DB_CONN.insert_entity(email_record['id'], e['type'], e['text'], e.get('confidence', 0.9))

    # Assign task based on intent + entities
    task = assign_task(email_record, intent, entities)
    DB_CONN.insert_task(email_record['id'], task['assigned_to'])

    DB_CONN.mark_processed(email_record['id'])
    logger.info(f"Finished email id={email_record['id']} -> assigned {task['assigned_to']}")

async def main_loop(batch_size=10, max_iterations=1):
    # max_iterations is small for demo; set to None or high for production loops
    it = 0
    while True:
        emails = fetch_unprocessed_emails(batch_size=batch_size)
        if not emails:
            logger.info('No new emails — sleeping for 5s (demo)')
            await asyncio.sleep(5)
            if max_iterations and it >= max_iterations:
                break
            it += 1
            continue
        await asyncio.gather(*(process_email(e) for e in emails))
        if max_iterations and it >= max_iterations:
            break
        it += 1
        await asyncio.sleep(1)

if __name__ == '__main__':
    try:
        asyncio.run(main_loop(batch_size=10, max_iterations=2))
    except KeyboardInterrupt:
        logger.info('Shutting down')
