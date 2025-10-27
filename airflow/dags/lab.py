from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

with DAG(
    dag_id='simple_bash_dag',
    start_date=datetime(2023, 1, 1),
    schedule_interval=timedelta(days=1),
    catchup=False,
    tags=['example'],
) as dag:
    # Task 1: Print a message
    task_start = BashOperator(
        task_id='start_message',
        bash_command='echo "Starting the simple DAG!"',
    )

    # Task 2: Print the current date
    task_print_date = BashOperator(
        task_id='print_current_date',
        bash_command='date',
    )

    # Task 3: Print a message indicating completion
    task_end = BashOperator(
        task_id='end_message',
        bash_command='echo "Simple DAG completed successfully!"',
    )

    # Define task dependencies
    task_start >> task_print_date >> task_end
