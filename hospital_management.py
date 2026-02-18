#Hospital Patient Management System
def search_by_disease(patients: list, disease: str):
    result = []
    for patient in patients:
        if patient["Disease"].lower() == disease.lower():
            result.append(patient["Name"])
    return result
def main():
    patients = [
        {"Name": "Siya", "Age": 30, "Disease": "Fever"},
        {"Name": "Jennie", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Dex", "Age": 35, "Disease": "Diabetes"},
        {"Name": "Mia", "Age": 28, "Disease": "Flu"},
        {"Name": "Leo", "Age": 50, "Disease": "Hypertension"}
    ]
    search_disease = "Diabetes"
    result = search_by_disease(patients, search_disease)
    print(f"Patients with {search_disease}:", result)
if __name__ == "__main__":
    main()