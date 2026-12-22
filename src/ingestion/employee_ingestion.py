import csv
import json
import logging


def read_employee_data(file_path):
    try:
        logging.info("Starting CSV ingestion")

        with open(file_path, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                yield row

    except FileNotFoundError:
        logging.error("Employee file not found: %s", file_path)

    finally:
        logging.info("CSV ingestion completed")


def write_employee_data(file_path, employees):
    fieldnames = ["employee_id", "name", "department", "salary"]

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(employees)

    logging.info("Employee CSV data written successfully")


def read_employee_json(file_path):
    try:
        logging.info("Starting JSON ingestion")

        with open(file_path, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        logging.error("JSON file not found: %s", file_path)
        return None

    except json.JSONDecodeError:
        logging.error("Invalid JSON format")
        return None

    finally:
        logging.info("JSON ingestion completed")


def write_employee_json(file_path, employees):
    with open(file_path, "w") as file:
        json.dump(employees, file, indent=4)

    logging.info("JSON data written successfully")