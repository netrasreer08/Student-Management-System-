from datetime import date, timedelta
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Student, Assignment

class CRUDAPITest(APITestCase):
    def test_student_full_crud(self):
        payload = {"name": "Test Student", "roll_number": "TEST001", "email": "test@example.com", "department": "CSE", "year": 2}
        create = self.client.post("/api/students/", payload, format="json")
        self.assertEqual(create.status_code, status.HTTP_201_CREATED)
        student_id = create.data["id"]
        self.assertEqual(self.client.get("/api/students/").status_code, status.HTTP_200_OK)
        self.assertEqual(self.client.get(f"/api/students/{student_id}/").status_code, status.HTTP_200_OK)
        update = self.client.patch(f"/api/students/{student_id}/", {"year": 3}, format="json")
        self.assertEqual(update.status_code, status.HTTP_200_OK)
        self.assertEqual(update.data["year"], 3)
        delete = self.client.delete(f"/api/students/{student_id}/")
        self.assertEqual(delete.status_code, status.HTTP_204_NO_CONTENT)

    def test_student_duplicate_roll_number(self):
        Student.objects.create(name="A", roll_number="DUP001", email="a@example.com", department="CSE", year=2)
        response = self.client.post("/api/students/", {"name":"B","roll_number":"DUP001","email":"b@example.com","department":"ECE","year":2}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_assignment_validation(self):
        response = self.client.post("/api/assignments/", {"title":"","subject":"DBMS","deadline":str(date.today()+timedelta(days=2)),"priority":"High","status":"Pending"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
