def validate_employee(employee):
     # Check employee_id
    if not employee.get("employee_id"):
        return False, "Missing employee ID"
    
    # Check name is not empty

    if not employee.get("name"):
        return False, "Missing employee name"

    
    # Check salary is a valid positive number

    try:
        salary = float(employee.get("salary"))
    except(ValueError,TypeError):
        return False,  "Invalid salary"

    if salary<=0:
        return False, "Salary must be positive"

    
    return True, None