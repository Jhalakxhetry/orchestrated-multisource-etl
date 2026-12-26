import getpass, os, subprocess, sys
from prefect import flow, task

@task(retries=2, retry_delay_seconds=5)
def extract_load():
    subprocess.run([sys.executable, "scripts/extract_load.py"], check = True)


@task
def transform():
    with open("sql/transform.sql") as f:
        subprocess.run(
            ["docker","compose","exec","-T", "postgres", "psql",
             "-v", "ON_ERROR_STOP=1", "-U", "etl_user", "-d", "etl_db"],
             stdin=f, check=True)
@flow(log_prints=True)
def etl_pipeline():
    extract_load()
    transform()

if __name__=="__main__":
    if not os.getenv("DB_PASSWORD"):
        os.environ["DB_PASSWORD"] = getpass.getpass("DB password: ")
    etl_pipeline()
