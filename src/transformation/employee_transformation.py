
def transform_employee(employee):
    employee["employee_id"]=int(employee.get("employee_id"))
    employee["name"] = employee.get("name").strip()
    employee["salary"]=float(employee.get("salary"))

    return employee
