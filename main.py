from src.ingestion.employee_ingestion import (
    read_employee_data,
    write_employee_data,
    read_employee_json,
    write_employee_json
)
from src.transformation.employee_validation import validate_employee
from src.transformation.employee_transformation import transform_employee



import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    logging.info("Starting employee pipeline")
    employees = read_employee_json("data/employees.json")
    if employees is None:
        logging.error("Pipeline stopped because ingestion failed")
        return
    
    valid_employees=[]
    rejected_employees=[]

    seen_ids=set()
    duplicate_ids=set()
    duplicate_count=0

    for employee in employees:

        is_valid, reason = validate_employee(employee)
        if is_valid:
            if employee.get("employee_id") not in seen_ids:

                valid_employees.append(employee)
                seen_ids.add(employee.get("employee_id"))

            else:
                duplicate_count+=1
                rejected_record={
                                **employee, "rejection_reason":"Duplicate employee ID"
                            }
                rejected_employees.append(rejected_record)
                duplicate_ids.add(employee.get("employee_id"))



        else:
            rejected_record={
                **employee,"rejection_reason": reason
            }
            rejected_employees.append(rejected_record)
            

    
    logging.info("%s Duplicate employee IDs: %s", duplicate_count,duplicate_ids)

    for employee in valid_employees:
        transform_employee(employee)

    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    output_file = f"data/output_employees_{timestamp}.json"
    rejected_file = f"data/rejected_employees_{timestamp}.json"

        

        
    write_employee_json(
        output_file,
        valid_employees
    )

    write_employee_json(
        rejected_file,
        rejected_employees
    )

    logging.info("Valid records: %s", len(valid_employees))
    logging.info("Rejected records: %s", len(rejected_employees))
    logging.info("total records: %s", len(employees))
    rejection_percentage = (len(rejected_employees)/(len(employees)))*100
    valid_percentage = (len(valid_employees)/(len(employees)))*100
    logging.info("Rejected records percentage: %.2f%%", rejection_percentage)
    logging.info("valid records percentage: %.2f%%", valid_percentage)


    


    logging.info("Employee pipeline completed")
    




if __name__ == "__main__":
    main()
   

